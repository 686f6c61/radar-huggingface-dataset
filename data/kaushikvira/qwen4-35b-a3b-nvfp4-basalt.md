# kaushikvira/Qwen4-35B-A3B-nvfp4-basalt

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal desarrollado por el equipo Qwen (Alibaba), con arquitectura Mixture-of-Experts de 35 mil millones de parametros totales y 3 mil millones activos por token. Combina un encoder de vision con un transformer hibrido que alterna capas de atencion lineal Gated DeltaNet y capas de atencion dispersa Qwen Sparse Attention, lo que le permite sostener una ventana de contexto nativa de 1 048 576 tokens (1 M) con una huella de KV cache reducida.

El repositorio que nos ocupa, `kaushikvira/Qwen4-35B-A3B-nvfp4-basalt`, no es un modelo nuevo sino un empaquetado del modelo base cuantizado a NVFP4 y serializado en un unico fichero `.basalt v2` para el motor de inferencia Basalt (fork Strata, arquitectura `qwen4exp`, sm_120). El autor lo publica como "get-it-working release": el objetivo es que el modelo arranque y sirva en Basalt, sin ajuste fino de rendimiento. El pack incluye texto, vision (mmproj), drafter MTP, tabla de embeddings n-gram y plantilla de chat.

Es relevante ahora porque demuestra la viabilidad de servir un MoE multimodal de 35 B con contexto de 1 M en una unica GPU Blackwell de 72 GB, manteniendo los 256 expertos residentes en VRAM (~16,9 GiB) y usando decodificacion especulativa con el drafter MTP. La licencia Apache-2.0 del modelo base facilita su uso comercial, aunque la madurez del motor Basalt y la ausencia de benchmarks optimizados son factores a considerar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM + encoder de vision; transformer hibrido con Gated DeltaNet (lineal) y Qwen Sparse Attention (MQA indexer); MoE |
| Parametros totales | 35 B (aprox.) + 20 B de embedding n-gram + 2 B de MTP |
| Parametros activos | 3 B por token (MoE: 8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1 048 576 tokens (1 M) nativa |
| Tipos de cuantizacion | NVFP4 (expertos y capas densas); checkpoint origen en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt v2` (fichero unico de 42,24 GiB); checkpoint origen en safetensors FP8 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea 40 capas organizadas en 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. La atencion es hibrida: las capas Gated DeltaNet son lineales (32 cabezas V, 16 cabezas QK, dimension de cabeza 128), mientras que las capas Qwen Sparse Attention usan atencion multi-query con indexer (16 cabezas Q, 2 cabezas KV, dimension de cabeza 256, RoPE 64, presupuesto de indexer de 512 bloques / 2048 tokens). La capa MoE tiene 256 expertos con 8 enrutados y 1 compartido, con intermedio de experto 512. El hidden es 2048 y el embedding de tokens 248 320 (padded). Incluye una capa MTP (multi-token prediction) que actua como drafter para decodificacion especulativa.

El empaquetado NVFP4 se genero a partir del checkpoint FP8 `Qwen/Qwen4-35B-A3B-FP8` (33 safetensors, 60,2 GB) con el conversor `tools/convert/convert.py` del motor Basalt, produciendo 16 secciones y 42,244 GiB en 167,7 s. No hubo reentrenamiento ni modificacion de pesos mas alla de la cuantizacion. El autor indica que se requirio un arreglo en el conversor para admitir el sufijo `weight_scale_inv` (escalas por experto 128×128 del checkpoint FP8). No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento causal multi-turno con contexto de hasta 1 M tokens.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), gracias al encoder de vision incluido en el pack.
- Razonamiento multi-paso y soporte de agentes, con decodificacion especulativa via drafter MTP.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Servicio mediante APIs compatibles con OpenAI y Anthropic a traves del motor Basalt.

## Casos de uso

- Analisis de documentos extensos: el contexto nativo de 1 M tokens permite ingerir contratos, informes anuales o expedientes completos sin fragmentacion, manteniendo coherencia entre secciones.
- Asistencia sobre repositorios de codigo: un unico prompt puede contener varios modulos y sus dependencias, lo que facilita revisiones de arquitectura y explicaciones de flujo entre ficheros.
- Procesamiento de imagenes con contexto textual largo: diagramas tecnicos, capturas de pantalla o figuras de papers acompanadas de su texto de referencia para tareas de documentacion o accesibilidad.
- Atencion al cliente automatizada: conversaciones multi-turno con historial largo y adjuntos de imagen, servidas mediante la API compatible con OpenAI del motor Basalt.
- Investigacion y sintesis bibliografica: carga de articulos completos y generacion de resumenes o comparativas entre ellos, aprovechando la ventana de 1 M.
- Despliegue en una unica GPU de 72 GB: escenarios de laboratorio o entornos con una sola Blackwell donde el pack NVFP4 con expertos residentes evita la orquestacion multi-GPU.
- Evaluacion de motores de inferencia alternativos: el pack sirve como banco de pruebas para Basalt frente a vLLM, llama.cpp o TGI en cargas MoE multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el benchmark incluido es una "primera linea base, no optimizada" y que se esperan mejoras significativas de decodificacion y throughput antes de considerarlo una referencia de produccion.

## Requisitos de hardware

- VRAM estimada: el pack ocupa 42,24 GiB en disco; con `resident-experts` los 256 expertos ocupan ~16,9 GiB en VRAM. El autor reserva 800 MiB de margen (`vram-reserve-mib 800`) y probo en una GPU NVIDIA Blackwell de 72 GB (sm_120).
- GPU recomendadas: NVIDIA Blackwell de 72 GB (unica configuracion probada). Otras GPUs sm_120 con VRAM suficiente podrian servir el pack, pero no se documentan.
- GPU de consumo: no disponible; el requisito de sm_120 y el tamano del pack lo alejan de GPUs consumer convencionales.
- Opciones de despliegue: motor Basalt (commit `53aa09a6`, CUDA 13.1, `BASALT_MODELS=qwen4exp`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt v2`.
- Latencia y throughput: no disponibles; la model card no publica cifras y califica el benchmark como primera linea base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35 B totales / 3 B activos | 1 M | Si | Apache-2.0 | safetensors / FP8 |
| Este pack (NVFP4 + Basalt) | 35 B totales / 3 B activos | 1 M | Si | Apache-2.0 | `.basalt v2` / Basalt |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado ni de modelos equivalentes documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Estado del artefacto: el autor lo declara "get-it-working release", sin ajuste de rendimiento; el benchmark es una linea base y no una referencia de produccion.
- Dependencia del motor: requiere Basalt en el commit `53aa09a6` o posterior con la arquitectura `qwen4exp`; no es portable a otros motores sin conversion.
- Hardware restringido: probado unicamente en una GPU Blackwell de 72 GB (sm_120); no hay validacion en otras GPUs.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue.
- Capacidades de tool calling, agentes y modo thinking no documentadas en la informacion disponible.
- Riesgo de alucinacion inherente a modelos causales; no se documentan mitigaciones especificas.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Licencia Apache-2.0 del modelo base, pero el formato `.basalt v2` y el motor Basalt pueden imponer condiciones propias no detalladas.
- El pack incluye pesos cuantizados a NVFP4; la perdida de precision respecto al FP8 original no esta cuantificada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kaushikvira/Qwen4-35B-A3B-nvfp4-basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 de origen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Motor Basalt: https://github.com/jesdga95/basalt
- Manifiesto de hashes: https://huggingface.co/kaushikvira/Qwen4-35B-A3B-nvfp4-basalt/blob/main/SHA256SUMS
- Configuracion de servicio: https://huggingface.co/kaushikvira/Qwen4-35B-A3B-nvfp4-basalt/blob/main/config.json
