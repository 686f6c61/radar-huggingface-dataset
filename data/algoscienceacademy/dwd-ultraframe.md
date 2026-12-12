# algoscienceacademy/DWD-UltraFrame

## Resumen

DWD UltraFrame (`DWD_Ultraframe.safetensors`) es un adaptador de difusión sin decodificador (Decoder-Free Diffusion, DWD) para el modelo de generación de vídeo MiniMax H3, en su variante Ref2VA. Lo desarrolla algoscienceacademy y se distribuye como un único fichero safetensors de 2,55 GiB (524 tensores) que se integra en ComfyUI mediante un node pack independiente. Su función es decodificar vídeo de 1080p y 2K directamente desde los estados ocultos del DiT (`SolH3DWDHead`) en FP16 puro, eliminando el cuello de botella del VAE de vídeo de 5B parámetros y evitando el post-procesado de desellado.

El modelo se destila a partir del teacher oficial MiniMax H3 Ref2VA, lo que corrige la limitación de compatibilidad con referencias múltiples de `pi-H3` (destilado desde la rama T2V/FL2V). Así, un único fichero cubre T2V, I2V, F2L y R2V con 1 a 9 imágenes de referencia. Está entrenado con DMD2 sobre material real nativo 1080p/4K (cine de acción real, sakuga 2D, CGI 3D y stop-motion), sin datos sintéticos ni realce artificial.

