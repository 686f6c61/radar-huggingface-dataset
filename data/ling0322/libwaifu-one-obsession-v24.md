# ling0322/libwaifu-one-obsession-v24

## Resumen

One Obsession v24 es un fine-tune de Stable Diffusion XL construido sobre Illustrious-XL-v2.0, un modelo base especializado en ilustración y estética anime. Lo desarrolla maxfeifei8 y lo publica en Hugging Face ling0322 empaquetado en el formato que consume libwaifu, su runtime de inferencia propio. El modelo original se distribuye a través de Civitai y este repositorio no modifica los pesos: solo cambia el contenedor para que libwaifu pueda leerlo directamente.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de conversión de checkpoints SDXL a un formato alternativo (manifiesto YAML más safetensors fragmentados) que preserva los pesos byte a byte. Por otro, sirve como ejemplo de las restricciones de licencia que acompañan a muchos fine-tunes comunitarios de Stable Diffusion: crédito obligatorio, licencia viral para derivados y prohibición de uso comercial general más allá de la venta de imágenes generadas.

El modelo es de tipo text-to-image e image-to-image, con arquitectura SDXL estándar (U-Net, dos text encoders CLIP y VAE), y está pensado para prompting con etiquetas de Danbooru en lugar de frases en lenguaje natural. El repositorio ocupa 7,1 GB y se distribuye en cuatro ficheros safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion XL (U-Net + doble text encoder CLIP + VAE), fine-tune de Illustrious-XL-v2.0 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion; el prompt se trunca a la ventana de tokens del tokenizer CLIP) |
| Tipos de cuantizacion | Pesos en float16 para U-Net y ambos text encoders; VAE en mayor precision porque desborda float16 |
| Idiomas soportados | no disponible (prompting mediante etiquetas Danbooru en ingles) |
| Licencia | one-obsession-civitai (other); requiere credito, derivados con los mismos terminos, sin uso comercial general |
| Formato de pesos | safetensors fragmentados en 4 shards + manifiesto YAML + tokenizer.json |
| Prediccion | epsilon-prediction |
| Tamano del repositorio | 7,1 GB |
| Resoluciones recomendadas | 1024x1536, 832x1216, 896x1152, 768x1344, 640x1536 |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Illustrious-XL-v2.0, que a su vez deriva de la arquitectura Stable Diffusion XL: un U-Net con bloques de atencion cruzada, dos text encoders CLIP (uno de ellos el encoder grande de OpenCLIP) y un VAE para codificar y decodificar imagenes. El checkpoint es de tipo epsilon-prediction, el modo que espera el sampler Euler del runtime libwaifu. Al conservar ambas mitades del autoencoder (encoder y decoder), el modelo admite tanto generacion desde prompt como image-to-image a partir de una imagen de referencia.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de pasos, la composicion de imagenes ni si hubo etapas de ajuste por preferencias. La model card indica que es un fine-tune de Illustrious y que se promptea con etiquetas de Danbooru, lo que situa su dominio en ilustracion anime. La conversion a formato libwaifu se realizo con la herramienta `sdxl_exporter.py`, que fragmenta el checkpoint en shards de aproximadamente 2 GB respetando los limites de tensor: cada fichero es un safetensors valido por si mismo y la salida es identica byte a byte a la del modelo sin fragmentar.

## Capacidades

- Generacion de imagenes text-to-image con estetica de ilustracion anime, condicionada por etiquetas Danbooru.
- Image-to-image: el repositorio incluye encoder y decoder del VAE, por lo que puede partir de una imagen de entrada.
- Prompting por etiquetas en lugar de frases: los tags de calidad y de artista son el mecanismo principal de control.
- Control fino de estilo mediante cadenas de artista ocultas en los prompts de las imagenes de muestra del autor.
- Resoluciones verticales (retrato) como caso de uso principal, con cinco tamanos recomendados.
- Sin soporte documentado de tool calling, agentes, razonamiento multi-paso ni modalidades de audio o video.
- Capacidades multilingues: no documentadas; el tokenizer CLIP y las etiquetas Danbooru estan en ingles.

## Casos de uso

