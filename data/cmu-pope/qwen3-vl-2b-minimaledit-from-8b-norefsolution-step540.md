# CMU-POPE/Qwen3-VL-2B-MinimalEdit-from-8B-noRefSolution-step540

## Resumen

Qwen3-VL-2B-MinimalEdit-from-8B-noRefSolution-step540 es un modelo multimodal de tipo image-text-to-text derivado de Qwen/Qwen3-VL-2B-Instruct, publicado por el grupo de investigacion CMU-POPE. Se trata de un checkpoint experimental (paso 540 de entrenamiento) obtenido mediante destilacion on-policy con edicion minima (minimal-edit) a partir de un profesor de mayor tamano, Qwen/Qwen3-VL-8B-Instruct, sobre el split de entrenamiento del dataset Geometry3K. La variante "noRefSolution" es una ablacion en la que se elimina la solucion de referencia del prompt de edicion del profesor, de modo que este debe corregir al estudiante unicamente a partir de la descripcion textual de la figura.

El modelo conserva la arquitectura y el tamano del estudiante original: aproximadamente 2.127 millones de parametros (2,13 B) en formato safetensors, con licencia Apache 2.0 y pipeline image-text-to-text. Su relevancia es fundamentalmente de investigacion: sirve para estudiar si la destilacion on-policy con ediciones minimas del profesor puede mejorar el razonamiento geometrico multimodal de un modelo pequeno sin acceso a la solucion de referencia durante el entrenamiento. No es un modelo de proposito general ni un lanzamiento de produccion, sino un artefacto de ablation con 0 descargas y 0 likes en el Hub en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformers, tipo qwen3_vl, multimodal image-text-to-text) |
| Parametros totales | 2.127.532.032 (aprox. 2,13 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no indicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-VL-2B-Instruct (finetune) |
| Profesor de destilacion | Qwen/Qwen3-VL-8B-Instruct |
| Dataset de entrenamiento | hiyouga/geometry3k (split train) |
| Paso de entrenamiento | 540 |
| Tamano del repositorio | 4,3 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-2B-Instruct, un transformer multimodal de la familia Qwen3-VL que procesa imagenes y texto conjuntamente para tareas de image-text-to-text. No se proporcionan en la informacion disponible detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni longitud de contexto del checkpoint base.

El entrenamiento sigue un esquema de destilacion on-policy con edicion minima. El estudiante muestrea soluciones a problemas de Geometry3K a partir unicamente de la imagen y la pregunta. Para cada rollout con respuesta final incorrecta, el profesor (Qwen3-VL-8B-Instruct) recibe una descripcion textual de la figura y una solucion de referencia verificada, y se le pide que edite la solucion del estudiante lo minimo posible para hacerla correcta; a continuacion se puntuan los tokens del propio estudiante bajo ese prompt de edicion. El estudiante se entrena con la recompensa de tarea en sus rollouts correctos y con un termino correctivo de KL inversa en los incorrectos, restringido a los tokens donde el profesor discrepa del estudiante (mascara correctiva de tokens), con un peso de edicion de 0,01 salvo indicacion contraria. En esta ablacion concreta ("noRefSolution") la solucion de referencia se elimina del prompt del profesor, de modo que la correccion debe basarse solo en la descripcion de la figura. En inferencia, el estudiante ve unicamente la imagen y la pregunta.

## Capacidades

- Generacion de texto multimodal condicionada por imagen (image-text-to-text).
- Razonamiento geometrico multimodal sobre diagramas y figuras, orientado a problemas de geometria del tipo Geometry3K.
- Resolucion de problemas con respuesta final en formato `\boxed{}`.
- Conversacion multimodal mediante plantilla de chat (apply_chat_template).
- Capacidad de razonamiento multi-paso sobre la imagen y la pregunta, heredada del modelo base Qwen3-VL-2B-Instruct.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (no se documenta en la model card).
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se especifican idiomas soportados.
- Modo thinking, vision adicional o audio: no disponible; solo se documenta entrada de imagen y texto.

## Casos de uso

- Investigacion en destilacion on-policy multimodal: el checkpoint permite reproducir y comparar la ablacion "noRefSolution" frente a variantes con solucion de referencia, analizando como afecta la ausencia de la solucion verificada a la calidad de las correcciones del profesor y al rendimiento final del estudiante.
- Evaluacion de razonamiento geometrico en modelos pequenos: sirve como punto de comparacion para medir cuanto de la capacidad de Qwen3-VL-8B-Instruct puede transferirse a un estudiante de 2,13 B en tareas de geometria visual.
- Experimentos de edicion minima de soluciones: el metodo de minimal-edit permite estudiar tecnicas de correccion token a token con mascara correctiva y KL inversa, aplicables a otros dominios de razonamiento multimodal.
- Analisis de alucinacion en modelos pequenos: al comparar rollouts correctos e incorrectos sobre Geometry3K, el checkpoint facilita el estudio de errores de razonamiento geometrico y de la eficacia de la senal correctiva del profesor.
- Prototipado de pipelines de evaluacion image-text-to-text: el ejemplo de uso con AutoModelForImageTextToText y AutoProcessor permite integrar el modelo en scripts de evaluacion sobre diagramas y preguntas con respuesta en `\boxed{}`.
- Base para fine-tuning posterior en dominios educativos: al estar bajo Apache 2.0 y compartir arquitectura con Qwen3-VL-2B-Instruct, puede servir como inicializacion para tareas de tutoria o resolucion de problemas visuales, siempre que se valide su rendimiento frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,13 B de parametros en safetensors, la carga en precision completa (fp32) requiere del orden de 8,5 GB de VRAM; en bf16/fp16, aproximadamente 4,3 GB; en cuantizacion de 8 bits, alrededor de 2,2 GB; en 4 bits, en torno a 1,1-1,5 GB. Estas cifras son estimaciones a partir del numero de parametros, no datos publicados por el autor.
- GPU recomendadas: no hay recomendaciones oficiales en la informacion disponible. Por tamano, el modelo puede ejecutarse en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4070 Ti en bf16, y en GPUs de gama media con cuantizacion; en entornos de servidor, A100, H100 o L40S son opciones sobradas para un modelo de 2,13 B.
- Cabida en GPU de consumo: si, en bf16 cabe en GPUs con 8 GB o mas de VRAM (por ejemplo RTX 3070/4060 Ti de 8 GB o superiores), y con cuantizacion en GPUs de 6 GB o menos, siempre que el backend lo permita.
- Opciones de despliegue: transformers (documentado en la model card con AutoModelForImageTextToText y AutoProcessor); otros backends como vLLM, llama.cpp, Ollama o TGI no estan documentados en la informacion disponible, aunque al ser un modelo transformers con safetensors podrian ser compatibles segun el soporte de qwen3_vl en cada herramienta.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-2B-MinimalEdit-from-8B-noRefSolution-step540 | 2,13 B | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-VL-2B-Instruct (modelo base) | 2 B (aprox.) | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct (profesor) | 8 B (aprox.) | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa se limita a los tres modelos citados en la informacion proporcionada. No se dispone de datos de rendimiento ni de contexto para ninguno de ellos, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- Es un checkpoint de investigacion (paso 540) con 0 descargas y 0 likes; no hay evidencia publicada de su rendimiento en produccion ni en benchmarks.
- La ablacion "noRefSolution" elimina la solucion de referencia del prompt del profesor, por lo que el modelo puede ser menos preciso que variantes con solucion de referencia; no se documenta comparacion cuantitativa.
- El entrenamiento se restringe a Geometry3K (problemas de geometria), por lo que la especializacion es estrecha y no se garantiza generalizacion a otras tareas visuales.
- No se especifican idiomas soportados; el comportamiento multilingue es desconocido.
- No se documenta tool calling, agentes ni modo thinking; no deben asumirse.
- Riesgo de alucinacion: inherente a modelos de 2,13 B en razonamiento multimodal; no hay evaluacion publicada de tasas de error.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero al ser un artefacto de investigacion sin validacion, su uso en produccion requiere evaluacion propia.
- No se dispone de informacion sobre sesgos, longitud de contexto ni cuantizaciones soportadas.

## Enlaces

- Hugging Face: https://huggingface.co/CMU-POPE/Qwen3-VL-2B-MinimalEdit-from-8B-noRefSolution-step540
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Profesor de destilacion: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Dataset: https://huggingface.co/datasets/hiyouga/geometry3k
