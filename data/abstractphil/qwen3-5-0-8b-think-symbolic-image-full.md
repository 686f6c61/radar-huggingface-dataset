# AbstractPhil/qwen3.5-0.8b-think-symbolic-image-full

## Resumen

Lucia 0.8B es un ajuste fino completo (full fine-tune) del modelo multimodal Qwen3.5-0.8B, desarrollado por AbstractPhil. Su proposito es observar una imagen y redactar una "fila de pensamiento simbolico" (thought-symbolic-image-captions): una cadena corta de pensamientos en lenguaje natural, un paso nombrado por linea, seguida de formulaciones (caption, prompt, etiquetas, critica por profundidad) y de las preguntas que un observador cuidadoso plantearia, cada una con su respuesta y el criterio que la resuelve. El modelo forma parte de la familia Lucia, descrita por el autor como "the thinking lookers".

Tecnicamente es un fine-tune completo sobre la base Qwen3.5-0.8B, con aproximadamente 853 millones de parametros y licencia Apache 2.0. La innovacion no reside en la arquitectura, que hereda del modelo base, sino en el formato de salida estructurado y en el entrenamiento especifico sobre un dataset de captions simbolicas con pasos de razonamiento encadenados. El autor lo presenta como el miembro mas ligero de la familia, orientado a tarjetas pequenas y ejecuciones masivas, y afirma que mantiene la forma de la fila completa y respalda sus pensamientos al nivel del modelo de 9B, aunque el termino medio y las filas de especificacion larga son donde el tamano se nota.

Es relevante para quienes necesitan un modelo de vision-lenguaje pequeno, desplegable en hardware modesto, que produzca descripciones estructuradas y auditables de imagenes artisticas y fotograficas, con separacion explicita entre hechos registrados, inferencias de la cadena y elementos desconocidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), heredada de Qwen3.5-0.8B; no se detalla mas |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un full fine-tune del Qwen3.5-0.8B multimodal, por lo que conserva la arquitectura del base (transformer con torre de vision y proyector al espacio de lenguaje, segun la familia Qwen3.5). El autor no documenta en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO; solo indica que se entreno sobre los datasets `AbstractPhil/thought-symbolic-image-captions` y `AbstractPhil/qwen-symbolic-thinking-image-training`, y que todas las tallas de la familia se ensenan con las mismas filas bajo la misma receta.

La innovacion principal es el formato de salida: una fila de pensamiento con pasos nombrados en un orden fijo (see, name, place, count, relate, form, light, colour, mood, mean, intend, story, compare, change, check, say), seguida de caption, prompt, etiquetas y preguntas clasificadas como `[record]` (hecho de la imagen), `[chain]` (inferido por la cadena) o `[unknown]`. El entrenamiento ensena explicitamente tres profundidades de mirada: "a quick look" (1 a 2 pensamientos), "a closer look" (3 a 5) y "a long look" (6 a 10). El autor indica que el modelo debe ejecutarse con thinking desactivado, decodificacion greedy y sin system prompt, ya que un turno de sistema no visto en entrenamiento provoca sobreescritura del formato. El parser, scorer y trainer estan en el repositorio `AbstractEyes/qwen-symbolic-thinking`.

## Capacidades

- Generacion de descripciones estructuradas de imagenes artisticas y fotograficas (pinturas, grabados, dibujos, fotografias, objetos de museo).
- Razonamiento visual encadenado con pasos nombrados y profundidad controlable mediante palabras clave en el prompt.
- Produccion de caption, prompt de generacion, etiquetas y critica en una sola salida.
- Formulacion de preguntas de seguimiento con su respuesta y su criterio de resolucion.
- Distincion explicita entre hechos registrados, inferencias y desconocidos.
- Capacidades multilingues: solo ingles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible mas alla de la cadena de pensamiento descrita.
- Capacidades especiales: modo de pensamiento simbolico estructurado (no es un modo thinking convencional; el autor recomienda desactivar el thinking del base).

## Casos de uso

