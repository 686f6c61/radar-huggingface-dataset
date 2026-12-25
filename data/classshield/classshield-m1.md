# ClassShield/ClassShield-M1

## Resumen

ClassShield-M1 es un modelo publicado por la organizacion ClassShield, orientado a la moderacion de imagenes y la seguridad de contenidos (image-moderation, content-safety) dentro del pipeline `image-classification` de Hugging Face. El repositorio se presenta como un adaptador LoRA con codigo personalizado (`custom-code`), declarando como modelos base `openai/clip-vit-large-patch14` (vision) y `microsoft/phi-2` (lenguaje), una combinacion coherente con un clasificador multimodal que combina representaciones visuales de CLIP con un backbone de lenguaje pequeno.

El modelo se publico y actualizo el 25 de diciembre de 2026, con un tamano de repositorio de 0,0 GB, 0 descargas y 1 like en el momento de la consulta. El acceso es restringido (gated): es necesario aceptar las condiciones en la pagina de Hugging Face antes de descargar los pesos o el codigo.

Su relevancia es limitada pero concreta: propone un enfoque de moderacion visual basado en adaptadores sobre modelos ya conocidos, lo que en teoria reduce el coste de entrenamiento y de despliegue frente a entrenar un clasificador de seguridad desde cero. No obstante, la ausencia de model card con datos de entrenamiento, metricas o idiomas soportados obliga a tratar la informacion como incompleta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelos base multimodales: `openai/clip-vit-large-patch14` (vision) y `microsoft/phi-2` (lenguaje); arquitectura interna exacta no disponible |
| Parametros totales | No disponible (repositorio de 0,0 GB; no se publican parametros del adaptador ni del conjunto) |
| Parametros activos | No aplica (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio incluye codigo personalizado y se declara uso de PyTorch; no se detalla el formato de los archivos de pesos) |

## Arquitectura y entrenamiento

La informacion disponible apunta a un diseno de adaptacion: los tags `base_model:microsoft/phi-2` y `base_model:adapter:microsoft/phi-2`, junto con `base_model:openai/clip-vit-large-patch14`, indican que ClassShield-M1 se construye como un adaptador LoRA sobre componentes preentrenados, en lugar de un modelo entrenado desde cero. CLIP ViT-Large/14 aporta la codificacion visual (parches de 14x14 y representaciones alineadas con texto) y phi-2 aporta capacidad de modelado de lenguaje con 2.700 millones de parametros en el modelo base original, aunque no se especifica como se combinan ambos ni que capas se adaptan.

No hay informacion sobre el volumen de tokens o imagenes de entrenamiento, la composicion del dataset, si se emplearon tecnicas de alineacion como RLHF o DPO, ni si existio una fase de ajuste supervisado especifica para moderacion. El tag `custom-code` implica que la inferencia requiere ejecutar codigo propio del repositorio (habitualmente con `trust_remote_code=True`), lo que anade una dependencia de revision manual del codigo antes de usarlo en produccion. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion de imagenes para moderacion de contenido, segun el pipeline declarado `image-classification`.
- Deteccion de contenido no seguro o inapropiado en imagenes (etiqueta `content-safety`), sin que se detallen las categorias concretas ni el esquema de etiquetas.
- Procesamiento multimodal potencial: al combinar un codificador visual CLIP con un backbone de lenguaje phi-2, el diseno admite en principio clasificacion asistida por texto, aunque no se documenta ninguna capacidad concreta de generacion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).
- Capacidades especiales (modo thinking, vision, audio): vision por el componente CLIP; no se documentan otras.
- No se han publicado ejemplos de inferencia, esquemas de salida ni umbrales de decision.

## Casos de uso

