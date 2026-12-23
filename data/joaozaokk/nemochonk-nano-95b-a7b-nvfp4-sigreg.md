# JoaoZaokk/NemoChonk-Nano-95B-A7B-NVFP4-SIGReg

## Resumen

NemoChonk-Nano-95B-A7B-NVFP4-SIGReg es una version comprimida y cuantizada del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un transformer de arquitectura Mixture of Experts (MoE) de Mistral con 95.000 millones de parametros nominales y unos 7.000 millones activos por token (de ahi el sufijo A7B). El autor, JoaoZaokk, aplica una compresion de precision mixta sobre el tronco no-experto en BF16/F32, el codificador de vision Pixtral, el `lm_head` sin atar y los embeddings, manteniendo intactos los 59.392 tensores de expertos enrutados MXFP4 oficiales de Mistral.

La innovacion principal es la combinacion de cuantizacion NVFP4 con grupo de 16, transformada de Walsh-Hadamard H128 y un proceso de Quantization-Aware Training (QAT) progresivo de 40 bloques basado en LeJEPA SIGReg con LSQ+, ejecutado en 13,4 minutos sobre una unica A100-SXM4-80GB. El resultado reduce el peso en disco de 63,284 GB a 54,614 GB (un 8,670 GB menos), con un suelo estricto de {16, 8, 4} bits y sin cuantizacion ternaria ni de 3 bits.

