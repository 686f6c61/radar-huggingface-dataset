# brevitech/molmo3-4b-mlx-4bit

## Resumen

Molmo3-4B MLX 4-bit es una distribucion cuantizada del modelo multimodal Molmo3-4B desarrollado por el Allen Institute for AI (Ai2). Brevitech empaqueta y verifica los pesos en formato MLX para ejecucion nativa en Apple Silicon, combinando el decodificador de lenguaje Qwen3-4B-Instruct-2507 con el codificador visual SigLIP 2 so400m. El resultado es un modelo de vision-lenguaje capaz de entender imagenes, localizar objetos con coordenadas de pixel (grounding), generar mascaras de segmentacion y razonar sobre informacion espacial 3D.

La relevancia de esta distribucion reside en que reduce un modelo multimodal de aproximadamente 3,7 GiB de pesos a un formato que cabe y funciona en memoria unificada de equipos consumer Apple, con velocidades de decodificacion medidas de entre 33 y 38 tokens por segundo en un MacBook Pro M2 Pro de 16 GB. La cuantizacion 4-bit se aplica solo a las capas lineales del decodificador y a la cabeza de salida, manteniendo en BF16 el encoder visual, el conector multimodal y las cabezas de pointing y segmentacion, lo que preserva la precision de las tareas de localizacion espacial.

