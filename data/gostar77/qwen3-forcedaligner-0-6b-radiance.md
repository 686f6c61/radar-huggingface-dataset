# gostar77/qwen3-forcedaligner-0.6b-radiance

## Resumen

Qwen3-ForcedAligner-0.6B-radiance es un empaquetado del modelo Qwen/Qwen3-ForcedAligner-0.6B-hf de Alibaba Qwen en el formato de contenedor Radiance, publicado por el usuario gostar77. No se trata de un reentrenamiento ni de un ajuste fino: los pesos son los originales de Qwen, almacenados en bf16 sin cuantizacion, de modo que el contenedor sirve exactamente lo mismo que el checkpoint original. Su proposito es el alineamiento forzado (forced alignment): dado un audio y su transcripcion conocida, devuelve el instante de inicio y fin de cada palabra.

El modelo resuelve un problema clasico en pipelines de voz: sincronizar texto con audio para generar subtitulos, marcar locuciones o construir datasets de habla etiquetados a nivel de palabra. Frente a un ASR convencional, aqui la transcripcion se aporta como entrada, lo que elimina errores de reconocimiento y permite una precision temporal alta. La model card reporta una resolucion temporal de 80 ms en todas las marcas.

La relevancia de esta publicacion es fundamentalmente de infraestructura: integra el alineador en el servidor Radiance mediante un endpoint HTTP (`/v1/audio/align`) y permite ademas anadir marcas de palabra a la salida de sintesis de voz. Con 0,6 mil millones de parametros y licencia Apache-2.0, es un componente ligero y desplegable en una sola GPU, incluso en hardware de consumo o en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-ASR, cabeza de clasificacion de tokens `Qwen3ASRForTokenClassification`) |
| Parametros totales | 0,6 mil millones (aproximado, segun el nombre del checkpoint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | audio de hasta 300 s por clip (limite de la version del modelo); 12288 tokens en el paso de 300 s |
| Tipos de cuantizacion | bf16 sin perdida en el contenedor; no se documentan otras cuantizaciones |
| Idiomas soportados | chino, cantonés, ingles, aleman, espanol, frances, italiano, portugues, ruso (japones y coreano se rechazan por requerir analizador morfologico) |
| Licencia | Apache-2.0 |
| Formato de pesos | contenedor Radiance `.rad` (bf16); checkpoint original en safetensors vía transformers |
| Tamano del archivo | 1,84 GB (`qwen3-forcedaligner-0.6b-bf16.rad`) |
| Tarea | alineamiento forzado a nivel de palabra (pipeline: automatic-speech-recognition) |
| Resolucion temporal | 80 ms |

## Arquitectura y entrenamiento

El modelo subyacente es el alineador de Qwen3 basado en la familia Qwen3-ASR, con una cabeza de clasificacion de tokens sobre la salida del encoder de audio. La tarea no es generar texto sino predecir, para cada token de la transcripcion de entrada, su posicion temporal en el audio; de ahi que el pipeline se etiquete como clasificacion de tokens y no como generacion. El contenedor Radiance no modifica los pesos: la conversion con `rad-convert` se realiza sin cuantizacion y conserva bf16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. La model card solo documenta la validacion del empaquetado frente a la referencia de transformers (`Qwen3ASRForTokenClassification` con `processing_qwen3_asr` en bf16), no el proceso de entrenamiento del modelo original.

La innovacion tecnica relevante esta en el plano del despliegue: el plugin `qwen3asr_bf16` de Radiance incorpora un modo alineador accesible por HTTP, con carga bajo demanda (`preload: false`) y descarga por inactividad (`ttl`), y permite acotar la memoria del encoder de audio mediante la opcion `align-seconds`. La tabla de embeddings de tokens (297 MiB) se mantiene por defecto en memoria de host fijada (pinned).

## Capacidades

- Alineamiento forzado de palabras: recibe audio y transcripcion y devuelve inicio y fin de cada palabra con resolucion de 80 ms.
- Generacion de marcas de tiempo a nivel de palabra sobre audio sintetizado: si el modelo TTS del despliegue declara un alineador, la respuesta de `/v1/audio/speech` incluye las palabras y sus tiempos (o un evento `speech.audio.words` en streaming).
- Multilingue en nueve idiomas: chino, cantonés, ingles, aleman, espanol, frances, italiano, portugues y ruso.
- Tratamiento de CJK: cada caracter chino se considera una palabra.
- Normalizacion de transcripcion: se descartan signos de puntuacion; solo cuentan letras y numeros.
- Procesamiento de clips largos: hasta 300 s por peticion, con posibilidad de reducir el limite para ahorrar memoria.
- Ejecucion en GPU o en CPU: un build de Radiance sin GPU sirve el modelo igualmente.
- No realiza reconocimiento de voz libre ni genera texto: requiere la transcripcion como entrada.

## Casos de uso

- Generacion de subtitulos a nivel de palabra: partiendo de una transcripcion ya revisada, el modelo produce los tiempos de cada palabra para formatos como SRT o WebVTT con karaoke o resaltado sincronizado, sin los errores de un ASR automatico.
- Etiquetado de corpus de habla: en la construccion de datasets para entrenar o evaluar modelos de voz, permite anadir marcas temporales por palabra a grabaciones transcritas de forma fiable y reproducible.
- Sincronizacion de locuciones en doblaje y audiodescripcion: al conocer el inicio y fin de cada palabra del guion, se pueden ajustar duraciones y detectar desajustes entre texto y audio real.
- Marcas de tiempo en sintesis de voz: integrado con un modelo TTS en Radiance, devuelve audio y palabras alineadas en una sola respuesta, util para aplicaciones de lectura guiada o accesibilidad.
- Analisis fonetico y prosodico: los intervalos por palabra permiten medir velocidad de habla, pausas y duraciones relativas en estudios linguisticos o en evaluacion de pronunciacion.
- Control de calidad de grabaciones: comparar la transcripcion esperada con los tiempos obtenidos ayuda a detectar omisiones, inserciones o desalineaciones en material ya transcrito.
- Procesamiento por lotes en CPU: para volumenes moderados o entornos sin GPU, el build sin HIP procesa un clip de 186 s en unos 34 s con 5,7 GiB de RAM, suficiente para pipelines offline.

## Benchmarks y rendimiento

La model card no incluye benchmarks academicos (MMLU, HumanEval, etc.), pero si una validacion de exactitud frente a la referencia de transformers en bf16:

| Prueba | Resultado |
|---|---|
| 16 clips de voz sintetica (566 palabras) | 15 de 16 clips con inicio y fin identicos a la referencia (554 de 566 palabras) |
| Clip con acotaciones no habladas | La referencia discrepa entre bf16 y fp32 (32 de 45 palabras iguales); el contenedor coincide con fp32 en 40 de 45 |
| Grabacion de 186 s (566 palabras) | 561 de 566 palabras identicas (la referencia bf16 y fp32 coinciden en 556) |
| Build sin GPU, clip de 186 s | 563 de 566 palabras identicas; 34 s en unos 5,7 GiB de RAM |

Rendimiento medido en una AMD Radeon AI PRO R9700 (gfx1201):

| `align-seconds` | Memoria de tarjeta | Arena de activaciones | Pesos en tarjeta | Clip de 186 s, 566 palabras |
|---|---|---|---|---|
| 300 (por defecto) | 4,7 GiB | 2,90 GiB | 1,42 GiB | 0,37 a 0,47 s |
| 60 | 2,3 GiB | 0,59 GiB | 1,42 GiB | rechazado (supera 60 s) |

## Requisitos de hardware

- VRAM estimada: 4,7 GiB en configuracion por defecto (clip de hasta 300 s) y 2,3 GiB con `align-seconds: 60`, medidos en una Radeon AI PRO R9700.
- Pesos en tarjeta: 1,42 GiB en bf16; el archivo ocupa 1,84 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 5 GiB de VRAM para el modo por defecto; el modelo esta validado en AMD Radeon AI PRO R9700 (gfx1201). Para NVIDIA se asume equivalencia por tamano, aunque no se documentan mediciones concretas.
- GPU de consumo: si, cabe en tarjetas consumer con 6-8 GiB o mas de VRAM, dado el reducido consumo de 4,7 GiB.
- CPU: un build de Radiance sin GPU (`-DRAD_WITH_HIP=OFF`) sirve el modelo en unos 5,7 GiB de RAM, con 34 s para un clip de 186 s.
- Despliegue: servidor Radiance con el plugin `qwen3asr_bf16` en modo alineador (requiere la rama del PR StillDeadcode/radiance#1237 hasta que exista release); endpoint `POST /v1/audio/align`. La carga es bajo demanda (`preload: false`) y puede descargarse por inactividad (`ttl`).
- Latencia: 0,37 a 0,47 s para un clip de 186 s en GPU; 34 s en CPU.
- Memoria de host: la tabla de embeddings de tokens (297 MiB) se mantiene en pinned host memory por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / limite | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Qwen3-ForcedAligner-0.6B-radiance | 0,6 B | 300 s por clip | 9 idiomas | Apache-2.0 | Contenedor Radiance, endpoint HTTP |
| Qwen/Qwen3-ForcedAligner-0.6B-hf (original) | 0,6 B | 300 s por clip | 9 idiomas | Apache-2.0 | safetensors, transformers |
| Alineadores tipo CTC (por ejemplo, basados en wav2vec2) | variable | dependiente del modelo | variable | variable | PyTorch / ONNX |

La comparacion con alineadores CTC genericos no puede cuantificarse con los datos disponibles: no se han publicado resultados de benchmarks comparativos en la informacion proporcionada. La diferencia principal frente al checkpoint original es el empaquetado y el endpoint HTTP, no el comportamiento del modelo.

## Limitaciones y advertencias

- Requiere la transcripcion como entrada: no transcribe audio; si el texto no coincide con lo hablado, la alineacion puede ser incorrecta o rechazarse.
- Japones y coreano no estan soportados: el servidor no incluye analizador morfologico y rechaza esas peticiones.
- Limite de 300 s por clip en la version del modelo; clips mas largos deben dividirse.
- Los signos de puntuacion se descartan de la transcripcion; en CJK cada caracter cuenta como palabra.
- Resolucion temporal limitada a 80 ms, suficiente para subtitulos pero no para analisis de fonemas.
- El despliegue exige una build de Radiance con el modo alineador (PR #1237); hasta que exista release oficial hay que compilar la rama.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede producir tiempos erroneos si el audio contiene ruido, habla solapada o acotaciones no habladas, como muestra el caso documentado del clip con direcciones de escena.
- No se documentan sesgos especificos ni evaluaciones por idioma o acento; la validacion se limita a 16 clips sinteticos y una grabacion de 186 s.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar los avisos de atribucion del modelo original.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no es el desarrollador original; verificar la integridad del contenedor antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gostar77/qwen3-forcedaligner-0.6b-radiance
- Modelo base: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B-hf
- Repositorio de Radiance: https://codeberg.org/StillDeadcode/radiance
- Pull request del modo alineador: https://codeberg.org/StillDeadcode/radiance/pulls/1237
