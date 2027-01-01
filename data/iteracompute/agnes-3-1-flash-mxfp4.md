# IteraCompute/Agnes-3.1-Flash-MXFP4

## Resumen

Agnes-3.1-Flash-MXFP4 es una version cuantizada del modelo multimodal Agnes-3.1-Flash, publicada por IteraCompute sobre el checkpoint original de Agnes-AI. El modelo base es un MoE disperso de 42.000 millones de parametros totales con 4.400 millones activos, acompanado de una tabla PLE (parameter lookup embedding) de 20.000 millones de parametros alojada en RAM y un modulo MTP (multi-token prediction) de 0.900 millones, con ventana de contexto de 1 millon de tokens y licencia Apache 2.0.

La aportacion de esta variante es la compresion: pasa de 118.51 GiB en BF16 a 44.46 GiB (25.38 GiB en GPU y 19.07 GiB de tabla PLE en FP8-E4M3 alojada en RAM del host), una reduccion del 62.5 %, mediante cuantizacion OCP MXFP4 (W4A16, grupo 32, exponentes compartidos E8M0) en 24.732 matrices MoE y LLM. Vision, MTP, routers MoE, expertos compartidos, embeddings, `lm_head` y normas se mantienen en BF16 nativo.

Es relevante porque reduce el minimo de hardware de 2 GPU de 80 GB a una sola GPU de 32 GB Blackwell o AMD ROCm, o una de 48 GB, con offload de la PLE a RAM del host. La calidad de reconstruccion medida es de 18.526 dB de SQNR medio (minimo 16.57 dB, RMSE equivalente del 11.85 %) frente al checkpoint BF16 fijado en `1dee682a`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso multimodal (familia `agnes_moe` / `Qwen4MoeForConditionalGeneration`), con PLE y MTP |
| Parametros totales | 42B (mas 20B de PLE en RAM de host y 0.9B de MTP) |
| Parametros activos | 4.4B |
| Longitud de contexto | 1M tokens (hasta 1.048.576; el ejemplo de despliegue usa 8192 por defecto) |
| Tipos de cuantizacion | OCP MXFP4 W4A16 (grupo 32, exponentes compartidos E8M0) para matrices MoE/LLM; FP8-E4M3 para la tabla PLE; BF16 nativo para modulos protegidos |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, 44.46 GiB totales), `compressed-tensors`, con `vllm_plugin/`, `tokenizer-compat/` y `tiktoken.model` incluidos |

## Arquitectura y entrenamiento

El modelo base es un MoE disperso de 42B parametros totales y 4.4B activos con arquitectura multimodal de tipo image-text-to-text. Incorpora tres componentes diferenciales: una tabla PLE de 20B parametros pensada para residir en memoria del host (en esta variante comprimida a FP8-E4M3, 19.07 GiB), un modulo MTP de 0.9B para prediccion multi-token, y mecanismos de atencion dispersa con indexadores, conexiones hiperbolicas (*hyper-connections*), routers MoE con expertos compartidos y compuertas de estado DeltaNet. La nomenclatura de tags apunta a una base derivada de la familia Qwen4 MoE.

La cuantizacion aplicada por IteraCompute se limita a las matrices lineales de MoE y del LLM (24.732 matrices, 19.89 GiB empaquetados) en OCP MXFP4 con bloque de grupo 32, mientras que vision (`model.visual.*`), MTP (`mtp.*`), hiper-conexiones, indexadores de atencion, routers, expertos compartidos, compuertas DeltaNet, embeddings, `lm_head` y normas permanecen en BF16 nativo (24.57 GiB). La validacion incluida cubre divisibilidad por grupo 32, formas de escala E8M0, escala global escalar para la PLE en FP8-E4M3, ausencia de valores NaN/Inf y comprobacion SHA256 de todas las shards. No se dispone de datos sobre corpus de entrenamiento, numero de tokens, composicion del dataset ni etapas de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto, razonamiento y modo de pensamiento (*thinking*) segun los tags de la model card.
- Generacion de codigo y tareas de programacion agentica (tags `coding`, `agentic`).
- Vision y entrada imagen-texto (pipeline `image-text-to-text`, modulo `model.visual.*`).
- Procesamiento de contexto largo, hasta 1 millon de tokens.
- Soporte multilingue para ingles y chino.
- Prediccion multi-token (MTP) para decodificacion especulativa interna.
- Compatibilidad con `vLLM` mediante plugin incluido (`vllm_plugin/`) y con `SGLang` segun el autor.
- Soporte de tool calling: no confirmado explicitamente en la model card; no disponible.
- Soporte de audio u otras modalidades: no disponible.

