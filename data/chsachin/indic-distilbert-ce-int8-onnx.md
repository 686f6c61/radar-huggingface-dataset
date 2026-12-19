# chsachin/indic-distilbert-ce-int8-onnx

## Resumen

Indic Intent Classifier es un modelo de clasificación de intenciones para hindi (código `hi-IN`) obtenido mediante ajuste fino de `distilbert/distilbert-base-multilingual-cased` sobre el subconjunto hindi del conjunto de datos MASSIVE de Amazon Science, con 60 clases de intención. El autor es el usuario de Hugging Face `chsachin`, y el artefacto publicado es una exportación a ONNX con cuantización dinámica INT8 del modelo ajustado con entropía cruzada (CE), entrenado con una única semilla (42).

El modelo resuelve una tarea acotada de clasificación de texto: asignar una de 60 etiquetas de intención a una frase de entrada en hindi, típicamente en el contexto de asistentes conversacionales y sistemas de diálogo. Su relevancia práctica radica en que ofrece una alternativa ligera (DistilBERT, 6 capas, formato ONNX INT8, repositorio de 0,1 GB) para despliegue en entornos con recursos limitados, con métricas de evaluación publicadas tanto en validación como en test.

La arquitectura subyacente es un transformer encoder destilado (DistilBERT) de 6 capas, y la información disponible no detalla la longitud máxima de contexto efectiva ni el número exacto de parámetros del checkpoint exportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder destilado (DistilBERT) exportado a ONNX |
| Parametros totales | no disponible (modelo base DistilBERT-multilingual-cased; el repositorio ocupa 0,1 GB en INT8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinamica (ONNX) |
| Idiomas soportados | hindi (`hi`, variante `hi-IN`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-multilingual-cased`, un encoder transformer destilado de 6 capas con tokenizador multilingüe case-sensitive. Sobre esa base se realizó un ajuste fino de clasificación con 60 clases de intención usando entropía cruzada (CE) como función de pérdida, con la semilla 42. El conjunto de entrenamiento es el split hindi (`hi-IN`) de `AmazonScience/massive`, un corpus de 60 intenciones traducidas del inglés y distribuido bajo licencia CC-BY-4.0.

La model card indica que se comparó CE frente a destilación de conocimiento (KD) y que la diferencia en macro-F1 de validación (`+0.0053` a favor de KD) queda dentro del ruido de una única semilla, sin que KD superase a CE en test. Tras el ajuste se realizó una exportación a ONNX con cuantización dinámica INT8, lo que reduce el tamaño del artefacto a 0,1 GB. No se detallan hiperparámetros de entrenamiento, número de épocas, composición exacta del dataset ni si hubo aumentos de datos.

## Capacidades

- Clasificación de texto en hindi en 60 clases de intención (tarea de intent classification).
- Inferencia en formato ONNX con cuantización INT8 dinámica, orientada a despliegue ligero.
- Procesamiento de frases cortas de usuario propias de sistemas de diálogo.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes.
- No se documenta modo de razonamiento ni etiquetas think.
- Capacidad multilingüe limitada al hindi según la model card, aunque el modelo base es multilingüe.

## Casos de uso

- Enrutamiento de intenciones en asistentes de voz o chat en hindi: el modelo clasifica la frase del usuario en una de las 60 intenciones de MASSIVE para decidir la siguiente acción del diálogo, con una precisión de test del 81,74 %.
- Clasificación previa a un LLM en pipelines híbridos: usar este clasificador ligero para filtrar o etiquetar consultas en hindi antes de invocar un modelo generativo, reduciendo coste y latencia en consultas que no requieren generación.
- Atención al cliente automatizada en hindi: asignar tickets o mensajes entrantes a categorías de intención (consultas de pedido, cancelaciones, información de cuenta, etc.) para su enrutamiento a colas o agentes humanos.
- Despliegue en dispositivos con recursos limitados: al ser un ONNX INT8 de 0,1 GB, puede ejecutarse en CPU o en hardware embebido con runtime de ONNX, sin necesidad de GPU.
- Análisis de conversaciones y métricas de producto: etiquetar automáticamente transcripciones de usuarios en hindi para medir la distribución de intenciones y detectar cambios de demanda.
- Filtrado y moderación de consultas: clasificar entradas de usuario en hindi por intención para aplicar reglas de negocio o priorización antes de procesarlas.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor | IC 95 % |
|---|---|---|---|
| Validacion (n=2.033) | Macro-F1 | 0,7706 | no disponible |
| Validacion (n=2.033) | Accuracy | 0,8219 | no disponible |
| Validacion, fp32 (n=2.033) | Macro-F1 | 0,7849 | no disponible |
| Validacion, fp32 (n=2.033) | Accuracy | 0,8318 | no disponible |
| Test (n=2.974) | Macro-F1 | 0,7750 | [0,7403; 0,7942] |
| Test (n=2.974) | Accuracy | 0,8174 | [0,8033; 0,8315] |

La cuantización INT8 supone una caída de 0,0143 puntos de macro-F1 y 0,0099 puntos de accuracy en validación respecto al modelo fp32. La evaluación de test se realizó una única vez (`--final`). El entrenamiento se hizo con una sola semilla (42), por lo que la variabilidad entre semillas no está caracterizada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,1 GB en ONNX INT8, por lo que la huella de memoria es muy reducida y cabe en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es sobrada, y el modelo está pensado para ejecución en CPU con ONNX Runtime.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Java), y servidores compatibles con ONNX como Triton Inference Server; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chsachin/indic-distilbert-ce-int8-onnx | no disponible (base DistilBERT-multilingual) | no disponible | Macro-F1 test 0,7750; accuracy test 0,8174 | Apache 2.0 | Hugging Face, ONNX INT8 |
| distilbert/distilbert-base-multilingual-cased | no disponible en la informacion | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros clasificadores de intenciones en hindi sobre MASSIVE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que la comparativa de rendimiento no puede completarse.

## Limitaciones y advertencias

- Entrenado con una única semilla (42); la variabilidad entre semillas no está caracterizada y los intervalos de confianza del test son amplios (macro-F1 entre 0,7403 y 0,7942).
- La cuantización INT8 reduce el rendimiento respecto a fp32 (macro-F1 de 0,7706 frente a 0,7849 en validación).
- Cobertura lingüística limitada al hindi según la model card, aunque el modelo base sea multilingüe; no se garantiza el rendimiento en otros idiomas.
- Clasificador cerrado de 60 intenciones: no puede manejar intenciones fuera de ese conjunto ni generar respuestas.
- El conjunto MASSIVE está traducido del inglés, por lo que pueden existir sesgos de traducción en las etiquetas.
- No se documentan sesgos demográficos ni evaluaciones de robustez frente a entradas adversarias.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- No se documenta la longitud máxima de secuencia soportada por la exportación ONNX.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/chsachin/indic-distilbert-ce-int8-onnx
- Modelo base: https://huggingface.co/distilbert/distilbert-base-multilingual-cased
- Dataset: https://huggingface.co/datasets/AmazonScience/massive
