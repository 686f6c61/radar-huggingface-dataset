# ahoybrotherbear/MiniCPM-o-5_5-MLX-bf16

## Resumen

MiniCPM-o 5.5 MLX (BF16) es la conversion a formato MLX de pesos completos en precision BF16 del modelo openbmb/MiniCPM-o-5_5, un modelo "any-to-any" (omnimodal) de 35.944.819.504 parametros con arquitectura de mezcla de expertos (MoE) y 3B parametros activos, desarrollado por OpenBMB y adaptado para Apple Silicon por el usuario ahoybrotherbear. El modelo acepta texto, imagenes y audio, y produce texto y voz, por lo que cubre conversacion por turnos y conversacion en vivo con interrupciones, vision continua y uso de herramientas.

La relevancia de esta ficha es doble: por un lado, MiniCPM-o 5.5 es una de las pocas familias omnimodales de codigo abierto con licencia Apache-2.0 que combinan vision, audio y sintesis de voz en un solo modelo; por otro, esta conversion concreta es la version sin cuantizar (71,9 GB en disco), pensada como base para generar cuantizaciones propias en Apple Silicon mediante mlx-vlm. El repo tiene 194 descargas y 1 "like", fue creado el 29 de diciembre de 2026 y actualizado el 30 de diciembre de 2026.

Es importante senalar que el autor indica explicitamente que no ha ejecutado esta version BF16 y que la rama de mlx-vlm necesaria para MiniCPM-o 5.5 aun no esta en una release (pull request 3087).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, familia MiniCPM-o; inferencia via mlx-vlm |
| Parametros totales | 35.944.819.504 (35,9B) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en esta ficha (los pesos son BF16 sin cuantizar; existe una version 4-bit del mismo autor: ahoybrotherbear/MiniCPM-o-5_5-MLX-4bit) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (custom_code); tamano del repo 72,0 GB (71,9 GB en disco) |

## Arquitectura y entrenamiento

El modelo subyacente, openbmb/MiniCPM-o-5_5, es un modelo omnimodal de tipo "any-to-any" construido sobre una arquitectura de mezcla de expertos con 35,9B parametros totales y 3B activos. Integra entrada de texto, imagen y audio, y salida de texto y audio (sintesis de voz mediante un vocoder causal de OpenBMB, `causal_hift.safetensors`, de 83 MB, portado a MLX). No se dispone en la informacion proporcionada de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si se emplearon tecnicas como RLHF o DPO.

La contribucion de esta ficha es la conversion: el autor no ha cuantizado nada, sino que ha renombrado y reorganizado los pesos BF16 originales al layout que espera MLX, anadiendo 1 a los pesos de normalizacion, tal como hace mlx-vlm para esta familia de modelos. El autor afirma haber verificado que cada peso tiene el nombre, forma y tipo esperados por el modelo, aunque no ha ejecutado la inferencia con esta version BF16.

## Capacidades

- Entrada multimodal: texto, imagenes y audio en una sola peticion (pipeline "any-to-any").
- Salida de texto y de voz: generacion de respuesta hablada mediante el decodificador de voz, con clonacion de voz opcional a partir de una grabacion corta de referencia (`--voice` o `ref_audio_path`).
- Transcripcion de audio: el autor muestra un ejemplo de escribir literalmente lo dicho en un archivo WAV.
- Descripcion de imagenes: ejemplo de prompt "What is in this picture?" con `mlx_vlm.generate`.
- Conversacion en vivo: el modelo escucha mientras habla, admite interrupciones, ve camara, pantalla o imagen fija a un fotograma por segundo y puede usar herramientas durante la llamada.
- Uso de herramientas (tool calling): el autor indica que las herramientas se anaden al inicio de `live/talk.py` como una funcion mas su descripcion en formato OpenAI; con herramientas de clima y busqueda web el modelo consulto datos a mitad de una llamada y continuo hablando.
- Memoria de conversacion: mantiene lo dicho y aproximadamente el ultimo minuto y medio de camara o medio minuto de pantalla (`picture_tokens`) para evitar que las llamadas largas se ralenticen.
- Multilingue limitado a ingles y chino segun los metadatos.
- Nota: el autor advierte que el modelo ve lo que hay en pantalla pero no lee textos largos palabra por palabra desde la imagen; para eso recomienda una herramienta de reconocimiento de texto.

## Casos de uso

- Conversacion en vivo en macOS: ejecutar `python live/page.py` y abrir el navegador en `http://localhost:8842` para mantener una llamada con camara, pantalla y voz activas, con el modelo escuchando y respondiendo en tiempo real. Adecuado por su soporte nativo de streaming de audio y vision continua en Apple Silicon.
- Asistente de camara para descripcion de escena o accesibilidad: con un fotograma por segundo y la opcion `--camera`, el modelo describe lo que ve mientras conversa; util para asistencia visual en tiempo real, siempre que no se requiera lectura literal de texto.
- Transcripcion y respuesta hablada por lotes: usar `mlx_vlm.generate --audio question.wav --prompt "Write down exactly what is said."` para transcribir grabaciones y, con `generate_audio`, devolver una respuesta sintetizada en voz, util en pipelines de atencion al cliente offline.
- Interfaz de voz en aplicaciones de escritorio: integrar `load()` y `generate_audio()` de mlx-vlm con un archivo de voz de referencia para dar respuestas habladas con una voz concreta (respetando los derechos de uso de la voz).
- Agente con herramientas durante una llamada: anadir funciones de clima, busqueda web o reconocimiento de texto al inicio de `live/talk.py` para que el modelo consulte datos externos y lea un articulo en pantalla en voz alta, como describe el autor.
- Base para cuantizacion propia: el modelo declara explicitamente que esta version BF16 sirve para crear cuantizaciones propias ("Use this one to make your own quants"), por ejemplo para obtener variantes 8-bit o 4-bit adaptadas a la memoria disponible de cada Mac.
- Evaluacion de modelos omnimodales sin cuantizar: al conservar los pesos originales en BF16 con el layout MLX, es util como referencia de calidad frente a la version 4-bit del mismo autor al medir degradacion por cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor aporta, no obstante, mediciones de latencia de la version 4-bit (no de esta BF16) en un M3 Ultra: un segundo de escucha tarda unos 0,2 s con camara y 0,4 s con pantalla, y un segundo de habla unos 0,5 s. Tambien indica que la version 4-bit mantuvo el ritmo en tiempo real en un M3 Ultra y que esta version BF16 no ha sido probada en vivo.

