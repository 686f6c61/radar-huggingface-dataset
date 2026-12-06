# infosave/LTX-2.5-cmf

## Resumen

LTX-2.5-cmf es una cuantizacion a 4 bits del modelo Lightricks/LTX-2.5, un transformer de difusion audio-video de 21 000 millones de parametros (35 650 millones contando todos los componentes del pipeline) que genera video y banda sonora de forma conjunta a partir de una unica instruccion de texto. El autor de esta version, infosave, ha empaquetado la totalidad del pipeline —transformer de difusion, codificador de prompts Gemma-4 de 12 000 millones de parametros, VAE de video 3D, VAE de audio, dos upscalers latentes y una cabeza de duracion— en un unico fichero CMF de 22,07 GB, frente a los 71,35 GB repartidos en seis safetensors del checkout de referencia.

La innovacion principal no es el modelo en si, sino el runtime: la inferencia se ejecuta con `cortiq`, un binario unico escrito en Rust que no depende de PyTorch, diffusers, el toolkit de CUDA ni Python. El fichero se mapea en memoria (`mmap`) y el binario detecta la GPU en tiempo de ejecucion (CUDA nativo, Vulkan en Linux y Windows, Metal en Apple Silicon) con caida a CPU cuando no hay acelerador disponible. En una RTX A5000, un clip de 384x256 y 49 fotogramas con su pista de audio tarda 22,3 s en CUDA y 28,9 s en Vulkan una vez cacheado el prompt.

El interes para desarrolladores e investigadores radica en la reduccion de huella (3,2x menos espacio), la portabilidad del stack (un solo proceso, un solo fichero, sin entorno Python) y la cobertura de nueve modalidades de entrada y salida desde el mismo artefacto. Es, por tanto, una via practica para desplegar generacion audio-video multimodal en hardware de gama profesional sin montar el ecosistema de difusion habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion audio-video (48 bloques que desruidan imagen y sonido de forma conjunta); pipeline completo con codificador de prompts Gemma-4 12B, VAE de video 3D, VAE de audio, dos upscalers latentes y cabeza de duracion |
| Parametros totales | 35 650 millones (21 000 millones en el transformer de difusion) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (sufijo `q4tp` del fichero `ltx25-q4tp.cmf`) |
| Idiomas soportados | no disponible |
| Licencia | LTX-2 Community License Agreement (`ltx-2-community-license-agreement`) |
| Formato de pesos | CMF (un unico fichero de 22,07 GB, mapeado en memoria) |
| Tamano del repositorio | 43,1 GB |
| Runtime de inferencia | `cortiq` (binario Rust, sin PyTorch ni Python) |
| Backends de computo | CUDA nativo, Vulkan (Linux, Windows), Metal (Apple Silicon), CPU |
| Salida de video | Y4M / PPM por fotograma (conversion a MP4 via ffmpeg) |
| Salida de audio | WAV estereo a 48 kHz |

## Arquitectura y entrenamiento

El modelo subyacente, LTX-2.5 de Lightricks, es un transformer de difusion que desruidan simultaneamente fotogramas de video y muestras de audio en los mismos 48 bloques, de modo que la banda sonora se genera alineada con la imagen en lugar de sintetizarse en una etapa posterior. El pipeline completo incluye un codificador de prompts Gemma-4 de 12 000 millones de parametros, un VAE de video tridimensional para comprimir y reconstruir la senal visual, un VAE de audio, dos upscalers latentes para refinar la resolucion y una cabeza de duracion que determina la longitud del clip. La version de referencia ocupa 71,35 GB en seis safetensors y requiere el stack de PyTorch con diffusers o ComfyUI.

