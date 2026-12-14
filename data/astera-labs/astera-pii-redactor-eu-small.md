# Astera-Labs/astera-pii-redactor-eu-small

## Resumen

Astera-pii-redactor-eu-small es un modelo de clasificación de tokens (token-classification) especializado en la detección y pseudonimización de datos personales (PII) y secretos en textos. Lo desarrolla Astera-Labs y se distribuye bajo licencia Apache-2.0, sin gating. Con 35,6 millones de parámetros y un peso INT8 ONNX de 34,4 MB, está pensado para ejecutarse en CPU con una latencia de aproximadamente 10,4 ms para secuencias de 64 tokens, lo que lo convierte en una opción viable para despliegues de cumplimiento normativo en entornos empresariales sin dependencia de APIs externas.

El modelo deriva de jhu-clsp/mmBERT-small, una arquitectura ModernBERT multilingüe, y está afinado para reconocer 29 entidades canónicas de PII y secretos en seis idiomas europeos: inglés, alemán, francés, español, italiano y neerlandés. Su relevancia actual radica en que aborda la necesidad de redactar o pseudonimizar información sensible conforme al RGPD, HIPAA y PCI-DSS con un coste computacional mínimo, algo crítico para pipelines de datos, logs y atención al cliente donde el volumen es alto y el presupuesto de inferencia es bajo.

La familia incluye tres variantes (Pro, Small y Nano) que cubren desde el máximo recall multilingüe hasta el despliegue en edge y CI/CD. Este checkpoint Small se posiciona como el valor por defecto equilibrado para producción en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base jhu-clsp/mmBERT-small |
| Parametros totales | 35.766.203 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (ONNX); pesos safetensors en precisión original |
| Idiomas soportados | en, de, fr, es, it, nl |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (INT8) |

## Arquitectura y entrenamiento

El modelo se basa en ModernBERT, un encoder transformer que incorpora mecanismos de atención eficiente y está diseñado para tareas de comprensión y clasificación de tokens. El checkpoint parte de jhu-clsp/mmBERT-small, un modelo multilingüe preentrenado, y se afina mediante token-classification para la detección de entidades PII y secretos. La model card menciona una innovación de despliegue denominada Split-Graph L4 Early-Exit, que permite una salida temprana en documentos empresariales limpios y reduce la latencia a unos 3,6 ms en esos casos.

Los datos de entrenamiento incluyen los conjuntos nvidia/Nemotron-PII, gretelai/gretel-pii-masking-en-v1, gretelai/synthetic_pii_finance_multilingual, nekomimi-llc/egemma-pii-secrets-synthetic y google-research-datasets/mbpp (usado como negativo de código). No se especifica el número total de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO, aunque por la naturaleza de la tarea (NER) es probable que se trate de aprendizaje supervisado con etiquetas de spans. La evaluación zero-shot se realiza sobre ai4privacy/pii-masking-300k sin haber usado ninguna fila de ese dataset en entrenamiento, lo que refuerza la validez de las métricas reportadas.

## Capacidades

- Detección y clasificación de 29 entidades PII y secretos (nombres, direcciones, correos, cuentas bancarias, identificadores, etc.).
- Pseudonimización: genera un mapa de restauración (`restore_map`) que permite revertir la transformación, manteniendo la condición de dato personal pseudonimizado según las directrices del EDPB.
- Multilingüe: cubre inglés, alemán, francés, español, italiano y neerlandés.
- Inferencia en CPU sin PyTorch mediante el paquete `solstrel-pii` y runtime ONNX.
- Integración con el pipeline `token-classification` de transformers.
- Capacidad de operar sobre código fuente sin falsos positivos (0% FPR en el conjunto MBPP test).
- Soporte de salida temprana (early-exit) para documentos limpios, optimizando latencia.

## Casos de uso

- Redacción de logs y trazas de aplicaciones: el modelo puede procesar flujos de logs en tiempo real en CPU, detectando correos, IPs, nombres y tokens antes de que se almacenen en sistemas de observabilidad, cumpliendo con RGPD sin enviar datos a terceros.
- Pseudonimización de datos para entrenamiento de modelos: antes de usar un corpus multilingüe para fine-tuning, se pasa por el redactor para sustituir entidades por marcadores y conservar el mapa de restauración si se necesita trazabilidad.
- Cumplimiento en atención al cliente: en transcripciones de chat o correo, el modelo identifica y enmascara datos personales en seis idiomas europeos, lo que facilita el cumplimiento de HIPAA y PCI-DSS en centros de contacto.
- Gateways de API y middleware de privacidad: al ser un modelo de 34,4 MB con latencia de ~10 ms, puede desplegarse como sidecar en un API gateway para inspeccionar y redactar payloads antes de reenviarlos a servicios externos.
- Anonimización de datasets para investigación: investigadores que manejan datos clínicos o financieros pueden usar el modelo para eliminar PII antes de compartir conjuntos de datos, manteniendo la coherencia mediante pseudónimos.
- Integración en CI/CD para escaneo de secretos: con 0% de falsos positivos en código Python real, el modelo puede incorporarse a pipelines de integración continua para detectar claves API, contraseñas o tokens en repositorios sin bloquear builds por falsas alarmas.
- Procesamiento de documentos empresariales en lote: la salida temprana L4 permite procesar grandes volúmenes de documentos limpios con una latencia de ~3,6 ms, ideal para tareas de clasificación y redacción masiva.

## Benchmarks y rendimiento

Los datos provienen del model-index de la model card y no están verificados de forma independiente.

