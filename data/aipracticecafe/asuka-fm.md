# aipracticecafe/asuka-fm

## Resumen

Asuka-fm es un modelo de generacion de imagenes texto-a-imagen especializado en estetica anime, desarrollado por el usuario aipracticecafe y publicado en Hugging Face bajo licencia OpenRAIL++. Se distribuye como pipeline de diffusers y emplea una arquitectura DiT (Diffusion Transformer) de doble flujo ("dual-stream-dit") entrenada con rectified flow / flow matching, una tecnica que linealiza las trayectorias de transporte entre ruido y datos para permitir muestreo con menos pasos. El repositorio ocupa 1,7 GB, lo que sugiere un modelo compacto de escala relativamente pequena en comparacion con los grandes modelos de difusion de miles de millones de parametros.

El modelo esta disenado para generar ilustraciones de personajes de anime a partir de prompts en formato Danbooru (etiquetas separadas por comas), incluyendo nombres de personajes, series, artistas y etiquetas de calidad. Los ejemplos de la model card muestran generacion de personajes como Asuka Langley (Neon Genesis Evangelion), Ai Hoshino (Oshi no Ko), Emilia (Re:Zero), Frieren y Kaede Hozuki, lo que indica un ajuste fino sobre un dataset curado de Danbooru.

Es relevante ahora porque combina varias tecnicas recientes (rectified flow, DiT, dual-stream) en un paquete ligero orientado a un dominio concreto, lo que lo hace atractivo para despliegues con recursos limitados y para experimentacion con modelos de difusion eficientes. No obstante, la informacion publica disponible es escasa: no hay datos de benchmarks, numero de parametros ni composicion exacta del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de doble flujo, flow matching / rectified flow |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos en precision original; repo de 1,7 GB) |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos) |
| Licencia | OpenRAIL++ |
| Formato de pesos | safetensors (formato estandar de diffusers; no confirmado explicitamente) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura DiT (Diffusion Transformer) denominada "dual-stream-dit" en las etiquetas del repositorio, entrenada con rectified flow (flow matching), segun indican las etiquetas `flow-matching` y `rectified-flow`. La etiqueta `sprint` sugiere el uso de una tecnica de muestreo o entrenamiento acelerado, aunque no se detalla su funcionamiento en la informacion disponible. El modelo se integra en diffusers como pipeline de texto-a-imagen.

El entrenamiento se realizo sobre datasets curados de Danbooru referenciados en las etiquetas: `curated-danbooru-2026-256px-flux2-vae`, `curated-danbooru-2026-512px-flux2-vae` y `curated-danbooru-2026`. Estos nombres indican resoluciones de 256 y 512 pixeles y el uso del VAE de Flux2, lo que apunta a un entrenamiento por etapas a distintas resoluciones. No se dispone de informacion sobre el numero de tokens, el tamano del dataset, ni sobre si se aplicaron fases de RLHF, DPO o ajuste por preferencias. Las referencias arXiv incluidas (`2611.26437`, `2606.11289`, `2304.12526`, `2509.06068`) probablemente documentan las tecnicas base, pero no se detalla su contenido en la informacion proporcionada.

## Capacidades

- Generacion de imagenes texto-a-imagen con estetica anime, a partir de prompts en formato de etiquetas Danbooru.
- Reconocimiento de nombres de personajes, series y artistas dentro del prompt, segun los ejemplos de la model card.
- Soporte de etiquetas de calidad y metadatos (por ejemplo, `masterpiece`, `absurdres`, `year 2025`, `newest`).
- Control de composicion mediante etiquetas de encuadre y pose (`cowboy shot`, `upper body`, `full body`, `sitting`, `standing`).
- Control de fondo y escena (`simple background`, `white background`, `outdoors`, `night`).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision de entrada ni audio; es un modelo exclusivamente generativo de imagen.
- Capacidades multilingues: no documentadas; los ejemplos usan etiquetas en ingles.

## Casos de uso

