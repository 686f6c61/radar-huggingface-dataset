# mlinzi-uoem/mlinzi-afroxlmr-document

## Resumen

MLINZI-UoEm whole-text model es un clasificador de texto basado en AfroXLMR-base, desarrollado por el grupo mlinzi-uoem, que etiqueta textos completos escritos en ingles, kiswahili o una mezcla de ambos como contenido de examen no publicado (`EXAM_CONTENT`), documento interno confidencial (`CONFIDENTIAL_INTERNAL`) o ninguno de los dos (`NONE`). Forma parte de MLINZI-UoEm, un prototipo de investigacion que decide si permitir, redactar o bloquear un texto antes de que se comparta con una herramienta de IA externa; el otro componente es el modelo a nivel de token `mlinzi-afroxlmr-tokens`.

El modelo resuelve un problema concreto de privacidad academica: evitar que material sensible de una universidad (examenes sin publicar, esquemas de correccion, borradores de politicas, datos de investigacion no publicados) se filtre a servicios de IA de terceros. Se trata de un fine-tuning de XLM-R-base ampliado con lenguas africanas, con 278 millones de parametros, ventana de 256 tokens y licencia Apache 2.0.

Es relevante ahora por su enfoque bilingue ingles-kiswahili y por su documentacion metodologica inusualmente transparente (eleccion del modelo entre semillas, conjuntos de validacion y test separados, revision de errores). No obstante, es un prototipo de investigacion con solo 940 ejemplos de entrenamiento sinteticos y no ha sido probado sobre documentos universitarios reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-base, fine-tuning de clasificacion) |
| Parametros totales | 278.045.955 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (limite usado en entrenamiento y evaluacion) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | Ingles (en), kiswahili (sw) y texto mixto en-sw |
| Licencia | Apache 2.0 (modelo base AfroXLMR-base bajo MIT) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder XLM-RoBERTa-base (12 capas, 768 dimensiones ocultas, 278 millones de parametros) con una cabeza de clasificacion de tres clases. Parte de `Davlan/afro-xlmr-base`, un XLM-R-base continuado sobre lenguas africanas, incluido el kiswahili, bajo licencia MIT del proyecto afro-maft.

El entrenamiento uso los 940 ejemplos de `mlinzi-uoem/mlinzi-data` v1.0 (commit `f35d26b`): 426 en ingles, 374 en kiswahili y 140 mixtos, todos sinteticos y generados a partir de plantillas sobre una universidad keniana. Configuracion: 5 epocas, learning rate 3e-5, batch de 16, maximo 256 tokens, precision mixta sobre una Tesla T4, semilla 46, con el notebook `notebooks/02-train-v1.ipynb` (commit `a8a13a6`). Se entrenaron cinco semillas tanto para AfroXLMR-base como para XLM-R-base y la variante elegida (semilla 46) se selecciono por resultados de validacion antes de tocar el conjunto de test. El repositorio contiene cinco ejecuciones, una por semilla: la rama `main` aloja la semilla 42 y la rama `seed-46` la usada por el prototipo, en el commit `55961f37d7695bee54742bc6897868a1a8c7abc9`.

## Capacidades

- Clasificacion de texto completo en tres etiquetas: `EXAM_CONTENT`, `CONFIDENTIAL_INTERNAL` y `NONE`.
- Deteccion de contenido de examen no publicado: enunciados, esquemas de correccion y claves de respuestas.
- Deteccion de documentos internos confidenciales: borradores de politicas, asuntos disciplinarios, datos de investigacion no publicados.
- Procesamiento de texto en ingles, kiswahili y mezcla de ambos.
- Salida de probabilidades por clase (con `top_k=None` en el pipeline de transformers), apta como senal de riesgo en un sistema de decision.
- Integracion con la libreria transformers y con text-embeddings-inference; endpoints compatibles.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es exclusivamente un clasificador.

## Casos de uso

- Puerta de privacidad antes de enviar texto a una IA externa: el modelo clasifica el mensaje del usuario y, si la probabilidad de examen o confidencial suma 0,5 o mas, el sistema lo bloquea; encaja en el flujo de decision documentado en `decision-rules.md`.
- Proteccion de examenes en plataformas de evaluacion: interceptar peticiones de estudiantes que piden respuestas a un examen no publicado antes de que lleguen a un chatbot.
- Filtrado de documentos internos en herramientas corporativas: detectar borradores de politicas o asuntos disciplinarios en el texto que un empleado pega en un asistente.
- Investigacion sobre privacidad bilingue: servir de base para experimentos de clasificacion sensible en contextos africanos con ingles y kiswahili.
- Preprocesado en pipelines de compliance academico: etiquetar lotes de mensajes y derivar los positivos a revision humana.
- Componente de un sistema de redaccion automatica: la probabilidad de clase alimenta reglas que deciden redactar fragmentos en lugar de bloquear el texto completo.
- Evaluacion comparativa de modelos multilingues: el repositorio incluye cinco semillas y dos arquitecturas base, util para estudiar varianza de fine-tuning en clasificacion de privacidad.