El modelo esta orientado a tareas de image-text-to-text con capacidades de grounding y razonamiento espacial, y su licencia Apache-2.0 permite uso comercial. Esta pensado para desarrolladores que quieran prototipar aplicaciones multimodales en local sobre hardware Apple sin depender de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: decodificador Qwen3-4B-Instruct-2507 + encoder visual SigLIP 2 so400m |
| Parametros totales | no disponible (el recuento del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine con group_size=64 en capas lineales del decodificador y cabeza de salida; BF16 en embeddings, encoder SigLIP 2, conector multimodal y cabezas de pointing/segmentacion |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 3,7 GiB, 6,51 BPW promedio |

## Arquitectura y entrenamiento

La arquitectura combina un encoder visual SigLIP 2 so400m con un decodificador de lenguaje Qwen3-4B-Instruct-2507, unidos mediante un conector multimodal. Sobre esta base, Molmo3 incorpora cabezas especializadas de pointing y segmentacion que permiten al modelo emitir coordenadas de pixel y mascaras en formato COCO RLE. El modelo soporta ademas decodificacion de informacion espacial 3D, incluyendo puntos 3D, normales y cajas 3D (box3d), asi como seguimiento de objetos a nivel de fotograma en video.

La distribucion de Brevitech aplica cuantizacion 4-bit affine con group_size=64 exclusivamente a las capas lineales del decodificador y a la cabeza de salida, dejando en BF16 los componentes criticos para la precision espacial (encoder visual, conector y cabezas de grounding/segmentacion). No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y respuesta a preguntas visuales (VQA) sobre imagenes.
- Grounding visual: localizacion de objetos con coordenadas de pixel precisas (confianza reportada de 0,9997 en la prueba del autor).
- Segmentacion de imagenes: generacion de mascaras decodificadas en formato COCO RLE.
- Razonamiento espacial 3D: decodificacion de puntos 3D, normales de superficie y cajas 3D.
- Procesamiento de video: seguimiento de objetos a nivel de fotograma (probado con clips de 4 fotogramas).
- Comprension de imagenes en formato conversacional multi-turno mediante plantilla de chat.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Anotacion automatica de datasets de vision: el modelo puede generar coordenadas de pixel y mascaras de segmentacion sobre imagenes, acelerando el etiquetado de objetos para entrenar otros modelos de deteccion o segmentacion.
- Analisis de imagenes medicas o tecnicas en local: gracias a su ejecucion en Apple Silicon con ~5,3 GB de memoria pico, permite procesar imagenes sensibles sin enviarlas a servicios en la nube.
- Inspeccion visual en robotica o automatizacion: las capacidades de grounding y de cajas 3D permiten localizar objetos y estimar su posicion espacial en escenas capturadas por camaras.
- Prototipado rapido de asistentes visuales: un desarrollador puede integrar el modelo en una aplicacion macOS o iOS mediante mlx-vlm para responder preguntas sobre fotos con latencias de 5,6 s en VQA sobre un M2 Pro.
- Analisis de video de vigilancia o deportivo: el seguimiento por fotograma permite rastrear objetos a lo largo de un clip corto, util para conteo o monitorizacion.
- Educacion y accesibilidad: descripcion de imagenes y respuesta a preguntas sobre contenido visual en aplicaciones de asistencia, con la ventaja de ejecucion local y licencia permisiva.
- Investigacion en vision-lenguaje: la licencia Apache-2.0 y el formato MLX facilitan experimentar con grounding y segmentacion en hardware consumer sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si reporta mediciones de rendimiento en inferencia sobre un MacBook Pro M2 Pro con 16 GB de memoria unificada, usando mlx-vlm 0.8.4 y mlx 0.32.5:

| Modo | Latencia total | Velocidad de decodificacion | Memoria pico (Metal / RSS) | Notas |
|---|---|---|---|---|
| Carga del modelo | 1,96 s | — | 3.787 MB | Residente en memoria unificada |
| Understand (VQA) | 5,59 s | 38,42 tok/s | 5.289 MB | 769 tokens de prompt / 85 generados |
| Point (grounding) | 3,37 s | 35,73 tok/s | 5.326 MB | Coordenadas de pixel precisas (conf=0,9997) |
| Segment (mascara) | 3,35 s | 33,87 tok/s | 5.325 MB | Mascara COCO RLE decodificada (8.005 px) |
| Spatial 3D | 3,64 s | 35,51 tok/s | 5.330 MB | Decodifica points_3d, normales y box3d |
| Video (4 fotogramas) | 2,52 s | 37,53 tok/s | 4.968 MB | 4 pistas a nivel de fotograma (361 tokens de prompt) |

## Requisitos de hardware

- VRAM/memoria: aproximadamente 3,7 GiB de pesos; memoria pico medida de entre 4,9 y 5,3 GB en memoria unificada durante inferencia.
- Hardware probado: MacBook Pro M2 Pro con 16 GB de memoria unificada.
- Cabe en equipos Apple Silicon consumer con al menos 16 GB de memoria unificada; no se dispone de datos para configuraciones de 8 GB.
- No esta pensado para GPUs NVIDIA ni CUDA: el formato es MLX y requiere Apple Silicon.
- Despliegue: libreria mlx-vlm (version >= 0.8.3; probado con 0.8.4) y mlx 0.32.5.
- Latencia y throughput medidos: 33-38 tok/s de decodificacion y latencias totales de 2,5 a 5,6 s segun la tarea (ver tabla de benchmarks).
- Limitaciones de despliegue: mlx-vlm no soporta chunked prefill, reutilizacion de prefix-cache, decodificacion especulativa ni cuantizacion de KV-cache en Molmo3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brevitech/molmo3-4b-mlx-4bit | no disponible (base 4B) | no disponible | MLX safetensors 4-bit | Apache-2.0 | Hugging Face |
| allenai/Molmo3-4B | no disponible (base 4B) | no disponible | safetensors BF16 | Apache-2.0 | Hugging Face |
| VisualInference/Molmo3-4B-MLX-4bit | no disponible (base 4B) | no disponible | MLX safetensors 4-bit | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; las coordenadas o mascaras generadas deben validarse en produccion.
- Requiere crear una cache nueva (`model.make_cache()`) para cada prompt multimodal.
- mlx-vlm no soporta chunked prefill, reutilizacion de prefix-cache, decodificacion especulativa ni cuantizacion de KV-cache en este modelo, lo que limita optimizaciones de latencia.
- La cuantizacion 4-bit puede degradar ligeramente la precision frente al modelo base en BF16, aunque las cabezas criticas se mantienen en BF16.
- Dependencia exclusiva de Apple Silicon: no es desplegable en GPUs NVIDIA ni en entornos CUDA.
- El recuento de parametros del repositorio no esta verificado; no debe usarse para inferir requisitos de memoria.
- Aunque la licencia Apache-2.0 permite uso comercial, conviene revisar los terminos del modelo base allenai/Molmo3-4B y de los componentes Qwen3 y SigLIP 2.
- Verificar la integridad de los archivos con `shasum -a 256 -c SHA256SUMS.txt` tras la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brevitech/molmo3-4b-mlx-4bit
- Modelo base: https://huggingface.co/allenai/Molmo3-4B
- Referencia del formato MLX: https://huggingface.co/VisualInference/Molmo3-4B-MLX-4bit
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