Es relevante porque permite generar vídeo 1080p/2K sincronizado con audio en 3 pasos (modo `2+1`) o 4 pasos (modo `3+1`) en GPUs de consumo como la RTX 3090 de 24 GB, con tiempos de 78,0 s en caliente y 106,6 s en frío para 1080p × 124f, evitando el fallback por tiles del VAE base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador Decoder-Free Diffusion (DWD) sobre DiT de MiniMax H3 Ref2VA; cabeza `SolH3DWDHead` que decodifica desde estados ocultos del DiT |
| Parametros totales | no disponible (fichero de 2,55 GiB, 524 tensores; el modelo base MiniMax H3 no detalla parámetros en la información disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (generación de vídeo: hasta 362 frames en los ejemplos mostrados) |
| Tipos de cuantizacion | Pesos en FP16 puro para el decodificador; el modelo base se ofrece en `pruned_int8_convrot` y `pruned_bf16` |
| Idiomas soportados | en |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (`DWD_Ultraframe.safetensors`, mixed-precision) |

## Arquitectura y entrenamiento

DWD UltraFrame es un adaptador de difusión sin decodificador que sustituye al VAE de vídeo de 5B parámetros del modelo base. En lugar de decodificar el latente a píxeles mediante un VAE, la cabeza `SolH3DWDHead` genera el vídeo directamente desde los estados ocultos del DiT en FP16, lo que elimina el coste computacional del decodificador y permite prescindir de post-procesado (`deseam = 0.0`). El adaptador se aplica sobre las variantes oficiales `minimax_h3_ref2va_pruned_int8_convrot.safetensors` y `minimax_h3_ref2va_pruned_bf16.safetensors` de `Comfy-Org/MiniMax-H3`.

El entrenamiento emplea destilación DMD2 (mode-seeking) sobre material real nativo 1080p/4K, sin PatchGAN, sin realce sintético y sin clips generados por IA. Incluye un Audio-DMD2 con `shift_audio = 6.0` y un bloqueo de audio en Stage-2 sobre `blocks.46..49`, que reduce el error de velocidad de audio de Stage-2 entre un 67 % y un 81 %. El resultado son dos modos de inferencia: `2+1` (3 pasos totales: 2 en baja resolución más 1 paso en alta resolución 2K) y `3+1` (4 pasos). El adaptador cae limpiamente a atención densa en GPUs Ampere (SM86) y, en flujos puramente T2V desde la versión v1.2.2, prescinde por completo del cargador del VAE de vídeo de 4,85 GiB.

## Capacidades

- Generación de vídeo texto-a-vídeo (T2V) en 1080p y 2K.
- Generación imagen-a-vídeo (I2V) con identidad bloqueada.
- Generación de primer y último fotograma (F2L, first-to-last).
- Generación con referencias múltiples (R2V) de 1 a 9 imágenes de referencia, con identidad consistente.
- Generación de audio sincronizado con el vídeo mediante Audio-DMD2.
- Inferencia rápida en 3 pasos (`2+1`) o 4 pasos (`3+1`), con conmutación de un clic en el node pack.
- Dimensiones de baja y alta resolución personalizables.
- Integración nativa en ComfyUI mediante el node pack `ComfyUI-DWD-UltraFrame`, sin dependencia de `ComfyUI-piFlow`.
- Flujos de trabajo arrastrables incluidos para T2V, R2V, I2V y F2L.
- Soporte de atención densa en GPUs Ampere (SM86) sin degradación del pipeline.

## Casos de uso

- Producción de vídeo publicitario en 2K: el modelo permite generar clips de producto con audio sincronizado en 3 pasos, lo que reduce el tiempo de iteración frente a pipelines con VAE de 5B y resulta adecuado para estudios que necesitan muchas variantes en plazos cortos.
- Creación de contenido para redes sociales en formato vertical: con resoluciones como 1088×1920 y 1440×2560, el modelo genera clips de 5 a 15 segundos con audio, útil para publicaciones de formato corto sin post-procesado adicional.
- Previsualización de animación (animatics): el modo F2L permite interpolar entre un primer y un último fotograma definidos por el artista, lo que sirve para validar transiciones y ritmo antes de la animación final.
- Generación de vídeo con personajes consistentes: el modo R2V con hasta 9 imágenes de referencia mantiene la identidad del personaje entre planos, aplicable a series, cortometrajes o contenido de marca con un protagonista recurrente.
- Anime y sakuga: el entrenamiento incluye sakuga 2D de alta tasa de fotogramas, lo que permite generar secuencias de acción estilizadas para prototipado de escenas o contenido fan.
- Doblaje y vídeo con audio sincronizado: el Audio-DMD2 con bloqueo de Stage-2 genera audio alineado con la imagen, útil para demos de diálogo, locuciones o vídeos explicativos.
- Iteración en estación de trabajo de consumo: al caber en una RTX 3090 de 24 GB con tiempos de 78 s en caliente para 1080p × 124f, el modelo es viable para artistas individuales y pequeños estudios sin clústeres de GPUs de datacenter.

## Benchmarks y rendimiento

La model card reporta comparaciones directas contra Base `pi-H3` en seis benchmarks flagship, con idénticos prompts, semillas, resoluciones y hardware (RTX 5090 de 32 GB, CRF 14). Los datos disponibles son:

| Comparativa | DWD UltraFrame `2+1` (3 pasos) | Base `pi-H3` (4 o 2 pasos) |
|---|---|---|
| T2V bosque 15,1 s (1088×1920 × 362f) | 21 s más rápido; 0,0 ppm de moteado | 15,1 ppm de moteado |
| T2V neo-noir 8,0 s (1440×2560 × 192f) | 0,0 ppm de moteado | 9,9–18,3 ppm de moteado |
| I2V shrine maiden 8,0 s (1440×2560 × 192f) | Identidad bloqueada | "Face meltdown" (pérdida de identidad facial) |
| F2L shrine 5,2 s (1440×2560 × 124f) | −99,1 % de moteado | Malla screen-door |
| T2V sakuga 5,2 s (1440×2560 × 124f) | Incluido en la comparativa | Incluido en la comparativa |
| R2V cyber heist con 5 referencias | Incluido en la comparativa | No aplica (limitación de referencias) |

Además, la model card indica una reducción de moteado del 96 % al 100 % y la eliminación de artefactos de rejilla 16×16. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de generación de vídeo.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 2,55 GiB; el modelo base MiniMax H3 Ref2VA se carga adicionalmente. Verificado en RTX 3090 de 24 GB, donde evita el fallback por tiles del VAE de 5B (que en esa GPU tarda 156 s).
- GPUs recomendadas: RTX 3090 (24 GB) verificada; RTX 5090 (32 GB) usada en las comparativas de rendimiento. En Ampere (SM86) cae a atención densa de forma limpia.
- Cabe en GPU de consumo: sí, en RTX 3090 de 24 GB y superiores.
- Opciones de despliegue: ComfyUI v0.46 o superior con el node pack `ComfyUI-DWD-UltraFrame` (`comfy node install comfyui-dwd-ultraframe`). No requiere `ComfyUI-piFlow`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 78,0 s en caliente y 106,6 s en frío para 1080p × 124f en RTX 3090. En RTX 5090, el modo `2+1` es 21 s más rápido que Base `pi-H3` 4 pasos en el benchmark de 15,1 s a 1088×1920 × 362f.
- En flujos puramente T2V (v1.2.2+), se puede omitir el cargador del VAE de vídeo de 4,85 GiB, liberando VRAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / duración | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DWD UltraFrame | Adaptador de 2,55 GiB sobre MiniMax H3 Ref2VA | Vídeo de hasta 362 frames; 1080p y 2K | 3 pasos; 0,0 ppm de moteado; 78 s en RTX 3090 para 1080p × 124f | AGPL-3.0 | Hugging Face y Comfy Registry |
| Base `pi-H3` (Lakonik/pi-H3) | no disponible | no disponible | 4 pasos o 2 pasos; 9,9–18,3 ppm de moteado; problemas de identidad en I2V y sin soporte multi-referencia | no disponible | Hugging Face |
| MiniMax H3 Ref2VA (Comfy-Org) | no disponible (VAE de vídeo de 5B) | no disponible | Requiere decodificación por VAE; fallback por tiles de 156 s en RTX 3090 | no disponible | Hugging Face (Comfy-Org) |

## Limitaciones y advertencias

- Solo soporta inglés (`en`) según los metadatos; no se documentan capacidades multilingües.
- Es un adaptador dependiente del modelo base MiniMax H3 Ref2VA; no funciona de forma autónoma y requiere cargar los pesos base en ComfyUI.
- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso comercial en servicios en red exige publicar el código fuente derivado. Es un caveat relevante para producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (2026-12-12); no hay validación independiente de la comunidad.
- Los benchmarks reportados provienen del propio autor y se limitan a comparaciones contra `pi-H3` y el modelo base, sin evaluación por terceros.
- Riesgo de alucinación y de artefactos visuales inherente a los modelos generativos de vídeo; la model card reporta moteado cero en sus pruebas, pero no hay verificación externa.
- El rendimiento en GPUs distintas de RTX 3090 y RTX 5090 no está documentado; en Ampere se usa atención densa, lo que puede afectar al throughput.
- No se detallan sesgos conocidos ni composición demográfica del dataset de entrenamiento más allá de la descripción de géneros (cine, anime, CGI, stop-motion).

## Enlaces

- Hugging Face: https://huggingface.co/algoscienceacademy/DWD-UltraFrame
- Repositorio del node pack en GitHub: https://github.com/Relic-Studios/ComfyUI-DWD-UltraFrame
- Comfy Registry: https://registry.comfy.org/publishers/relic-studios/nodes/comfyui-dwd-ultraframe
- Modelo base MiniMax H3: https://huggingface.co/Comfy-Org/MiniMax-H3
- Modelo `pi-H3`: https://huggingface.co/Lakonik/pi-H3
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.en.html
