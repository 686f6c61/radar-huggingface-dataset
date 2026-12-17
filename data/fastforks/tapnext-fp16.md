# fastforks/tapnext-fp16

## Resumen

`fastforks/tapnext-fp16` es una conversión a FP16 del checkpoint original de BootsTAPNext, un modelo de estimación de flujo óptico y seguimiento de puntos desarrollado por Google DeepMind. El modelo original se distribuye en formato JAX/NPZ (776,98 MB) y esta conversión lo reempaqueta en un único `safetensors` de 390,69 MB para su uso en PyTorch dentro del runtime FastForks, sin reentrenamiento alguno.

La conversión la realiza el proyecto FastForks (autor `fastforks`) mediante herramientas de conversión publicadas bajo Apache-2.0. El proceso mapea los arrays JAX a layout PyTorch, reconstruye la tabla determinista de posiciones de query al cargar y mantiene en precisión completa los tokens, los parámetros de convolución temporal y determinados sesgos. Según la model card, ambos ficheros producen tensores de runner y salidas de referencia idénticos bit a bit en una RTX 5060 Ti en CUDA FP16.

Es relevante porque reduce a la mitad el tamaño de descarga del checkpoint original y permite seleccionarlo en descargas CUDA FP16 de FastForks, aunque no es un modelo de lenguaje: es un modelo de visión para seguimiento de puntos y flujo óptico en vídeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BootsTAPNext (Google DeepMind); bloques con `ssm_block` (recurrent_block con conv_1d y rg_lru, mlp_block con ffw_up), 12 bloques identificados (blocks.0 a blocks.11) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP16 (conversión desde el checkpoint original en precisión completa); tokens, convoluciones temporales y sesgos seleccionados permanecen en precisión completa |
| Idiomas soportados | no disponible (no aplica; modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (único fichero `tapnext-fp16.safetensors`, 390,69 MB); original en NPZ (776,98 MB) |

## Arquitectura y entrenamiento

BootsTAPNext es el modelo de seguimiento de puntos de Google DeepMind (familia TAPNet/TAPNext). La conversión expone una estructura de 12 bloques (`blocks.0` a `blocks.11`), cada uno con un `ssm_block` que contiene un `recurrent_block` (convolución 1D `conv_1d` y módulo `rg_lru` con `a_gate` e `input_gate`) y un `mlp_block` con `ffw_up`. La nomenclatura `ssm_block` y `rg_lru` sugiere componentes de tipo state-space model con compuertas recurrentes, aunque la model card no detalla la arquitectura completa.

No se ha reentrenado el modelo: FastForks convierte matrices seleccionadas del checkpoint JAX original a layout PyTorch y reconstruye al cargar la tabla determinista de posiciones de query. Los tokens (`mask_token`, `point_query_token`, `unknown_token`), los parámetros de convolución temporal y ciertos sesgos se mantienen en precisión completa. La validación reportada compara ambos ficheros en CUDA FP16 con resultados idénticos bit a bit: 403 tensores en modo portable y 655 tensores en modo kernels, con 1 llamada de referencia en cada modo. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Seguimiento de puntos en vídeo y estimación de flujo óptico (tarea principal de BootsTAPNext).
- Procesamiento de secuencias temporales mediante convoluciones 1D y módulos recurrentes con compuertas.
- Inferencia en CUDA FP16 dentro del runtime FastForks.
- Modos de ejecución `portable` (403 tensores) y `kernels` (655 tensores).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, ni agentes, ni capacidades multilingües.
- No se documentan capacidades de visión general (clasificación, detección, VQA) ni modos de razonamiento.

## Casos de uso

- Seguimiento de puntos en vídeo para análisis de movimiento: el modelo rastrea puntos de query a lo largo de fotogramas, útil en pipelines de visión por computador que necesitan trayectorias densas.
- Estimación de flujo óptico en investigación: reproducción de resultados de BootsTAPNext en PyTorch sin depender del checkpoint JAX original.
- Integración en FastForks con descarga CUDA FP16: selección del checkpoint reducido (390,69 MB frente a 776,98 MB) en entornos con VRAM o ancho de banda limitados.
- Prototipado en GPU de consumo: validado en RTX 5060 Ti, permite experimentar con seguimiento de puntos en hardware de gama media.
- Verificación de conversiones: el fichero incluye SHA-256 esperado (`f5d44ab7...`) y herramientas de reproducción para auditar la equivalencia con el original.
- Benchmarking de runtime: los modos portable y kernels permiten comparar rendimiento de kernels CUDA en tareas de visión temporal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única validación reportada es la equivalencia bit a bit entre el checkpoint original y la conversión FP16 en RTX 5060 Ti (403 tensores en modo portable, 655 en modo kernels, 1 llamada de referencia cada uno).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el fichero de pesos ocupa 390,69 MB en FP16, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: RTX 5060 Ti (validada por el autor); cualquier GPU NVIDIA con soporte CUDA FP16 debería ser suficiente.
- Cabe en GPU de consumo: sí, validado en RTX 5060 Ti.
- Opciones de despliegue: runtime FastForks (librería `fastforks`), con modos portable y kernels; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/tapnext-fp16 | no disponible | no aplica (visión) | equivalencia bit a bit con el original en RTX 5060 Ti | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| BootsTAPNext original (Google DeepMind) | no disponible | no aplica (visión) | referencia | Apache-2.0 | storage.googleapis.com (NPZ, 776,98 MB) |
| TAPNet / TAPIR (Google DeepMind) | no disponible | no aplica (visión) | no disponible | Apache-2.0 (según repositorio tapnet) | GitHub google-deepmind/tapnet |

No se dispone de datos de parámetros ni benchmarks para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un modelo de visión (seguimiento de puntos y flujo óptico), no un modelo de lenguaje: no sirve para generación de texto, código, razonamiento ni tareas conversacionales.
- La conversión no ha sido reentrenada; cualquier limitación del BootsTAPNext original se hereda íntegramente.
- La model card no documenta sesgos, riesgos de alucinación (no aplica en sentido estricto) ni limitaciones de idioma.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar la atribución a Google DeepMind y el aviso de cambios (NOTICE).
- El modelo depende del runtime FastForks y de sus dependencias de tracking; no hay soporte documentado para otros motores de inferencia.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-17: no hay evidencia de uso en producción ni comunidad que lo valide.
- La reconstrucción de la tabla de posiciones de query es determinista y se hace al cargar; modificaciones del runtime podrían romper la equivalencia con el original.
- El SHA-256 del NPZ original debe verificarse contra `base_model_sha256` en `config.json` antes de reproducir la conversión.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/tapnext-fp16
- Checkpoint original BootsTAPNext (NPZ): https://storage.googleapis.com/dm-tapnet/tapnext/bootstapnext_ckpt.npz
- Repositorio TAPNet (Google DeepMind): https://github.com/google-deepmind/tapnet
- Herramientas de conversión FastForks: https://github.com/kleinicke/fastforks/tree/6cb690499c064d364eb69d770a6292524fb94952/tools
- Licencia de conversión: https://github.com/kleinicke/fastforks/tree/6cb690499c064d364eb69d770a6292524fb94952/LICENSE-conversion
