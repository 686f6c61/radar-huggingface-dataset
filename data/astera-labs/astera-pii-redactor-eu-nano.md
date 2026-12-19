# Astera-Labs/astera-pii-redactor-eu-nano

## Resumen

Astera PII Redactor EU Nano es un modelo de clasificación de tokens (token-classification) especializado en la detección y pseudonimización de datos personales identificables (PII) y secretos en texto multilingüe. Lo desarrolla Astera-Labs y se publica bajo licencia Apache-2.0, sin gating, lo que permite su uso comercial sin restricciones. Deriva del modelo base jhu-clsp/mmBERT-small, una arquitectura ModernBERT multilingüe, y se distribuye principalmente en formato ONNX cuantizado a INT8.

Con 10.843.099 parámetros y un tamaño en disco de 10,5 MB en ONNX INT8, el modelo está diseñado para inferencia en CPU, navegador (WASM), pipelines de CI/CD y pasarelas de alto rendimiento, con una latencia declarada de entre 3,5 y 4,1 ms en CPU estándar y sin llamadas a APIs externas. Cubre seis idiomas europeos (inglés, alemán, francés, español, italiano y neerlandés) y detecta 29 entidades distintas, incluyendo identificadores de cuenta, tarjetas de crédito, fechas de nacimiento, coordenadas y secretos.

Su relevancia actual radica en que ofrece una alternativa ligera y de código abierto para cumplimiento normativo (RGPD, HIPAA, PCI-DSS) en entornos donde no es viable desplegar modelos de varios cientos de megabytes o enviar datos a servicios en la nube. Compite directamente con soluciones como piiranha-v1 (1.120 MB, licencia CC-BY-NC-ND), superándola en algunos benchmarks declarados por el autor con un modelo dos órdenes de magnitud más pequeño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), basado en jhu-clsp/mmBERT-small |
| Parámetros totales | 10.843.099 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT8 (ONNX), safetensors en precisión completa |
| Idiomas soportados | en, de, fr, es, it, nl |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre jhu-clsp/mmBERT-small, un encoder de la familia ModernBERT adaptado a múltiples idiomas europeos. La tarea es de clasificación de tokens (NER) con 29 etiquetas de entidad, orientada a la detección de PII y secretos. La arquitectura resultante tiene 4 capas y un vocabulario de aproximadamente 8.000 tokens, según se desprende de la model card, lo que explica su reducido tamaño y su baja latencia en CPU.

El ajuste fino se realizó sobre una combinación de datasets: nvidia/Nemotron-PII, gretelai/gretel-pii-masking-en-v1, gretelai/synthetic_pii_finance_multilingual, nekomimi-llc/egemma-pii-secrets-synthetic y google-research-datasets/mbpp (usado como fuente de negativos de código). El autor declara que no se empleó ninguna fila de ai4privacy/pii-masking-300k durante el entrenamiento, de modo que la evaluación sobre ese dataset es estrictamente zero-shot. La model card indica un coste estimado de 14,0 kg de CO2eq para el ajuste fino, realizado en una NVIDIA L4 o A100 en la nube (EE. UU.). No se especifica el número total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO, que en un modelo de clasificación de tokens no son habituales.

## Capacidades

- Detección de PII y secretos en texto multilingüe con 29 tipos de entidad, entre ellos ACCOUNT_ID, AGE, BANK_ACCOUNT, COORDINATE, CREDIT_CARD, CREDIT_CARD_CVV, DATE, DATE_OF_BIRTH y DEVICE (la lista completa no está disponible en la información proporcionada).
- Pseudonimización: el paquete solstrel-pii devuelve el texto enmascarado junto con un mapa de restauración (restore_map) para recuperar los valores originales.
- Clasificación de tokens (NER) compatible con el pipeline token-classification de transformers en las variantes small y pro; la variante nano se distribuye con la librería onnx y el paquete solstrel-pii.
- Inferencia en CPU y en navegador mediante ONNX Runtime y WASM, sin dependencias de PyTorch ni llamadas a APIs externas.
- Soporte multilingüe en seis idiomas europeos: inglés, alemán, francés, español, italiano y neerlandés.
- Bajo índice de falsos positivos en código fuente Python real (0,00 % en el split de test de MBPP según el autor).
- No se declaran capacidades de generación de texto, razonamiento, tool calling, agentes ni visión; es un modelo exclusivamente de etiquetado de tokens.

## Casos de uso

