# colinb83/SenseNova-Realita-V1.0-NVFP4

## Resumen

SenseNova-Realita V1.0 NVFP4 es una compilación autocontenida en cuantización NVFP4 de SenseNova-Realita V1.0, un modelo de generación de vídeo guiado por audio y por imagen de referencia (refa2v) desarrollado por OpenSenseNova a partir de un ajuste fino de MiniMax-H3. Esta versión, publicada por el usuario colinb83, reempaqueta los pesos para GPUs NVIDIA Blackwell con el objetivo de reducir el peso en VRAM y acelerar la inferencia sin depender de las versiones bf16 o FP8 oficiales.

El modelo resuelve el problema de generar vídeo de talking-head realista y en tiempo casi real a partir de una imagen de referencia, una pista de audio, un prompt global y una secuencia de indicaciones de movimiento. La compilación NVFP4 reduce el DiT de 34 GB en FP8 a 12,6 GB y el codificador de texto Qwen3-VL de 26 GB a 15,3 GB, lo que permite ejecutarlo en una o dos RTX PRO 6000 Blackwell de 96 GB con LightX2V.

Es relevante ahora porque demuestra la viabilidad de la cuantización NVFP4 sobre arquitecturas de difusión para vídeo en hardware Blackwell, con una mejora de velocidad medible (de 3,4 fps a 5,35 fps en una GPU y 8,8 fps en dos) frente a la versión FP8 oficial, manteniendo la calidad del pipeline original. El repositorio ocupa 32,9 GB e incluye todos los componentes necesarios para la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) sobre MiniMax-H3, con codificador de texto Qwen3-VL y VAE de vídeo y audio |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (vídeo de hasta 974 frames en el ejemplo oficial, 768x1344 a 24 fps) |
| Tipos de cuantizacion | NVFP4 (DiT y codificador de texto), FP8 (VAE de vídeo), bf16 (vision tower) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license (MiniMax H3 Community License Agreement) |
| Formato de pesos | safetensors (diffusers) |

## Arquitectura y entrenamiento

El modelo base SenseNova-Realita V1.0 es un ajuste fino de MiniMax-H3 orientado a la tarea refa2v (reference-to-video con audio). La arquitectura combina un DiT para la generación de vídeo, un codificador de texto derivado de Qwen3-VL-32B (con torre de visión en bf16), un VAE de vídeo y un VAE de audio, junto con tokenizer, processor y schedulers. Esta compilación NVFP4 sustituye los pesos del DiT y del codificador de texto por versiones cuantizadas a 4 bits (NVFP4) y reemplaza los 26 GB de pesos `adaln_proj` por tablas AdaLN precalculadas en `adaln_cache/`, que cubren la modalidad refa2v a cualquier resolución o longitud.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La innovación técnica destacable de esta compilación es la cuantización NVFP4 con kernels de atención INT8 proporcionados por comfy-kitchen, junto con el soporte de paralelismo de secuencia para ejecución en dos GPUs. Los cambios respecto a la versión oficial se documentan en `MODIFICATIONS.md`.

## Capacidades

- Generación de vídeo a partir de una imagen de referencia y una pista de audio (image-to-video audio-driven).
- Generación de talking-head realista con sincronización labial guiada por audio.
- Control de movimiento mediante indicaciones de movimiento (motion cues) alineadas a límites de 17 frames.
- Generación de vídeo de larga duración: el ejemplo oficial produce 974 frames a 768x1344 y 24 fps (unos 40 segundos).
- Codificación de texto e imagen mediante Qwen3-VL, lo que aporta comprensión multimodal de la referencia visual y del prompt.
- Ejecución en una o dos GPUs con paralelismo de secuencia.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-step ni soporte multilingüe explícito.

## Casos de uso

- Generación de avatares parlantes para vídeo corporativo: a partir de una foto del ponente y una locución de audio, el modelo produce un vídeo de talking-head sincronizado, adecuado para formación interna o comunicados.
- Doblaje y localización de contenido: usando la imagen de un actor y una pista de audio en otro idioma, se regenera el vídeo con la nueva locución manteniendo la identidad visual de referencia.
- Creación de contenido para redes sociales: el modelo genera clips de hasta 974 frames a 24 fps, suficiente para piezas cortas verticales u horizontales con motion cues que controlan la expresividad.
- Prototipado rápido en estudios de animación: la imagen de referencia y las indicaciones de movimiento permiten iterar sobre poses y gestos sin rodaje, con tiempos de generación de 133 a 200 segundos por clip de 40 segundos.
- Presentadores virtuales para e-learning: la combinación de audio guionizado y referencia visual permite producir lecciones con un presentador consistente y sin grabación.
- Investigación en generación de vídeo audio-driven: la compilación NVFP4 facilita la experimentación en hardware Blackwell con un consumo de VRAM reducido (unos 95 GB en una GPU, o unos 80 GB con offload del codificador de texto).
- Demostraciones interactivas en ferias o kioscos: con dos GPUs en paralelo de secuencia se alcanzan 8,8 fps, lo que permite flujos de generación casi en tiempo real para clips cortos.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los tiempos de generación del ejemplo oficial de 40 segundos (974 frames, 768x1344, 24 fps, audio-driven), incluyendo el tiempo de carga:

| Configuracion | Tiempo total | Generacion |
|---|---|---|
| FP8 oficial, 1 GPU | 328 s | 3,4 fps |
| Esta compilacion NVFP4, 1 GPU | 200 s | 5,35 fps |
| Esta compilacion NVFP4, 2 GPUs (sequence parallel) | 133 s | 8,8 fps |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de generación de vídeo y no de lenguaje.

## Requisitos de hardware

- VRAM estimada: unos 95 GB en una GPU con el codificador de texto residente (mayoritariamente caché del allocator); con `"text_encoder_cpu_offload": true` se liberan unos 15 GB a cambio de una pequeña penalización de velocidad.
- GPUs recomendadas: una o dos NVIDIA RTX PRO 6000 Blackwell (96 GB) con arquitectura sm_120; el modelo está pensado específicamente para Blackwell.
- No cabe en GPUs de consumo convencionales (RTX 4090, 5090) según los requisitos indicados; se necesita hardware Blackwell de 96 GB.
- Opciones de despliegue: LightX2V en la rama `realita-nvfp4` con los parches NVFP4, comfy-kitchen para los kernels NVFP4 e INT8, torch 2.11 (cu130) y diffusers.
- Lanzadores incluidos: `run_release.sh` (una GPU) y `run_release_2gpu.sh` (dos GPUs con `CUDA_VISIBLE_DEVICES=0,1`).
- Throughput: 5,35 fps en una GPU y 8,8 fps en dos GPUs para el ejemplo de 974 frames; latencia total de 200 s y 133 s respectivamente.
- Restricción de entrada: `num_frames` debe ser de la forma 17n+5 y las motion cues deben situarse en límites de 17 frames.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Realita V1.0 NVFP4 (esta version) | no disponible | 974 frames (40 s) a 24 fps | 5,35 fps (1 GPU), 8,8 fps (2 GPUs) | MiniMax H3 Community License | Hugging Face (colinb83) |
| SenseNova-Realita V1.0 FP8 oficial | no disponible | 974 frames (40 s) a 24 fps | 3,4 fps (1 GPU) | MiniMax H3 Community License | Hugging Face (lightx2v) |
| SenseNova-Realita V1.0 bf16 oficial | no disponible | no disponible | no disponible | MiniMax H3 Community License | Hugging Face (lightx2v) |

No se dispone de información sobre otros modelos comparables de la misma categoría (generación de vídeo audio-driven de talking-head) en la información proporcionada.

## Limitaciones y advertencias

- La licencia MiniMax H3 Community License limita el uso y la distribución al "Applicable Territory", que excluye expresamente la Unión Europea, el Reino Unido, la República de Corea y los Estados Unidos de América. Esto afecta directamente a usuarios en España.
- Incluye una Acceptable Use Policy vinculante para todos los usuarios.
- El contenido generado publicado en un entorno público debe declararse claramente como generado por máquina.
- El modelo está diseñado específicamente para GPUs NVIDIA Blackwell (sm_120); no es portable a otras arquitecturas sin recompilación.
- Requiere parches y una rama específica de LightX2V, además de comfy-kitchen y torch 2.11 (cu130), lo que añade complejidad de despliegue.
- El consumo de VRAM es elevado (unos 95 GB en una GPU) y depende del offload del codificador de texto para reducirse.
- Restricciones de entrada estrictas: `num_frames` debe cumplir 17n+5 y las motion cues deben alinearse a límites de 17 frames.
- No se dispone de información sobre sesgos, riesgo de alucinación visual, limitaciones idiomáticas ni calidad en dominios específicos.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/colinb83/SenseNova-Realita-V1.0-NVFP4
- Modelo base: https://huggingface.co/lightx2v/SenseNova-Realita-V1.0
- LightX2V: https://github.com/ModelTC/LightX2V
- Rama LightX2V con parches NVFP4: https://github.com/Colnb83/LightX2V/tree/realita-nvfp4
- comfy-kitchen: https://pypi.org/project/comfy-kitchen/
- Qwen3-VL (codificador de texto, Apache-2.0): https://github.com/QwenLM/Qwen3-VL/blob/main/LICENSE
- Licencia: LICENSE (en el repositorio)
- Aviso legal: NOTICE (en el repositorio)
- Cambios respecto a la versión oficial: MODIFICATIONS.md (en el repositorio)
- Model card original: ORIGINAL_README.md (en el repositorio)
