# asm3515/distilbert-base-uncased-sst2-full-run2

## Resumen

`asm3515/distilbert-base-uncased-sst2-full-run2` es un ajuste fino completo de DistilBERT-base-uncased, publicado por Ajinkya Shekhar More (usuario `asm3515`), para clasificación binaria de sentimiento en frases de críticas de cine en inglés. Se entrenó sobre el conjunto SST-2 (`stanfordnlp/sst2`) y se distribuye como modelo de la librería `transformers` con pesos en `safetensors`, bajo licencia Apache 2.0.

Con 66.955.010 parámetros, el modelo resuelve una tarea muy acotada: asignar `LABEL_0` (negativo) o `LABEL_1` (positivo) a una entrada textual. Su interés no reside en la capacidad generalista, sino en el contexto de investigación en el que se publica: forma parte de un trabajo sobre robustez adversarial de métodos de ajuste eficiente en parámetros (PEFT, en concreto LoRA) frente a ajuste completo, publicado en IEEE SoutheastCon 2026 y en una tesis de Purdue de 2025.

Es relevante ahora como referencia reproducible de una línea base de ajuste completo con métricas declaradas (90,02 % de exactitud y Macro F1 de 0,9002 en la validación de SST-2) y tasas de éxito de ataque documentadas (TextFooler 96,9 %, TextBugger 72,1 %, BAE 66,4 %). Es un artefacto de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT-base-uncased) |
| Parametros totales | 66.955.010 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado aplicado en la evaluación del autor); la longitud máxima nativa de DistilBERT es 512 |
| Tipos de cuantizacion | no disponible (el repositorio publica safetensors en precisión estándar; no se citan cuantizaciones) |
| Idiomas soportados | inglés (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | distilbert/distilbert-base-uncased |
| Relación con el modelo base | finetune |
| Tamaño del repositorio | 0,8 GB |
| Librería | transformers |
| Etiquetas de salida | LABEL_0 = negativo, LABEL_1 = positivo |
| Infraestructura declarada | text-embeddings-inference, endpoints compatible |
| Descargas / likes en el Hub | 18 / 0 |
| Fecha de creación | 2024-11-07 |
| Última actualización del repo | 2026-12-25 |

## Arquitectura y entrenamiento

Arquitectura BERT encoder de tipo solo-encoder, obtenida por destilación de BERT-base-uncased (6 capas frente a 12, dimensión oculta 768). Sobre ella se aplica una cabeza de clasificación secuencial con dos etiquetas para sentimiento. El ajuste fino es completo, no se aplicó LoRA ni otra técnica PEFT en esta variante, lo que la convierte en el brazo de control de la comparación adversarial que motiva el trabajo.

El entrenamiento usa el split de SST-2 del autor: 3 épocas, tasa de aprendizaje 5e-05, tamaño de lote 16, optimizador Adam y semilla 42. La tabla de registro por época reportada por el autor muestra tres puntos de control: época 1 con pérdida 0,1167, pérdida de validación 0,2910, exactitud 0,9002, F1 0,9010, precisión 0,9103 y recall 0,8919; época 2 con pérdida 0,0852, exactitud 0,8865 y F1 0,8937; y época 3 con pérdida 0,1275, pérdida de validación 0,3879, exactitud 0,9117 y F1 0,9155. El autor advierte que el modelo guardado puede corresponder a una época anterior a la última; la métrica principal declarada en el model-index es 0,9002, coincidente con la época 1. No se documenta uso de RLHF ni DPO.

La innovación no es arquitectónica sino metodológica: el modelo sirve de línea base para medir si el ajuste eficiente en parámetros reduce la vulnerabilidad adversarial. El hallazgo principal reportado es que, en 54 comparaciones directas, el ajuste completo ganó en 27, LoRA en 26 y hubo un empate; los ataques fuertes rompieron ambos tipos de modelo.

## Capacidades

- Clasificación binaria de sentimiento en texto en inglés, orientada a frases de críticas cinematográficas.
- Salida de probabilidades de dos clases (`LABEL_0` negativo, `LABEL_1` positivo), apta para umbralizado propio.
- Integración directa con `transformers.pipeline("text-classification")`.
- Compatibilidad con infraestructura de despliegue de Hugging Face (`text-embeddings-inference`, endpoints compatibles).
- Evaluación documentada de robustez adversarial frente a TextFooler, TextBugger y BAE.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en robustez adversarial: este modelo actúa como línea base de ajuste completo frente a variantes LoRA del mismo modelo base y dataset, reproduciendo la comparativa de 54 pruebas cruzadas del trabajo de tesis. Es adecuado porque el autor publica las tablas de resultados y las tasas de éxito de ataque.
- Evaluación de ataques de sustitución de palabras: permite medir con TextFooler, TextBugger y BAE cuántas predicciones correctas se degradan, con métricas de referencia ya conocidas (96,9 %, 72,1 % y 66,4 %), lo que simplifica la validación de una implementación propia de los ataques.
- Clasificación de reseñas de cine en un corpus cerrado y controlado en inglés: en entornos donde el texto proviene de fuentes no adversarias y el dominio es cinematográfico, el modelo acierta aproximadamente el 90 % de las frases de validación SST-2, una precisión suficiente para estudios de sentiment analysis de dominio.
- Prototipado rápido de tuberías de clasificación con `pipeline`: al pesar unos 0,8 GB en el repositorio y usar safetensors estándar, se carga en entornos de desarrollo o notebooks sin cuantización especial, útil para validar formatos de salida, etiquetado y umbrales.
- Filtrado previo de corpus en investigación: aplicar el clasificador para etiquetar o descartar frases de crítica positiva o negativa antes de seleccionar datos de entrenamiento, dado su bajo coste de cómputo y su ventana de 512 tokens.
- Docencia en PEFT y evaluación: sirve como caso de estudio reproducible de un ajuste fino completo con hiperparámetros y registro por época explícitos, para ilustrar la comparación entre ajuste total y LoRA en una tarea sencilla.
- Despliegue en servidores de inferencia compatibles con Hugging Face: la compatibilidad declarada con `text-embeddings-inference` y endpoints permite montar un servicio de clasificación local para pruebas internas de latencia y carga.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Benchmark | Tarea | Split | Métrica | Valor |
|---|---|---|---|---|
| SST-2 | text-classification | validation (872 ejemplos) | Accuracy | 0,9002 |
| SST-2 | text-classification | validation (872 ejemplos) | Macro F1 | 0,9002 |

Registro por época reportado en la model card:

| Época | Pérdida de entrenamiento | Pérdida de validación | Accuracy | F1 | Precision | Recall |
|---|---|---|---|---|---|---|
| 1.0 | 0,1167 | 0,2910 | 0,9002 | 0,9010 | 0,9103 | 0,8919 |
| 2.0 | 0,0852 | 0,3781 | 0,8865 | 0,8937 | 0,8542 | 0,9369 |
| 3.0 | 0,1275 | 0,3879 | 0,9117 | 0,9155 | 0,8929 | 0,9392 |

Tasas de éxito de ataque reportadas por el autor (menor es mejor), en el contexto de su tesis:

| Ataque | Tasa de éxito |
|---|---|
| TextFooler | 96,9 % |
| TextBugger | 72,1 % |
| BAE | 66,4 % |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K ni otras tareas estándar, lo cual es coherente con un modelo de clasificación de sentimiento.

## Requisitos de hardware

- VRAM estimada: con 66,96 M de parámetros, el peso en FP32 ronda los 268 MB y en FP16 los 134 MB; sumando activaciones para lotes pequeños, la inferencia cabe en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer o integrada moderna sirve, desde una GTX 1050 o una iGPU con soporte de PyTorch; para servir a muchas peticiones concurrentes en bolsa de trabajo, una T4 o una L4 resultan holgadas. No se requiere A100 ni H100 para esta tarea.
- Cabe en GPU consumer: sí, incluso en modelos con 4 GB o menos de VRAM; no se publican comprobaciones específicas por tarjeta.
- Opciones de despliegue: `transformers` con `pipeline`, servidores del Hub inferidos por las etiquetas (text-embeddings-inference, endpoints compatibles), y exportación manual a ONNX; no se documenta soporte de GGUF, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible. No se aportan medidas de latencia ni de peticiones por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultado en SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| asm3515/distilbert-base-uncased-sst2-full-run2 | 66.955.010 | 512 tokens | 0,9002 accuracy (validación, declarado) | apache-2.0 | Hugging Face, 18 descargas |
| distilbert/distilbert-base-uncased | 66 M aproximadamente | 512 tokens | no disponible (es modelo base preentrenado sin cabeza de tarea) | apache-2.0 | Hugging Face, ampliamente usado |
| distilbert-base-uncased-finetuned-sst-2-english | 66 M aproximadamente | 512 tokens | no disponible en la información proporcionada | apache-2.0 | Hugging Face, referencia habitual de esta tarea |
| Las variantes LoRA del mismo trabajo | no disponible en la información disponible | 512 tokens | rendimiento comparable en robustez: 26 victorias frente a 27 del ajuste completo en 54 pruebas | no disponible | no disponible en la información disponible |

## Limitaciones y advertencias

- Vulnerabilidad adversarial alta: los ataques de sustitución de palabras modifican respuestas correctas en el 96,9 % (TextFooler), 72,1 % (TextBugger) y 66,4 % (BAE) de los casos, según el autor. No debe usarse donde la entrada pueda ser manipulada maliciosamente.
- Sesgos no evaluados: el autor indica explícitamente que el modelo se construyó para investigación y no se ha comprobado sesgo alguno.
- Dominio y idioma restringidos: entrenado solo con frases de críticas de cine en inglés; el rendimiento cae fuera de ese dominio y no hay soporte multilingüe.
- Longitud de contexto: la evaluación se hizo truncando a 512 tokens, la longitud nativa del encoder; textos más largos pierden información.
- Naturaleza de la métrica: 0,9002 es el valor declarado y marcado como no verificado en el model-index; la medición del autor se realizó en diciembre de 2026 sobre el conjunto completo de validación (872 ejemplos).
- Entrenamiento con una sola semilla (42): no se reportan intervalos de confianza ni medias de múltiples ejecuciones, por lo que las diferencias con modelos comparables pueden caer dentro del ruido.
- Modelo guardado: el autor advierte que el check de guardado pueden corresponder a una época anterior a la última del registro de entrenamiento.
- Licencia: Apache 2.0 permite uso comercial con las condiciones habituales de atribución, pero el autor recomienda expresamente no desplegarlo en producción sin protección adicional.
- Uso de salida: las etiquetas `LABEL_0` y `LABEL_1` no llevan texto semántico; cualquier integración debe mapearlas manualmente a negativo y positivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asm3515/distilbert-base-uncased-sst2-full-run2
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset SST-2: https://huggingface.co/datasets/stanfordnlp/sst2
- Artículo (IEEE SoutheastCon 2026): https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis (Purdue University, 2025): https://doi.org/10.25394/PGS.29661128.v1
- Tablas de resultados y código: https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Perfil del autor: https://www.theasmtheory.com
- GitHub del autor: https://github.com/Asm3515
- LinkedIn del autor: https://linkedin.com/in/ajinkyasmore
