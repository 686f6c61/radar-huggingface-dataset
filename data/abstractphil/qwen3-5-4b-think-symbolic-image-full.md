# AbstractPhil/qwen3.5-4b-think-symbolic-image-full

## Resumen

Lucia 4B es un ajuste fino completo (full fine-tune) del modelo base Qwen/Qwen3.5-4B, desarrollado por AbstractPhil. Se trata de un modelo vision-lenguaje de 4.539 millones de parametros que, a partir de una imagen, genera una "fila" estructurada de pensamiento simbolico: una cadena corta de reflexiones en lenguaje natural, un paso nombrado por linea, seguida de formulaciones concretas (caption, prompt, etiquetas, critica por profundidad) y de las preguntas que un observador cuidadoso aun se plantearia, cada una con su respuesta y el criterio que la resuelve.

El modelo forma parte de la familia Lucia ("the thinking lookers"), en la que cada tamano se entrena con las mismas filas y la misma receta; las diferencias entre tamanos estan en lo que cada uno puede retener. Segun la model card, esta version de 4B alcanza el nivel del 9B en la forma y en el termino medio (medium term), aunque respalda sus reflexiones con algo menos de frecuencia, lo que la convierte en la opcion practica cuando el 9B no cabe en el hardware disponible.

El interes actual del modelo reside en su enfoque especializado: no es un asistente generalista, sino un generador de descripciones visuales con estructura de cadena de pensamiento explicita y verificable, orientado a dominios como arte, fotografia y catalogacion de museo. Su licencia Apache 2.0 y su compatibilidad con transformers 5 lo hacen desplegable en entornos de investigacion y produccion sin restricciones comerciales adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (base Qwen3.5-4B, familia qwen3_5) |
| Parametros totales | 4.539.265.536 (4,54 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; la model card solo menciona bfloat16 para inferencia) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 9,1 GB |
| Pipeline | image-text-to-text |
| Libreria | transformers (requiere transformers 5) |
| Modelo base | Qwen/Qwen3.5-4B |
| Tipo de ajuste | full fine-tune |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal del Qwen3.5-4B: un transformer que procesa conjuntamente imagen y texto mediante un procesador (AutoProcessor) y un modelo de lenguaje multimodal (AutoModelForMultimodalLM). Sobre esa base, AbstractPhil aplica un ajuste fino completo (no un adaptador) entrenado para producir un formato de salida muy especifico: filas de pensamiento simbolico con pasos nombrados y un vocabulario controlado de operaciones (see, name, place, count, relate, form, light, colour, mood, mean, intend, story, compare, change, check, say).

El entrenamiento se realizo sobre los datasets propios AbstractPhil/thought-symbolic-image-captions y AbstractPhil/qwen-symbolic-thinking-image-training. La receta ensena a cada tamano de la familia las mismas filas; la profundidad del razonamiento se controla mediante palabras de profundidad explicitas ("a quick look" para 1-2 pensamientos, "a closer look" para 3-5, "a long look" para 6-10). Las preguntas generadas se etiquetan con un marcador de procedencia: [record] (hecho de la imagen), [chain] (deducido por la cadena) o [unknown] (desconocido). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO. Existe una version equivalente en forma de adaptador LoRA (AbstractPhil/qwen3.5-4b-think-symbolic-image) que requiere peft 0.18 o superior.

## Capacidades

- Generacion de descripciones visuales estructuradas: a partir de una imagen produce una fila con cadena de pensamiento, caption, prompt, etiquetas y critica.
- Razonamiento visual por pasos con profundidad controlable (1-2, 3-5 o 6-10 pensamientos segun la palabra de profundidad empleada).
- Generacion de preguntas de seguimiento con marcado de procedencia ([record], [chain], [unknown]).
- Descripcion de medios y tecnicas artisticas: tinta, grafito, aguada, tipos de imagen (pintura, grabado, dibujo, fotografia).
- Analisis de composicion, luz, color, forma y estado de animo de una imagen.
- Capacidad de captioning y generacion de prompts para dominios de arte, fotografia y museo.
- Conversacion multimodal de un solo turno efectivo (la model card advierte que un turno de sistema no entrenado provoca sobreescritura).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, audio ni modo thinking nativo mas alla de las etiquetas think del formato aprendido.

## Casos de uso

