# immanuelpeter/C-RADIOv4-H

## Resumen

C-RADIOv4-H-3-Omni es un paquete de pesos extraido del modelo multimodal Nemotron 3 Nano Omni de NVIDIA, publicado por el usuario immanuelpeter. No se trata de una reproduccion del encoder independiente nvidia/C-RADIOv4-H, sino de una copia literal de la torre de vision (`vision_model.*`) y del proyector (`mlp1.*`) que NVIDIA integro dentro de su modelo Omni de 30.000 millones de parametros totales con 3.000 millones activos. El repositorio contiene 653.611.529 parametros en formato safetensors, correspondientes a la torre RADIO (390 tensores) mas el proyector (3 tensores).

El interes de este paquete es practico: permite reutilizar el extractor de caracteristicas visuales de Nemotron Omni de forma aislada, sin necesidad de cargar el modelo completo de 30B. La torre mantiene la arquitectura C-RADIOv4-H con 1280 dimensiones ocultas y parches de 16x16, e incorpora la compresion de tokens de InternVL v2 mediante pixel shuffle 2x2 con escala 0.5, que reduce el numero de tokens visuales sin parametros aprendidos adicionales.

La relevancia es doble. Por un lado, ofrece a desarrolladores e investigadores un punto de entrada ligero (2,9 GB de repositorio) para experimentar con las representaciones visuales de un modelo frontera sin disponer de hardware para un 30B. Por otro, la validacion publicada por el autor demuestra identidad bit a bit con el padre Omni mediante `torch.equal` sobre los 393 tensores, lo que garantiza fidelidad numerica respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer C-RADIOv4-H (tower) + proyector MLP; compresion de tokens InternVL v2 2x2 pixel shuffle |
| Parametros totales | 653.611.529 |
| Parametros activos | no disponible (no es MoE; el modelo padre Omni si es MoE 30B-A3B) |
| Longitud de contexto | no disponible (modelo de extraccion de caracteristicas visuales) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model Agreement |
| Formato de pesos | safetensors (model.safetensors, projector.safetensors) |

## Arquitectura y entrenamiento

La torre es C-RADIOv4-H con 1280 dimensiones ocultas y tamano de parche 16. Sobre ella se aplica compresion de tokens mediante pixel shuffle 2x2 de InternVL v2 con escala 0.5, sin parametros aprendidos, lo que reduce la secuencia visual antes de entrar al proyector. El proyector `mlp1` se compone de `RMSNorm(5120)`, una `Linear(5120, 20480)` sin sesgo, activacion SquaredReLU y una `Linear(20480, 2688)` sin sesgo. Adicionalmente existe un `video_embedder` lineal sobre el generador de parches de RADIO para tubelets de 2 fotogramas.

Los pesos no provienen de un entrenamiento propio del autor, sino de una extraccion directa de la shard 1 de `nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16`. El script de reproduccion lee `vision_model.*` y `mlp1.*`, elimina los prefijos y escribe los tensores BF16 originales. Es importante notar que las etapas SFT de Omni entrenan mas alla del proyector, por lo que los tensores del ViT pueden diferir de los del encoder independiente nvidia/C-RADIOv4-H. La validacion de paridad compara los 390 tensores de la torre y los 3 del proyector con el padre Omni fijado, usando `torch.equal`, confirmando identidad bit a bit con Omni, no con el encoder standalone.

## Capacidades

- Extraccion de caracteristicas de imagen: genera embeddings visuales a partir de imagenes de entrada, con salida de 1280 dimensiones en la torre.
- Compresion de tokens visuales: el pixel shuffle 2x2 con escala 0.5 reduce la secuencia de parches antes del proyector.
- Proyeccion a espacio multimodal: el proyector `mlp1` transforma las caracteristicas de 5120 a 2688 dimensiones, el espacio de entrada del LLM de Omni.
- Soporte de video: el `video_embedder` procesa tubelets de 2 fotogramas sobre el generador de parches.
- Integracion con transformers: configuracion vision-only `RADIOModel` con `trust_remote_code=True`.
- No incluye generacion de texto, razonamiento, codigo ni tool calling: es exclusivamente un modulo de vision.
- Capacidades multilingues: no aplica a este componente.

## Casos de uso

