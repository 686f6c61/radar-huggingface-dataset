# jerichosiahaya/Naluri-1B-vision

## Resumen

Naluri-1B-vision es un modelo de decision multimodal desarrollado por el usuario de Hugging Face jerichosiahaya dentro de la familia Naluri. No es un modelo generativo de texto: recibe texto y una imagen opcional, y responde preguntas tipadas (`noul`, `choice`, `score`) devolviendo una probabilidad por cada opcion en un unico forward pass. Por tanto, su pipeline declarado es zero-shot-image-classification y su proposito es tomar decisiones estructuradas, no redactar respuestas.

El modelo combina un backbone de texto Qwen3.5 de aproximadamente 752 millones de parametros totales (segun metadatos del Hub), una cabeza de decision pequena y un codificador de imagen de unos 100 millones de parametros, lo que da un total cercano a los 0,85-0,9 mil millones de parametros efectivos. Su etiqueta "system-one" alude a un enfoque de razonamiento rapido (una sola pasada, sin cadenas de pensamiento explicitas).

Es relevante ahora porque propone una alternativa ligera (entrenada con LoRA rango 16 sobre una GPU de portatil de 8 GB) a los modelos multimodales generativos para tareas de clasificacion y decision con opciones cerradas, con soporte multilingue declarado y resultados publicados en MMBench dev en ingles y CVQA en diez idiomas. El repositorio es privado segun la propia model card y el modelo no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de texto Qwen3.5 (`qwen3_5_text`) con cabeza de decision + codificador de imagen (~0,1B); inferencia en un unico forward pass |
| Parametros totales | 752.393.024 (metadatos del Hub); ~0,85B sumando el codificador de imagen (~0,1B) segun la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Multilingue (declarado) e ingles; evaluado en CVQA en 10 idiomas: chino, coreano, ruso, japones, indonesio, javanes, espanol, hindi, sondanes y malayo |
| Licencia | no disponible |
| Formato de pesos | safetensors; requiere cargar `naluri.py` desde el repositorio y `transformers>=5.17` |

## Arquitectura y entrenamiento

La arquitectura es un modelo multimodal de decision: un backbone transformer de texto (familia Qwen3.5) al que se anade una cabeza de decision que emite probabilidades sobre opciones tipadas, y un codificador de imagen de aproximadamente 0,1B de parametros. La model card menciona compatibilidad opcional con `flash-linear-attention`, cuyo kernel rapido requiere GPU, lo que sugiere el uso de atencion lineal o hibrida en el backbone. El modelo no genera texto libre: responde cuestionarios con campos `noul`, `choice` y `score`. Cada pregunta admite como maximo una imagen, reescalada a un area maxima de 448x448 pixeles.

El entrenamiento partio de 60.000 preguntas sobre imagenes procedentes de 12 conjuntos publicos de The Cauldron (AI2D, A-OKVQA, ScienceQA, TQA, VSR, IconQA, Hateful Memes, VQAv2, TextVQA, TallyQA, COCO-QA y ChartQA) y 60.000 preguntas de texto del mix previo de Naluri; parte de las preguntas de texto llevan etiquetas generadas por DeepSeek y, segun el autor, no se usaron salidas de Jev. El procedimiento fue de dos pasadas sobre 127.452 preguntas de texto y una pasada sobre las 120.000 preguntas mixtas, con LoRA de rango 16 sobre una GPU de portatil de 8 GB. No se indica numero total de tokens ni uso de RLHF o DPO.

## Capacidades

- Clasificacion zero-shot de imagenes con opciones cerradas mediante preguntas tipadas (`noul`, `choice`, `score`).
- Respuesta con distribucion de probabilidad por opcion en una sola pasada, sin generacion de texto.
- Funcionamiento en modo solo texto (sin imagen) para decisiones sobre texto.
- Soporte multilingue declarado, con evaluacion especifica en 10 idiomas via CVQA.
- Procesamiento de imagenes hasta un area de 448x448 pixeles.
- Ejecucion en CPU (lenta) y en GPU; kernel rapido opcional con `flash-linear-attention`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: el modelo no escribe texto ni planifica.
- No dispone de modo thinking, vision generativa (descripcion de imagenes) ni audio.

## Casos de uso

- Moderacion de contenido visual: clasificar imagenes de usuario en categorias cerradas (segura, sensible, prohibida) devolviendo una probabilidad por clase, aprovechando la salida calibrada por opciones sin necesidad de generar texto.
- Analisis de graficos e infografias: responder preguntas `choice` sobre ChartQA-style, si bien el propio autor advierte de un fallo en una pregunta de grafico de barras, por lo que conviene validar el caso.
- Encuestas visuales y estudios de percepcion: preguntas del tipo "que estado de animo transmite esta imagen" con opciones fijas (el ejemplo de la model card usa exactamente ese caso).
- Clasificacion multilingue de imagenes para mercados con varios idiomas: CVQA reporta 71,7% en chino y 53,3% en coreano, aunque con rendimiento inferior en malayo (26,7%), lo que limita su uso en esos idiomas.
- Filtrado previo en pipelines de datos: etiquetar pares imagen-pregunta de conjuntos de datos con opciones cerradas para construir conjuntos de entrenamiento o validacion.
- Triaje de bajo coste en hardware modesto: el modelo cabe y se entrena/infiere en GPU de portatil de 8 GB, por lo que sirve para prototipos y entornos sin aceleradores de datacenter.
- Decisiones sobre texto sin imagen: clasificacion de noticias o categorizacion con opciones cerradas (AG News: 86,4% de exactitud en la unica pasada reportada).