- Catalogacion de fondos museisticos: el modelo genera filas estructuradas con medio, composicion y estado de animo para cada pieza, lo que permite poblar metadatos de colecciones de dibujo, grabado y fotografia de forma semiautomatica.
- Generacion de pies de foto y prompts para bancos de imagenes artisticas: produce caption y prompt en una sola pasada, con vocabulario controlado (tipo de imagen, medio, vista) que facilita la indexacion y la busqueda.
- Asistencia a documentalistas e historiadores del arte: las preguntas de seguimiento con marcado [record]/[chain]/[unknown] senalan que datos son hechos de la imagen y cuales quedan por verificar, lo que acelera la revision humana.
- Enriquecimiento de datasets de vision-lenguaje: al generar descripciones por capas (forma, color, luz, mood) se obtienen anotaciones ricas para entrenar o evaluar otros modelos de captioning.
- Herramientas educativas de lectura de imagenes: el formato de "pasos de un observador cuidadoso" sirve para ensenar analisis visual formal en cursos de arte o fotografia.
- Moderacion y revision de contenido visual en dominios creativos: la critica por profundidad permite clasificar y comentar imagenes con un criterio consistente y explicito.
- Despliegue ligero en produccion: al ser un modelo de 4,5B con licencia Apache 2.0, puede servirse en una unica GPU para pipelines de descripcion de imagenes a escala media sin coste de licencia.

## Benchmarks y rendimiento

La model card menciona una evaluacion sobre 60 imagenes y 40 especificaciones no vistas en entrenamiento, comparando la forma de la fila, el criterio "said / backed" y las definiciones, ademas de una prueba de termino medio sobre 500 imagenes de la National Gallery of Art y 200 imagenes de AIC, NGA, Cleveland y el Met. Sin embargo, la informacion proporcionada se corta antes de mostrar los valores numericos de la tabla comparativa (Lucia 4B full fine-tune, Lucia 4B adaptador y Lucia v1 9B).

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros estandares no aparecen en la model card).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bfloat16 ocupan aproximadamente 9,1 GB, por lo que se necesitan en torno a 10-12 GB de VRAM para el modelo mas el procesador de vision y las activaciones.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia comoda en bfloat16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas (RTX 4070 Ti, RTX 4080, RTX 4090), aunque con margen ajustado en las de 12 GB.
- Opciones de despliegue: transformers 5 con AutoModelForMultimodalLM y AutoProcessor; la model card no menciona vLLM, llama.cpp, Ollama ni TGI, y el soporte de estos motores para la arquitectura qwen3_5 multimodal no esta confirmado en la informacion disponible.
- Latencia y throughput: no disponibles. La model card recomienda decodificacion greedy (do_sample=False) y max_new_tokens=800, lo que sugiere generaciones de varios cientos de tokens por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lucia 4B (full fine-tune) | 4,54B | no disponible | Captioning estructurado con cadena de pensamiento | apache-2.0 | Hugging Face |
| Lucia 4B (adaptador LoRA) | 4,54B (base + adaptador) | no disponible | Misma receta, mas ligero de almacenar y desactivar | apache-2.0 | Hugging Face |
| Lucia v1 (9B) | no disponible | no disponible | Misma receta, mayor capacidad de retencion | no disponible | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Vision-lenguaje generalista | no disponible | Hugging Face |

La comparativa con alternativas externas de la misma categoria (por ejemplo, otros modelos de captioning artistico) no esta disponible en la informacion proporcionada. La comparacion mas directa es interna a la familia Lucia: segun la model card, el 4B iguala al 9B en forma y termino medio, pero respalda sus reflexiones con algo menos de frecuencia.

## Limitaciones y advertencias

- El modelo solo esta entrenado en ingles; las salidas en castellano no estan soportadas de forma nativa.
- Requiere un protocolo de uso estricto: thinking desactivado (enable_thinking=False), decodificacion greedy y sin turno de sistema. Un system prompt no entrenado provoca sobreescritura de la salida.
- Es un modelo especializado: fuera del dominio de descripcion visual artistica su comportamiento no esta documentado y probablemente degrade.
- Riesgo de alucinacion en las preguntas marcadas [chain]: son deducciones de la cadena, no hechos de la imagen, y deben verificarse; el marcado [unknown] ayuda a identificar lo no resuelto.
- La model card indica que esta version respalda sus reflexiones con menos frecuencia que el 9B, lo que implica mayor proporcion de afirmaciones no sustentadas.
- No se documentan sesgos especificos, pero al entrenarse sobre catalogos de museos occidentales (NGA, AIC, Cleveland, Met) puede heredar sesgos de representacion de esos fondos.
- La licencia Apache 2.0 permite uso comercial, pero la model card no ofrece garantias sobre exactitud en produccion.
- La longitud de contexto no esta especificada, lo que limita la planificacion de cargas con imagenes de alta resolucion o conversaciones largas.
- El soporte en motores de inferencia de alto rendimiento (vLLM, TGI) no esta confirmado para esta arquitectura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPhil/qwen3.5-4b-think-symbolic-image-full
- Adaptador LoRA de la misma receta: https://huggingface.co/AbstractPhil/qwen3.5-4b-think-symbolic-image
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de captions: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-captions
- Dataset de entrenamiento: https://huggingface.co/datasets/AbstractPhil/qwen-symbolic-thinking-image-training
- Repositorio de codigo (parser, scorer, trainer): https://github.com/AbstractEyes/qwen-symbolic-thinking
