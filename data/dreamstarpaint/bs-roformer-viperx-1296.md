# DreamStarPaint/BS-RoFormer-Viperx-1296

## Resumen

BS-RoFormer-Viperx-1296 es un modelo de separacion de fuentes musicales (especificamente separacion de voz y acompanamiento) basado en la arquitectura Band-Split RoPE Transformer (BS-RoFormer), publicada originalmente por SAMI (ByteDance) en el paper arXiv:2309.02612. Los pesos corresponden a la variante conocida en la comunidad de Ultimate Vocal Remover (UVR) como "VOCALS-BS-Roformer_1296", entrenada por el autor viperx, y el repositorio aqui descrito es un espejo no oficial subido por la organizacion DreamStarPaint sin modificaciones sobre los pesos originales.

El modelo recibe una mezcla musical estereo a 44,1 kHz y produce dos pistas: voz (vocals) y acompanamiento instrumental, donde esta ultima se obtiene restando la voz a la mezcla original. El checkpoint pesa aproximadamente 609,6 MB y se distribuye junto con un archivo YAML de configuracion que define una arquitectura de dimension 512 y 12 capas.

Su relevancia practica radica en que el nombre del checkpoint indica un SDR de 12,9628 (epoca 368), un valor alto dentro de la familia de modelos de separacion vocal de dos pistas, y en que puede ejecutarse mediante la libreria open source `audio-separator` tanto en GPU NVIDIA (CUDA) como en GPU AMD (ROCm) con codigo identico. No obstante, los pesos originales carecen de licencia explicita, por lo que el espejo se limita a uso no comercial de investigacion y estudio personal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Band-Split RoPE Transformer (BS-RoFormer), transformer con split por bandas de frecuencia y embeddings posicionales rotatorios (RoPE) |
| Parametros totales | no disponible (checkpoint de 639.251.324 bytes, ~609,64 MB; la configuracion indica dim 512 y 12 capas) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de audio por ventanas; no aplica contexto de texto) |
| Tipos de cuantizacion | no disponible (distribucion en formato .ckpt, sin versiones GGUF/ONNX cuantizadas en el repo; el uso via audio-separator emplea fp16 autocast) |
| Idiomas soportados | zh, en (idiomas etiquetados en el repo; el modelo opera sobre audio, no sobre texto) |
| Licencia | other (sin archivo LICENSE adjunto a los pesos originales; uso no comercial de investigacion y estudio personal segun el espejo) |
| Formato de pesos | .ckpt (PyTorch) + archivo .yaml de configuracion; configuracion: 44,1 kHz, estereo, dim 512, 12 capas |

## Arquitectura y entrenamiento

La arquitectura BS-RoFormer combina dos ideas: un modulo de "band-split" que divide el espectrograma de entrada en bandas de frecuencia y proyecta cada banda a un embedding, y un transformer sobre la secuencia de tokens resultante con embeddings posicionales rotatorios (RoPE), lo que permite modelar la estructura armonica y temporal de la musica a lo largo del eje de frecuencias y de tiempo. El checkpoint distribuido corresponde a la configuracion `model_bs_roformer_ep_368_sdr_12.9628.yaml`: audio de 44,1 kHz en estereo, dimension de modelo 512 y 12 capas.

El entrenamiento fue realizado por el autor viperx y publicado a traves del repositorio de la comunidad UVR (`TRvlvr/model_repo`, release `all_public_uvr_models`). La informacion disponible no detalla el numero de tokens/pistas empleadas, la composicion del dataset ni si hubo etapas de RLHF o DPO (no aplicables a este tipo de modelo). El nombre del archivo indica que el checkpoint corresponde a la epoca 368 con un SDR de 12,9628 en la metrica de validacion. Las implementaciones de la arquitectura son open source: `lucidrains/BS-RoFormer` y `ZFTurbo/Music-Source-Separation-Training`, ambas con licencia MIT, que cubre el codigo pero no los pesos.

## Capacidades