## Benchmarks y rendimiento

Resultados del modelo con sus predicciones crudas (etiqueta mas probable, sin umbral), segun la model card:

| Datos | Accuracy | Macro F1 | Exam: precision / recall | Confidencial: precision / recall |
|---|---|---|---|---|
| Validacion v1.0 (126 ejemplos generados) | 0,992 | 0,986 | 1,000 / 0,929 | 1,000 / 1,000 |
| Test v1.0 (134 ejemplos generados) | 0,903 | 0,814 | 0,690 / 1,000 | 0,857 / 0,522 |
| Test escrito a mano (120 mensajes de una persona) | 0,900 | 0,811 | 1,000 / 0,583 | 1,000 / 0,611 |

Las puntuaciones de validacion estan sesgadas al alza porque se usaron para elegir la ejecucion. Los conjuntos de test se usaron una sola vez. No hay comparacion con MMLU, HumanEval, GSM8K ni otros benchmarks estandar, ya que la tarea es de clasificacion especifica.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en fp32 (278 millones de parametros) y unos 0,6 GB en fp16; el repo ocupa 6,7 GB por incluir cinco ejecuciones.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; el entrenamiento se hizo en una Tesla T4.
- Cabe en GPU de consumo: si, en GTX 1650, RTX 3050, RTX 4060 y superiores; tambien en CPU para lotes pequenos.
- Opciones de despliegue: pipeline de transformers, text-embeddings-inference, endpoints compatibles; tambien es viable exportar a ONNX para latencia baja.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un encoder de 278 millones de parametros con entradas de 256 tokens, la inferencia es de milisegundos en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MLINZI-UoEm whole-text (este) | 278 M | 256 tokens | Clasificacion de privacidad academica en-sw | Apache 2.0 | Hugging Face |
| Davlan/afro-xlmr-base | 278 M | 512 tokens (tipico de XLM-R) | Modelo base multilingue africano | MIT | Hugging Face |
| XLM-RoBERTa-base | 278 M | 512 tokens (tipico de XLM-R) | Modelo base multilingue | MIT | Hugging Face |

No se dispone de resultados de benchmarks comparables entre estos modelos en la informacion proporcionada. La diferencia principal frente a los modelos base es la cabeza de clasificacion de tres clases y el ajuste sobre datos de privacidad universitaria.

## Limitaciones y advertencias

- Se le escapan muchos textos de examen y confidenciales escritos por personas: en el test manual reconocio 7 de 12 textos de examen y 11 de 18 confidenciales.
- Entrenado solo con texto sintetico generado por plantillas sobre una universidad keniana, menos variado que la escritura real.
- El test manual tiene 120 mensajes de un unico autor, por lo que sus resultados son inciertos.
- Entrenamiento y evaluacion limitados a 256 tokens; el pipeline de ejemplo no aplica ese limite, asi que hay que comprobar la longitud manualmente si se usa el modelo de forma aislada.
- Juzga solo el texto recibido: un mensaje que solo hace referencia a un archivo adjunto no revela su contenido.
- Las probabilidades no estan calibradas.
- Es un prototipo de investigacion no probado con documentos universitarios reales; no debe usarse para proteger datos reales sin pruebas adicionales y revision humana.
- Patrones de error documentados: peticiones de examen informales en kiswahili o texto mixto, y decisiones confidenciales sobre personas con nombre y apellidos.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos negativos y falsos positivos en la clasificacion.
- La licencia Apache 2.0 permite uso comercial, pero las limitaciones de robustez desaconsejan produccion sin validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlinzi-uoem/mlinzi-afroxlmr-document
- Modelo complementario a nivel de token: https://huggingface.co/mlinzi-uoem/mlinzi-afroxlmr-tokens
- Repositorio del proyecto: https://github.com/mlinzi-uoem/mlinzi-uoem
- Reglas de decision: https://github.com/mlinzi-uoem/mlinzi-uoem/blob/main/docs/decision-rules.md
- Guia de etiquetado: https://github.com/mlinzi-uoem/mlinzi-uoem/blob/main/docs/labeling-guide.md
- Eleccion del modelo: https://github.com/mlinzi-uoem/mlinzi-uoem/blob/main/docs/model-choice.md
- Resultados y revision de errores: https://github.com/mlinzi-uoem/mlinzi-uoem/blob/main/results/README.md
- Dataset de entrenamiento: https://huggingface.co/datasets/mlinzi-uoem/mlinzi-data
- Modelo base AfroXLMR-base: https://huggingface.co/Davlan/afro-xlmr-base
- Proyecto afro-maft: https://github.com/uds-lsv/afro-maft
