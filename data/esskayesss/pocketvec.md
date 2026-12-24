# esskayesss/pocketvec

## Resumen

pocketvec es un repositorio de modelos de embeddings pequenos y orientados a dispositivos moviles, publicado por el usuario esskayesss. Agrupa cinco modelos de extraccion de caracteristicas (feature-extraction) para imagenes, texto y audio: dos variantes de TinyCLIP (40M y 8M) para imagen y texto en ingles, CLAP2-xxs para audio y texto en ingles, y dos modelos de la familia potion (multilingual-128M y base-2M) para texto, el primero con soporte para 101 idiomas.

El valor practico del repositorio es la conversion a formatos ejecutables en telefono: TinyCLIP y CLAP2 estan convertidos a LiteRT (`.tflite`) con pesos de 8 bits y entradas de tamano fijo, mientras que los modelos potion son tablas de embeddings que no requieren runtime especifico. El tamano total del repositorio es de aproximadamente 0,3 GB.

Es relevante porque demuestra un patron de despliegue en el dispositivo (on-device) con modelos de 8 a 130 MB, util para busqueda semantica local, clasificacion y recuperacion multimodal sin depender de servicios en la nube. No es un modelo entrenado por el autor: es un reempaquetado de trabajo ajeno, y el propio autor atribuye la autoria a los modelos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP (ViT + encoder de texto) en TinyCLIP; CLAP2 (audio + texto) en clap2-xxs; tablas de embeddings estaticos en los modelos potion |
| Parametros totales | no disponible (variantes de 8M, 40M, 128M segun nombre y tabla de tamanos) |
| Parametros activos | no aplica (no son modelos MoE) |
| Longitud de contexto | no aplica; TinyCLIP texto admite 77 tokens; CLAP2 texto admite 256 tokens; CLAP2 audio admite hasta 10 segundos por fragmento |
| Tipos de cuantizacion | pesos de 8 bits en los `.tflite` de TinyCLIP y CLAP2; tabla int8 con escala en potion-multilingual; float en potion-2m |
| Idiomas soportados | ingles en TinyCLIP, CLAP2 y potion-2m; 101 idiomas en potion-multilingual |
| Licencia | mit-and-apache-2.0 (etiqueta `license: other` en la model card) |
| Formato de pesos | LiteRT (`.tflite`) para TinyCLIP y CLAP2; safetensors para potion-multilingual y potion-2m |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo; realiza conversiones y reempaquetados. TinyCLIP es una variante de CLIP con encoder de vision ViT y encoder de texto, destilado sobre el modelo original de CLIP; las variantes incluidas son ViT-40M/Text-19M (LAION400M) y ViT-8M/Text-3M (YFCC15M). CLAP2-xxs es un modelo de audio y texto de LAION (audioxl-s1B). Los modelos potion son representaciones estaticas de tipo model2vec: tablas de embeddings que se promedian y normalizan sin pasar por un transformer en inferencia.

Los cambios aplicados sobre los modelos originales son: conversion a LiteRT, division en dos mitades (imagen/texto o audio/texto), entradas de tamano fijo y almacenamiento de pesos en 8 bits. La tabla multilingue de potion se guardo tambien en 8 bits. El autor indica explicitamente que nada se reentreno y que los sesgos y limitaciones de los modelos originales siguen aplicando.

La fidelidad de la cuantizacion se documenta con similitud coseno media frente al modelo float original en muestras pequenas: 0,993/0,996 en tinyclip-40m (imagen/texto), 0,999/1,000 en tinyclip-8m (imagen/texto) y 1,000/1,000 en clap2-xxs (audio/texto).

## Capacidades

- Extraccion de embeddings de imagen y texto en ingles con TinyCLIP (512 dimensiones, salida normalizada).
- Extraccion de embeddings de audio y texto en ingles con CLAP2 (224 dimensiones, salida normalizada), con audio de hasta 10 segundos por fragmento y promedio de embeddings para audios mas largos.
- Extraccion de embeddings de texto multilingue (101 idiomas) con potion-multilingual (256 dimensiones) y en ingles con potion-2m.
- Ejecucion en el dispositivo en Android mediante LiteRT (`.tflite`), sin servidor.
- Modelos potion sin runtime: basta con indexar filas, multiplicar por la escala, promediar y normalizar.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: son modelos de embeddings, no generativos.
- No se documenta soporte de vision generativa ni de audio generativo; solo representaciones.
- Los embeddings de modelos distintos no son comparables entre si, segun advierte la propia model card.

## Casos de uso