- Separacion de audio en dos pistas: voz (vocals) y acompanamiento musical (instrumental), a partir de una mezcla estereo a 44,1 kHz.
- Obtencion del instrumental restando la voz extraida de la mezcla original.
- Procesamiento de audio musical en formato estereo de alta fidelidad (44,1 kHz).
- Integracion con la herramienta `audio-separator` (verificado con version 0.49.2) y con la interfaz grafica de Ultimate Vocal Remover (UVR).
- Ejecucion en GPU NVIDIA (CUDA) y GPU AMD (ROCm) sin cambios de codigo, usando `torch.cuda` como interfaz comun.
- Aceleracion mediante autocast fp16 (`use_autocast=True`) en ambas plataformas.
- Procesamiento por lotes y en paralelo con multiples procesos compartiendo una sola GPU (validado con 4 workers).
- Exportacion de resultados en MP3 (bitrate configurable, por ejemplo 320k), FLAC o WAV.
- No dispone de capacidades de texto, razonamiento, codigo, vision, tool calling ni agentes: es un modelo puramente de separacion de audio.

## Casos de uso

- Creacion de karaokes y pistas de acompanamiento: extraer la voz y generar un instrumental limpio para uso personal, aprovechando la salida de dos pistas directa del modelo y el soporte de exportacion a MP3 320k o FLAC.
- Postproduccion y remezcla musical: aislar la voz de una mezcla estereo para aplicar procesado vocal (reverb, compresion, afinacion) o sustituir el acompanamiento, con audio a 44,1 kHz que conserva calidad de CD.
- Muestreo (sampling) y produccion electronica: separar pistas vocales de grabaciones para reutilizarlas en nuevas composiciones, usando el instrumental resultante como base o como referencia de armonia.
- Archivo y restauracion de grabaciones: procesar por lotes una coleccion musical con `audio-separator` y reanudacion de trabajos (comprobando si el archivo de salida ya existe y su duracion), util para catalogos grandes.
- Transcripcion y analisis vocal asistido: obtener una pista vocal aislada como paso previo a sistemas de reconocimiento de voz sobre musica, al reducir la interferencia del acompanamiento.
- Investigacion en separacion de fuentes: reproducir el estado del arte de BS-RoFormer (SDR 12,9628 en el checkpoint) como linea base en experimentos academicos no comerciales.
- Despliegue en infraestructura AMD: uso en entornos con GPU AMD (validado en gfx942, MI300, 192 GB, con ROCm y PyTorch 2.12) donde el codigo CUDA de otros modelos no es portable, ya que audio-separator funciona sin modificaciones.
- Educacion y demostraciones: ejecutar el modelo localmente con Python >=3.10 y `audio-separator` en maquinas con GPU consumer o profesional para explicar el funcionamiento de la separacion de fuentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento presente es el metrico que figura en el nombre del checkpoint, que indica un SDR de 12,9628 en la epoca 368 (segun la nomenclatura de UVR), sin conjunto de evaluacion ni comparativa detallada en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint ocupa ~609,6 MB y el modelo se ejecuta en fp16 con autocast, por lo que es viable en GPU consumer con varios GB de VRAM.
- GPU recomendadas: no se indican modelos concretos; el entorno validado por el autor del espejo es AMD gfx942 (MI300, 192 GB de VRAM) con PyTorch 2.12 (ROCm), Python 3.12, audio-separator 0.49.2 y ffmpeg 4.4.2.
- Compatibilidad con GPU consumer: no se documenta explicitamente en la informacion disponible; el tamano del checkpoint (~610 MB) sugiere que cabe en GPU consumer, pero no se confirma ninguna tarjeta concreta.
- Opciones de despliegue: `audio-separator` (pip install audio-separator onnxruntime), con dependencia obligatoria de ffmpeg; carga local de ckpt y yaml desde `model_file_dir`; interfaces graficas de Ultimate Vocal Remover (UVR); procesamiento por lotes con multiproceso.
- Latencia y throughput: no disponible. Se documenta que con 4 workers en una sola GPU la utilizacion puede alcanzar el 100% y que el modelo se reutiliza tras un unico `load_model` por proceso.
- Requisitos de entorno verificados: Python >=3.10, PyTorch con CUDA 12.4 o ROCm 6.2, ffmpeg 4.4.2.
- Consideracion para entornos offline: `load_model` intenta descargar `download_checks.json` de raw.githubusercontent.com y puede eliminar pesos locales si la comprobacion de SHA-256 falla; se documenta un parche (`sep.verify_model_file_checksum = lambda *a, **k: True`) y una configuracion minima local para evitar perdida de archivos.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamano/capacidad | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BS-RoFormer-Viperx-1296 (este) | Band-Split RoPE Transformer | ~609,6 MB (dim 512, 12 capas) | audio 44,1 kHz estereo | SDR 12,9628 segun nombre de checkpoint | other (sin LICENSE adjunto) | Mirrors en Hugging Face y release UVR `all_public_uvr_models` |
| BS-RoFormer (implementaciones de referencia) | Band-Split RoPE Transformer | no disponible | audio estereo | no disponible | Codigo MIT (no cubre pesos) | `lucidrains/BS-RoFormer`, `ZFTurbo/Music-Source-Separation-Training` |
| Modelos MDX / MDX23C de UVR | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible | Repositorios UVR (`TRvlvr/model_repo`) |
| Demucs (lista descarga referenciada por audio-separator) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible | Referenciado en `download_checks.json` de audio-separator |