Esta ficha corresponde a la cuantizacion de infosave, que reduce todos los pesos a 4 bits y los empaqueta en un unico fichero CMF junto con el tokenizador de Gemma-4 y todas las configuraciones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La innovacion tecnica destacable del artefacto es el runtime: `cortiq` ejecuta los 48 bloques de cada paso como una cadena residente en la GPU, decodifica el VAE de video en la tarjeta y permite limitar la VRAM ocupada mediante la variable `CMF_GPU_VRAM_MB`. El backend CUDA es una feature de compilacion (`--features cuda`) que enlaza dinamicamente `libnvrtc.so.12` y `libcublas.so.12` en tiempo de carga, sin enlazado estatico contra el toolkit.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con resoluciones como 384x256 y clips de 49 fotogramas a 24 fps.
- Generacion de audio a partir de texto (text-to-audio), incluyendo bandas sonoras estereo a 48 kHz.
- Generacion conjunta de video y audio desde un mismo prompt (text-to-audio-video), con el audio alineado al contenido visual.
- Generacion de video condicionada por imagen y texto (image-text-to-video).
- Transformacion de video a video (video-to-video) y de video a audio (video-to-audio).
- Generacion de video a partir de audio (audio-to-video) y de audio a audio (audio-to-audio).
- Generacion de video condicionada por imagen y audio (image-to-video con pista sonora).
- Control de la generacion mediante semilla, altura, anchura, numero de fotogramas y fps.
- Ejecucion sin dependencias de Python, PyTorch, diffusers ni toolkit de CUDA; verificacion de integridad de tensores mediante `cortiq verify`.
- Portabilidad entre CUDA, Vulkan, Metal y CPU con el mismo fichero de pesos.

## Casos de uso

- Prototipado rapido de clips publicitarios: un equipo de marketing puede generar un video corto con su banda sonora desde una descripcion textual en una sola invocacion de `cortiq`, sin instalar el ecosistema de difusion, lo que reduce el tiempo de puesta en marcha a minutos.
- Generacion de video en estaciones de trabajo sin Python: estudios que trabajan en entornos Rust o C++ pueden integrar la generacion audio-video en sus herramientas nativas gracias al binario unico y al formato CMF mapeado en memoria.
- Creacion de material de previsualizacion para produccion audiovisual: a partir de un guion breve se obtienen clips de 384x256 con sonido para validar encuadres, ritmo y atmosfera antes de rodar.
- Sincronizacion de audio y video en contenido educativo: el modelo genera la narracion sonora junto con la imagen, lo que simplifica la produccion de piezas explicativas donde ambos flujos deben coincidir.
- Despliegue en hardware de gama profesional con VRAM limitada: la cuantizacion a 4 bits y el limite configurable de VRAM (`CMF_GPU_VRAM_MB`) permiten ejecutar el pipeline en tarjetas como la RTX A5000, donde el checkout de referencia de 71,35 GB no cabria con holgura.
- Experimentacion en Apple Silicon: el backend Metal permite generar clips con audio en portatiles y equipos de sobremesa de Apple sin GPU dedicada, util para investigadores que trabajan fuera de clusters.
- Generacion de sonido para video existente: la modalidad video-to-audio permite dotar de banda sonora a metraje ya rodado, un flujo util en postproduccion de bajo presupuesto.
- Evaluacion comparativa de backends: investigadores pueden medir el rendimiento relativo de CUDA frente a Vulkan sobre el mismo fichero de pesos, con cifras de referencia como 22,3 s frente a 28,9 s para un clip de 49 fotogramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento medidos que aporta la model card son los tiempos de inferencia en una RTX A5000 para un clip de 384x256 y 49 fotogramas con banda sonora:

