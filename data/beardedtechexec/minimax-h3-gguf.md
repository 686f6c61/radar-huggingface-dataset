# beardedTechExec/MiniMax-H3-GGUF

## Resumen

MiniMax-H3 es un sistema generativo omnicanal desarrollado por MiniMax que produce vídeo con audio estéreo nativo, hasta 15 segundos a 24 FPS y audio estéreo de 32 kHz. Este repositorio concreto, `beardedTechExec/MiniMax-H3-GGUF`, es una cuantización en formato GGUF del modelo base `MiniMaxAI/MiniMax-H3`, publicada por un tercero (beardedTechExec) y pensada para ejecutar el modelo localmente en hardware de consumo mediante `stable-diffusion.cpp` y el stack de Unsloth. El modelo genera audio de forma conjunta con el vídeo, por lo que la pista sonora forma parte de la salida del propio modelo y no se añade a posteriori.

La particularidad arquitectónica más relevante es que H3 incluye dos denoisers independientes, no configuraciones de un mismo checkpoint: `fl2va_pruned` (variante de primer y último fotograma, que acepta texto más cero, uno o dos fotogramas) y `ref2va_pruned` (variante de referencia, que acepta texto más imágenes, vídeos y audio de referencia). Ambos se cuantizan aquí en los mismos niveles, de modo que un quant dado cuesta aproximadamente lo mismo en cualquiera de las dos variantes. El codificador de texto compartido es un Qwen3-VL de 32B, también cuantizado en este repositorio.

