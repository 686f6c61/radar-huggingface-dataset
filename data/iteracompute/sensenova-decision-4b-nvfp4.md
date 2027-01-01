# IteraCompute/SenseNova-Decision-4B-NVFP4

## Resumen

SenseNova-Decision-4B-NVFP4 es una build cuantizada en NVFP4 (W4A16) del modelo multimodal sensenova/SenseNova-Decision-4B, publicada por IteraCompute. El modelo base es un modelo de decision tipada con grounding espacial en imagenes y grounding temporal en video, construido sobre un backbone Qwen3.5-4B con cabezas estructuradas de decision, bbox y temporal. Resuelve el problema de obtener decisiones estructuradas y localizacion visual/temporal fiable a partir de entradas imagen-texto y video-texto. La cuantizacion reduce el checkpoint de 8,47 GiB en BF16 a 5,44 GiB (-35,8 %), lo que permite desplegarlo en una unica GPU de consumo de 8 GB. El modelo esta licenciado bajo Apache-2.0 y soporta ingles y chino. Es relevante ahora porque lleva un modelo multimodal con cabezas de grounding a un rango de VRAM accesible, manteniendo en BF16 nativo las cabezas de grounding, la torre de vision, los gates DeltaNet y las proyecciones de atencion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con backbone Qwen3.5-4B, atencion hibrida (self-attention y DeltaNet linear attention) y cabezas de decision tipada, grounding espacial (bbox) y grounding temporal |
| Parametros totales | 4B (segun el nombre del modelo base; no disponible el desglose exacto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 E2M1 (W4A16), group_size=16, escalas FP8-E4M3 por bloque, weight_global_scale FP32 co-fusionada; componentes criticos preservados en BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, libreria vllm); repo de 5,9 GB, 2 shards, 940 tensores |

Datos adicionales de la cuantizacion: 96 proyecciones cuantizadas (1,19 GiB) y 4,25 GiB en modulos BF16 preservados. Tamano del checkpoint: 5,44 GiB (5,84 GB). SQNR medio de pesos lineales: 20,451 dB (minimo 20,43 dB, RMSE aproximado del 9,49 %).

## Arquitectura y entrenamiento

El modelo base es un Qwen3.5-4B adaptado a tareas de decision multimodal. Combina atencion completa (self_attn) con capas de atencion lineal DeltaNet, cuyos gates (in_proj_a, in_proj_b, A_log, dt_bias y conv1d) se han mantenido en BF16 nativo. Sobre el backbone se anaden cabezas especializadas: bbox_head y bbox_confidence_head para grounding espacial en imagenes, y temporal_head y temporal_confidence_head para grounding temporal en video, todas preservadas en BF16 para no degradar la calibracion de coordenadas y spans temporales. La torre de vision (model.model.visual), los embeddings, lm_head y todas las RMSNorms tambien quedan en BF16.

La cuantizacion se realizo por IteraCompute mediante cuantizacion en streaming desde el commit fijado e45a98aeb216903eb96e8f0b446b93a2e1d4a454, con preflight estructural mediante scripts/validate_artifact.py, SHA256SUMS y un archivo quantization-run.json para verificacion. Solo se cuantizaron 96 matrices MLP y proyecciones lineales del backbone de lenguaje; el resto del grafo permanece sin tocar. No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, numero de tokens, proceso de RLHF/DPO ni innovaciones de decodificacion especulativa del modelo base.

## Capacidades

- Generacion de texto y razonamiento conversacional en ingles y chino.
- Decisiones tipadas y estructuradas ("typed decisions") mediante cabezas dedicadas.
- Grounding espacial en imagenes: prediccion de cajas delimitadoras (bbox) con cabezas de confianza calibradas.
- Grounding temporal en video: localizacion de intervalos temporales con cabezas de confianza.
- Procesamiento multimodal imagen-texto y video-texto (pipeline image-text-to-text).
- Soporte de inferencia con vLLM y pesos en formato compressed-tensors.
- Preservacion de fidelidad en el subsistema de vision y en las cabezas de salida gracias a la proteccion BF16.
- Compatibilidad con GPUs NVIDIA Blackwell para el formato NVFP4 (existe una build gemela MXFP4 para Blackwell, Hopper/Ampere Marlin y AMD ROCm).
- Soporte de tool calling, agentes, thinking mode, audio o vision avanzada adicional: no disponible en la informacion proporcionada.

## Casos de uso