- Catalogacion de fondos museisticos: el modelo genera filas con medio, soporte, composicion y mood de cada pieza, con preguntas abiertas marcadas como `[unknown]`, lo que permite a un catalogador revisar solo lo dudoso en lugar de describir desde cero.
- Generacion masiva de metadatos para bancos de imagenes: al ser el miembro mas ligero de la familia, esta pensado para ejecuciones por lotes sobre miles de imagenes en tarjetas pequenas, produciendo caption, prompt y etiquetas en un unico paso.
- Creacion de prompts para modelos de generacion de imagen: la linea `prompt` del formato de salida ofrece directamente un prompt con termino de tipo de imagen (painting, print, drawing, photograph) y terminos de estilo y medio.
- Accesibilidad y audiodescripcion: la estructura por pasos (see, place, form, colour, mood) facilita convertir la salida en descripciones progresivas para lectores de pantalla o visitas guiadas.
- Investigacion en razonamiento visual: el formato etiqueta cada paso y cada respuesta como `[record]`, `[chain]` o `[unknown]`, lo que permite medir la fidelidad de la cadena frente a los hechos de la imagen con el scorer del repositorio del autor.
- Control de calidad de datasets de vision-lenguaje: el modelo puede usarse para generar descripciones de referencia y comparar captions existentes, detectando omisiones o inferencias no respaldadas.
- Prototipado en hardware de consumo: con 853 millones de parametros, cabe en GPUs de gama media para experimentacion con el formato antes de escalar al modelo de 9B de la familia.

## Benchmarks y rendimiento

La model card menciona lecturas comparativas (60 imagenes y 40 especificaciones no vistas en entrenamiento, mas 500 imagenes de la National Gallery of Art y 200 de AIC, NGA, Cleveland y el Met) frente al adaptador LoRA y al modelo Lucia de 9B, pero la informacion proporcionada se interrumpe antes de mostrar los valores numericos de la tabla.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 853 millones de parametros en bfloat16, el peso ronda 1,7 GB, por lo que la VRAM necesaria sera moderada (del orden de pocos GB incluyendo activaciones y la torre de vision).
- GPU recomendadas: no especificadas por el autor; por tamano, cualquier GPU con suficiente VRAM para el modelo base Qwen3.5-0.8B es apta.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano, aunque el autor no lo confirma.
- Opciones de despliegue: la model card solo documenta transformers 5 con `AutoModelForMultimodalLM` y `AutoProcessor`; no menciona vLLM, llama.cpp, Ollama ni TGI, y no se ofrecen pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Lucia 0.8B (este modelo) | 852.985.920 | no disponible | apache-2.0 | Full fine-tune de Qwen3.5-0.8B para captions simbolicas |
| AbstractPhil/qwen3.5-0.8b-think-symbolic-image (LoRA) | mismo base | no disponible | apache-2.0 | Adaptador LoRA de la misma receta, mas ligero de almacenar y desactivar |
| Lucia 9B (familia Lucia) | no disponible | no disponible | no disponible | Miembro mayor de la familia; el autor afirma que el 0.8B respalda sus pensamientos a su nivel |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | no disponible | Modelo base multimodal sin el formato de captions simbolicas |

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- El autor advierte que un system prompt no visto en entrenamiento provoca sobreescritura del formato; debe ejecutarse sin system prompt.
- Debe usarse con thinking desactivado y decodificacion greedy; otros ajustes de generacion pueden romper la estructura de la fila.
- El termino medio y las filas de especificacion larga son los puntos donde el tamano de 0,8B se nota frente al modelo de 9B, segun el propio autor.
- Riesgo de alucinacion en las lineas de hecho: aunque el formato separa `[record]`, `[chain]` y `[unknown]`, nada garantiza que una respuesta marcada como `[record]` sea correcta.
- No hay datos publicados de sesgos, benchmarks ni evaluaciones independientes en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-0.8B.
- Requiere transformers 5; la compatibilidad con stacks de inferencia alternativos no esta documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPhil/qwen3.5-0.8b-think-symbolic-image-full
- Adaptador LoRA de la misma receta: https://huggingface.co/AbstractPhil/qwen3.5-0.8b-think-symbolic-image
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de captions: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-captions
- Dataset de entrenamiento: https://huggingface.co/datasets/AbstractPhil/qwen-symbolic-thinking-image-training
- Repositorio de codigo (parser, scorer, trainer): https://github.com/AbstractEyes/qwen-symbolic-thinking