El modelo base declara 20.111.438.744 parámetros (dato de safetensors) y el repositorio completo ocupa 212,2 GB, aunque las descargas individuales de cada quant van desde 6,22 GiB hasta 19,97 GiB. Está disponible en inglés y chino, y se distribuye bajo la MiniMax H3 Community License Agreement, que define un territorio aplicable y excluye algunas jurisdicciones. Es relevante ahora porque permite inferencia local de generación de vídeo con audio en GPUs de consumo, algo poco habitual en modelos de esta categoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema omnicanal de difusión con dos denoisers (fl2va y ref2va) y codificador de texto Qwen3-VL 32B |
| Parametros totales | 20.111.438.744 (safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, UD-Q2_K_XL, Q3_K, UD-Q3_K_XL, Q4_K, Q5_0, Q6_K, Q8_0 (denoisers); Q2_K_M y Q4_K_M (codificador de texto) |
| Idiomas soportados | en, zh |
| Licencia | MiniMax H3 Community License Agreement (license: other) |
| Formato de pesos | GGUF (denoisers y codificador de texto); VAE en safetensors (fp16 vídeo, fp32 audio) |

## Arquitectura y entrenamiento

H3 es un sistema de generación de vídeo basado en difusión que integra la generación de audio de forma nativa y conjunta. La inferencia se articula en torno a dos denoisers separados que se eligen según la tarea: `fl2va_pruned` para generación condicionada por texto y por cero, uno o dos fotogramas (primer y último fotograma), y `ref2va_pruned` para generación condicionada por referencias visuales y sonoras. Ambos comparten el codificador de texto Qwen3-VL de 32B y los VAE (vídeo y audio), de modo que cambiar de denoiser solo requiere descargar un denoiser adicional.

El modelo está destilado y es libre de CFG (cfg-free), lo que se traduce en una restricción operativa: `--cfg-scale` debe fijarse explícitamente a 1.0, ya que el modelo aborta con valores superiores. La generación de audio es parte del proceso de difusión, no un post-proceso. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Las cuantizaciones UD (dynamic, mixed-precision) mezclan precisiones dentro del mismo archivo, mientras que los niveles uniformes mantienen un único tipo en todo el checkpoint.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con audio estéreo nativo de 32 kHz, hasta 15 segundos a 24 FPS.
- Generación de vídeo condicionada por imagen (image-to-video) y por primer y último fotograma mediante el denoiser `fl2va_pruned`.
- Generación condicionada por referencias multimodales (imágenes, vídeos y audio) mediante el denoiser `ref2va_pruned`.
- Generación conjunta de audio y vídeo en una sola pasada de difusión.
- Soporte multilingüe de prompts en inglés y chino.
- Ejecución local en hardware de consumo mediante `stable-diffusion.cpp` y el stack de Unsloth.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso; el modelo es generativo audiovisual, no un LLM de propósito general.

## Casos de uso

- Prototipado rápido de vídeo publicitario: generar clips cortos de hasta 15 segundos con audio nativo a partir de un prompt de texto, útil para validar conceptos creativos antes de producir con herramientas tradicionales.
- Iteración de guiones gráficos (storyboards): usar `fl2va_pruned` con primer y último fotograma para interpolar transiciones entre dos imágenes clave y visualizar el movimiento de una secuencia.
- Generación de vídeo con audio sincronizado para redes sociales: el audio estéreo de 32 kHz generado conjuntamente evita el paso de doblaje o musicalización posterior en clips cortos.
- Recreación de estilo a partir de referencias: con `ref2va_pruned`, aportar imágenes, vídeos o audio de referencia para generar nuevas piezas que mantengan coherencia visual o sonora con el material original.
- Investigación en generación multimodal: el repositorio expone denoisers y codificador de texto por separado en GGUF, lo que facilita experimentar con distintas cuantizaciones y medir el impacto en calidad audiovisual.
- Despliegue en entornos con GPU de consumo: gracias a los quants Q2_K y UD-Q2_K_XL (6-7,5 GiB) y al offload del codificador de texto a CPU, es viable ejecutar generación de vídeo en una única tarjeta de gama alta de consumo.
- Educación y demostraciones: ejecutar el modelo localmente sin depender de APIs permite mostrar el funcionamiento interno de un sistema de difusión audiovisual en cursos o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del quant. Denoisers desde 6,22 GiB (Q2_K de ref2va) o 6,26 GiB (Q2_K de fl2va) hasta 19,97 GiB (Q8_0 de fl2va). El codificador de texto añade 12,20 GiB (Q2_K_M) o 16,97 GiB (Q4_K_M).
- El flag `--backend te=cpu` mantiene el codificador de texto de 12 GB fuera de la GPU; `--offload-to-cpu` permite ajustar el modelo en GPUs más pequeñas.
- Configuración mínima práctica: denoiser UD-Q2_K_XL (7,51 GiB) con codificador Q2_K_M en CPU, lo que deja la mayor parte de la VRAM para el denoiser y los VAE.
- Configuración de mayor calidad: denoiser Q8_0 (19,97 GiB) con codificador Q4_K_M, que requiere una GPU de 24 GB o superior o bien offload parcial.
- GPUs recomendadas: no se especifican modelos concretos en la información disponible; por tamaño de los quants, una RTX 4090 (24 GB) permite los quants altos con el codificador en CPU, y tarjetas de 12-16 GB requieren quants bajos y offload.
- Opciones de despliegue: `stable-diffusion.cpp` (comando `sd-cli --mode vid_gen`), stack de Unsloth; los checkpoints PyTorch pre-cuantizados en FP8 están en `unsloth/MiniMax-H3-FP8`.
- Latencia y throughput: no disponibles. El ejemplo documentado usa 960x544, 124 fotogramas, 24 FPS, 8 pasos y guidance 1.0 en una sola tarjeta, sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Audio nativo | Licencia | Formato local |
|---|---|---|---|---|---|
| MiniMax-H3 (este repo, GGUF) | 20.111.438.744 | no disponible | Sí, estéreo 32 kHz | MiniMax H3 Community License | GGUF |
| MiniMax-H3 (base, FP8) | 20.111.438.744 | no disponible | Sí, estéreo 32 kHz | MiniMax H3 Community License | PyTorch FP8 |
| Alternativas de vídeo open source | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- La licencia MiniMax H3 Community License Agreement define un territorio aplicable y excluye algunas jurisdicciones; es imprescindible leerla antes de cualquier uso, incluido el comercial.
- Estos archivos son Model Derivatives (transformador y codificador de texto cuantizados), no una copia literal; la sección III de la licencia exige declarar los cambios, recogidos en el archivo NOTICE.
- No es un producto oficial de MiniMax ni está respaldado por MiniMax.
- El modelo está destilado y es libre de CFG: `--cfg-scale` debe ser exactamente 1.0 o la inferencia aborta.
- Es obligatorio usar `--mode vid_gen`; en caso contrario, el modelo toma la ruta de imagen y aborta.
- Los dos denoisers son checkpoints separados, no ajustes: hay que elegir el correcto según la tarea (fl2va para texto y fotogramas, ref2va para referencias).
- Idiomas soportados limitados a inglés y chino; no se documenta castellano.
- Riesgo de alucinación visual y sonora inherente a los modelos generativos; no se documentan sesgos específicos.
- Los VAE no están incluidos en este repositorio y deben obtenerse de `Comfy-Org/MiniMax-H3`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento de estos quants.
- No se dispone de información sobre límites de contexto, composición del dataset de entrenamiento ni métricas de calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/beardedTechExec/MiniMax-H3-GGUF
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Preguntas frecuentes sobre la licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/QA-about-License.md
- Checkpoints PyTorch FP8: https://huggingface.co/unsloth/MiniMax-H3-FP8
- Repositorio GGUF de Unsloth: https://huggingface.co/unsloth/MiniMax-H3-GGUF
- VAE (vídeo y audio): https://huggingface.co/Comfy-Org/MiniMax-H3
- Unsloth: https://github.com/unslothai/unsloth/
- Clip de ejemplo con audio: https://huggingface.co/unsloth/MiniMax-H3-GGUF/blob/main/assets/h3_gguf_ud_q2_k_xl.mp4
