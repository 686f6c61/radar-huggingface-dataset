# Astera-Labs/astera-pii-redactor-eu-pro

## Resumen

Astera-Labs/astera-pii-redactor-eu-pro es un modelo de clasificación de tokens (token-classification) especializado en la detección y pseudonimización de datos personales (PII) y secretos en seis idiomas europeos: inglés, alemán, francés, español, italiano y neerlandés. Lo desarrolla Astera-Labs y se distribuye bajo licencia Apache-2.0 sin restricciones de acceso. Con 85.983.035 parámetros (aproximadamente 85,4 millones), está construido sobre el modelo base jhu-clsp/mmBERT-base, un transformer encoder multilingüe.

El modelo resuelve un problema concreto de cumplimiento normativo: identificar entidades sensibles (nombres, correos, IBAN, tarjetas, secretos) en textos empresariales para permitir su enmascaramiento o pseudonimización reversible antes de que esos datos entren en pipelines de terceros, logs o sistemas de IA. Su principal atractivo es que funciona íntegramente en CPU, sin dependencia de PyTorch en su variante ONNX INT8 (82,0 MB), lo que lo hace desplegable en entornos con recursos limitados y sin llamadas a APIs externas.

Es relevante ahora porque combina un tamaño reducido, latencia de milisegundos y una cobertura multilingüe europea con métricas declaradas de recall alto en datos no vistos, lo que encaja con las exigencias del RGPD, HIPAA y PCI-DSS en aplicaciones de procesamiento local de documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-base) para token-classification |
| Parametros totales | 85.983.035 (85,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (ONNX); pesos safetensors en transformers |
| Idiomas soportados | en, de, fr, es, it, nl (multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (INT8) |

## Arquitectura y entrenamiento

El modelo es un encoder tipo ModernBERT (derivado de jhu-clsp/mmBERT-base) adaptado a clasificación de tokens con 29 entidades canónicas de PII y secretos. Se distribuye en dos formatos: pesos safetensors para su uso con la librería transformers y un grafo ONNX cuantizado a INT8 de 82,0 MB que permite inferencia sin PyTorch mediante ONNX Runtime. La familia incluye tres tamaños (Pro de 85,4 M, Small de 35,6 M y Nano de 10,8 M), todos con la misma tarea.

El entrenamiento se apoya en varios conjuntos de datos: nvidia/Nemotron-PII, gretelai/gretel-pii-masking-en-v1, gretelai/synthetic_pii_finance_multilingual, nekomimi-llc/egemma-pii-secrets-synthetic y google-research-datasets/mbpp (este último para ejemplos negativos de código). La model card indica que la evaluación zero-shot sobre ai4privacy/pii-masking-300k se realizó con cero filas de ese dataset en entrenamiento, y que el split de test de MBPP no solapa con los negativos de código usados en training. No se detalla el número total de tokens de entrenamiento ni si hubo RLHF o DPO (no aplicable a una tarea de etiquetado). Como innovación destacable, el paquete solstrel-pii incorpora validadores deterministas de checksum (IBAN mod-97 de SEPA, Luhn, prefijos de secretos) que complementan la detección neuronal.

## Capacidades

- Detección de entidades PII y secretos en seis idiomas europeos (en, de, fr, es, it, nl) sobre 29 entidades canónicas.
- Pseudonimización reversible: genera un mapa de restauración (restore_map) que permite recuperar los valores originales.
- Validación determinista de checksums para IBAN (mod-97), tarjetas (Luhn) y prefijos de secretos, reduciendo falsos positivos.
- Inferencia en CPU sin PyTorch mediante ONNX Runtime (paquete solstrel-pii) y también vía pipeline estándar de transformers.
- Clasificación a nivel de span con estrategia de agregación simple en el pipeline.
- Baja tasa de falsos positivos sobre código fuente real (declarada 0,00 % en MBPP test).
- No incluye tool calling, agentes ni razonamiento multi-paso: es un modelo de etiquetado, no generativo.
- No soporta visión ni audio.

## Casos de uso

- Cumplimiento del RGPD en pipelines de datos: el modelo se coloca antes de enviar textos a servicios externos para enmascarar nombres, correos e IBAN, y el mapa de restauración permite recomponer los datos en el sistema de origen bajo control de acceso.
- Redacción de logs y trazas de aplicaciones: integrado en un middleware, detecta y pseudonimiza PII en tiempo de escritura de logs, con latencia de unos 19 ms para secuencias de 64 tokens en CPU.
- Anonimización previa al entrenamiento de modelos: se usa como filtro para eliminar datos personales de corpus multilingües europeos antes de usarlos en fine-tuning, con recall declarado del 97,1 % en seis idiomas.
- Atención al cliente y transcripciones: procesa conversaciones multi-turno en varios idiomas para enmascarar datos antes de almacenarlas o analizarlas, sin depender de APIs de terceros.
- Pasarelas de datos financieros: detecta IBAN, tarjetas y secretos en documentos financieros multilingües, apoyándose en los validadores de checksum para reducir falsos positivos en producción.
- Gateways de CI/CD y entornos edge: la variante Pro cabe en 82 MB y corre en CPU, lo que permite desplegarla en contenedores ligeros o en el propio runner para escanear artefactos y código.
- Procesamiento de documentos sanitarios: pseudonimiza datos de pacientes en textos clínicos antes de compartirlos con equipos de análisis, alineado con HIPAA.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | astera-pii-redactor-eu-pro (82,0 MB, Apache-2.0) | iiiorg/piiranha-v1 (1.120 MB, CC-BY-NC-ND) |
|---|---|---|
| Zero-shot ai4privacy-300k PII F2 | 77,3 % (recall 78,1 %) | 64,7 % |
| Zero-shot ai4privacy-300k Typed Span F1 | 65,9 % | no disponible |
| FPR en código Python real (MBPP test, 250 funciones) | 0,00 % (0/250) | 3,20 % (8/250) |
| Sondas empresariales multilingües y de secretos | 37/37 (0/6 FP en decoys) | 25/37 (1/6 FP en decoys) |
| Recall PII en 6 idiomas (held-out) | 97,1 % (95,1 % en capa crítica) | no disponible |
| Recall capa crítica UE en 6 idiomas (ciego) | 99,4 % | no disponible |
| FPR en documentos con negativos duros (579 docs) | 0,17 % | no disponible |

## Requisitos de hardware

- VRAM: no requiere GPU; el formato ONNX INT8 ocupa 82,0 MB y la inferencia se ejecuta en CPU con ONNX Runtime.
- GPU recomendadas: no necesarias; opcionalmente cualquier GPU compatible con ONNX Runtime o transformers si se quiere acelerar, pero el diseño está orientado a CPU.
- Cabe en cualquier equipo consumer: portátiles, contenedores pequeños y entornos edge.
- Opciones de despliegue: pipeline de transformers, ONNX Runtime vía paquete solstrel-pii, y exportación a otros runtimes que consuman ONNX.
- Latencia declarada: aproximadamente 19 ms para secuencias de 64 tokens en CPU (unos 8 ms con salida temprana en secuencias limpias de 4 tokens). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| astera-pii-redactor-eu-pro | 85,4 M | no disponible | F2 77,3 % zero-shot; FPR código 0,00 % | Apache-2.0 | Hugging Face, sin gate |
| iiiorg/piiranha-v1 | no disponible (1.120 MB) | no disponible | F2 64,7 % zero-shot; FPR código 3,20 % | CC-BY-NC-ND | Hugging Face |
| solstrel-pii-redactor-eu-small (misma familia) | 35,6 M | no disponible | no disponible (tier equilibrado) | Apache-2.0 | Hugging Face |
| solstrel-pii-redactor-eu-nano (misma familia) | 10,8 M | no disponible | no disponible (tier edge) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La pseudonimización no equivale a anonimización legal: según las directrices EDPB 01/2025, si se conserva el restore_map el texto sigue siendo dato personal y debe tratarse con los mismos controles de acceso y retención que los datos originales.
- Es una capa más de defensa en profundidad: conviene combinarla con validadores de checksum y controles de acceso, no sustituirlos.
- El recall no es del 100 %: en la evaluación zero-shot sobre ai4privacy-300k el recall es del 78,1 %, por lo que pueden escaparse entidades, especialmente en dominios alejados del entrenamiento.
- Cobertura idiomática limitada a seis idiomas europeos; otros idiomas no están soportados de forma declarada.
- No es un modelo generativo: no razona, no hace tool calling ni soporta agentes.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- La model card se trunca en la sección de limitaciones conocidas, por lo que puede haber caveats adicionales no recogidos aquí.
- Riesgo de alucinación no aplicable en sentido estricto (tarea de etiquetado), pero sí de falsos positivos y falsos negativos en spans ambiguos.

## Enlaces

- Hugging Face: https://huggingface.co/Astera-Labs/astera-pii-redactor-eu-pro
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Repositorio GitHub (referenciado en la model card): https://github.com/Solstrel-Labs/solstrel-pii-redactor-eu
- Demo interactiva (Space): https://huggingface.co/spaces/Solstrel-Labs/solstrel-pii-redactor-eu-demo
- Notebook de benchmark en CPU: https://colab.research.google.com/github/Solstrel-Labs/solstrel-pii-redactor-eu/blob/main/notebooks/benchmark_my_data.ipynb
- Notebook de localización y reentrenamiento: https://colab.research.google.com/github/Solstrel-Labs/solstrel-pii-redactor-eu/blob/main/notebooks/localize_and_finetune.ipynb
- Dataset de evaluación: https://huggingface.co/datasets/ai4privacy/pii-masking-300k
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