- Busqueda visual y recuperacion de imagenes: usar los embeddings de 1280 dimensiones como representacion para indexar un corpus de imagenes y hacer busqueda por similitud vectorial, aprovechando que el extractor cabe en una GPU consumer.
- Preprocesamiento para pipelines multimodales propios: emplear la torre y el proyector como front-end visual de un LLM propio, alimentando el espacio de 2688 dimensiones que espera la arquitectura Omni.
- Analisis de video ligero: el `video_embedder` permite procesar secuencias cortas como tubelets de 2 fotogramas para tareas de clasificacion o deteccion temporal.
- Investigacion en representaciones visuales: comparar las activaciones de esta torre con las del encoder standalone nvidia/C-RADIOv4-H para estudiar el efecto del SFT multimodal sobre los tensores del ViT.
- Destilacion y adaptacion: congelar la torre como extractor fijo y entrenar cabezas ligeras para tareas downstream (clasificacion, segmentacion, captioning) sin tocar los 653M de parametros.
- Validacion de fidelidad de extracciones: usar el script de paridad como referencia para verificar que una reimplementacion o conversion de pesos reproduce exactamente el comportamiento del modelo padre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es la comprobacion de paridad bit a bit (`torch.equal`) sobre los 390 tensores de la torre y los 3 del proyector frente al padre Omni.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 1,3 GB solo para pesos (653,6M parametros x 2 bytes), mas activaciones y buffers de atencion.
- VRAM estimada en FP32: aproximadamente 2,6 GB para pesos.
- Cabe holgadamente en GPU consumer: RTX 3060 12 GB, RTX 4070, RTX 4090, asi como en GPUs de datacenter A100 y H100.
- Despliegue: el autor indica que `AutoModel.from_pretrained` falla en este repositorio; hay que construir el modelo RADIO desde el `vision_config` de Omni con `trust_remote_code=True` y cargar los pesos manualmente segun `examples/inference.py`.
- No se documentan opciones de vLLM, llama.cpp, Ollama ni TGI para este paquete; al ser un extractor de caracteristicas, el flujo natural es PyTorch/transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| C-RADIOv4-H-3-Omni (este) | 653,6M | no disponible | Extraccion de caracteristicas visuales | NVIDIA Open Model Agreement | Hugging Face, 65 descargas |
| nvidia/C-RADIOv4-H | no disponible | no disponible | Extraccion de caracteristicas visuales | no disponible en la informacion | Hugging Face (referenciado) |
| nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16 | 30B totales, 3B activos | no disponible | Multimodal completo (vision + razonamiento) | NVIDIA Open Model Agreement | Hugging Face (modelo padre) |

La diferencia clave frente al encoder standalone es que este paquete incluye la ruta del proyector Omni y tensores del ViT potencialmente alterados por el SFT multimodal, mientras que el standalone no incluye esa ruta. Frente al modelo padre, este repositorio es un subconjunto de 653M parametros que no puede generar texto ni razonar.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, codigo ni respuestas; solo extrae caracteristicas visuales.
- La carga directa con `AutoModel.from_pretrained` falla; requiere construccion manual del modelo desde `vision_config` y carga explicita de pesos.
- Los tensores del ViT pueden diferir de nvidia/C-RADIOv4-H debido al entrenamiento SFT de Omni; no debe asumirse equivalencia con el encoder standalone.
- Licencia NVIDIA Open Model Agreement: revisar las condiciones antes de uso comercial, redistribucion o despliegue en produccion.
- Riesgo de sesgos heredados del dataset de entrenamiento de Nemotron Omni, no documentados en esta ficha.
- Idiomas soportados no disponibles; el componente es visual, por lo que el sesgo linguistico depende del LLM asociado, no de este paquete.
- Repositorio con muy baja adopcion (65 descargas, 0 likes) y mantenido por un autor individual; no hay garantia de soporte ni actualizaciones.
- No se documentan cuantizaciones oficiales ni resultados de benchmarks downstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/immanuelpeter/C-RADIOv4-H
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16
- Encoder standalone: https://huggingface.co/nvidia/C-RADIOv4-H
- Paper de Omni: https://arxiv.org/abs/2604.24954
- Script de paridad: https://github.com/immanuel-peter/vision-tower-bench/blob/main/vtb/parity/nemotron_omni.py
- Script de exportacion: https://github.com/immanuel-peter/vision-tower-bench/blob/main/vtb/adapters/nemotron_omni.py
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