- Ilustracion de personajes anime para proyectos personales: el modelo esta afinado sobre Illustrious y responde a etiquetas Danbooru, por lo que permite obtener retratos de personaje con control de estilo mediante tags de calidad y de artista.
- Prototipado de conceptos visuales en estudio: con resoluciones de 832x1216 y 1024x1536 se pueden generar laminas verticales listas para revision sin reescalado posterior.
- Image-to-image para variaciones de bocetos: al incluir el encoder del VAE, se puede partir de un boceto o una imagen de referencia y generar variaciones manteniendo la composicion.
- Generacion de arte para publicaciones en redes: la licencia permite vender las imagenes generadas, lo que habilita su uso en tiendas de prints o encargos, siempre citando al autor del modelo.
- Integracion en el runtime libwaifu: el manifiesto YAML permite invocar el modelo con `waifu draw -m sdxl:obsession` sin descarga manual, util para entornos donde ya se usa esta herramienta.
- Experimentacion con pipelines SDXL en investigacion: al ser safetensors estandar legibles por torch y numpy, sirve para probar samplers, schedulers y tecnicas de cuantizacion sobre un checkpoint comunitario real.
- Creacion de derivados (LoRAs, merges): la licencia permite derivados siempre que hereden los mismos terminos, lo que abre la puerta a ajustes especificos de estilo sobre esta base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los modelos de difusion de este tipo no suelen reportar metricas como MMLU o HumanEval; en su lugar se evaluan con FID, CLIP score o preferencia humana, y la model card no incluye ninguno de estos datos.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo en float16 ronda los 7 GB, por lo que se necesitan al menos 8 GB de VRAM para cargarlo sin cuantizar; con cuantizacion a fp8 o int8 el requisito baja a unos 4-5 GB, aunque la model card no documenta variantes cuantizadas.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB) y H100 para lotes grandes o generacion en paralelo. Una RTX 3060 de 12 GB deberia ser suficiente para una imagen a 832x1216 en float16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en float16; en 6 GB seria necesario recurrir a offloading o cuantizacion.
- Opciones de despliegue: el runtime libwaifu es el soportado de forma nativa por este repositorio. Al ser safetensors estandar, tambien puede cargarse con Diffusers, ComfyUI o Automatic1111 tras convertir el manifiesto al formato de checkpoint habitual.
- Latencia y throughput: no disponibles. Como referencia general de SDXL, una RTX 4090 genera una imagen a 1024x1024 en torno a 2-4 segundos con 20-25 pasos, pero no hay mediciones publicadas para este checkpoint concreto.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto de prompt | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| One Obsession v24 | Illustrious-XL-v2.0 | no disponible | ventana CLIP | one-obsession-civitai (no comercial general) | Hugging Face + Civitai |
| Illustrious-XL-v2.0 | SDXL | no disponible | ventana CLIP | no disponible en esta ficha | Hugging Face (OnomaAIResearch) |
| SDXL 1.0 | SDXL | no disponible | ventana CLIP | CreativeML Open RAIL++-M | Hugging Face (Stability AI) |
| Pony Diffusion V6 XL | SDXL | no disponible | ventana CLIP | no disponible en esta ficha | Civitai / Hugging Face |

La comparacion se limita a la categoria (fine-tunes SDXL para ilustracion). No hay datos de rendimiento comparativo publicados para este checkpoint, por lo que la eleccion entre alternativas depende del estilo deseado y de las restricciones de licencia, no de metricas objetivas.

## Limitaciones y advertencias

- Licencia restrictiva: prohibe el uso comercial general. Solo permite vender las imagenes generadas y ejecutar el modelo en Civitai; cualquier otro uso comercial requiere permiso del autor.
- Licencia viral: los derivados deben distribuirse con los mismos terminos, lo que condiciona la publicacion de LoRAs o merges sobre esta base.
- Credito obligatorio a maxfeifei8 en cualquier uso o redistribucion.
- Contenido para adultos: el tag `not-for-all-audiences` indica que el modelo puede generar material no apto para todos los publicos; requiere moderacion en entornos de produccion.
- Prompting no intuitivo: funciona con etiquetas Danbooru, no con frases naturales; los resultados dependen del conocimiento de la taxonomia de tags.
- Riesgo de sesgos: los fine-tunes de anime heredan sesgos de estilo, representacion de genero y cuerpo del dataset de entrenamiento, no documentados.
- Alucinacion visual: como todo modelo de difusion, puede generar anatomia incorrecta, texto ilegible y artefactos en manos y ojos, especialmente fuera de las resoluciones recomendadas.
- Idioma: no hay soporte multilingue documentado; los prompts en castellano probablemente rindan peor que en ingles con etiquetas.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria independiente.
- Formato propietario del runtime: el manifiesto YAML exige que los ficheros esten en el mismo directorio y no sigue rutas externas, lo que complica su integracion en pipelines que esperan un checkpoint unico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ling0322/libwaifu-one-obsession-v24
- Modelo original en Civitai: https://civitai.com/models/1318945
- Version concreta v24 en Civitai: https://civitai.com/models/1318945?modelVersionId=3218603
- Perfil del autor original: https://civitai.com/user/maxfeifei8
- Runtime libwaifu: https://github.com/ling0322/libwaifu
- Modelo base Illustrious-XL-v2.0: https://huggingface.co/OnomaAIResearch/Illustrious-XL-v2.0
- Terminos de licencia: https://civitai.com/models/1318945
