# Astera-Labs/astera-pii-redactor-eu-small

## Resumen

Astera-Labs/astera-pii-redactor-eu-small es un modelo de clasificación de tokens (token-classification) especializado en detección de información personal identificable (PII) y secretos en textos multilingües. Se construye mediante fine-tuning de jhu-clsp/mmBERT-small, un modelo encoder de la familia ModernBERT, y cuenta con 35,7 millones de parámetros totales, lo que lo sitúa en la gama compacta para inferencia en CPU.

El modelo cubre seis idiomas europeos (inglés, alemán, francés, español, italiano y neerlandés) y está orientado a casos de cumplimiento normativo (RGPD, HIPAA, PCI-DSS) y pseudonimización en flujos empresariales. Su relevancia actual radica en que ofrece una alternativa de código abierto (licencia Apache 2.0) que puede ejecutarse localmente sin llamadas a API externas, con latencias del orden de milisegundos en CPU y un tamaño de repositorio de 0,3 GB.

La model card menciona que el modelo se distribuye también en formato ONNX INT8 (34,4 MB) y que forma parte de una familia de tres variantes (pro, small y nano) orientadas a distintos equilibrios entre precisión y coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-small) |
| Parametros totales | 35.766.203 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (ONNX); pesos safetensors en precisión completa en el repo |
| Idiomas soportados | en, de, fr, es, it, nl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (INT8) |

## Arquitectura y entrenamiento

El modelo se basa en jhu-clsp/mmBERT-small, un encoder de la familia ModernBERT optimizado para eficiencia computacional y contexto extendido. Sobre esa base se realizó un fine-tuning para la tarea de token-classification con el objetivo de detectar entidades PII y secretos en textos multilingües. La model card indica que el entrenamiento se llevó a cabo con una GPU NVIDIA L4 o A100 en la nube (EE. UU.), con unas emisiones estimadas de 22 kg de CO2 equivalente.

Los conjuntos de datos empleados en el entrenamiento incluyen nvidia/Nemotron-PII, gretelai/gretel-pii-masking-en-v1, gretelai/synthetic_pii_finance_multilingual, nekomimi-llc/egemma-pii-secrets-synthetic y google-research-datasets/mbpp (este último utilizado para negativos de código). La model card destaca que no se usó ninguna fila de ai4privacy/pii-masking-300k en el entrenamiento, lo que permite una evaluación zero-shot estricta sobre ese benchmark.

Entre las innovaciones técnicas mencionadas figura una estrategia de "Split-Graph L4 Early-Exit" que reduce la latencia en documentos empresariales limpios (aproximadamente 3,6 ms frente a 10,4 ms en el caso general). También se menciona la disponibilidad de una librería propia (solstrel-pii) para inferencia ONNX en CPU sin dependencia de PyTorch.

## Capacidades

- Detección de entidades PII en seis idiomas europeos (en, de, fr, es, it, nl).
- Detección de secretos y credenciales (la model card menciona "secrets" en los datasets y en las pruebas empresariales).
- Pseudonimización: sustitución de entidades detectadas por marcadores como `<PERSON_1>`, `<EMAIL_1>`, `<BANK_ACCOUNT_1>`, con generación de un mapa de restauración (`restore_map`).
- Clasificación de tokens con 29 entidades canónicas en la evaluación zero-shot.
- Ejecución en CPU con latencias de milisegundos y sin llamadas a API externas.
- Integración con el pipeline estándar de `transformers` (`token-classification`, `aggregation_strategy="simple"`).
- Soporte de inferencia ONNX INT8 mediante la librería `solstrel-pii`.
- No se indica soporte de tool calling, agentes, visión, audio ni modo de razonamiento (etiquetas think).

## Casos de uso

- Redacción de PII en atención al cliente: el modelo puede procesar conversaciones o tickets antes de almacenarlos o enviarlos a sistemas externos, sustituyendo nombres, correos y cuentas bancarias por marcadores pseudonimizados. Su latencia de ~10 ms en CPU permite integrarlo en línea sin añadir coste apreciable.
- Cumplimiento RGPD en pipelines de datos: antes de exportar registros a entornos de analítica o entrenamiento, el modelo detecta y pseudonimiza PII en textos en seis idiomas europeos, reduciendo el riesgo de exposición de datos personales.
- Enmascarado de secretos en logs y código: la model card reporta una tasa de falsos positivos del 0 % en 250 funciones Python de MBPP, lo que lo hace adecuado para preprocesar logs o repositorios antes de compartirlos con terceros.
- Pseudonimización en entornos sanitarios o financieros: la detección de entidades como cuentas bancarias y datos personales encaja con requisitos HIPAA y PCI-DSS mencionados en las etiquetas del modelo.
- Filtrado previo a modelos generativos: como etapa de preprocesado antes de enviar texto a un LLM externo, el modelo reduce la fuga de datos personales en la petición.
- Gateways de alta concurrencia o entornos edge: la variante small (34,4 MB INT8) y la existencia de una variante nano (10,5 MB) permiten desplegar la detección en dispositivos con recursos limitados o en pasarelas de alto throughput.
- Evaluación de calidad de datos: el modelo puede usarse para auditar conjuntos de datos y detectar presencia de PII antes de su publicación o uso en entrenamiento.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el model-index (no verificados) son los siguientes:

| Benchmark | Metrica | Valor |
|---|---|---|
| ai4privacy/pii-masking-300k (validation, zero-shot, 29 entidades) | Zero-Shot PII F1 (%) | 76,14 |
| ai4privacy/pii-masking-300k (validation, zero-shot, 29 entidades) | Zero-Shot PII F2 (%) | 71,85 |
| ai4privacy/pii-masking-300k (validation, zero-shot, 29 entidades) | Zero-Shot Typed Span F1 (%) | 67,66 |
| MBPP test (250 funciones Python) | Code False-Positive Rate (%) | 0,00 |

La model card incluye además una comparativa con iiiorg/piiranha-v1 (1.120 MB, CC-BY-NC-ND) en la que se reportan, para el modelo small: F2 zero-shot de 71,9 % frente a 64,7 %; FPR en código Python de 0,00 % (0/250) frente a 3,20 % (8/250); 36/37 en sondas empresariales multilingües y de secretos frente a 25/37; F1/recall en PII en seis idiomas de 97,1 %/96,1 %; recall en nivel crítico UE a ciegas de 98,0 %; y FPR en 579 documentos con negativos difíciles de 0,17 %. Estos datos provienen de la model card y no están verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 35,7 M de parámetros, la inferencia en FP32 requeriría del orden de 150 MB, y en INT8 ONNX el modelo ocupa 34,4 MB en disco.
- GPU recomendadas: no se especifican; el modelo está diseñado para ejecución en CPU. La model card cita NVIDIA L4 y A100 únicamente para el entrenamiento.
- Cabe en GPU consumer: sí, con cualquier GPU con al menos ~1 GB de VRAM libre; también funciona en CPU sin GPU.
- Opciones de despliegue: pipeline de `transformers`, ONNX Runtime mediante la librería `solstrel-pii`, y presumiblemente cualquier runtime compatible con ONNX (no se detallan otras opciones como vLLM, llama.cpp u Ollama, que no aplican a un modelo de clasificación de tokens).
- Latencia y throughput estimados: ~10,4 ms en CPU para L=64 en el caso general, y ~3,6 ms con la salida temprana L4 en documentos limpios (datos de la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Astera-Labs/astera-pii-redactor-eu-small | 35,7 M | No disponible | F1 zero-shot 76,1 %; FPR código 0 % | Apache 2.0 | Hugging Face |
| iiiorg/piiranha-v1 | No disponible (repo 1.120 MB) | No disponible | F2 zero-shot 64,7 %; FPR código 3,2 % | CC-BY-NC-ND | Hugging Face |
| Astera-Labs/astera-pii-redactor-eu-pro | 85,4 M | No disponible | No disponible en la información | Apache 2.0 | Hugging Face |
| Astera-Labs/astera-pii-redactor-eu-nano | 10,8 M | No disponible | No disponible en la información | No disponible | Hugging Face |

La comparativa con piiranha-v1 procede de la propia model card del autor y no ha sido verificada de forma independiente. Las variantes pro y nano pertenecen a la misma familia y se diferencian por tamaño y latencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan sesgos específicos en la información proporcionada.
- Riesgo de alucinación: al ser un modelo de clasificación de tokens, no genera texto libre; el riesgo principal es de falsos positivos y falsos negativos en la detección de entidades.
- Limitaciones de contexto e idioma: el modelo está entrenado y evaluado explícitamente en seis idiomas (en, de, fr, es, it, nl). La model card indica que idiomas como polaco, nórdicos, checo, europeos del este y CJK quedan fuera del alcance. La longitud máxima de contexto no está disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card advierte que, cuando la salida se acompaña de un `restore_map`, el texto transformado sigue siendo dato personal pseudonimizado según el RGPD (directrices EDPB 01/2025), no anonimización legal.
- Caveats para producción: los benchmarks declarados no están verificados de forma independiente (`verified: false` en el model-index); la evaluación zero-shot sobre ai4privacy se realizó con un mapeo canónico de 29 entidades, por lo que los resultados pueden variar con otros esquemas de etiquetado. El modelo no es un LLM y no debe esperarse de él generación de texto ni razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Astera-Labs/astera-pii-redactor-eu-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Repositorio GitHub (según la model card): https://github.com/Solstrel-Labs/solstrel-pii-redactor-eu
- Demo interactiva (según la model card): https://huggingface.co/spaces/Solstrel-Labs/solstrel-pii-redactor-eu-demo
- Notebook de benchmark en CPU (según la model card): https://colab.research.google.com/github/Solstrel-Labs/solstrel-pii-redactor-eu/blob/main/notebooks/benchmark_my_data.ipynb
- Notebook de localización y fine-tuning (según la model card): https://colab.research.google.com/github/Solstrel-Labs/solstrel-pii-redactor-eu/blob/main/notebooks/localize_and_finetune.ipynb
- Variante pro: https://huggingface.co/Solstrel-Labs/solstrel-pii-redactor-eu-pro
- Variante nano: https://huggingface.co/Solstrel-Labs/solstrel-pii-redactor-eu-nano
- Dataset de evaluación zero-shot: https://huggingface.co/datasets/ai4privacy/pii-masking-300k
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset Gretel PII masking (EN): https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
- Dataset Gretel PII finance multilingüe: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Dataset Egemma PII secrets: https://huggingface.co/datasets/nekomimi-llc/egemma-pii-secrets-synthetic

Nota: los resultados de búsqueda web proporcionados corresponden a entidades no relacionadas con el modelo (Astera cooperativa, iluminación LED, etc.) y no se han incluido como enlaces relevantes.