- Moderacion y revision de video: el modelo localiza intervalos temporales concretos con temporal_head y confianza asociada, util para marcar segmentos problematicos en flujos de contenido en una GPU de 8 GB.
- Anotacion automatica de datasets de vision: genera cajas delimitadoras calibradas para imagenes, acelerando el etiquetado previo a entrenamiento en pipelines de datos.
- Indexado y busqueda semantica visual: el grounding espacial permite devolver regiones especificas de una imagen junto a una respuesta textual, integrable en buscadores multimodales con presupuesto reducido de VRAM.
- Analisis de video en produccion: el desglose temporal permite segmentar eventos en clips largos dentro de servicios que solo disponen de GPUs de consumo.
- Asistentes de escritorio o edge: con 5,44 GiB de pesos cabe en una GPU de 8 GB, adecuado para un asistente multimodal local con decisiones estructuradas (por ejemplo, clasificacion combinada con localizacion).
- Sistemas de decision tipada en backend: la salida estructurada y las cabezas de decision permiten enrutar llamadas a APIs o acciones en agentes con formato controlado.
- Prototipado rapido de investigacion en grounding: al ser Apache-2.0 y con checkpoint verificable (SHA256SUMS), es util para reproducir experimentos de grounding espacial y temporal en un unico equipo.
- Despliegue con vLLM en clusters heterogeneos: la build NVFP4 cubre Blackwell y la gemela MXFP4 permite ejecutar el mismo modelo en Hopper/Ampere Marlin o AMD ROCm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento numericos que aparecen son de cuantizacion, no de tareas:

| Metrica | Valor |
|---|---|
| Tamano checkpoint BF16 (referencia) | 8,47 GiB (9,09 GB) |
| Tamano checkpoint NVFP4 | 5,44 GiB (5,84 GB) |
| Reduccion de VRAM vs BF16 | -35,8 % |
| SQNR medio de pesos lineales | 20,451 dB |
| SQNR minimo | 20,43 dB |
| RMSE aproximado | 9,49 % |
| Matrices cuantizadas | 96 |
| Tensores totales | 940 (2 shards) |
| Modulos preservados en BF16 | 4,25 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 5,44 GiB (5,84 GB); con overhead de activaciones y KV cache se apunta a una GPU de 8 GB de consumo, aunque el contexto largo o batch mayor elevara el uso por encima de 8 GB.
- GPUs recomendadas: NVIDIA Blackwell (RTX 50-series, PRO 6000, B200) para NVFP4 nativo; para Hopper/Ampere se recomienda la build gemela MXFP4 (compatible con Marlin) o AMD ROCm.
- Cabe en GPU de consumo: si, en una GPU de 8 GB (tier objetivo declarado por el autor) con cuantizacion NVFP4; el modelo BF16 requiere una GPU de 12-16 GB.
- Opciones de despliegue: vLLM es la libreria indicada (library_name: vllm) y el formato compressed-tensors; la informacion no confirma soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano de pesos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IteraCompute/SenseNova-Decision-4B-NVFP4 (este repo) | 4B (base) | 5,44 GiB | no disponible | SQNR 20,451 dB; benchmarks de tarea no disponibles | Apache-2.0 | Hugging Face (46 descargas, 1 like) |
| sensenova/SenseNova-Decision-4B (BF16) | 4B (base) | 8,47 GiB | no disponible | Referencia de cuantizacion | Apache-2.0 | Hugging Face |
| IteraCompute/SenseNova-Decision-4B-MXFP4 | 4B (base) | ~3,9 GiB | no disponible | SQNR medido en su repo | Apache-2.0 | Hugging Face |

No se dispone de comparacion con otros modelos de decision/grounding de tamano similar en la informacion proporcionada; los unicos comparables directos son las variantes BF16 y MXFP4 del mismo modelo base.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce error numerico (SQNR medio 20,451 dB, RMSE cercano al 9,49 % en proyecciones lineales); las tareas de grounding y decision pueden mostrar pequenas diferencias frente al BF16, especialmente si se reduce aun mas la precision.
- La proteccion BF16 de cabezas, torre de vision y gates DeltaNet mitiga la degradacion, pero no la elimina por completo; conviene validar en el dominio concreto antes de produccion.
- El modelo solo soporta ingles y chino; no hay evidencia de rendimiento en castellano u otros idiomas.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K o equivalentes de grounding), por lo que no hay evidencia publica de calidad relativa frente a otros modelos.
- NVFP4 esta optimizado para GPU NVIDIA Blackwell; en Hopper, Ampere o AMD puede requerir la build MXFP4 o kernels compatibles.
- La longitud de contexto no esta documentada en la informacion disponible; no debe asumirse una ventana concreta para entradas de video largas.
- Riesgo de alucinacion y sesgos: no hay informacion disponible sobre evaluaciones de seguridad, sesgos o alineacion del modelo base o de esta build.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe conservar avisos de licencia y atribucion; verificar requisitos de dependencias (Qwen3.5, compressed-tensors, vLLM).
- El recuento de parametros no esta verificado; no se debe inferir tamano de pesos o VRAM mas alla de las cifras declaradas por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/SenseNova-Decision-4B-NVFP4
- Modelo base BF16: https://huggingface.co/sensenova/SenseNova-Decision-4B
- Build gemela MXFP4: https://huggingface.co/IteraCompute/SenseNova-Decision-4B-MXFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-mxfp4-and-fp8-open-weight-quantizations-171-models-6b17b7402d966c3919ccd775
- Sitio de IteraCompute (modelos): https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
