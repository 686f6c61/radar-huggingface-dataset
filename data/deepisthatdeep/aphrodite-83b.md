# deepisthatdeep/Aphrodite-83B

## Resumen

Aphrodite 83B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el usuario deepisthatdeep, derivado del modelo base Qwen/Qwen4-35B-A3B mediante un proceso de entrenamiento continuado (CPT), ajuste supervisado (SFT), RLVR, SimPO y tecnicas de ortogonalizacion quirurgica de rango 1 con vectores de control. El modelo cuenta con 82.724.024.153 parametros totales en BF16, de los cuales aproximadamente 3B estan activos por token, distribuidos en 256 expertos con 8 activos por capa a lo largo de 40 capas.

La innovacion principal reside en la arquitectura Dual-PLE (Per-Layer Embeddings), con capas PLE en las posiciones 2 y 18, que concentran 42,30B de parametros (21,80B en la capa 1 y 20,50B en la capa 17). El tronco principal y el modulo MTP suman 37,94B, mientras que los embeddings y el lm_head aportan 2,03B adicionales. Incluye una torre de vision de 0,45B de parametros, lo que sugiere capacidades multimodales.

El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors (37 shards, 1.603 tensores) y GGUF, con un tamano de repositorio de 165,7 GB. Incluye artefactos adicionales como vectores de control para refusal y precision, y un paquete de calibracion de 512 muestras. Fue publicado el 10 de diciembre de 2026 y, en el momento de la consulta, registra 0 descargas y 1 like.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (model_type: qwen4_moe), MoE con Dual-PLE |
| Parametros totales | 82.724.024.153 (~82,72B) |
| Parametros activos | ~3B por token (256 expertos, 8 activos por token, 40 capas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos completos); GGUF disponible en el repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (37 shards, 1.603 tensores) y GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de tipo Mixture of Experts con 40 capas y 256 expertos, de los cuales 8 se activan por token, resultando en aproximadamente 3B parametros activos sobre un total de 82,72B. La caracteristica estructural mas destacada es la Dual-PLE (Per-Layer Embeddings) con `ple_layer_ids = [2, 18]`, que anade 42,30B de parametros en dos capas especificas (21,80B en la capa 1 y 20,50B en la capa 17). El desglose de parametros incluye 37,94B para el tronco y el modulo MTP (Multi-Token Prediction), 2,03B para embeddings y lm_head, y 0,45B para una torre de vision, lo que indica soporte multimodal.

El entrenamiento se realizo en varias fases: CPT (Continued Pre-Training), SFT (Supervised Fine-Tuning), RLVR (Reinforcement Learning with Verifiable Rewards), SimPO (Simple Preference Optimization) y una etapa de ortogonalizacion quirurgica de rango 1 combinada con vectores de control. Esta ultima etapa busca modificar comportamientos especificos (como la tasa de rechazo de peticiones) sin degradar las capacidades generales del modelo. El repositorio incluye dos vectores de control en formato GGUF v3 de 30 capas (`aphrodite_v3_cvec_refusal.gguf` y `aphrodite_v3_cvec_precision.gguf`) y un informe de compuerta de rechazo (`zero_refusal_gate_report.json`) que reporta 1/200 rechazos (0,50%), es decir, un 99,5% de cumplimiento. Tambien se incluye un paquete de calibracion de 512 muestras (`aphrodite_v3_calib.jsonl`).

## Capacidades

