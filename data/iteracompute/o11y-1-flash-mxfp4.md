# IteraCompute/o11y-1-flash-MXFP4

## Resumen

o11y-1-flash-MXFP4 es una cuantizacion en OCP MXFP4 del modelo multimodal grafanalabs/o11y-1-flash, un VLM de 27.000 millones de parametros orientado a observabilidad, SRE y DevOps, publicado por IteraCompute bajo licencia Apache-2.0. El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration con 64 capas hibridas (48 Gated DeltaNet y 16 de atencion completa), 333 tensores de vision y 15 tensores de decodificacion especulativa (mtp), y esta disenado para tareas de image-text-to-text sobre paneles de Grafana, trazas y metricas.

La contribucion de esta variante es reducir el peso de 51,75 GiB en BF16 a 18,47 GiB (-64,3 %) mediante cuantizacion de 400 proyecciones lineales con OCP MXFP4 (group_size=32, escalas E8M0 seleccionadas por busqueda MSE de 3 candidatos), manteniendo en BF16 nativo todos los subsistemas sensibles: los 333 tensores del encoder de vision, los 48 gates de estado de Gated DeltaNet, los 15 tensores mtp, los embeddings de 248.000 entradas, lm_head, QK-Norms y todas las RMSNorms.

El resultado permite desplegar el modelo en una unica GPU de 24 GB (Blackwell, Marlin en Hopper/Ampere o AMD ROCm) con una fidelidad media de 18,957 dB de SQNR (minimo 18,25 dB), lo que lo hace relevante para equipos de plataforma que quieren ejecutar inferencia multimodal de observabilidad en hardware consumer o de gama media sin renunciar a la precision del encoder visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration hibrida: 64 capas (48 Gated DeltaNet + 16 Full-Attention), encoder de vision multimodal y modulo MTP de decodificacion especulativa |
| Parametros totales | 27.000 millones (modelo base); recuento no verificado en el repo cuantizado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (group_size=32, escalas E8M0, busqueda MSE de 3 candidatos) en 400 proyecciones; BF16/FP32 nativo en modulos sensibles; build hermana NVFP4 (group_size=16, escalas FP8-E4M3) |
| Idiomas soportados | en, zh, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (5 shards, 1.599 tensores), compatible con vLLM y compressed-tensors |

## Arquitectura y entrenamiento

El modelo base combina atencion lineal mediante Gated DeltaNet (48 capas) con atencion completa (16 capas), una topologia hibrida pensada para reducir el coste computacional en contextos largos manteniendo capacidad de recuperacion de informacion. El encoder de vision consta de 333 tensores y el modulo mtp de 15 tensores permite decodificacion especulativa para acelerar la generacion. El checkpoint cuantizado ocupa 18,47 GiB repartidos en 12,04 GiB de proyecciones cuantizadas y 6,43 GiB de modulos preservados en BF16/FP32.

La cuantizacion se realizo de forma reproducible en streaming desde el commit fa9d1604b16a9f6bbbca0604132d75925a3a186c del repositorio base, con validacion estructural previa mediante scripts/validate_artifact.py, sumas SHA256 exactas y un fichero quantization-run.json con los parametros de la ejecucion. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si el modelo base empleo RLHF o DPO.

## Capacidades

- Generacion de texto multimodal image-text-to-text: interpretacion de paneles de Grafana, graficas de metricas, trazas y capturas de dashboards.
- Razonamiento tecnico orientado a observabilidad, SRE y DevOps (analisis de incidentes, correlacion de metricas, interpretacion de alertas).
- Decodificacion especulativa nativa mediante el modulo mtp, con los tensores correspondientes preservados en BF16.
- Soporte multilingue con enfasis en ingles y chino.
- Compatibilidad con el ecosistema vLLM y compressed-tensors para despliegue en servidor.
- Compatibilidad de inferencia en NVIDIA Blackwell, Hopper/Ampere via Marlin y AMD ROCm.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de pensamiento con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis automatizado de dashboards de Grafana: el modelo recibe una captura del panel junto con la pregunta del operador y devuelve una explicacion de la anomalia; el encoder de vision preservado en BF16 permite inspeccionar graficas y ejes sin perdida de fidelidad.
- Triaje de incidentes en guardias SRE: se alimenta al modelo con trazas, logs resumidos y metricas y se le pide una hipotesis de causa raiz; la arquitectura hibrida con 48 capas Gated DeltaNet reduce el coste en ventanas largas de telemetria.
- Asistente de consulta sobre documentacion operativa: integrado en una herramienta interna de chat para responder preguntas sobre runbooks y procedimientos en ingles y chino.
- Generacion de consultas y alertas: el modelo puede redactar consultas PromQL o reglas de alerta a partir de una descripcion en lenguaje natural, util en pipelines de plataforma.
- Revision de configuraciones de infraestructura: analisis de manifiestos de Kubernetes o ficheros de configuracion de monitorizacion para detectar problemas comunes.
- Despliegue en entornos de borde o laboratorio con una sola GPU de 24 GB: al ocupar 18,47 GiB, el modelo cabe en una RTX 4090, L4, RTX 5090 o GPU AMD con ROCm, lo que permite prototipar asistentes de observabilidad sin acceso a A100/H100.
- Servicio de resumen de postmortems: a partir de transcripciones y metricas de un incidente, generar un borrador estructurado de postmortem.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento publicados son metricas de fidelidad de cuantizacion:

| Metrica | o11y-1-flash-MXFP4 | o11y-1-flash-NVFP4 | o11y-1-flash (BF16) |
|---|---|---|---|
| Tamano safetensors | 18,47 GiB (19,83 GB) | 19,18 GiB (20,59 GB) | 51,75 GiB (55,56 GB) |
| Ahorro vs BF16 | -64,3 % | -62,9 % | referencia |
| SQNR lineal medio | 18,957 dB | 20,461 dB | referencia |
| SQNR minimo | 18,25 dB | no disponible | no disponible |
| RMSE aproximado | 11,28 % | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: 18,47 GiB solo de pesos; con overhead de KV cache y activaciones se recomienda una GPU de 24 GB o superior.
- GPU recomendadas: una unica GPU de 24 GB en NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200), NVIDIA Hopper/Ampere mediante kernels Marlin, o AMD con ROCm.
- Cabe en GPU consumer: si, en RTX 5090 (32 GB) y RTX 4090 (24 GB), asi como en L4 (24 GB).
- Opciones de despliegue: vLLM (libreria declarada en el repo) con compressed-tensors; el modelo base en BF16 requiere 1x 80 GB A100/H100 o 2x 32-48 GB.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/o11y-1-flash-MXFP4 | 27B (base) | no disponible | MXFP4 + BF16 selectivo, 18,47 GiB | Apache-2.0 | Hugging Face, vLLM |
| IteraCompute/o11y-1-flash-NVFP4 | 27B (base) | no disponible | NVFP4 + BF16 selectivo, 19,18 GiB | Apache-2.0 | Hugging Face, vLLM |
| grafanalabs/o11y-1-flash | 27B | no disponible | BF16, 51,75 GiB | Apache-2.0 | Hugging Face |

La diferencia principal entre las tres variantes es el compromiso entre fidelidad y portabilidad: NVFP4 ofrece mayor SQNR (20,461 dB) pero requiere NVIDIA Blackwell para aprovechar sus escalas FP8-E4M3; MXFP4 sacrifica aproximadamente 1,5 dB de SQNR a cambio de compatibilidad con Marlin en Hopper/Ampere y con AMD ROCm, ademas de un ahorro adicional de 0,71 GiB.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo no publica analisis de sesgos.
- Riesgo de alucinacion: inherente a los modelos generativos; en tareas de observabilidad conviene verificar las hipotesis de causa raiz contra las metricas reales.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; los idiomas declarados son ingles, chino y multilingue, sin garantia de calidad en castellano.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base grafanalabs/o11y-1-flash debe verificarse en su propia model card antes de produccion.
- Caveats de cuantizacion: la perdida de fidelidad de 18,957 dB de SQNR medio (minimo 18,25 dB) puede degradar tareas sensibles a precision numerica; el encoder de vision y los modulos mtp se preservan en BF16 precisamente para mitigar este efecto.
- El recuento de parametros no ha sido verificado en el repositorio cuantizado; no debe inferirse el tamano ni la VRAM a partir de el.
- El modelo esta orientado a un dominio vertical (observabilidad/SRE) y no se han publicado evaluaciones generales que permitan compararlo con LLM de proposito general del mismo tamano.
- El repositorio tiene un numero muy bajo de descargas (32) y ningun like en el momento de la consulta, lo que sugiere un uso limitado y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/o11y-1-flash-MXFP4
- Modelo base: https://huggingface.co/grafanalabs/o11y-1-flash
- Build hermana NVFP4: https://huggingface.co/IteraCompute/o11y-1-flash-NVFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Pagina de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
