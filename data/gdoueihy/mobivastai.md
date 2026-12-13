# gdoueihy/mobivastai

## Resumen

Mobivastai es un repositorio de pesos empaquetados para InfiniteTalk, un sistema de generacion de video hablado (talking-video) construido sobre el modelo de difusion Wan2.1 I2V 14B en resolucion 480P. Lo publica el usuario gdoueihy y no entrena ningun modelo nuevo: su funcion es reorganizar y compactar los pesos de tres componentes (Wan2.1, InfiniteTalk y el codificador de audio chinese-wav2vec2-base) en una unica carpeta de 57,43 GB, frente a los aproximadamente 103 GB de las fuentes originales.

La compactacion consiste en almacenar ya convertidos a bfloat16 o float16 los tensores que InfiniteTalk convertiria a 16 bits en el momento de la carga. Segun el autor, los valores numericos que llegan a la GPU son identicos y cada valor convertido se verifico contra el original. No hay reentrenamiento ni ajuste fino: es un artefacto de distribucion para simplificar el despliegue de InfiniteTalk sobre Wan2.1.

El interes practico es reducir a la mitad el espacio en disco y el tiempo de preparacion de un pipeline de generacion de video con audio sincronizado, manteniendo las licencias permisivas de los componentes (Apache-2.0 para Wan2.1 e InfiniteTalk, MIT para el codificador de audio). Es relevante para quienes quieran montar InfiniteTalk sin gestionar manualmente las conversiones de precision ni descargar los repositorios originales por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion (Wan2.1 I2V 14B) con modulo InfiniteTalk para sincronizacion audio-video; codificador de audio chinese-wav2vec2-base |
| Parametros totales | 14B en el modelo de difusion Wan2.1 I2V; total del conjunto no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | Pesos almacenados en bfloat16 y float16; sin variantes GGUF ni cuantizaciones de 4/8 bits publicadas |
| Idiomas soportados | no disponible; el codificador de audio incluido es chinese-wav2vec2-base, orientado a chino |
| Licencia | Apache-2.0 (Wan2.1 e InfiniteTalk); MIT (chinese-wav2vec2-base) |
| Formato de pesos | safetensors, .pth y configs; estructura de carpetas para carga por InfiniteTalk |
| Tamano del repositorio | 57,43 GB |
| Resolucion de video | 480P (variante I2V 14B) |
| Libreria | diffusers |

## Arquitectura y entrenamiento

El repositorio no entrena nada. Reune los pesos de Wan2.1-I2V-14B-480P (modelo de difusion imagen-a-video de 14B parametros), el modulo InfiniteTalk en sus variantes single y multi, y el codificador de audio chinese-wav2vec2-base. InfiniteTalk anade la logica que sincroniza el audio de entrada con el movimiento labial y facial del video generado, de modo que el pipeline completo produce un video hablado a partir de una imagen y una pista de audio.

La unica transformacion aplicada es de precision: los ficheros de difusion y los modelos CLIP se guardan en bfloat16 y float16 respectivamente, en lugar de float32, porque InfiniteTalk los convertiria a esos mismos tipos al cargarlos. El T5, el VAE, los tokenizers y las configuraciones se mantienen sin cambios. El autor indica que cada valor convertido se comprobo contra el original. El add-on de aceleracion lightx2v (LoRA de destilacion de CFG, rango 32) no se incluye porque su model card no declara licencia; las maquinas lo descargan de Kijai/WanVideo_comfy.

## Capacidades

- Generacion de video a partir de una imagen (image-to-video) con el modelo Wan2.1 I2V 14B en 480P.
- Generacion de video hablado con sincronizacion labial a partir de audio de entrada, mediante el modulo InfiniteTalk.
- Modo single y modo multi de InfiniteTalk, segun la variante de pesos cargada.
- Extraccion de caracteristicas de audio con chinese-wav2vec2-base para condicionar el movimiento facial.
- Compatibilidad con el ecosistema diffusers y con el pipeline de referencia de InfiniteTalk.
- Aceleracion opcional mediante la LoRA de destilacion lightx2v (descarga externa).
- No incluye capacidades de texto, razonamiento, codigo ni tool calling: es un modelo generativo de video.