- Generacion de texto y razonamiento multi-paso, con un modo de entrenamiento que incluye RLVR y SimPO para alineacion con preferencias.
- Procesamiento de codigo y matematicas, aunque no se especifican benchmarks concretos en la informacion disponible.
- Capacidades de vision gracias a la torre de vision de 0,45B de parametros integrada en la arquitectura.
- Soporte de tool calling y function calling: no confirmado explicitamente en la model card, pero la arquitectura MoE y el formato de chat de la familia Qwen suelen incluirlo; se indica como no disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card no especifica idiomas soportados.
- Modo de razonamiento extendido (thinking mode): no confirmado en la informacion disponible.
- Vectores de control para modificar la tasa de rechazo (refusal) y la precision, con un 99,5% de cumplimiento reportado en la compuerta de rechazo.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para autocompletar, revisar y refactorizar codigo, aprovechando su entrenamiento en SFT y RLVR y su capacidad de razonamiento multi-paso, aunque no se han publicado benchmarks especificos de HumanEval o MBPP.
- Atencion al cliente automatizada: con 82,72B de parametros totales y solo ~3B activos por token, el modelo ofrece un coste de inferencia relativamente bajo por token generado, adecuado para conversaciones multi-turno en entornos de alta concurrencia, siempre que se confirme la longitud de contexto (no disponible).
- Analisis de documentos con imagenes: la torre de vision de 0,45B permite procesar capturas, diagramas o documentos escaneados combinados con texto, util para extraccion de informacion en flujos de trabajo empresariales.
- Generacion aumentada por recuperacion (RAG): el modelo puede emplearse como generador en pipelines RAG para responder preguntas sobre documentacion tecnica o bases de conocimiento internas, con la ventaja de su bajo numero de parametros activos.
- Moderacion y control de contenido: los vectores de control incluidos (`cvec_refusal` y `cvec_precision`) permiten ajustar la tasa de rechazo de peticiones (reportada en 0,50% en la compuerta de rechazo), lo que facilita desplegar el modelo con politicas de seguridad personalizadas sin reentrenar.
- Asistente de investigacion y sintesis: el modelo puede resumir articulos cientificos, generar hipotesis o sintetizar informacion de multiples fuentes, aprovechando su entrenamiento en CPT y SFT, aunque la ausencia de benchmarks publicos hace recomendable una evaluacion previa en el dominio concreto.
- Despliegue en entornos con recursos limitados: gracias a la cuantizacion GGUF incluida en el repositorio, el modelo puede ejecutarse en hardware consumer o en servidores con GPUs de gama media, aunque el tamano total de 82,72B en BF16 (165,7 GB) requiere cuantizacion agresiva para caber en VRAM limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta el informe de compuerta de rechazo (`zero_refusal_gate_report.json`) con 1/200 rechazos (0,50%) y un 99,5% de cumplimiento, que no constituye un benchmark de capacidad general.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 165,7 GB (tamano del repositorio), lo que requiere multiples GPUs de alta gama (por ejemplo, 2x A100 80GB o 2x H100 80GB) o una H200 de 141GB con cuantizacion parcial.
- VRAM estimada con cuantizacion GGUF: no disponible con precision; para un modelo de 82,72B, una cuantizacion Q4_K_M rondaria los 45-50 GB, lo que permitiria ejecutarlo en una sola GPU de 48GB (A6000, L40S) o en configuraciones multi-GPU consumer.
- GPUs recomendadas: A100 80GB, H100 80GB, H200 141GB para BF16; RTX 4090 (24GB) solo con cuantizaciones muy agresivas (Q2/Q3) o en configuracion multi-GPU.
- Cabe en GPU consumer: parcialmente; con cuantizacion GGUF agresiva (Q2_K o Q3_K) podria caber en una RTX 4090 de 24GB, aunque con perdida de calidad y posible offloading a CPU.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para safetensors en BF16 (sujeto a soporte de la arquitectura `qwen4_moe`, no confirmado); el tag `aphrodite` sugiere compatibilidad con el motor Aphrodite.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aphrodite 83B | 82,72B | ~3B | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen4-35B-A3B (base) | 35B (aproximado, segun nombre) | 3B (segun nombre) | no disponible | no disponible | Hugging Face |
| Alternativas MoE de ~80B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con modelos alternativos de la misma categoria en terminos de rendimiento o benchmarks. El modelo base Qwen/Qwen4-35B-A3B es la referencia directa, pero no se han proporcionado sus especificaciones completas ni resultados de evaluacion.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al derivar de Qwen4, podria heredar sesgos del modelo base, pero no se especifica.
- Riesgo de alucinacion: no cuantificado; la ausencia de benchmarks de fidelidad o veracidad impide estimar su tasa de alucinacion en produccion.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible, lo que impide garantizar su idoneidad para tareas de contexto largo; los idiomas soportados tampoco se especifican.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, pero se recomienda verificar la licencia del modelo base Qwen4-35B-A3B, que no se detalla en la informacion proporcionada.
- Caveat importante para produccion: el modelo tiene 0 descargas y 1 like, y fue creado el 10 de diciembre de 2026, por lo que no cuenta con validacion independiente de la comunidad; se recomienda una evaluacion exhaustiva antes de desplegarlo.
- La arquitectura `qwen4_moe` y el soporte de Dual-PLE pueden no estar implementados en todos los motores de inferencia (vLLM, TGI), lo que limita las opciones de despliegue a aquellas que soporten explicitamente esta arquitectura.
- El proceso de ortogonalizacion quirurgica y los vectores de control son tecnicas poco documentadas fuera de la model card; su efecto sobre el comportamiento general del modelo no ha sido validado de forma independiente.
- El tag `dual-ple` y la presencia de una torre de vision sugieren complejidad adicional en el grafo de computo, lo que puede incrementar la latencia y la memoria necesaria en comparacion con un MoE estandar de parametros activos similares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deepisthatdeep/Aphrodite-83B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
