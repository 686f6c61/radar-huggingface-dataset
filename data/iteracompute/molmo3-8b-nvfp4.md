# IteraCompute/Molmo3-8B-NVFP4

## Resumen

Molmo3-8B-NVFP4 es una cuantizacion de precision mixta en formato NVFP4 (W4A16) del modelo vision-lenguaje `allenai/Molmo3-8B` de AllenAI, publicada por IteraCompute. El modelo base esta especializado en grounding espacial 2D y 3D y segmentacion, y esta cuantizacion comprime el checkpoint original de 32,39 GiB hasta 10,16 GiB (una reduccion del 68,7%), permitiendo su despliegue en una unica GPU NVIDIA Blackwell de 16 GB o superior.

La cuantizacion afecta unicamente a las 144 matrices lineales del backbone (3,64 GiB), manteniendo intactos en precision nativa el Vision Transformer completo (`model.vit.*`, 403 tensores, 6,52 GiB), el conector, las cabezas de grounding 2D/3D, los embeddings `wte`, el `lm_head` y las capas de normalizacion. Esto preserva la precision geometrica y de coordenadas de localizacion, que es precisamente el punto debil habitual de las cuantizaciones agresivas en modelos espaciales.

El modelo se distribuye bajo licencia Apache 2.0 y utiliza el formato `compressed-tensors` con esquema `nvfp4-pack-quantized`, pensado para su ejecucion en vLLM sobre hardware Blackwell. Es relevante ahora porque demuestra que es viable llevar modelos multimodales de grounding espacial a GPUs de consumo de gama alta sin degradar la precision de localizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje transformer multimodal (base: allenai/Molmo3-8B) |
| Parametros totales | 8.695.178.240 (~8,7 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (group_size=16, escalas de bloque FP8-E4M3 + escalas globales FP32); resto de tensores en precision nativa |
| Idiomas soportados | en (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, 3 shards, 1.021 tensores) |

## Arquitectura y entrenamiento

El modelo base Molmo3-8B es un VLM compuesto por un Vision Transformer, un conector vision-lenguaje y un backbone de lenguaje, con cabezas adicionales dedicadas a grounding espacial 2D y 3D y segmentacion. La cuantizacion de IteraCompute aplica NVFP4 exclusivamente a las 144 matrices lineales del backbone, empleando el esquema `nvfp4-pack-quantized` de `compressed-tensors` con `group_size=16`, escalas de bloque en FP8-E4M3 y escalas globales compartidas en FP32. El resto de componentes (ViT, conector, cabezas de grounding, embeddings y normalizaciones) permanece en precision nativa para evitar la deriva de coordenadas.

El proceso se construyo a partir del commit fijado `b00d957bc9516a4483c7ee83d63718c25a53c108` de `allenai/Molmo3-8B`, con validacion estructural previa (`scripts/validate_artifact.py`) y sumas SHA256 publicadas. La fidelidad de la cuantizacion se midio por capa, con un SQNR medio de 20,466 dB (minimo 20,42 dB, RMSE relativo ~9,48%), registrado en `quantization-run.json`. No se dispone de informacion sobre los datos de entrenamiento del modelo base en la informacion proporcionada (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto e imagen-texto en formato conversacional multi-turno.
- Grounding espacial 2D y 3D: localizacion de objetos y puntos con coordenadas.
- Segmentacion de imagenes mediante cabezas dedicadas de mascara.
- Razonamiento espacial y geometrico sobre escenas.
- Comprension de imagenes (pipeline `image-text-to-text`).
- Capacidades multilingues limitadas al ingles segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Robotica y manipulacion: el modelo puede localizar objetos en 3D y devolver coordenadas espaciales, lo que permite a un brazo robotico calcular puntos de agarre a partir de una imagen y una instruccion en lenguaje natural.
- Analisis de imagenes medicas o industriales con segmentacion: las cabezas de mascara intactas en precision nativa permiten delimitar regiones de interes sin degradacion geometrica, util en inspeccion de defectos o anotacion asistida.
- Anotacion automatica de datasets: generacion de bounding boxes, puntos y mascaras para pre-etiquetar imagenes en pipelines de datos de vision, reduciendo el trabajo manual de anotadores.
- Asistentes visuales en el borde: al caber en una GPU Blackwell de 16 GB (RTX 5080/5090), puede desplegarse en estaciones de trabajo locales para tareas de descripcion y localizacion de escenas sin depender de la nube.
- Realidad aumentada y navegacion: grounding 2D/3D para anclar elementos virtuales a posiciones fisicas detectadas en la imagen, con coordenadas estables gracias a la preservacion de las cabezas de localizacion.
- Automatizacion de QA visual: verificacion de presencia, posicion y segmentacion de componentes en lineas de fabricacion mediante consultas imagen-texto sobre fotografias de producto.
- Investigacion en VLMs: servir como variante de bajo consumo del modelo base para experimentos de grounding donde el presupuesto de VRAM es limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica de fidelidad reportada es el SQNR de cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR medio (lineales del backbone) | 20,466 dB |
| SQNR minimo por capa | 20,42 dB |
| RMSE relativo | ~9,48% |
| Tamano del checkpoint | 10,16 GiB (frente a 32,39 GiB del base) |
| Reduccion de tamano | -68,7% |
| Tensores cuantizados | 144 matrices lineales (3,64 GiB) |
| Tensores en precision nativa | 6,52 GiB (ViT, conector, cabezas, embeddings, normas) |

## Requisitos de hardware

- VRAM estimada para inferencia: 16 GB o superior en una unica GPU NVIDIA Blackwell (RTX 5080, RTX 5090, B200).
- El checkpoint ocupa 10,16 GiB en disco; el pico de VRAM durante la inferencia depende de la resolucion de imagen y de la longitud de contexto, no especificados.
- No es compatible con GPUs Ampere o Ada (RTX 30/40) ni con Hopper en su variante nativa NVFP4; para ese hardware IteraCompute publica la variante MXFP4 (`IteraCompute/Molmo3-8B-MXFP4`), que ademas cubre ROCm.
- Opciones de despliegue: vLLM (recomendado, con el soporte de AllenAI `molmo3-vllm`) y Transformers con `compressed-tensors`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano checkpoint | Cuantizacion | SQNR | Licencia | Hardware |
|---|---|---|---|---|---|---|
| IteraCompute/Molmo3-8B-NVFP4 | ~8,7 B | 10,16 GiB | NVFP4 W4A16 | 20,466 dB | Apache 2.0 | Blackwell 16 GB+ |
| IteraCompute/Molmo3-8B-MXFP4 | ~8,7 B | 9,95 GiB | MXFP4 W4A16 | 18,920 dB | Apache 2.0 | Blackwell, Hopper Marlin, RTX 30/40, ROCm |
| allenai/Molmo3-8B (base) | ~8,7 B | 32,39 GiB | Sin cuantizar | Referencia | Apache 2.0 | 48 GB+ |

## Limitaciones y advertencias

- La cuantizacion NVFP4 requiere hardware NVIDIA Blackwell; no funciona en GPUs anteriores sin recurrir a la variante MXFP4.
- Aunque las cabezas de grounding y el ViT se mantienen en precision nativa, las 144 matrices lineales del backbone presentan un RMSE relativo de ~9,48%, lo que puede introducir degradacion en tareas de razonamiento puro no evaluadas en la model card.
- Idioma limitado al ingles segun la model card; el rendimiento en castellano no esta documentado.
- No se han publicado evaluaciones de tareas (grounding, segmentacion, VQA) sobre esta cuantizacion, solo metricas de fidelidad de pesos; el impacto real en calidad no esta verificado de forma independiente.
- Riesgo de alucinacion inherente a los VLM, no mitigado por la cuantizacion.
- Sesgos conocidos del modelo base: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `allenai/Molmo3-8B`.
- La model card referencia el repositorio `IteraCompute/qwen4-35b-a3b-quant` para los SHA256SUMS, un nombre que no coincide con este modelo; conviene verificar la integridad de los pesos antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Molmo3-8B-NVFP4
- Modelo base: https://huggingface.co/allenai/Molmo3-8B
- Variante MXFP4: https://huggingface.co/IteraCompute/Molmo3-8B-MXFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio de scripts y sumas de verificacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- API de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