## Benchmarks y rendimiento

Los resultados son de una unica ejecucion y las pruebas con imagen no se usaron en entrenamiento, segun el autor.

| Prueba con imagen | Con imagen | Imagen oculta | Azar |
|---|---|---|---|
| MMBench dev, ingles (996 preguntas) | 81,3% | 35,6% | 27,7% |
| CVQA, 10 idiomas (600 preguntas) | 44,2% | 30,0% | 25,0% |

CVQA por idioma (60 preguntas cada uno, cifras aproximadas segun el autor): chino 71,7; coreano 53,3; ruso 50,0; japones 46,7; indonesio 41,7; javanes 41,7; espanol 38,3; hindi 36,7; sondanes 35,0; malayo 26,7.

| Prueba de texto | Este modelo | Naluri-561M-jev-distilled |
|---|---|---|
| gen-dev (macro accuracy) | 69,0 | 71,2 |
| typed-decisions | 54,8 | 54,2 |
| AG News | 86,4 | 84,2 |

En la demo citada (17 preguntas de ejemplo, una ejecucion en RTX 5050 de portatil), el modelo acerto 16 con imagen y 7 con la imagen oculta; el unico fallo fue en un grafico de barras no incluido en el video.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,7 GB en fp16/bf16 por el tamano del repositorio (1,7 GB) y ~752M parametros mas el codificador de imagen; en cuantizaciones de 8 y 4 bits bajaria de forma aproximada a ~1 GB y ~0,5 GB respectivamente (no hay cuantizaciones publicadas verificadas).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas, incluida la RTX 5050 de portatil usada por el autor; tambien es viable en CPU (lento).
- Cabe en GPU consumer: si, con 8 GB de VRAM o mas en precision completa; en 4-6 GB con cuantizacion, aunque la model card no documenta cuantizaciones preparadas.
- Opciones de despliegue: carga via `naluri.py` con `huggingface_hub` y `transformers>=5.17`; kernel opcional `flash-linear-attention` (requiere GPU). No hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo indica una unica ejecucion en RTX 5050 sin mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naluri-1B-vision | ~752M (texto) + ~100M (imagen) | no disponible | Decision multimodal tipada (sin generacion) | no disponible | Repo privado segun la model card; 0 descargas |
| Naluri-561M-jev-distilled | 561M (texto) | no disponible | Decision sobre texto | no disponible | Referenciado por el autor |
| Modelos multimodales generativos tipo Qwen-VL / LLaVA de ~1B | ~1B | variable | Generacion texto+vision | variable | Publicos |

La unica comparativa disponible con datos concretos es con Naluri-561M-jev-distilled en tareas de texto, donde el modelo de 561M gana en gen-dev (71,2 frente a 69,0) y este modelo gana en typed-decisions (54,8 frente a 54,2) y AG News (86,4 frente a 84,2). No se han publicado comparativas con modelos multimodales generativos en la informacion disponible.

## Limitaciones y advertencias

- Las imagenes funcionan mucho mieux en ingles que en otros idiomas; CVQA por idioma muestra el malayo en 26,7% frente al chino en 71,7%.
- Solo admite una imagen por pregunta y la reescala a un area maxima de 448x448 pixeles, por lo que se puede perder texto pequeno o detalles finos.
- Como modelo solo texto queda por detras de Naluri-561M-jev-distilled en gen-dev.
- No genera texto: no sirve para respuestas abiertas, resumenes, descripciones ni razonamiento explicable.
- Licencia no disponible: no se puede asumir uso comercial libre sin consultar al autor.
- El repositorio es privado segun la model card: sera necesario autenticarse con `hf auth login` para descargar el modelo.
- Riesgo de alucinacion y de dependencia de las etiquetas de entrenamiento: parte de las etiquetas de texto provinieron de DeepSeek, lo que puede introducir sesgos del modelo docente.
- Los resultados de benchmarks son de una unica ejecucion y sin intervalos de confianza, con muestras pequenas en CVQA (60 preguntas por idioma).
- El entrenamiento se hizo con LoRA de rango 16 sobre 8 GB de VRAM, lo que sugiere una capacidad intrincada limitada frente a modelos mas grandes.
- El autor reporta fallos en graficos de barras; conviene no usar el modelo como unica fuente en tareas de lectura de graficos.
- La informacion publicada no detalla la longitud de contexto, la cuantizacion ni el rendimiento de latencia, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jerichosiahaya/Naluri-1B-vision
- Video demo (en el repositorio): https://huggingface.co/jerichosiahaya/Naluri-1B-vision/resolve/main/naluri-vision.mp4
- Script `naluri.py` (en el repositorio): https://huggingface.co/jerichosiahaya/Naluri-1B-vision/resolve/main/naluri.py
- Conjunto de datos referenciado por el autor, The Cauldron: no disponible en los datos proporcionados (nombre citado en la model card, sin enlace)
- Paper o blog oficial: no disponible en la informacion proporcionada