- Generacion de ilustraciones de personajes de anime para proyectos personales o prototipos: el modelo acepta prompts con etiquetas Danbooru y produce imagenes coherentes con el personaje solicitado, como muestran los ejemplos de Asuka, Emilia o Frieren.
- Creacion de arte conceptual para fan art y comunidades: permite reproducir estilos y personajes concretos mediante etiquetas de serie y artista, agilizando la exploracion de variantes.
- Generacion de avatares y retratos: con etiquetas como `portrait` o `upper body`, el modelo puede producir imagenes de busto adecuadas para avatares de perfil.
- Pruebas de pipelines de difusion en entornos con recursos limitados: al ocupar 1,7 GB, es viable en GPU de consumo y sirve para validar flujos de trabajo con diffusers antes de escalar a modelos mayores.
- Experimentacion con rectified flow y DiT: util para investigadores que quieran estudiar el comportamiento de modelos de difusion con flow matching en dominios acotados.
- Generacion de material para ilustracion de ficcion y doujinshi: el control por etiquetas de vestuario, pose y escena permite producir ilustraciones consistentes con una descripcion detallada.
- Docencia y demostraciones de texto-a-imagen: su tamano reducido y su integracion en diffusers lo hacen adecuado para talleres y ejemplos practicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con un repositorio de 1,7 GB, la inferencia en precision original requeriria del orden de 4-6 GB de VRAM, y menos con cuantizacion, aunque esta estimacion no esta confirmada por el autor.
- GPU recomendadas: no especificadas. Por tamano, deberia funcionar en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Compatibilidad con GPU de consumo: probable, dado el tamano del repositorio, aunque no confirmada.
- Opciones de despliegue: diffusers (libreria declarada). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto ni rendimiento del modelo, por lo que la comparacion cuantitativa no es posible. Se ofrece una comparacion cualitativa con alternativas de la misma categoria (texto-a-imagen orientadas a anime):

| Modelo | Parametros | Licencia | Formato | Enfoque |
|---|---|---|---|---|
| Asuka-fm | no disponible | OpenRAIL++ | diffusers | DiT + rectified flow, anime Danbooru |
| Stable Diffusion 1.5 (fine-tunes anime) | ~0,86 mil millones | CreativeML OpenRAIL-M | safetensors, diffusers | UNet + DDPM, anime via fine-tuning |
| SDXL (fine-tunes anime) | ~2,6 mil millones (UNet) | CreativeML OpenRAIL++-M | safetensors, diffusers | UNet doble, mayor resolucion |
| Flux.1 (fine-tunes anime) | ~12 mil millones | Apache 2.0 / no comercial segun variante | safetensors, diffusers | DiT + flow matching |

La comparacion con Flux.1 es especialmente relevante porque Asuka-fm usa el VAE de Flux2 y rectified flow, tecnicas asociadas a la familia Flux. Sin embargo, no hay datos publicos que permitan comparar calidad, velocidad ni fidelidad de prompts.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre Danbooru, puede heredar sesgos de representacion y estereotipos presentes en el dataset, especialmente en la representacion de personajes.
- Riesgo de alucinacion: como todo modelo generativo, puede producir imagenes incoherentes, anatomia incorrecta o mezclar atributos de personajes cuando el prompt es ambiguo.
- Limitaciones de contexto e idioma: los prompts parecen estar pensados en ingles con etiquetas Danbooru; el rendimiento con prompts en castellano no esta documentado.
- Restricciones de licencia: OpenRAIL++ incluye clausulas de uso responsable que restringen ciertos usos (por ejemplo, generacion de contenido danino o suplantacion). Conviene revisar los terminos antes de uso comercial.
- Caveat para produccion: no hay benchmarks ni documentacion sobre estabilidad, por lo que no se recomienda su uso en produccion sin una evaluacion previa propia.
- Posible infraccion de derechos de imagen o marca: la generacion de personajes con derechos de autor puede tener implicaciones legales segun la jurisdiccion.
- El modelo tiene 0 descargas y 10 likes en el momento de la consulta, lo que indica una adopcion muy limitada y escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aipracticecafe/asuka-fm
- Dataset curado Danbooru 256px: https://huggingface.co/datasets/aipracticecafe-mirror/curated-danbooru-2026-256px-flux2-vae
- Dataset curado Danbooru 512px: https://huggingface.co/datasets/aipracticecafe/curated-danbooru-2026-512px-flux2-vae
- Dataset curado Danbooru: https://huggingface.co/datasets/aipracticecafe/curated-danbooru-2026
- Paper arXiv 2611.26437: https://arxiv.org/abs/2611.26437
- Paper arXiv 2606.11289: https://arxiv.org/abs/2606.11289
- Paper arXiv 2304.12526: https://arxiv.org/abs/2304.12526
- Paper arXiv 2509.06068: https://arxiv.org/abs/2509.06068