## Casos de uso

- Creacion de avatares hablados para formacion corporativa: se parte de una fotografia del ponente y de una locucion de audio, y el pipeline genera un video con lip-sync para cursos internos sin necesidad de rodaje.
- Doblaje y localizacion de contenido: a partir de un clip de imagen fija y una pista de audio traducida, se produce un video con movimiento labial coherente con el nuevo idioma.
- Prototipado rapido de personajes para videojuegos o animacion: el modo single permite generar tomas cortas de un personaje a partir de un retrato y una linea de dialogo.
- Generacion de contenido para redes sociales: videos breves de presentacion o mensajes personalizados a partir de una imagen y un audio pregrabado.
- Investigacion en sincronizacion audio-video: el empaquetado compacto facilita reproducir experimentos de InfiniteTalk sobre Wan2.1 sin gestionar conversiones de precision manualmente.
- Demostraciones y pruebas de concepto en entornos con almacenamiento limitado: los 57,43 GB frente a los ~103 GB originales reducen el coste de disco y de descarga en maquinas de inferencia.
- Integracion en pipelines de produccion de video con diffusers: al estar los pesos ya en 16 bits, se elimina el paso de conversion en la carga y se acorta el arranque del servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un modelo de difusion de 14B en bfloat16 requiere del orden de 28 GB solo para los pesos, mas el VAE, el T5 y el codificador de audio, por lo que se recomienda GPU de 40 GB o mas para inferencia comoda en 480P.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) queda justa y puede requerir offloading parcial o tecnicas de ahorro de memoria.
- Almacenamiento: 57,43 GB para el repositorio, mas espacio para el add-on lightx2v descargado aparte.
- Opciones de despliegue: pipeline de InfiniteTalk sobre diffusers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de video.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mobivastai (este repo) | 14B (difusion) | Talking-video empaquetado sobre Wan2.1 I2V | 480P | Apache-2.0 + MIT | Hugging Face, 57,43 GB |
| Wan-AI/Wan2.1-I2V-14B-480P | 14B | Imagen-a-video sin audio | 480P | Apache-2.0 | Hugging Face |
| MeiGen-AI/InfiniteTalk | no disponible | Talking-video sobre Wan2.1 | 480P | Apache-2.0 | Hugging Face |
| chinese-wav2vec2-base | no disponible | Codificador de audio | no aplica | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo original: es un reempaquetado de pesos de terceros; cualquier problema de calidad proviene de Wan2.1 o InfiniteTalk, no de este repositorio.
- El autor afirma que los valores convertidos se verificaron, pero no se aportan scripts de verificacion ni hashes en la informacion disponible.
- El codificador de audio incluido es chino (chinese-wav2vec2-base), lo que puede degradar la sincronizacion con audio en otros idiomas; el soporte multilingue no esta documentado.
- Resolucion limitada a 480P en esta variante; no hay pesos 720P en el repositorio.
- El add-on lightx2v no se incluye por falta de licencia declarada y debe descargarse de un tercero, lo que anade una dependencia externa y un riesgo de licencia.
- Riesgo de artefactos propios de los modelos de difusion de video: parpadeo temporal, inconsistencias faciales y desalineacion labial en audios largos o ruidosos.
- Sin datos de benchmarks ni de evaluacion de sesgos; no se recomienda su uso en produccion sin validacion propia.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones de Wan2.1 e InfiniteTalk y del add-on externo antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gdoueihy/mobivastai
- Wan2.1 I2V 14B 480P: https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-480P
- InfiniteTalk: https://huggingface.co/MeiGen-AI/InfiniteTalk
- chinese-wav2vec2-base: https://huggingface.co/TencentGameMate/chinese-wav2vec2-base
- Add-on lightx2v (Kijai/WanVideo_comfy): https://huggingface.co/Kijai/WanVideo_comfy
