# Abdelhadi04/banking77-distilbert

## Resumen

`banking77-distilbert` es un modelo de clasificación de texto desarrollado por Abdelhadi04 que detecta la intención (intent detection) de mensajes breves de atención al cliente bancaria en inglés. Clasifica la entrada en una de 77 intenciones fijas definidas en el conjunto de datos BANKING77 (por ejemplo, `card_arrival` para «My card has not arrived yet»). Está construido mediante fine-tuning completo de `distilbert/distilbert-base-uncased` con una nueva cabeza de 77 clases.

El modelo se creó como proyecto de curso (Computing Systems for Data Science and AI, Al-Ahliyya Amman University) centrado en evaluación de hardware, cuantización y despliegue, por lo que se publican variantes en FP32 y en INT8 dinámico exportadas a ONNX. El interés práctico reside en su tamaño reducido (67 MB en INT8) y su baja latencia en CPU (2,60 ms por mensaje con 4 hilos), lo que lo hace apto para enrutado de consultas en sistemas de atención al cliente con recursos limitados.

No es un modelo de propósito general: es un clasificador cerrado de dominio bancario, solo en inglés y sin clase «unknown», por lo que cualquier mensaje fuera de las 77 intenciones se asigna a la más probable. No debe usarse para decisiones financieras automatizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT), con cabeza de clasificación de 77 clases |
| Parametros totales | 67.012.685 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (longitud máxima usada en entrenamiento e inferencia) |
| Tipos de cuantizacion | ONNX FP32 y ONNX INT8 dinámico; pesos PyTorch en FP32 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32), ONNX (FP32 e INT8) |
| Tamano del repositorio | 0,6 GB |
| Pipeline | text-classification (intent-detection) |
| Dataset de entrenamiento | PolyAI/banking77 (CC BY 4.0) |
| Modelo base | distilbert/distilbert-base-uncased |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura DistilBERT descrita en Sanh et al. (2019): un encoder transformer de 6 capas obtenido por destilación de BERT, sin segment embeddings. Se ha realizado fine-tuning completo de todos los pesos sobre el corpus BANKING77 de Casanueva et al. (2020), que contiene 13.083 mensajes de atención al cliente bancaria en inglés distribuidos en 77 intenciones (partición oficial: 10.003 de entrenamiento y 3.080 de test).

El preprocesado eliminó duplicados del conjunto de entrenamiento y copias exactas o casi idénticas de mensajes de test (similitud coseno TF-IDF ≥ 0,95; 78 mensajes eliminados). El resto se dividió 90/10 de forma estratificada (semilla 42) en 8.932 mensajes de entrenamiento y 993 de validación; el test oficial se reservó íntegro para la evaluación final. El entrenamiento se realizó durante 4 épocas, con batch de 32, optimizador AdamW (lr 5e-5, weight decay 0,01), esquema lineal con 10 % de warmup, precisión mixta bf16, longitud máxima de 64 tokens y semilla 42. Se conservó la época con mejor macro-F1 de validación (época 3). El cómputo se ejecutó en una NVIDIA GeForce RTX 4060 Ti (8 GB), con unos 55 s de entrenamiento y un pico de memoria GPU asignada de 1.365 MB.

## Capacidades

- Clasificación de intención en inglés sobre mensajes cortos de banca online, en 77 clases predefinidas.
- Detección de intención orientada a enrutado de conversaciones en atención al cliente.
- Inferencia en CPU sin PyTorch: exportación ONNX (FP32 e INT8) compatible con `onnxruntime`.
- Cuantización dinámica INT8 que reduce el tamaño un 75 % y acelera la inferencia en CPU aproximadamente un 60 % respecto a FP32.
- Compatible con `transformers` (`pipeline` de text-classification) y con text-embeddings-inference / endpoints compatibles según metadatos del Hub.
- No soporta generación de texto, razonamiento multi-paso, tool calling, agentes, visión ni audio.
- No soporta multilingüismo: únicamente inglés.

## Casos de uso

- Enrutado de peticiones en un chatbot bancario: el clasificador recibe el mensaje del usuario y devuelve una de las 77 intenciones para dirigirlo al flujo o al equipo adecuado. Su latencia de 2,60 ms en CPU (INT8, 4 hilos) permite clasificar en línea antes de invocar al modelo generador.
- Clasificación en streaming de tickets de atención al cliente: el formato INT8 de 67 MB cabe en cualquier servidor sin GPU y permite procesar miles de mensajes por minuto con un coste de infraestructura muy bajo.
- Preetiquetado de correos y mensajes de soporte para análisis de motivos de contacto: se usaría el modelo en lote para asignar intenciones y calcular métricas de volumen por tipo de consulta.
- Filtrado previo en verificadores de fraude o reclamaciones: dado el conjunto de intenciones bancarias (tarjetas, transferencias, identidad, etc.), sirve para detectar primero la categoría de la consulta y aplicar después reglas específicas.
- Despliegue en dispositivos con recursos limitados o entornos edge: al no requerir GPU y tener un modelo INT8 de 67 MB, puede ejecutarse en CPUs de portátil o de servidor compartido para tareas de clasificación auxiliar.
- Componente de enrutado en pipelines de agentes: se puede usar como primer paso para seleccionar qué herramienta o flujo activar en función de la intención detectada, evitando llamadas innecesarias a modelos grandes.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de test oficial (3.080 mensajes):