- Pseudonimización de logs en producción: el modelo procesa líneas de log en unos 3,5–4,1 ms por secuencia en CPU, lo que permite enmascarar correos, IPs, identificadores de cuenta y secretos en tiempo real dentro de una pasarela o colector de logs sin enviar datos a servicios externos.
- Cumplimiento RGPD en pipelines de datos: antes de almacenar o exportar textos de clientes, el modelo detecta y sustituye PII, generando un restore_map que permite la reversibilidad controlada cuando el proceso legal lo exige.
- Anonimización previa a entrenamiento de modelos: como filtro en etapas de preprocesado para eliminar datos personales de corpus antes de usarlos en ajuste fino, gracias a su baja latencia y a su ejecución en CPU.
- Integración en CI/CD: el modelo se puede ejecutar en runners de integración continua para escanear artefactos, ficheros de configuración o fixtures de test en busca de secretos y credenciales, con un coste de recursos mínimo (10,5 MB en disco).
- Procesamiento en el navegador: mediante ONNX Runtime Web o WASM, se puede enmascarar texto en aplicaciones web del lado del cliente antes de enviarlo al servidor, reduciendo la exposición de datos personales.
- Atención al cliente y formularios: redacción automática de campos libres en tickets o formularios para cumplir con PCI-DSS (tarjetas, CVV) y HIPAA (datos de salud) antes de persistir la información.
- Enmascarado en documentación técnica y código: el 0,00 % de falsos positivos declarado en código Python real lo hace adecuado para escanear repositorios y documentación sin generar ruido excesivo.

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Benchmark | astera-pii-redactor-eu-nano (10,5 MB, Apache-2.0) | iiiorg/piiranha-v1 (1.120 MB, CC-BY-NC-ND) |
|---|---|---|
| Zero-Shot ai4privacy-300k PII F2 (%) | 65,8 | 64,7 |
| Zero-Shot Typed Span F1 (%) | 61,36 | No disponible |
| Real Python Code FPR (MBPP test, 250 funciones) | 0,00 % (0/250) | 3,20 % (8/250) |
| Enterprise Multilingual & Secrets Probes | 35/37 (0/6 decoy FP) | 25/37 (1/6 decoy FP) |
| Held-Out 6-Lang Critical-Tier Recall / F1 | 99,0 % / 97,9 % | No disponible |
| Blind 6-Lang EU Critical-Tier Recall | 93,5 % | No disponible |
| Enterprise Hard-Negative Doc FPR (579 docs) | 0,00 % (4,1 ms CPU) | No disponible |

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en inferencia con ONNX INT8; el modelo pesa 10,5 MB en disco y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU estándar con 3,5–4,1 ms de latencia declarada para L=64. En GPU, cualquier tarjeta como RTX 4090, L4 o A100 puede ejecutarlo, pero el beneficio es marginal frente a CPU.
- Cabe en cualquier GPU consumer (RTX 3060, 4060, 4090) y en dispositivos edge; también en navegador vía WASM.
- Opciones de despliegue: ONNX Runtime (CPU y Web/WASM), paquete solstrel-pii, y pipeline token-classification de transformers para las variantes small y pro. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de clasificación de tokens.
- Latencia y throughput: 3,5 ms por secuencia en CPU para L=64 según el autor; 4,1 ms en el benchmark de documentos con negativos difíciles. No se proporcionan cifras de throughput (secuencias por segundo).

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño INT8 | Contexto | Licencia | Rendimiento declarado |
|---|---|---|---|---|---|
| astera-pii-redactor-eu-nano | 10,8 M | 10,5 MB | No disponible | Apache-2.0 | F2 65,8 %; FPR código 0,00 % |
| astera-pii-redactor-eu-small | 35,6 M | 34,4 MB | No disponible | Apache-2.0 | No disponible en la información proporcionada |
| astera-pii-redactor-eu-pro | 85,4 M | 82,0 MB | No disponible | Apache-2.0 | No disponible en la información proporcionada |
| iiiorg/piiranha-v1 | No disponible | 1.120 MB | No disponible | CC-BY-NC-ND | F2 64,7 %; FPR código 3,20 % |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de otros modelos de redacción de PII en la información proporcionada.

## Limitaciones y advertencias

- Capacidad reducida por arquitectura: con 4 capas y un vocabulario de unos 8.000 tokens, el modelo rinde peor que small y pro en prosa ruidosa fuera de distribución y en tipado de entidades ambiguo. Para documentos complejos donde la exhaustividad importa más que la latencia, se recomienda usar small o pro.
- Ámbito lingüístico limitado: solo se ha entrenado y evaluado en seis idiomas (en, de, fr, es, it, nl); el rendimiento en otros idiomas no está garantizado.
- Pseudonimización frente a anonimización: según las directrices del EDPB 01/2025, si la salida se acompaña de un restore_map, el texto resultante sigue siendo dato personal pseudonimizado bajo el RGPD, no anonimización legal.
- Riesgo de falsos negativos y positivos: el F2 zero-shot de 65,8 % indica que en datos fuera de distribución la exhaustividad es moderada; en entornos regulados conviene combinar con reglas o revisión humana.
- Sesgos: no se documentan sesgos específicos en la información disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin restricciones; no obstante, el uso del modelo no exime del cumplimiento normativo aplicable (RGPD, HIPAA, PCI-DSS).
- Compatibilidad: la variante nano no se integra directamente con transformers.pipeline("token-classification"); para ello deben usarse small o pro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Astera-Labs/astera-pii-redactor-eu-nano
- Repositorio GitHub: https://github.com/Solstrel-Labs/solstrel-pii-redactor-eu
- Demo interactiva (Space): https://huggingface.co/spaces/Solstrel-Labs/solstrel-pii-redactor-eu-demo
- Notebook de benchmark en CPU (Colab): https://colab.research.google.com/github/Solstrel-Labs/solstrel-pii-redactor-eu/blob/main/notebooks/benchmark_my_data.ipynb
- Notebook de localización y reentrenamiento (Colab): https://colab.research.google.com/github/Solstrel-Labs/solstrel-pii-redactor-eu/blob/main/notebooks/localize_and_finetune.ipynb
- Variante small: https://huggingface.co/Solstrel-Labs/solstrel-pii-redactor-eu-small
- Variante pro: https://huggingface.co/Solstrel-Labs/solstrel-pii-redactor-eu-pro
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