## Requisitos de hardware

- Almacenamiento: 71,9 GB en disco (72,0 GB de repo). Es imprescindible disponer de ese espacio libre antes de descargar, mas unos 0,8 GB adicionales para el decodificador de voz en la primera respuesta hablada (83 MB de archivo del vocoder en el repo).
- VRAM/memoria unificada estimada para inferencia: no disponible de forma explicita; con pesos BF16 de 35,9B parametros la cifra teorica para cargar los pesos ronda los 72 GB, a lo que hay que anadir KV cache y buffers, por lo que en la practica solo cabe en equipos Apple Silicon con memoria unificada de 96 GB o superior.
- GPU recomendadas: chips de Apple Silicon; el autor cita un M3 Ultra como referencia y recomienda empezar por la version 4-bit (ahoybrotherbear/MiniCPM-o-5_5-MLX-4bit) para conversacion en vivo.
- Compatibilidad con GPU de consumo: no aplica a GPUs NVIDIA/AMD, ya que el formato es MLX (Apple Silicon). No hay datos sobre ejecucion en RTX 4090 ni similares con esta conversion.
- Opciones de despliegue: mlx-vlm (rama especifica del autor, con PR 3087 pendiente de release), mlx-audio >= 0.4.8, sounddevice y soundfile; para conversacion en vivo con los GGUF oficiales de OpenBMB existe llama.cpp-omni (https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf y https://github.com/OpenBMB/llama.cpp-omni).
- Latencia y throughput: no medidos para esta version BF16. El autor advierte que otros programas que usen la GPU hacen que el modelo entrecorte la voz, y que una llamada con microfono termina mostrando el tiempo del segundo mas lento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 MLX BF16 (esta ficha) | 35,9B totales / 3B activos | no disponible | texto, imagen, audio de entrada; texto y voz de salida | Apache-2.0 | Hugging Face, requiere rama de mlx-vlm no publicada en release |
| openbmb/MiniCPM-o-5_5 (original) | 35,9B totales / 3B activos | no disponible | texto, imagen, audio de entrada; texto y voz de salida | Apache-2.0 | Hugging Face, modelo base oficial |
| ahoybrotherbear/MiniCPM-o-5_5-MLX-4bit | no disponible | no disponible | igual que el base | Apache-2.0 | Hugging Face, version cuantizada del mismo autor |
| openbmb/MiniCPM-o-5_5-gguf | no disponible | no disponible | igual que el base | Apache-2.0 | Hugging Face, para llama.cpp-omni |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada, ni de modelos de otras familias con los que comparar cifras.

## Limitaciones y advertencias

- El autor no ha ejecutado esta version BF16: no hay verificacion empirica de que la inferencia funcione correctamente, solo una comprobacion de nombres, formas y tipos de los pesos.
- Dependencia de codigo no publicado: requiere una rama concreta de mlx-vlm (`git+https://github.com/BurntToastGPT/mlx-vlm@minicpm-o-5.5-live`) porque el soporte esta en el pull request 3087 y aun no esta en una release.
- Riesgo de alucinacion en lectura de pantalla: el autor advierte que el modelo omite palabras e inventa algunas al leer textos largos solo desde la imagen; recomienda usar una herramienta de reconocimiento de texto para leer articulos completos.
- Idiomas limitados a ingles y chino segun los metadatos; no hay soporte declarado para castellano.
- Requisitos de memoria muy altos para la version BF16 (72 GB de pesos mas cache), lo que restringe su uso a equipos Apple Silicon de gama alta.
- En conversacion en vivo con altavoces el modelo puede oirse a si mismo y dejar de hablar; el autor recomienda auriculares.
- Otros procesos que usen la GPU provocan cortes en la voz durante llamadas en tiempo real.
- La clonacion de voz (`--voice`) exige usar solo voces sobre las que se tenga derecho de uso.
- No hay informacion disponible sobre sesgos conocidos del modelo, longitud de contexto, ni sobre el proceso de entrenamiento.
- Licencia Apache-2.0: permite uso comercial con atribucion, pero el credito del modelo corresponde a OpenBMB; conviene revisar los terminos del modelo base por si anaden condiciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ahoybrotherbear/MiniCPM-o-5_5-MLX-bf16
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Version cuantizada 4-bit del mismo autor: https://huggingface.co/ahoybrotherbear/MiniCPM-o-5_5-MLX-4bit
- GGUF oficiales: https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf
- mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Pull request con soporte de MiniCPM-o 5.5: https://github.com/Neywa-Labs/mlx-vlm/pull/3087
- Rama con conversacion en vivo: https://github.com/BurntToastGPT/mlx-vlm/tree/minicpm-o-5.5-live
- llama.cpp-omni: https://github.com/OpenBMB/llama.cpp-omni
- Organizacion OpenBMB en Hugging Face: https://huggingface.co/openbmb