| Modelo | Accuracy | Macro-F1 | Tamano (MB) | Latencia CPU, 4 hilos (ms) |
|---|---|---|---|---|
| Baseline: TF-IDF + regresión logística | 89,06 % | 0,8907 | n/d | n/d |
| DistilBERT, FP32 (ONNX) | 91,36 % | 0,9134 | 268,2 | 6,51 |
| DistilBERT, INT8 (ONNX, dinámico) | 90,88 % | 0,9088 | 67,4 | 2,60 |

La latencia indicada es la media por mensaje incluyendo tokenización, medida sobre 300 mensajes de test en un Intel Core i5-14400F. La cuantización INT8 reduce el tamaño un 75 % y es aproximadamente un 60 % más rápida en CPU que FP32, con una pérdida de 0,49 puntos de accuracy; la coincidencia de predicción entre INT8 y FP32 es del 97,66 % de los mensajes de test.

## Requisitos de hardware

- VRAM/inferencia: en CPU es viable sin GPU; en GPU el pico asignado durante entrenamiento fue de 1.365 MB, y la inferencia FP32 de un modelo de 67 M de parámetros requiere menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el autor entrenó en una NVIDIA GeForce RTX 4060 Ti (8 GB). GPUs de centro de datos (A100, H100) son innecesarias por el tamaño del modelo.
- Cabe en cualquier GPU consumer: sí, incluso iGPU o CPU; en INT8 ONNX de 67 MB funciona en CPU sin problemas.
- Opciones de despliegue: `transformers` con pipeline de text-classification, `onnxruntime` (CPUExecutionProvider) para las exportaciones ONNX, text-embeddings-inference y endpoints compatibles según metadatos del Hub.
- Latencia y throughput: 2,60 ms por mensaje en CPU con 4 hilos (INT8) y 6,51 ms en FP32 ONNX, medidos sobre un Intel Core i5-14400F. El throughput no se reporta explícitamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en BANKING77 test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| banking77-distilbert (este modelo) | 67 M | 64 tokens | 91,36 % (FP32), 90,88 % (INT8) | Apache 2.0 | Hugging Face (Abdelhadi04/banking77-distilbert) |
| Baseline TF-IDF + regresión logística (incluido en la ficha) | n/d | n/d | 89,06 % | n/d | reproducido por el autor |
| DistilBERT-base-uncased (sin fine-tuning) | 66 M | 512 tokens | no disponible | Apache 2.0 | huggingface.co/distilbert/distilbert-base-uncased |

No se dispone de otros modelos comparables de la misma tarea (intent detection en BANKING77) con métricas publicadas en la información proporcionada; los dos primeros son las referencias medidas en la propia ficha.

## Limitaciones y advertencias

- Solo inglés y un único dominio (banca online) con 77 intenciones fijas.
- No existe clase «unknown»: los mensajes fuera de dominio o fuera de las 77 intenciones se fuerzan a una de las clases disponibles.
- Las intenciones más débiles son pares semánticamente cercanos; por ejemplo, `why_verify_identity` obtiene F1 de 0,71 y se confunde con `verify_my_identity`.
- Los mensajes cortos aportan poco contexto y algunos podrían pertenecer legítimamente a dos intenciones.
- La cuantización INT8 supone una pérdida de en torno a 0,5 puntos de accuracy respecto a FP32.
- No apto para decisiones financieras automatizadas; se recomienda revisión humana del resultado.
- Modelo de curso académico; no se reportan procesos de RLHF, auditoría de sesgos ni evaluación de robustez frente a entradas adversarias.

## Enlaces

- Hugging Face: https://huggingface.co/Abdelhadi04/banking77-distilbert
- Dataset BANKING77: https://huggingface.co/datasets/PolyAI/banking77
- Paper BANKING77 (Casanueva et al., 2020): https://arxiv.org/abs/2003.04807
- Paper DistilBERT (Sanh et al., 2019): https://arxiv.org/abs/1910.01108
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Repositorio de código: https://github.com/Abdelhadi-Jou/banking77-intent-service
