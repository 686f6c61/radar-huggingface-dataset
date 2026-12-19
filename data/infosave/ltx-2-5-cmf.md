# infosave/LTX-2.5-cmf

## Resumen

LTX-2.5-cmf es una cuantizacion a 4 bits del modelo Lightricks/LTX-2.5, un transformer de difusion audio-video de 21.000 millones de parametros que genera video y su banda sonora de forma conjunta a partir de un prompt. El modelo base incluye un codificador de prompts Gemma-4 de 12.000 millones de parametros, un VAE de video 3D, un VAE de audio, dos escaladores latentes y una cabeza de duracion; en total, 35.650 millones de parametros repartidos en seis ficheros safetensors (71,35 GB).

La contribucion de esta ficha es el empaquetado: infosave ha consolidado todos los componentes, configuraciones y el tokenizador en un unico fichero CMF de 22,07 GB (3,2 veces menor), disenado para ser cargado mediante `mmap` por `cortiq`, un binario Rust sin dependencias de PyTorch, diffusers ni el kit de CUDA. El modelo expone nueve modos de generacion multimodal (texto a video, texto a audio, video a video, audio a video, entre otros) desde el mismo fichero.

Es relevante porque reduce drasticamente la barrera de despliegue de un modelo de difusion audio-video de gran tamano: permite inferencia en GPUs de consumo y profesionales (RTX A5000, Vulkan, Metal) con un unico proceso y sin pila Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion audio-video (48 bloques) con codificador de prompts Gemma-4, VAE de video 3D, VAE de audio, dos escaladores latentes y cabeza de duracion |
| Parametros totales | 35,65 B (modelo completo empaquetado); 21 B en el transformer de difusion audio-video |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | 4 bits (fichero `ltx25-q4tp.cmf`) |
| Idiomas soportados | no disponible |
| Licencia | ltx-2-community-license-agreement |
| Formato de pesos | CMF (fichero unico memory-mapped); el modelo base usa safetensors |

## Arquitectura y entrenamiento

El modelo base LTX-2.5 es un transformer de difusion que denoisa imagen y audio simultaneamente en los mismos 48 bloques, lo que permite generar video y banda sonora coherentes a partir de un unico prompt. El pipeline completo incluye un codificador de prompts Gemma-4 de 12 B, un VAE de video 3D, un VAE de audio, dos escaladores latentes y una cabeza de duracion que controla la longitud del clip generado.

La version CMF mantiene los 35,65 B de parametros pero los cuantiza a 4 bits y los empaqueta en un solo fichero de 22,07 GB, junto con el tokenizador de Gemma-4 y todas las configuraciones. El runtime `cortiq` (Rust 1.85+) ejecuta la inferencia sin PyTorch ni diffusers, con backend nativo CUDA (requiere `libnvrtc.so.12` y `libcublas.so.12`), Vulkan en Linux y Windows, Metal en Apple silicon y respaldo en CPU. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con resoluciones configurables (ejemplo documentado: 384x256, 49 frames, 24 fps).
- Generacion de audio a partir de texto (text-to-audio), incluida banda sonora sincronizada con el video.
- Generacion conjunta de video y audio desde un unico prompt (text-to-audio-video).
- Condicionamiento por imagen (image-to-video, image-text-to-video, image + sound-to-video).
- Transformacion de video (video-to-video) y extraccion de audio desde video (video-to-audio).
- Generacion de video condicionada por audio (audio-to-video) y transformacion de audio (audio-to-audio).
- Modo "any-to-any" segun las etiquetas del modelo.
- Inferencia con un unico binario Rust, sin Python, con verificacion de integridad por hash de tensores (`cortiq verify`).
- Control de semilla, resolucion, numero de frames y fps por linea de comandos.

## Casos de uso