- Busqueda semantica de imagenes en galerias locales de Android: se calcula el embedding de cada foto con `tinyclip-8m` (25 MB) y se compara con el embedding de la consulta de texto; cabe en movil y funciona sin conexion.
- Clasificacion y etiquetado de fotos en el dispositivo: usando `tinyclip-40m` (87 MB) como encoder visual y comparando contra una lista de etiquetas de texto precalculadas, se obtiene etiquetado zero-shot sin subir imagenes a la nube.
- Deteccion de eventos sonoros en aplicaciones moviles: `clap2-xxs` (30 MB) permite comparar fragmentos de 10 segundos contra frases como "A dog is barking." y activar alertas locales, promediando embeddings para audios mas largos.
- Busqueda semantica multilingue en aplicaciones de notas o documentos: `potion-multilingual` (130 MB, 101 idiomas) indexa texto en varios idiomas con embeddings de 256 dimensiones y recuperacion por similitud coseno.
- Clasificacion rapida de texto en ingles con muy bajo coste: `potion-2m` (8 MB, sin runtime) permite filtrar, agrupar o enrutar textos con una simple media de filas y normalizacion.
- Recuperacion multimodal en movil: combinar `tinyclip` (imagen/texto) y `clap2` (audio/texto) para construir un indice unificado de fotos, notas de voz y texto, siempre comparando cada modalidad con su propio modelo.
- Filtrado previo en pipelines de moderacion o recomendacion: usar los embeddings en el dispositivo para descartar candidatos y enviar solo los relevantes al backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es la similitud coseno entre los archivos de 8 bits y los modelos float originales:

| Archivo | Similitud coseno (imagen/texto o audio/texto) |
|---|---|
| `tinyclip-40m` | 0,993 / 0,996 |
| `tinyclip-8m` | 0,999 / 1,000 |
| `clap2-xxs` | 1,000 / 1,000 |

## Requisitos de hardware

- VRAM/RAM estimada: entre 8 MB (`potion-2m`) y 130 MB (`potion-multilingual`) de pesos; `tinyclip-8m` 25 MB, `clap2-xxs` 30 MB, `tinyclip-40m` 87 MB. El pico de memoria en inferencia es del orden de pocas veces el tamano de pesos.
- GPU recomendadas: no aplica para el caso objetivo (telefonos Android con LiteRT); en escritorio puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, con holgura; cualquier GPU moderna o incluso CPU es suficiente por el tamano de los modelos.
- Opciones de despliegue: LiteRT (`.tflite`) en Android para TinyCLIP y CLAP2; carga directa de safetensors para los modelos potion (sin runtime de inferencia, solo operaciones de indexado y normalizacion).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| pocketvec (repositorio) | variantes de 8M a 128M | 77 tokens (TinyCLIP), 256 tokens (CLAP2 texto), 10 s (CLAP2 audio) | mit-and-apache-2.0 | Hugging Face (`esskayesss/pocketvec`) |
| TinyCLIP original (wkcn) | 8M y 40M | 77 tokens | no disponible en esta ficha | Hugging Face |
| CLAP2-xxs original (laion) | no disponible | 256 tokens, 10 s audio | no disponible en esta ficha | Hugging Face |
| potion-multilingual-128M (minishlab) | 128M | texto, 101 idiomas | no disponible en esta ficha | Hugging Face |

La ventaja de pocketvec frente a los originales es el formato listo para movil (`.tflite` de 8 bits con entradas fijas) y el empaquetado conjunto; la desventaja es que no aporta mejoras de calidad ni benchmarks propios.

## Limitaciones y advertencias

- Es un reempaquetado: los sesgos, limitaciones y errores de los modelos originales se heredan sin cambios.
- Los embeddings de modelos distintos no son comparables; mezclar salidas de TinyCLIP, CLAP2 y potion invalida la similitud coseno.
- TinyCLIP y CLAP2 solo trabajan con texto en ingles; potion-multilingual cubre 101 idiomas, pero potion-2m solo ingles.
- La entrada de texto de TinyCLIP esta limitada a 77 tokens y la de CLAP2 a 256; el audio de CLAP2 se procesa en fragmentos de 10 segundos.
- La cuantizacion a 8 bits introduce pequenas perdidas de fidelidad (similitud coseno de 0,993 en tinyclip-40m imagen), relevante en tareas de recuperacion fina.
- La licencia se declara como `other` con nombre `mit-and-apache-2.0`; conviene revisar `LICENSE.md` antes de uso comercial, ya que las condiciones de los modelos originales pueden variar.
- No hay benchmarks publicados ni datos de latencia; la evaluacion en produccion debe hacerse con datos propios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/esskayesss/pocketvec
- TinyCLIP-ViT-40M-32-Text-19M-LAION400M: https://huggingface.co/wkcn/TinyCLIP-ViT-40M-32-Text-19M-LAION400M
- TinyCLIP-ViT-8M-16-Text-3M-YFCC15M: https://huggingface.co/wkcn/TinyCLIP-ViT-8M-16-Text-3M-YFCC15M
- CLAP2-xxs-audioxl-s1B: https://huggingface.co/laion/clap2-xxs-audioxl-s1B
- potion-multilingual-128M: https://huggingface.co/minishlab/potion-multilingual-128M
- potion-base-2M: https://huggingface.co/minishlab/potion-base-2M