| Benchmark | astera-pii-redactor-eu-small | iiiorg/piiranha-v1 |
|---|---|---|
| Zero-Shot ai4privacy-300k PII F1 | 76,14% | no disponible |
| Zero-Shot ai4privacy-300k PII F2 | 71,85% | 64,7% |
| Zero-Shot ai4privacy-300k Typed Span F1 | 67,66% | no disponible |
| FPR en código Python real (MBPP test, 250 funciones) | 0,00% (0/250) | 3,20% (8/250) |
| Sondas empresariales multilingües y secretos | 36/37 (0/6 FP en decoys) | 25/37 (1/6 FP en decoys) |
| F1 / Recall PII en 6 idiomas (held-out) | 97,1% / 96,1% | no disponible |
| Recall crítico UE en 6 idiomas (ciego) | 98,0% | no disponible |
| FPR en documentos empresariales hard-negative (579 docs) | 0,17% (100% salida temprana L4) | no disponible |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo está diseñado para inferencia en CPU. En formato INT8 ONNX ocupa 34,4 MB en disco y una fracción similar en memoria.
- GPU recomendadas: no aplica para el caso de uso principal; cualquier GPU moderna puede ejecutarlo, pero no es necesario.
- Cabe en cualquier CPU consumer; no se requiere GPU dedicada. Para despliegues de alto throughput se recomienda un servidor con CPU multinúcleo.
- Opciones de despliegue: pipeline de transformers (PyTorch), runtime ONNX (paquete `solstrel-pii`), y potencialmente servidores de inferencia compatibles con ONNX Runtime. No se mencionan vLLM, llama.cpp ni Ollama, ya que no es un modelo generativo.
- Latencia: ~10,4 ms para L=64 en CPU; ~3,6 ms con salida temprana L4 en documentos limpios. Throughput no especificado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Latencia CPU | Notas |
|---|---|---|---|---|---|---|
| astera-pii-redactor-eu-small | 35,6M | no disponible | Apache-2.0 | safetensors, ONNX INT8 | ~10,4 ms | 6 idiomas, 29 entidades, 0% FPR en código |
| iiiorg/piiranha-v1 | no disponible (1.120 MB) | no disponible | CC-BY-NC-ND | no disponible | no disponible | Restringido para uso comercial; F2 64,7% |
| Solstrel-Labs/solstrel-pii-redactor-eu-pro | 85,4M | no disponible | Apache-2.0 | safetensors, ONNX INT8 | ~19 ms | Mayor recall multilingüe, misma familia |
| Solstrel-Labs/solstrel-pii-redactor-eu-nano | 10,8M | no disponible | Apache-2.0 | safetensors, ONNX INT8 | ~3,5 ms | Edge y CI/CD |

## Limitaciones y advertencias

- El modelo está entrenado y validado únicamente en seis idiomas europeos; no se ha validado en polaco, lenguas nórdicas, checo, lenguas de Europa del Este ni CJK.
- La pseudonimización no equivale a anonimización legal: si se conserva el `restore_map`, el texto sigue siendo dato personal según el RGPD (directrices EDPB 01/2025).
- El recall zero-shot es inferior al de la variante Pro; el modelo Small prioriza precisión sobre exhaustividad, por lo que puede omitir entidades poco frecuentes o con formatos atípicos.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede haber falsos negativos y falsos positivos en la detección de entidades; se recomienda validación en el dominio específico.
- Aunque la licencia es Apache-2.0, el uso en producción debe considerar las obligaciones normativas de protección de datos, que recaen sobre el responsable del tratamiento.
- No se dispone de información sobre sesgos demográficos o lingüísticos específicos; se desconoce el impacto en variedades dialectales.
- La longitud máxima de contexto no está documentada; para textos largos puede requerir segmentación.

## Enlaces

- [Hugging Face: Astera-Labs/astera-pii-redactor-eu-small](https://huggingface.co/Astera-Labs/astera-pii-redactor-eu-small)
- [GitHub: Solstrel-Labs/solstrel-pii-redactor-eu](https://github.com/Solstrel-Labs/solstrel-pii-redactor-eu)
- [Demo interactiva en Hugging Face Spaces](https://huggingface.co/spaces/Solstrel-Labs/solstrel-pii-redactor-eu-demo)
- [Notebook de benchmark en Colab](https://colab.research.google.com/github/Solstrel-Labs/solstrel-pii-redactor-eu/blob/main/notebooks/benchmark_my_data.ipynb)
- [Notebook de localización y fine-tuning](https://colab.research.google.com/github/Solstrel-Labs/solstrel-pii-redactor-eu/blob/main/notebooks/localize_and_finetune.ipynb)
- [Modelo base: jhu-clsp/mmBERT-small](https://huggingface.co/jhu-clsp/mmBERT-small)
- [Dataset ai4privacy/pii-masking-300k](https://huggingface.co/datasets/ai4privacy/pii-masking-300k)
- [Dataset nvidia/Nemotron-PII](https://huggingface.co/datasets/nvidia/Nemotron-PII)
- [Dataset gretelai/gretel-pii-masking-en-v1](https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1)
- [Dataset gretelai/synthetic_pii_finance_multilingual](https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual)
- [Dataset nekomimi-llc/egemma-pii-secrets-synthetic](https://huggingface.co/datasets/nekomimi-llc/egemma-pii-secrets-synthetic)
- [Dataset google-research-datasets/mbpp](https://huggingface.co/datasets/google-research-datasets/mbpp)