- **Generacion de clips publicitarios con sonido**: el modelo produce video y banda sonora en una sola pasada desde un prompt, lo que permite generar anuncios cortos (49 frames a 24 fps) sin pipeline de audio separado.
- **Prototipado rapido de storyboards**: con resolucion baja (384x256) y 49 frames, un equipo puede iterar sobre ideas visuales en menos de 30 segundos por clip en una RTX A5000, usando la semilla para reproducir variantes.
- **Doblaje y postproduccion (video-to-audio)**: a partir de un video existente se puede generar una pista de audio nueva, util para demos o material sin sonido original.
- **Animacion de imagenes fijas (image-to-video)**: convertir una fotografia o ilustracion en un clip animado con movimiento controlado por prompt, aplicable a redes sociales y presentaciones.
- **Generacion de video condicionada por audio (audio-to-video)**: crear visuales que acompanen una pista musical o locucion, util para visualizadores y contenido de podcast.
- **Despliegue en entornos sin Python**: al ser un binario Rust con `mmap` sobre un unico fichero, encaja en contenedores minimos, estaciones de trabajo con GPU de consumo o entornos Apple silicon (Metal).
- **Investigacion en difusion multimodal**: el empaquetado unico y la verificacion por hash facilitan la reproducibilidad experimental en comparacion con un checkout de seis safetensors y pila PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (FVD, CLIP score, MMLU u otros) en la informacion disponible. Los unicos datos de rendimiento documentados son tiempos de inferencia medidos por el autor en una RTX A5000 para un clip de 384x256 y 49 frames con banda sonora: 22,3 s en CUDA y 28,9 s en Vulkan una vez cacheado el prompt; la primera ejecucion de un prompt anade 35-45 s por la codificacion del prompt.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explicita; el fichero de pesos ocupa 22,07 GB en disco y se carga por `mmap`, por lo que la memoria residente depende del backend y de `CMF_GPU_VRAM_MB`.
- **GPU recomendadas**: RTX A5000 (medicion oficial documentada); cualquier GPU con soporte CUDA 12.x, Vulkan o Metal.
- **GPU de consumo**: no se documenta explicitamente, pero el respaldo en CPU y el backend Vulkan/Metal permiten ejecucion en GPUs de consumo compatibles; el limite principal es la memoria necesaria para el fichero mapeado.
- **Opciones de despliegue**: `cortiq-cli` (Rust 1.85+) con backend CUDA (`--features cuda`), Vulkan, Metal o CPU; no requiere PyTorch, diffusers ni Python.
- **Latencia y throughput**: 22,3 s (CUDA) y 28,9 s (Vulkan) por clip de 384x256 y 49 frames en RTX A5000, mas 35-45 s de codificacion de prompt en la primera ejecucion.
- **Almacenamiento**: el fichero debe residir en disco local; en sistemas de ficheros de red (NFS, MooseFS, volumenes remotos) el `mmap` provoca un round trip por peso y el proceso se queda al 1 % de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2.5-cmf (esta ficha) | 35,65 B totales (21 B transformer) | no disponible; clips de 49 frames a 24 fps en ejemplos | ltx-2-community-license-agreement | CMF unico de 22,07 GB, 4 bits | Hugging Face, runtime Rust `cortiq` |
| Lightricks/LTX-2.5 (base) | 35,65 B totales | no disponible | ltx-2-community-license-agreement | 6 safetensors, 71,35 GB | Hugging Face, diffusers / ComfyUI + PyTorch |
| Otros modelos de difusion audio-video | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia `ltx-2-community-license-agreement` no es una licencia permisiva estandar; es necesario revisar sus terminos antes de cualquier uso comercial.
- El modelo cuantizado a 4 bits puede presentar perdida de calidad frente al modelo base en safetensors; no se documentan metricas comparativas.
- El fichero debe estar en disco local; el uso sobre sistemas de ficheros de red degrada gravemente el rendimiento por el comportamiento de `mmap`.
- La primera ejecucion de cada prompt anade 35-45 s de codificacion; las siguientes usan cache.
- El backend CUDA no esta incluido en los binarios precompilados: requiere compilar con `--features cuda` y tener `libnvrtc.so.12` y `libcublas.so.12` en el path del cargador.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion en la model card proporcionada.
- El `pipeline_tag` declarado es `text-to-video` aunque el modelo soporta nueve modos; las herramientas que filtren por ese tag pueden no reflejar todas las capacidades.
- Las resoluciones y duraciones documentadas en los ejemplos son bajas (384x256, 49 frames); no se especifican limites maximos de resolucion o duracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/LTX-2.5-cmf
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Licencia: https://github.com/Lightricks/LTX-2/blob/main/LICENSE.md
- Repositorio CMF: https://github.com/infosave2007/cmf
- Crate `cortiq-core`: https://crates.io/crates/cortiq-core
- Ejemplos del autor: https://huggingface.co/infosave/LTX-2.5-cmf/tree/main/examples
- Perfil del autor: https://huggingface.co/infosave