| Medicion | Valor |
|---|---|
| Tiempo en CUDA (prompt cacheado) | 22,3 s |
| Tiempo en Vulkan (prompt cacheado) | 28,9 s |
| Coste adicional del primer uso de un prompt | 35-45 s (codificacion y cacheado) |
| Reduccion de tamano frente a la referencia | 3,2x (22,07 GB frente a 71,35 GB) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el fichero de pesos ocupa 22,07 GB y el proceso mantiene en la GPU los 48 bloques del transformer y el decodificador del VAE de video, con un limite configurable mediante `CMF_GPU_VRAM_MB`.
- GPU recomendadas: RTX A5000 como referencia medida; se espera funcionamiento en tarjetas NVIDIA con drivers compatibles con CUDA 12.x y en cualquier GPU con soporte Vulkan o Metal.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el tamano del fichero (22,07 GB) supera la VRAM de muchas tarjetas de consumo, aunque el mapeo en memoria y el limite de VRAM podrian permitir configuraciones parciales.
- Opciones de despliegue: `cortiq` (binario Rust instalable con `cargo install cortiq-cli`), con backend CUDA compilado mediante `--features cuda`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 22,3 s por clip de 49 fotogramas en CUDA y 28,9 s en Vulkan sobre RTX A5000, mas 35-45 s adicionales la primera vez que se usa un prompt por la codificacion y el cacheado.
- Almacenamiento: el fichero debe residir en disco local; en sistemas de ficheros en red el mapeo en memoria provoca una lectura remota por peso y el proceso queda bloqueado. Se recomienda copiarlo a disco local o a `/dev/shm` si hay RAM suficiente.
- Requisitos de compilacion: Rust 1.85 o superior; el backend CUDA necesita `libnvrtc.so.12` y `libcublas.so.12` en la ruta del cargador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato y runtime |
|---|---|---|---|---|---|
| LTX-2.5-cmf (esta ficha) | 35,65 B totales (21 B en el transformer) | no disponible | Texto, imagen, video y audio en nueve combinaciones | LTX-2 Community License | CMF unico de 22,07 GB, runtime Rust `cortiq` |
| Lightricks/LTX-2.5 (referencia) | 35,65 B totales | no disponible | Las mismas nueve combinaciones | LTX-2 Community License | Seis safetensors, 71,35 GB, PyTorch con diffusers o ComfyUI |
| Otros modelos de generacion audio-video | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa mas relevante es con el modelo base sin cuantizar: esta version conserva los 35 650 millones de parametros, reduce el tamano 3,2 veces y sustituye el stack de Python por un binario Rust, a cambio de depender del runtime `cortiq` y de un formato propietario (CMF) que no es compatible con diffusers ni ComfyUI. No se dispone de informacion sobre alternativas de otros fabricantes con las que contrastar calidad, contexto o rendimiento.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo ni sobre la composicion del dataset de entrenamiento, por lo que no es posible evaluar sesgos demograficos, culturales o de otro tipo.
- Riesgo de alucinacion visual y sonora: como modelo generativo de difusion, puede producir contenido fisicamente incoherente, artefactos en los fotogramas o audio desincronizado respecto a la imagen, especialmente en prompts ambiguos.
- Resolucion y duracion limitadas en los ejemplos publicados: los clips medidos son de 384x256 y 49 fotogramas; no se documenta el comportamiento en resoluciones o duraciones mayores.
- Idiomas soportados no disponibles: se desconoce si el codificador de prompts Gemma-4 y el modelo manejan instrucciones en castellano con la misma calidad que en ingles.
- Licencia LTX-2 Community License Agreement: es una licencia "other" que puede imponer restricciones al uso comercial; debe revisarse el texto completo antes de desplegar en produccion.
- Dependencia del runtime `cortiq`: el fichero CMF no se carga con diffusers ni ComfyUI, lo que limita la integracion con herramientas del ecosistema de difusion y ata el despliegue a la evolucion del binario Rust.
- Dependencia de version: las velocidades indicadas requieren `cortiq` 0.8.77 o posterior.
- El backend CUDA no esta incluido en los binarios precompilados de release; hay que compilarlo con `--features cuda`.
- El fichero debe estar en almacenamiento local: en NFS, MooseFS o volumenes de pods alquilados el proceso se bloquea con un consumo de CPU del 1 %.
- El repositorio ocupa 43,1 GB, mas del doble que el fichero de pesos, lo que exige espacio de disco adicional durante la descarga.
- No se documentan resultados de benchmarks de calidad (fidelidad al prompt, coherencia temporal, calidad de audio), por lo que no es posible comparar su rendimiento cualitativo con el modelo sin cuantizar ni con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/LTX-2.5-cmf
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Repositorio del formato CMF: https://github.com/infosave2007/cmf
- Licencia LTX-2: https://github.com/Lightricks/LTX-2/blob/main/LICENSE.md
- Ejemplos con audio y comandos exactos: https://huggingface.co/infosave/LTX-2.5-cmf/tree/main/examples
