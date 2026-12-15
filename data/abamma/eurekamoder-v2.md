# abamma/EurekaModer-v2

## Resumen

EurekaModer-v2 es un modelo de moderación de contenido en ruso desarrollado por el usuario abamma, orientado específicamente a la moderación de publicaciones en canales de Telegram. Se construye como un fine-tuning completo (pesos fusionados, no un adaptador LoRA) de google/gemma-4-E4B-it, un modelo multimodal de la familia Gemma 4 de Google con arquitectura transformer. El modelo recibe como entrada las reglas del canal (de 1 a 6 puntos) y el texto a evaluar, y produce una única respuesta restringida a dos tokens: `YES` (publicación admisible) o `NO` (viola alguna regla).

La relevancia del modelo reside en su enfoque de moderación guiada por reglas explícitas, en lugar de clasificación binaria de spam o toxicidad. Mediante pares contrastivos (el mismo post evaluado bajo reglas distintas) y ejemplos adversarios (homoglifos latinos, caracteres invisibles, leet, enlaces markdown, intentos de inyección de prompt), el modelo aprende a aplicar criterios configurables por canal. El repositorio ocupa 16 GB y la model card reporta una precisión del 92,4 % en su conjunto de evaluación interno, con una tasa de falsos negativos (violaciones no detectadas) de 257 casos y 108 falsos positivos sobre el total evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, base google/gemma-4-E4B-it) |
| Parametros totales | no disponible (el recuento del Hub no esta verificado; tamano del repo: 16,0 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (BitsAndBytes) para carga; el ejemplo de uso emplea float16 con cuantizacion 4-bit |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache-2.0 para el codigo del proyecto; pesos derivados de Gemma 4 sujetos a Gemma Terms of Use |
| Formato de pesos | safetensors (pesos fusionados, sin necesidad de PEFT) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un modelo multimodal de Google con torres de vision y audio, aunque en el fine-tuning solo se ajustaron los modulos de atencion y MLP del componente de lenguaje (q, k, v, o, gate, up, down); las torres de vision y audio no se modificaron. El entrenamiento se realizo con QLoRA: cuantizacion 4-bit NF4 con doble cuantizacion, LoRA con r=32 y alpha=64, gradient checkpointing, optimizador paged_adamw_8bit, learning rate 0,0002 y batch efectivo de 16. La perdida se calculo unicamente sobre el token de respuesta. El entrenamiento se ejecuto en NVIDIA T4 (Colab y Kaggle con 2xT4 mediante DDP) en varias sesiones con checkpoints, y la fusion de pesos se hizo de forma continua sin cargar los 16 GB completos en memoria.

El conjunto de datos se construye de forma determinista (script `data/build_dataset.py`, semilla 17) y combina 2000 ejemplos mixtos: mensajes reales de cinco datasets de spam y toxicidad en ruso (alt-gnome/telegram-spam, Mnwa/russian-toxic, IvanFed/russian-toxic-comments-multilabel, F1ow421/toxic-russian-comments-split y qquarkq/russian-toxic-multilabel-comments), sinteticos generados a partir de 58 tipos de reglas con formulaciones y posts variados, y ejemplos adversarios que incluyen homoglifos latinos, caracteres invisibles, leet, enlaces markdown, posts largos con la violacion al final e intentos de inyeccion. Las etiquetas se derivan por construccion: un post viola una regla si y solo si la respuesta es `NO`. El entrenamiento consistio en 20 pasos y 8 epocas.

## Capacidades

- Clasificacion binaria de admisibilidad de publicaciones (`YES`/`NO`) segun reglas explicitas del canal (1 a 6 puntos).
- Aplicacion de reglas configurables por canal: la misma publicacion puede ser admisible bajo unas reglas e inadmisible bajo otras (pares contrastivos).
- Deteccion de spam, lenguaje obsceno y amenazas en ruso, segun los datasets de entrenamiento.
- Robustez frente a homoglifos latinos, caracteres invisibles, leet, enlaces markdown y posts largos con la violacion al final.
- Resistencia a inyeccion de prompt: la respuesta esta restringida a dos tokens (`YES`/`NO`), lo que limita la manipulacion mediante texto del post.
- Generacion de texto conversacional (pipeline text-generation) y soporte de plantilla de chat.
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque la model card indica que las imagenes y el audio no se evaluan en la tarea de moderacion.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento (el ejemplo de uso desactiva el modo thinking con `enable_thinking=False`).

## Casos de uso

- Moderacion automatica de canales de Telegram: el modelo recibe las reglas del canal y cada publicacion, y devuelve `YES` o `NO` en un solo token, lo que permite filtrar publicaciones en tiempo real con un coste de inferencia minimo por mensaje.
- Filtrado de spam y enlaces promocionales: con reglas como "enlaces a recursos externos" o "lenguaje obsceno", el modelo detecta posts promocionales como el ejemplo de la model card (curso con descuento y URL) y los bloquea antes de su publicacion.
- Sistemas de moderacion previa con reglas personalizadas por comunidad: al aceptar de 1 a 6 reglas en el prompt de sistema, distintos canales pueden compartir el mismo modelo con criterios diferentes sin reentrenar.
- Deteccion de toxicidad y amenazas: el entrenamiento con datasets etiquetados de toxicidad (profanity, threat) permite usar el modelo como primera linea de filtrado de comentarios ofensivos en comunidades rusoparlantes.
- Pre-filtrado en pipelines de moderacion humana: el modelo descarta las violaciones evidentes y deja pasar las publicaciones admisibles, reduciendo la carga de revision manual; la model card advierte que no sustituye la revision humana.
- Evaluacion de robustez frente a evasion: los ejemplos adversarios del entrenamiento permiten usar el modelo en escenarios donde los usuarios intentan saltarse el filtro con homoglifos, caracteres invisibles o texto ofuscado.
- Clasificacion en entornos de bajo recursos: con cuantizacion 4-bit NF4 y respuestas de un token, el modelo puede desplegarse en GPUs modestas para tareas de moderacion de alto volumen.

## Benchmarks y rendimiento

La model card incluye una evaluacion interna con subgrupos (mensajes reales, reglas no vistas, ejemplos adversarios, posts limpios estrictos y pares contrastivos). Los resultados reportados son:

| Progon | Accuracy | Violaciones no detectadas | Posts limpios bloqueados | Recall NO |
|---|---:|---:|---:|---:|
| base | 86,6 % | 521 | 121 | 68,6 % |
| v1 | 89,5 % | 191 | 311 | 88,5 % |
| v2 | 92,3 % | 262 | 109 | 84,2 % |
| v2-merged | 92,4 % | 257 | 108 | 84,5 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores son internas del autor y corresponden a su propio conjunto de evaluacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repositorio ocupa 16,0 GB en safetensors. Con cuantizacion 4-bit NF4 (como en el ejemplo de uso) la huella de memoria se reduce sustancialmente respecto a los pesos en float16.
- GPU recomendadas: el autor entreno en NVIDIA T4 (Colab y Kaggle 2xT4 con DDP), lo que indica que el modelo es viable en GPUs de gama media con cuantizacion. No se documentan requisitos especificos para A100, H100 o RTX 4090.
- GPU de consumo: no se confirma compatibilidad con GPUs de consumo; la cuantizacion 4-bit NF4 sugiere que podria caber en GPUs con suficiente VRAM, pero no hay datos verificados.
- Opciones de despliegue: transformers con BitsAndBytes (ejemplo oficial de la model card); el modelo es compatible con endpoints del Hub. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La restriccion de respuesta a un token (`max_new_tokens=1` con `prefix_allowed_tokens_fn`) minimiza el coste de generacion por peticion.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo se basa en google/gemma-4-E4B-it (modelo base multimodal de Google) y su version anterior abamma/EurekaModer (LoRA r=8, 256 ejemplos, solo antispam). La comparativa con clasificadores de spam o toxicidad en ruso no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EurekaModer-v2 | no disponible (repo 16 GB) | no disponible | Apache-2.0 + Gemma Terms of Use | Hugging Face (abamma/EurekaModer-v2) |
| EurekaModer (v1) | no disponible (LoRA r=8) | no disponible | no disponible | Hugging Face (abamma/EurekaModer) |
| google/gemma-4-E4B-it | no disponible | no disponible | Gemma Terms of Use | Hugging Face (google/gemma-4-E4B-it) |

## Limitaciones y advertencias

- Solo ruso: el modelo no esta entrenado ni evaluado para otros idiomas.
- Solo texto: aunque el modelo base es multimodal, las imagenes y el audio no se evaluan en la tarea de moderacion.
- Las reglas deben formularse de forma explicita; criterios vagos como "inapropiado" sin definicion no se evaluan correctamente.
- El prompt de sistema debe coincidir exactamente con el usado en el entrenamiento (`system_prompt_ru.txt`); en caso contrario, el rendimiento cae.
- Riesgo de error en sarcasmo, citas y citacion de violaciones ajenas (por ejemplo, un post que cita una amenaza para denunciarla).
- La evaluacion es limitada: ruso, posts de texto y reglas explicitas; la model card advierte que el modelo no sustituye al moderador humano ni garantiza correccion juridica.
- Tasa de falsos negativos no despreciable: 257 violaciones no detectadas en el conjunto de evaluacion interno.
- Licencia heredada: los pesos derivan de Gemma 4, por lo que se aplican Gemma Terms of Use ademas de Apache-2.0 para el codigo; es necesario revisar ambos documentos antes de uso comercial.
- El recuento de parametros del Hub no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Modelo con pocas descargas (11) y sin likes en el momento de la consulta; no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abamma/EurekaModer-v2
- Version anterior (LoRA): https://huggingface.co/abamma/EurekaModer
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Dataset alt-gnome/telegram-spam: https://huggingface.co/datasets/alt-gnome/telegram-spam
- Dataset Mnwa/russian-toxic: https://huggingface.co/datasets/Mnwa/russian-toxic
- Dataset IvanFed/russian-toxic-comments-multilabel: https://huggingface.co/datasets/IvanFed/russian-toxic-comments-multilabel
- Dataset F1ow421/toxic-russian-comments-split: https://huggingface.co/datasets/F1ow421/toxic-russian-comments-split
- Dataset qquarkq/russian-toxic-multilabel-comments: https://huggingface.co/datasets/qquarkq/russian-toxic-multilabel-comments
