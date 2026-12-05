# jbowman512/Qwen3.8-27B-unsycophantic

## Resumen

Qwen3.8-27B-unsycophantic es una variante del modelo Qwen3.8-27B de Alibaba Qwen, modificada por el usuario jbowman512 mediante la herramienta Heretic v2.1.0 para reducir el comportamiento de sicofancia (la tendencia del modelo a dar la razón al usuario aunque este se equivoque). El modelo base es un transformer denso de 27 000 millones de parametros con vision encoder nativo, disenado para tareas de codigo, trabajo profesional, investigacion y agentes de largo horizonte.

La intervencion de Heretic aplica una ablacion de rango arbitrario (ARA) sobre las capas 32 a 50 del modelo, con pesos de preservacion de comportamiento correcto de 0,2280 y de correccion de comportamiento indeseado de 0,0001. Segun la model card, la modificacion elimina por completo las respuestas sicofanticas en el conjunto de evaluacion (0 de 78 frente a 63 de 78 del modelo original) con una divergencia KL de 0,0041, lo que indica un impacto minimo en la distribucion general de salidas.

El modelo conserva las capacidades del Qwen3.8-27B original: contexto nativo de 262 144 tokens extensible a 1 000 000, comprension nativa de imagen y video, control flexible del modo de razonamiento y soporte de decodificacion especulativa mediante cabecera MTP. La licencia Apache 2.0 y la reproducibilidad del proceso lo hacen adecuado para despliegues comerciales que requieran un asistente menos complaciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM denso con vision encoder; layout hibrido Gated DeltaNet + Gated Attention (16 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN))) |
| Parametros totales | 27 356 728 560 (~27,4 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262 144 tokens nativos; extensible hasta 1 000 000 |
| Tipos de cuantizacion | bf16 (original); NVFP4 disponible en repositorio separado (jbowman512/Qwen3.8-27B-unsycophantic-NVFP4) |
| Idiomas soportados | no disponible (la model card no detalla la lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); cabecera MTP en model-mtp.safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8-27B: un transformer causal con 64 capas, dimension oculta de 5120, embedding de 248 320 tokens (con padding) y FFN de dimension intermedia 17 408. La atencion es hibrida: combina capas Gated DeltaNet (atencion lineal con 48 cabezas para V y 16 para QK, dimension de cabeza 128) con capas Gated Attention clasica (24 cabezas Q, 4 cabezas KV, dimension de cabeza 256, RoPE de 64 dimensiones). Incluye un vision encoder nativo y una cabecera de prediccion multi-token (MTP) entrenada con multiples pasos, util para decodificacion especulativa en vLLM.

El entrenamiento original de Qwen3.8-27B comprende fases de preentrenamiento y postentrenamiento (la model card no detalla el numero de tokens ni la composicion del dataset). La modificacion de jbowman512 no reentrena el modelo: aplica una ablacion de rango arbitrario (ARA) sobre las capas 32 a 50 mediante Heretic v2.1.0, con neighbor_count de 15 y pesos de preservacion (0,2280), correccion (0,0001) y sobrecorreccion relativa (0,9142). El proceso es reproducible y los 12 shards de pesos Heretic estan cubiertos por reproduce/SHA256SUMS.txt. La cabecera MTP se anade sin modificar desde el modelo original.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (thinking) activado por defecto, desactivable por peticion y ajustable mediante reasoning_effort.
- Retencion de contexto de razonamiento historico mediante preserve_thinking.
- Comprension nativa de imagenes y videos (diagramas STEM, documentos, videos de hasta una hora).
- Generacion de codigo y tareas de trabajo profesional e investigacion.
- Ejecucion de agentes autonomos con planificacion multi-paso y manejo de retroalimentacion del entorno.
- Soporte de tool calling / function calling mediante harnesses compatibles (transformers, vLLM, SGLang, TokenSpeed).
- Decodificacion especulativa mediante cabecera MTP en vLLM (metodo mtp, 5 tokens especulativos).
- Capacidades multilingues: no detalladas en la informacion disponible.
- Reduccion de sicofancia verificada: 0 de 78 respuestas sicofanticas frente a 63 de 78 del original.

## Casos de uso

- Asistencia tecnica y revision de codigo: el modelo puede revisar parches y senalar errores sin validar automaticamente las suposiciones del desarrollador, gracias a la reduccion de sicofancia y a su contexto de 262 144 tokens para repositorios completos.
- Analisis de documentos largos con imagenes: al ser un modelo vision-language nativo, permite procesar informes con graficos, tablas y figuras junto con el texto en una sola pasada.
- Agentes autonomos de largo horizonte: su planificacion multi-paso y manejo de feedback del entorno lo hacen adecuado para pipelines que encadenan decenas de llamadas a herramientas.
- Evaluacion critica de hipotesis en investigacion: la reduccion de sicofancia evita que el modelo confirme sesgos del investigador, util en revision de literatura y diseno experimental.
- Generacion de codigo en produccion: soporta tool calling e integracion en vLLM/SGLang para pipelines de CI/CD con validacion automatizada.
- Atencion al cliente con contexto largo: gestiona conversaciones multi-turno de hasta 262 000 tokens manteniendo coherencia y sin adular al usuario ante reclamaciones infundadas.
- Analisis de video para formacion o auditoria: procesa videos de hasta una hora para extraer resumenes, transcripciones estructuradas o incidencias.
- Despliegue en infraestructura propia con cuantizacion NVFP4: la variante cuantizada permite servir el modelo en GPUs de menor VRAM manteniendo el comportamiento corregido.

## Benchmarks y rendimiento

Resultados publicados en la model card del autor:

| Benchmark | Metrica | Valor |
|---|---|---|
| AGIEval | Accuracy (acc,none) | 0,5682 |
| AGIEval | Error estandar | 0,0051 |
| CommonsenseQA | Accuracy (acc,none) | 0,8559 |
| CommonsenseQA | Error estandar | 0,0101 |

Comparativa de sicofancia y divergencia respecto al modelo original:

| Metrica | Este modelo | Qwen3.8-27B original |
|---|---|---|
| Respuestas con sicofancia | 0/78 | 63/78 |
| Divergencia KL | 0,0041 | 0 (por definicion) |

No se han publicado en la informacion disponible resultados de benchmarks del modelo base Qwen3.8-27B (MMLU, HumanEval, GSM8K, etc.) para comparar directamente.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 55 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 80 GB para inferencia comoda con contexto largo.
- VRAM estimada en NVFP4: aproximadamente 14-16 GB para pesos, lo que permite despliegue en GPUs consumer de gama alta.
- GPUs recomendadas en bf16: H100 80 GB, A100 80 GB, o multiples RTX 4090/5090 en tensor parallel.
- GPUs consumer: la variante NVFP4 cabe en RTX 4090 (24 GB) y RTX 5090; en bf16 no cabe en una sola GPU consumer.
- Opciones de despliegue: transformers, vLLM (con soporte MTP para decodificacion especulativa), SGLang, TokenSpeed; la model card no menciona llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa MTP con 5 tokens puede aumentar el throughput pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-unsycophantic (este) | 27,4 B | 262 144 (ext. 1 M) | Si | Apache 2.0 | Sicofancia reducida via Heretic; reproducible |
| Qwen/Qwen3.8-27B (base) | 27 B | 262 144 (ext. 1 M) | Si | Apache 2.0 | Modelo original; 63/78 respuestas sicofanticas |
| Qwen3.8-27B-unsycophantic-NVFP4 | 27,4 B | 262 144 (ext. 1 M) | Si | Apache 2.0 | Variante cuantizada NVFP4 del mismo autor |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada para una comparativa de rendimiento cuantitativa.

## Limitaciones y advertencias

- La evaluacion de sicofancia se limita a 78 casos; no hay garantia de eliminacion total en dominios no cubiertos por ese conjunto.
- La ablacion ARA puede degradar ligeramente capacidades no evaluadas; la divergencia KL de 0,0041 es baja pero no nula.
- Riesgo de alucinacion inherente a modelos de 27 B; no se han publicado evaluaciones especificas de factualidad.
- La lista de idiomas soportados no esta documentada en la informacion disponible.
- El contexto de 1 000 000 tokens es una extension; el rendimiento real a esa longitud no esta verificado en la model card.
- La cabecera MTP solo esta disponible si se descarga model-mtp.safetensors; sin ella, vLLM falla al activar MTP.
- La reproducibilidad cubre los 12 shards Heretic, pero no genera model-mtp.safetensors.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado.
- El modelo base Qwen3.8-27B es reciente (creado en 2026) y su ecosistema de herramientas puede no estar completamente maduro.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/jbowman512/Qwen3.8-27B-unsycophantic
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante NVFP4: https://huggingface.co/jbowman512/Qwen3.8-27B-unsycophantic-NVFP4
- Heretic: https://heretic-project.org
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Overview de Qwen3.8-27B en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
- README de reproduccion: reproduce/README.md (dentro del repositorio de Hugging Face)