## Casos de uso

- Analisis de documentos extensos: con 1M tokens de contexto, el modelo puede procesar informes financieros, expedientes legales o repositorios completos en una sola pasada sin chunking, util para resumen y busqueda semantica.
- Revisión de codigo a escala de repositorio: el contexto de 1M y los tags de codigo permiten auditar pull requests extensos o razonar sobre dependencias entre modulos.
- Asistente multimodal de escritorio: diseno compatible con aplicaciones tipo IteraBot, donde el modelo responde sobre capturas de pantalla y documentos con tool calling al sistema local.
- Servicio de inferencia en una sola GPU de 32 GB: la reduccion a 25.38 GiB en GPU con PLE en RAM permite desplegar el modelo en Blackwell de gama de consumo o profesional (RTX 5090, RTX Pro) o ROCm.
- Agentes de navegacion y automatizacion multi-paso: el modelo soporta razonamiento agentico y decodificacion especulativa (MTP) que reduce latencia en cadenas de varias herramientas.
- Atencion al cliente en ingles y chino: el bilingue suficientemente soportado habilita despliegues combinados de soporte para mercados asiaticos sin añadir modelos adicionales.
- Generacion asistida de codigo en CI/CD: integrado via vLLM expuesto como API OpenAI-compatible, puede servir de revisora automatica en pipelines de integracion continua.
- Investigacion de cuantizacion: como referencia reproducible para estudios comparativos MXFP4 frente a NVFP4, dado el telemetrado SQNR documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor esta vacio (`results: []`) y la unica metrica declarada es tecnicamente una metrica de reconstruccion, no de rendimiento extremo a extremo:

| Metrica | Valor |
|---|---|
| SQNR medio de reconstruccion de pesos | 18.526 dB (medido en 1.911 tensores de salida) |
| SQNR minimo | 16.57 dB |
| RMSE equivalente | 11.85 % |
| Reduccion de tamano total | 62.5 % (118.51 GiB a 44.46 GiB) |
| Reduccion peso en GPU | de ~80.4 GiB a 25.38 GiB |
| Pesos en BF16 protegidos | 24.57 GiB |

El propio autor advierte que la evaluacion de calidad agentica, multimodal, de razonamiento y de contexto largo debe validarse en el runtime objetivo antes de produccion.

## Requisitos de hardware

- VRAM minima: 32 GB de GPU (1x Blackwell o AMD ROCm) con offload de PLE a RAM del host; tambien compatible con una unica GPU de 48 GB.
- Requisito de RAM del host: al menos ~19.07 GiB adicionales para la tabla PLE en FP8-E4M3, mas margen del sistema operativo y del runtime (recomendado 32-48 GiB para comodidad y caché).
- GPU recomendadas: NVIDIA Blackwell (RTX 5090, RTX Pro 6000, B200), AMD ROCm con 32 GB o mas, o cualquier GPU de 48 GB (A6000, L40, RX 7900 XTX) con margen. El checkpoint BF16 exige 2x 80 GB.
- En GPU de consumo: si cabe en RTX 5090 / RTX Pro 6000 (32 GB y superiores con PLE en RAM); no cabe en RTX 4090 de 24 GB sin cuantizacion adicional o offload parcial de capas.
- Despliegue: vLLM >= 0.36 nightly con plugin `vllm_plugin/` incluido y `--trust-remote-code`; SGLang citado por el autor. Para llama.cpp / GGUF no esta documentada la conversion.
- Latencia y throughput: no disponibles. El MTP de 0.9B sugiere mejora de latencia por decodificacion especulativa, pero no hay cifras publicadas.
- Ejemplo de despliegue: `vllm serve` con `--max-model-len 8192`, `--served-model-name agnes-3.1-flash-mxfp4`, `--host 127.0.0.1 --port 8000`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | GPU minima | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Agnes-3.1-Flash-MXFP4 (este) | 42B-A4.4B (PLE 20B) | 1M | MXFP4 W4A16 + FP8 PLE | 1x 32 GB (PLE en RAM) | Apache 2.0 | HF, actualizado 2026-12-31 |
| Agnes-3.1-Flash (BF16 upstream) | 42B-A4.4B (PLE 20B) | 1M | BF16 | 2x 80 GB | Apache 2.0 | HF, Agnes-AI |
| Agnes-3.1-Flash-NVFP4 (iteracion paralela) | 42B-A4.4B (PLE 20B) | 1M | NVFP4 grupo 16 + doble escala | 1x 32 GB Blackwell | Apache 2.0 | HF, IteraCompute |
| Otros MoE cuantizados en MXFP4 del ecosistema `compressed-tensors` | no disponible | no disponible | MXFP4 | no disponible | no disponible | no disponible |

