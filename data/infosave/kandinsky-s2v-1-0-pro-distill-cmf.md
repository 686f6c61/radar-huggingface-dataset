# infosave/Kandinsky-S2V-1.0-Pro-distill-cmf

## Resumen

Kandinsky S2V 1.0 Pro-distill en formato CMF es una cuantizacion del modelo de generacion de video speech-to-video de Kandinsky Lab, empaquetada por el usuario infosave para el motor de inferencia cortiq (escrito en Rust, sin Python ni frameworks de ML). El modelo toma un fotograma de referencia y una pista de audio de voz y produce un video de avatar en el que se mueve la figura completa, no solo la cabeza. La version original es un pipeline DiT (Diffusion Transformer) destilado que integra el DiT, los codificadores de voz y texto (Qwen2.5-Omni Thinker), CLIP y el VAE de HunyuanVideo.

La relevancia de esta ficha radica en que el paquete CMF permite ejecutar el pipeline completo en un unico archivo, con cuantizacion de 4 y 8 bits, sobre GPU de consumo (24 GB) o Apple Silicon, sin necesidad de entorno Python. El repo ocupa 56,3 GB y ofrece dos variantes: q4tp (24,0 GB, 16,2 GB de VRAM pico a 512x512) y q8 (32,3 GB, 23,7 GB de VRAM pico). El modelo soporta ingles, ruso y chino, y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) destilado con codificadores de voz y texto, CLIP y VAE de HunyuanVideo |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el codificador de voz admite hasta 300 s de audio) |
| Tipos de cuantizacion | q4tp (DiT 4 bits), q8 (DiT 8 bits); bloques de voz y prompt del DiT, Thinker y torre de audio en 8 bits; VAE en 16 bits |
| Idiomas soportados | en, ru, zh |
| Licencia | MIT |
| Formato de pesos | CMF (archivo unico para cortiq) |
| Tamano del repo | 56,3 GB |
| Pipeline | image-to-video (speech-to-video / avatar) |
| Resoluciones entrenadas | 512x512, 768x512, 512x768 (256x256 solo como borrador, fuera de las resoluciones entrenadas) |

## Arquitectura y entrenamiento

El modelo base es un pipeline de difusion basado en DiT destilado (Pro-distill), disenado especificamente para animar un avatar a partir de una imagen fija y una pista de voz. La arquitectura combina un Diffusion Transformer con un codificador de voz y texto basado en Qwen2.5-Omni Thinker, un codificador CLIP para la imagen de referencia y el VAE de HunyuanVideo para la decodificacion de latentes a fotogramas. El proceso genera el video por fragmentos (chunks) de 5 segundos, cada uno condicionado por el anterior, con 16 pasos de pi-Flow por fragmento por defecto.

La version CMF cuantiza el DiT a 4 o 8 bits manteniendo los bloques de voz y prompt del DiT, el Thinker y la torre de audio en 8 bits, y el VAE en 16 bits. Las condiciones de texto del prompt por defecto se almacenan dentro del archivo, de modo que el codificador de texto de 7B solo se carga si se usa un prompt personalizado. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible en la documentacion proporcionada.

## Capacidades

- Generacion de video speech-to-video: anima un avatar completo (cuerpo entero, no solo la cabeza) a partir de una imagen de referencia y una pista de audio.
- Generacion de video image-to-video con prompt de movimiento opcional.
- Procesamiento de audio de voz de hasta 300 segundos, con generacion por fragmentos encadenados.
- Soporte multilingue en ingles, ruso y chino.
- Salida en MJPEG dentro de contenedor AVI a 25 fps, convertible a MP4 mediante ffmpeg.
- Resoluciones de salida 512x512, 768x512 y 512x768; 256x256 disponible como modo borrador (pierde detalle en cara y manos).
- Inferencia en GPU NVIDIA (CUDA o Vulkan), Apple Silicon (Metal) y CPU (muy lenta).
- No se mencionan capacidades de tool calling, agentes ni razonamiento multi-paso; el modelo es exclusivamente generativo de video.

## Casos de uso

- Generacion de avatares para presentaciones corporativas: a partir de un retrato y una locucion grabada, el modelo produce un video con movimiento corporal completo, adecuado para comunicados internos o formacion sin necesidad de rodaje.
- Doblaje y localizacion de video: dado un fotograma de un presentador y una pista de voz en otro idioma (en, ru o zh), se genera el video sincronizado con la nueva locucion, util para adaptar contenido a mercados internacionales.
- Creacion de contenido para redes sociales: produccion rapida de clips de avatar a partir de una unica fotografia y un guion leido en voz alta, con resoluciones 512x512 o 768x512 aptas para formatos verticales y cuadrados.
- Prototipado de personajes virtuales en videojuegos o experiencias interactivas: el modelo permite generar animaciones faciales y corporales basicas para validar disenos de personaje antes de invertir en captura de movimiento.
- Educacion y e-learning: generacion de videos de instructores virtuales a partir de una foto y un audio de clase, reduciendo costes de produccion en cursos con multiples lecciones.
- Pruebas de concepto de asistentes con presencia visual: integracion en demos de agentes conversacionales que requieran una representacion visual animada del asistente, aprovechando la ejecucion local en GPU de consumo o Apple Silicon.
- Investigacion en generacion de video condicionada por audio: el paquete CMF permite reproducir el pipeline en entornos sin Python, facilitando experimentos de comparacion de cuantizaciones (q4tp frente a q8) y de fidelidad de latentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, al tratarse de un modelo generativo de video. Si se proporcionan metricas de rendimiento y fidelidad del proceso de cuantizacion:

| Metrica | q4tp | q8 |
|---|---|---|
| Tamano del archivo | 24,0 GB | 32,3 GB |
| VRAM pico a 512x512 | 16,2 GB | 23,7 GB |
| Similitud coseno con el original (latentes finales) | 0,9996 | 0,9999 |
| PSNR de fotogramas decodificados (primer chunk) | 40,9 dB | no disponible |

Rendimiento medido en un chunk de 5 s (125 fotogramas, 16 pasos) en L40S con Vulkan:

| Resolucion | Tokens | Tiempo por paso | VAE por chunk | 5 s de video | VRAM pico (q4tp) |
|---|---:|---:|---:|---:|---:|
| 512x512 | 36736 | 19,7 s | 8,3 s | 5,6 min | 16,2 GB |
| 768x512 / 512x768 | 55104 | 36,9 s | 12,6 s | 10 min | 20,2 GB |
| 256x256 (borrador) | 9184 | 3,3 s | 2,9 s | 64 s | no disponible |

En RTX A5000 (24 GB) con q4tp a 512x512: CUDA 36,9 s por paso y 31,5 s de VAE por chunk (10,5 min para 5 s, 22,9 GB pico); Vulkan 50,6 s por paso y 17,9 s de VAE (13,9 min, 15,5 GB pico). En MacBook Air M4 (24 GB, Metal, q4tp) a 512x512: 955-1047 s por paso, 362 s de VAE por chunk, 4,45 h para 5 s de video y 14,6 GB de memoria pico; a 256x256 el tiempo estimado es de unos 39 min y 4,7 GB de memoria.

## Requisitos de hardware

- VRAM estimada para inferencia: 16,2 GB (q4tp, 512x512, Vulkan), 20,2 GB (q4tp, 768x512), 23,7 GB (q8, 512x512).
- GPU recomendadas: NVIDIA con 24 GB o mas (RTX A5000, RTX 4090, L40S, RTX 5090, A100, H100); Apple Silicon con Metal (MacBook Air M4 con 24 GB de memoria unificada).
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como RTX 4090 o RTX A5000 con q4tp; en Apple Silicon con 24 GB de memoria unificada (14,6 GB pico a 512x512, 4,7 GB a 256x256).
- Opciones de despliegue: cortiq 0.8.55 o superior (CLI `cortiq s2v`), con backends CUDA (cortiq 0.8.85+), Vulkan y Metal; CPU solo con `CMF_GPU=0` (horas por paso). Binarios precompilados para Linux, macOS y Windows.
- Latencia y throughput: en L40S con Vulkan, 19,7 s por paso a 512x512 y 5,6 min por cada 5 s de video; en RTX 5090 con q8, 16,8 s por paso y 6,8 s de VAE por chunk. El modo borrador 256x256 reduce el tiempo a 64 s por 5 s de video en L40S.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky S2V 1.0 Pro-distill CMF (esta ficha) | no disponible | audio hasta 300 s | 512x512, 768x512, 512x768 | MIT | Hugging Face (CMF para cortiq) |
| Kandinsky S2V 1.0 Pro-distill (original Diffusers) | no disponible | audio hasta 300 s | 512x512, 768x512, 512x768 | MIT | Hugging Face (Diffusers, requiere Python) |
| Otros modelos speech-to-video de avatar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de comparacion documentado es el modelo original en Diffusers, que en la misma tarjeta (L40S) tarda 19,5 s por paso frente a los 19,7 s del paquete CMF q4tp con Vulkan, con una fidelidad de latentes de 0,9996 (coseno) y 40,9 dB de PSNR en los fotogramas decodificados del primer chunk.

## Limitaciones y advertencias

- Riesgo de alucinacion y artefactos: a 256x256 (fuera de las resoluciones entrenadas) el modelo conserva la voz y el movimiento pero pierde detalle en cara y manos; no se documentan otros modos de fallo.
- Limitacion de audio: el codificador de voz deja de procesar a los 300 s; las pistas mas largas no se cubren correctamente.
- Limitacion de idioma: solo se declaran en, ru y zh; no hay soporte documentado para castellano.
- Restricciones de licencia: el paquete es MIT, pero el Thinker de Qwen2.5-Omni y el VAE de HunyuanVideo incluidos en el archivo se rigen por sus propias licencias, que deben consultarse en sus paginas upstream antes de uso comercial.
- Caveat de produccion: el uso de CUDA en tarjetas de 24 GB eleva el pico de VRAM a 22,9 GB, muy cerca del limite; Vulkan reduce el pico a 15,5-16,2 GB a costa de mayor tiempo por paso.
- Uso responsable: el modelo anima a una persona real a partir de una fotografia con una voz que puede no ser la suya; se requiere consentimiento del sujeto y no debe presentarse el resultado como una grabacion autentica.
- Dependencia de hardware: en CPU el rendimiento es de horas por paso, lo que lo hace inviable para produccion; en Apple Silicon el tiempo a 512x512 es de 4,45 h por 5 s de video.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/infosave/Kandinsky-S2V-1.0-Pro-distill-cmf
- Modelo base original: https://huggingface.co/kandinskylab/Kandinsky-S2V-1.0-Pro-distill-Diffusers
- Repositorio CMF: https://github.com/infosave2007/cmf
- Releases de CMF: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