- Moderacion previa a la publicacion en plataformas UGC: el modelo se usaria como filtro de primera pasada sobre imagenes subidas por usuarios, clasificando cada imagen y enviando solo las marcadas como dudosas a revision humana, lo que reduce el coste de moderacion manual.
- Filtrado de datasets de entrenamiento: antes de incorporar imagenes de origen web a un corpus de entrenamiento, se aplicaria el clasificador para descartar contenido no apto y evitar que el sesgo o el material inapropiado contamine el dataset.
- Moderacion de comentarios con imagen en foros y comunidades: integrado como servicio interno que recibe la URL o los bytes de la imagen y devuelve una etiqueta de riesgo, conectado a un sistema de colas para no bloquear la peticion del usuario.
- Revision de catalogos de marketplace: clasificacion automatica de imagenes de producto para detectar articulos prohibidos o imagenes que incumplen las politicas de la plataforma antes de la activacion del listado.
- Prefiltrado en pipelines de anotacion: como paso previo a anotadores humanos, el modelo prioriza las imagenes con mayor probabilidad de ser relevantes para la tarea de seguridad, acelerando el etiquetado.
- Investigacion en seguridad de contenidos: uso como linea base reproducible (licencia MIT, adaptador LoRA sobre modelos publicos) para comparar tecnicas de moderacion visual frente a clasificadores entrenados desde cero.
- Integracion en puertas de calidad de CI/CD de contenidos: validacion automatica de los recursos graficos de una aplicacion antes de un despliegue, bloqueando el build si se detectan imagenes no permitidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia del modelo base, CLIP ViT-Large/14 (unos 428 millones de parametros) y phi-2 (2.700 millones de parametros) requeririan en conjunto del orden de 7-8 GB en FP16 si se cargan ambos completos, pero no se confirma que ClassShield-M1 cargue los pesos completos ni en que precision.
- GPU recomendadas: no disponible. Por el tamano de los modelos base, una GPU con 16-24 GB (RTX 4090, A10, L4) seria un punto de partida razonable, sin datos del autor que lo confirmen.
- Cabe en GPU de consumo: probablemente si en tarjetas de 12-16 GB o superiores si solo se ejecuta el adaptador sobre los bases en FP16; no confirmado.
- Opciones de despliegue: no disponible. El tag `custom-code` exige cargar codigo del repositorio, por lo que vLLM, llama.cpp, Ollama o TGI solo serian viables si el repositorio incluye soporte explicito, algo que no se documenta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClassShield-M1 | No disponible (adaptador LoRA) | No disponible | Clasificacion de imagenes para moderacion sobre CLIP ViT-Large/14 y phi-2 | MIT | Gated en Hugging Face, repo de 0,0 GB, 0 descargas |
| CLIP ViT-Large/14 (base declarado) | ~428 M | 77 tokens de texto | Clasificacion imagen-texto zero-shot | MIT (segun el modelo original) | Publico en Hugging Face |
| phi-2 (base declarado) | 2.700 M | 2.048 tokens | Modelo de lenguaje causal | MIT | Publico en Hugging Face |
| Clasificadores de moderacion visual especializados | No disponible | No disponible | Clasificacion de seguridad de imagenes | Variables | No disponible en la informacion recogida |

No se dispone de datos de rendimiento de ninguno de los modelos comparados en la informacion proporcionada, por lo que la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- No existe model card con detalles de entrenamiento: se desconocen el dataset, las categorias de moderacion, el esquema de etiquetas y las metricas de evaluacion, lo que impide valorar su fiabilidad.
- Riesgo de alucinacion y falsos positivos/negativos: sin benchmarks publicados no puede estimarse la tasa de error en moderacion, un dominio donde los falsos negativos tienen consecuencias directas.
- Sesgos conocidos: no documentados; al derivar de CLIP y phi-2 heredaria los sesgos de sus datos de preentrenamiento, no evaluados por el autor.
- Idiomas: el campo de idiomas no esta informado; no hay garantia de comportamiento multilingue en las etiquetas o en prompts de texto.
- Licencia MIT en los metadatos, pero el acceso es restringido (gated) y requiere aceptar condiciones en Hugging Face; conviene revisar los terminos del repositorio antes de un uso comercial.
- El tag `custom-code` implica ejecutar codigo arbitrario del repositorio: es obligatorio auditar el codigo antes de cargarlo con `trust_remote_code=True` en entornos de produccion.
- El repositorio ocupa 0,0 GB y registra 0 descargas y 1 like: no hay evidencia de uso en produccion ni de mantenimiento continuado.
- No se especifica el formato de pesos ni si el adaptador es compatible con las herramientas estandar de inferencia, lo que puede complicar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/ClassShield/ClassShield-M1
- Modelo base vision: https://huggingface.co/openai/clip-vit-large-patch14
- Modelo base lenguaje: https://huggingface.co/microsoft/phi-2