Es relevante porque demuestra que es posible comprimir un MoE de gran tamano manteniendo paridad estadistica en evaluaciones generativas (GSM8K, HumanEval, MMLU) con una perdida de KLD de solo 0,021793 frente al modelo oficial, lo que abre la puerta a desplegar modelos de 95B en hardware mas modesto sin degradacion apreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con vision encoder Pixtral y capas MTP |
| Parametros totales | 54.530.042.879 (metadatos del Hub); 95B nominales segun el nombre del modelo |
| Parametros activos | Aproximadamente 7B (sufijo A7B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (g=16, H_128), FP8_E4M3, INT8 per-row, MXFP4 oficial en expertos enrutados |
| Idiomas soportados | No disponibles (evaluado en EN, code, math/reasoning y PT-BR) |
| Licencia | mistral-5-ecosystem-open-weight (other) |
| Formato de pesos | safetensors (4 shards + index.json), PyTorch |

## Arquitectura y entrenamiento

El modelo parte del checkpoint oficial `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un MoE con expertos enrutados y capas MTP (multi-token prediction). La compresion se aplica en capas: los 59.392 tensores de expertos enrutados MXFP4 oficiales (49,627 GB) se dejan intactos; las proyecciones densas por capa se cuantizan de forma diferenciada (28 `routed_expert_up_proj` en FP8_E4M3 y 28 `routed_expert_down_proj` en NVFP4 con Hadamard de bloque 128 y grupo 16); y el tronco no-experto en BF16/F32 (13,657 GB) se comprime a 4,987 GB mediante Walsh-Hadamard H128, NVFP4 (g=16) y QAT progresivo de 40 bloques con LeJEPA SIGReg + LSQ+.

La asignacion final por capa es: 412 capas NVFP4 (199 de texto, 213 de vision Pixtral), 125 capas FP8_E4M3 (113 de texto sensibles guiadas por datos y 12 de MTP), 2 capas INT8 per-row (embeddings y `lm_head` sin atar), 59.392 expertos MXFP4 intactos y 818 tensores de normas, convoluciones y routers sin cuantizar. El codificador de vision Pixtral pasa de 3,339 GB a 0,956 GB, con una reduccion de curtosis de pesos del 97,1% y una SNR media de 17,90 dB. La verificacion de recarga bit-exacta sobre `layers.0.attention.wk` da un error maximo absoluto de 0,00000000.

## Capacidades

- Generacion de texto autoregresiva con arquitectura MoE de 95B nominales y ~7B activos.
- Razonamiento y matematicas, con evaluacion en GSM8K y GPQA-Diamond.
- Generacion de codigo, evaluada con HumanEval mediante pruebas unitarias.
- Conocimiento general multitema, evaluado en MMLU de 40 asignaturas.
- Capacidad multimodal de vision gracias al codificador Pixtral incluido y comprimido.
- Multilingue parcial: evaluado en ingles, codigo, matematicas/razonamiento y portugues de Brasil (PT-BR).
- Modo de razonamiento configurable mediante `reasoning_effort` (evaluado en nivel "low").
- Soporte de prediccion multi-token (capas MTP).
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con calidad cercana al modelo oficial (paridad en MMLU y GSM8K), aunque la longitud de contexto no esta documentada y debe verificarse antes de produccion.
- Generacion de codigo en produccion: con un 95,83% en HumanEval (23/24) identico al modelo oficial, es adecuado para asistentes de codigo y pipelines de revision automatizada donde el ahorro de 8,67 GB de peso en disco reduce costes de almacenamiento y despliegue.
- Razonamiento matematico y resolucion de problemas: el 96,88% en GSM8K y el 83,33% en GPQA-Diamond (con paridad estadistica McNemar p=0,375 frente al oficial) lo hacen apto para tutoria matematica y sistemas de apoyo a la decision tecnica.
- Procesamiento de documentos con vision: el codificador Pixtral comprimido a 0,956 GB permite extraccion de informacion de imagenes y documentos escaneados sin cargar un modelo de vision separado.
- Despliegue en infraestructura con VRAM limitada: al reducir el peso total a 54,614 GB (51,845 GB en modo solo texto), cabe en configuraciones de una o dos GPU de 80 GB donde el modelo oficial de 63,284 GB no entraba comodamente.
- Evaluacion e investigacion de tecnicas de cuantizacion: el repo incluye `nemochonk_95b_report.json` con metricas crudas, perfilado por capa y logs de KLD/PPL, util para reproducir y comparar metodos de compresion de MoE.
- Aplicaciones en portugues de Brasil: aunque con una ligera caida de 5 puntos porcentuales en la evaluacion PT-BR (95% frente a 100%), sigue siendo viable para tareas de matematica, divisas (BRL), hechos y generacion de JSON en ese idioma.

## Benchmarks y rendimiento

Evaluacion de KLD y PPL retenida con vocabulario completo de 262.144 tokens (N = 12.240 tokens, sin solapamiento de 12-gramas con la calibracion):

| Escalon | Metodo | GB total (texto) | KLD exacta (menor mejor) | PPL retenida (menor mejor) | Acuerdo Top-1 (mayor mejor) |
|---|---|---:|---:|---:|---:|
| 0 | Tronco BF16 oficial + expertos MXFP4 | 63,284 (58,067) | 0,000000 | 4,9282 | 100,00% |
| 1 | PTQ FP8_E4M3 + INT8 embed/lm_head | 56,466 (52,967) | 0,012307 | 4,9377 | 96,11% |
| 2 | PTQ NVFP4 (g=16) sin H128 ni QAT | 54,284 (51,513) | 0,058366 | 5,0955 | 91,44% |
| 3 | PTQ H128 + NVFP4 (g=16) sin QAT | 54,284 (51,513) | 0,063903 | 5,0829 | 91,25% |
| 4 | H128 + NVFP4 (g=16) + QAT SIGReg 40 bloques + LSQ+ | 54,614 (51,845) | 0,021793 (-65,9%) | 4,9694 | 94,41% |

Evaluacion generativa emparejada (N = 140, greedy temp=0,0, `reasoning_effort="low"`):

| Benchmark | N | Arm 1 oficial (63,28 GB) | Arm 2 comprimido (54,61 GB) | Delta |
|---|---:|---:|---:|---:|
| GSM8K | 32 | 96,88% (31/32) | 96,88% (31/32) | 0,00 pp |
| HumanEval (pruebas unitarias) | 24 | 95,83% (23/24) | 95,83% (23/24) | 0,00 pp |
| MMLU (40 asignaturas) | 40 | 97,50% (39/40) | 97,50% (39/40) | 0,00 pp |
| PT-BR (matematicas/BRL/hechos/JSON) | 20 | 100,00% (20/20) | 95,00% (19/20) | -5,00 pp |
| GPQA-Diamond (limite 640 tokens)* | 24 | 66,67% (16/24) | 83,33% (20/24) | +16,66 pp |
| Micro global | 140 | 92,14% (129/140) | 94,29% (132/140) | +2,15 pp |
| Macro global | 140 | 91,38% | 93,71% | +2,33 pp |

*El autor declara que GPQA-Diamond se evaluo con `reasoning_effort="low"` y limite de 640 tokens; de los 4 aciertos extra del modelo comprimido, 3 se deben a que el modelo oficial agoto el limite de tokens. La prueba de McNemar exacta da p = 0,375, lo que indica paridad estadistica, no superioridad.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso en safetensors ocupa 54,614 GB en total y 51,845 GB en modo solo texto; a esto hay que sumar la cache KV y overhead de ejecucion, por lo que se recomienda al menos 64-70 GB de VRAM en FP4/FP8 nativo.
- GPU recomendadas: una A100-SXM4-80GB es suficiente (el propio QAT se ejecuto en una sola A100-SXM4-80GB en 13,4 minutos); para inferencia se recomienda A100/H100 de 80 GB o configuraciones multi-GPU.
- Cabe en consumer GPU: no en tarjetas de 24 GB; seria necesario repartir el modelo entre varias GPU o aplicar cuantizacion adicional no documentada.
- Opciones de despliegue: el repo incluye `nemochonk_sm80.py`, un cargador de referencia en PyTorch + Triton para `sm_80` con dequantizacion MXFP4 a BF16 fusionada y `bmm` por lotes para el MoE. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el autor indica que los benchmarks de throughput en Blackwell nativo (`sm_120`) con kernels NVFP4 estan planificados como trabajo futuro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-NVFP4-SIGReg (este) | 54,53B (metadatos) / 95B nominales, ~7B activos | No disponible | 94,29% micro en 140 tareas; KLD 0,021793 | mistral-5-ecosystem-open-weight | Hugging Face, 53 descargas |
| NemoChonk-Nano-95B-A7B-Preview (base oficial) | 95B nominales, ~7B activos | No disponible | 92,14% micro; KLD 0,000000 (referencia) | mistral-5-ecosystem-open-weight | Hugging Face (Mistral) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye datos de otros modelos comparables de Mistral ni de terceros, por lo que la comparativa se limita al modelo base oficial.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al derivar de un modelo Mistral, hereda los sesgos del checkpoint base.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad; la KLD de 0,021793 frente al oficial indica divergencia distribucional baja pero no nula.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; el soporte multilingue solo se evaluo en ingles, codigo, matematicas y PT-BR, con una caida de 5 pp en este ultimo.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight` es de tipo "other" y debe revisarse el archivo `LICENSE.md` antes de cualquier uso comercial; no es una licencia permisiva estandar.
- Caveats para produccion: los benchmarks generativos se realizaron con N=140 y `reasoning_effort="low"`, lo que limita la significancia estadistica; GPQA-Diamond tiene limite de 640 tokens y la mejora observada se explica por el truncamiento del modelo oficial. No hay benchmarks de throughput en kernels NVFP4 nativos (Blackwell `sm_120`) ni evaluaciones de razonamiento largo sin limite de tokens.
- El cargador de referencia es para `sm_80` (Ampere) con Triton; no se garantiza compatibilidad con otros backends ni se documenta integracion con servidores de inferencia estandar.
- No se usaron compuertas de entrenamiento "Cassandra" en este run de QAT, segun declara el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JoaoZaokk/NemoChonk-Nano-95B-A7B-NVFP4-SIGReg
- Modelo base oficial: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Archivos incluidos en el repo: `model-nvfp4-00001-of-00004.safetensors` a `00004-of-00004.safetensors`, `model.safetensors.index.json`, `nemochonk_sm80.py`, `quantization_config.json`, `nemochonk_95b_report.json`, `params.json`, `tekken.json`, `LICENSE.md`
- Imagen comparativa: `nemochonk_95b_nvfp4_sigreg_swiss.png` (referenciada en la model card)