No hay datos de benchmark publicados que permitan comparar calidad frente a las variantes NVFP4 o el checkpoint BF16; el autor solo aporta SQNR de reconstruccion, que no es comparable con metricas de tarea. La ventaja declarada de la variante NVFP4 es una precision dual-escala de grupo 16 en Blackwell, mientras que MXFP4 utiliza grupo 32 con escalas E8M0 compartidas, ligeramente menos precisa pero de formato abierto OCP.

## Limitaciones y advertencias

- Sesgo y alucinacion: no hay documentacion sobre sesgos, filtrado de seguridad ni tasas de alucinacion en la informacion proporcionada; al derivar de un checkpoint upstream, se esperan los sesgos tipicos del pipeline de Agnes-AI.
- Cobertura limitada de idiomas: solo ingles y chino; el rendimiento en castellano no esta garantizado y debe validarse empiricamente.
- Precision reducida: la cuantizacion MXFP4 de grupo 32 introduce un error de reconstruccion medio de SQNR 18.526 dB (RMSE ~11.85 %) con minimo de 16.57 dB; tareas sensibles a precision (matematicas simbolicas, codigo de bajo nivel) pueden degradarse frente a BF16.
- Evaluacion no verificada: la model card declara explícitamente que faltan validaciones end-to-end agentic, multimodal, de razonamiento y long-context; no afirmesy de calidad no son extrapolables del SQNR.
- El MTP (0.9B) permanece en BF16, por lo que el ahorro de VRAM no lleva asociado un ahorro de latencia garantizado.
- Requiere offload a RAM del host para la tabla PLE: deploys con RAM escasa o con intercambio a disco pueden caer significativamente en rendimiento de tokens por segundo.
- Requiere `vLLM >= 0.36 nightly`, `--trust-remote-code` y el plugin incluido; la compatibilidad con stacks estable (transformers, TGI, SGLang) no esta confirmada.
- Restricciones de licencia: Apache 2.0 permite uso comercial y redistribucion; se debe conservar la atribucion de Agnes-AI y de IteraCompute.
- Checkpoint recien publicado (0 descargas y 0 likes en la fecha de creacion); el soporte y mantenimiento futuro no estan garantizados.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/IteraCompute/Agnes-3.1-Flash-MXFP4
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- Edicion NVFP4: https://huggingface.co/IteraCompute/Agnes-3.1-Flash-NVFP4
- Organizacion en Hugging Face: https://huggingface.co/IteraCompute
- Sitio de IteraCompute: https://iteracompute.com/
- Pagina de modelos: https://iteracompute.com/models/
- Harness / IteraBot: https://iteracompute.com/harness/
- Prueba gratuita de API: https://iteracompute.com/free/
- Aplicacion Windows: https://apps.microsoft.com/detail/9MT45W3LQC6N
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Subprocesadores: https://platform.iteracompute.com/subprocessors/
- Verificacion de integridad: `SHA256SUMS` incluido en el repositorio del modelo (no hay URL publica directa).