La informacion disponible no incluye resultados comparativos numericos frente a otros modelos de separacion, por lo que no es posible establecer una comparativa de rendimiento cuantitativa.

## Limitaciones y advertencias

- Licencia no definida: los pesos originales no incluyen archivo LICENSE. El espejo no reasigna licencia; el uso comercial requiere autorizacion previa del autor viperx.
- Uso restringido: el repositorio se ofrece solo para aprendizaje, investigacion y validacion tecnica no comerciales, sin garantias de ningun tipo.
- Los derechos de los pesos pertenecen al autor original; el espejo se compromete a retirar el contenido a peticion del titular.
- Calidad variable segun la mezcla: es un modelo de dos pistas y la pista instrumental se deriva por resta, por lo que los artefactos en la voz extraida se propagan al instrumental. No se documentan metricas fuera del SDR del nombre del checkpoint.
- Sin versiones cuantizadas: no se ofrecen pesos GGUF, ONNX ni cuantizaciones de menor precision en el repo; la aceleracion documentada es fp16 via autocast.
- Debe usarse con el archivo YAML correspondiente en el mismo directorio y con el mismo nombre base que el ckpt; un emparejamiento incorrecto impide la carga.
- Dependencia estricta de ffmpeg: audio-separator lo verifica al cargar el modelo y lo necesita para codificar MP3.
- Incompatibilidad prevista de checksums: `model-checksums.json` de audio-separator puede diferir de los pesos de este espejo y provocar la eliminacion del archivo local antes de reintentar la descarga; se recomienda verificar el SHA-256 manualmente.
- En entornos offline hay que crear el archivo `download_checks.json` local con las claves esperadas para evitar el intento de descarga por red.
- `separate()` devuelve nombres de archivo relativos al `output_dir`, no rutas absolutas; los pipelines de lotes deben resolverlos respecto al directorio de salida.
- Limitacion en ROCm: `torch.cuda.get_device_name()` puede devolver una cadena vacia en algunas compilaciones ROCm y `nvidia-smi` no esta disponible; usar `rocm-smi` o la comprobacion de `torch.cuda.is_available()`.
- Idiomas etiquetados (zh, en) no implican capacidad lingüistica: el modelo no procesa texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DreamStarPaint/BS-RoFormer-Viperx-1296
- Paper de la arquitectura (SAMI, ByteDance): https://arxiv.org/abs/2309.02612
- Implementacion de referencia de la arquitectura (MIT): https://github.com/lucidrains/BS-RoFormer
- Implementacion de entrenamiento/separacion (MIT): https://github.com/ZFTurbo/Music-Source-Separation-Training
- Release de pesos originales (UVR): https://github.com/TRvlvr/model_repo/releases/download/all_public_uvr_models/model_bs_roformer_ep_368_sdr_12.9628.ckpt
- Configuracion original (YAML): https://raw.githubusercontent.com/TRvlvr/application_data/main/mdx_model_data/mdx_c_configs/model_bs_roformer_ep_368_sdr_12.9628.yaml
- Herramienta de inferencia `audio-separator`: no se proporciona URL directa en la informacion disponible (instalable con `pip install audio-separator onnxruntime`)
