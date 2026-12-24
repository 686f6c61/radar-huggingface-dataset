# IteraCompute/IteraCoder-9B-v3-FP8

## Resumen

IteraCoder-9B-v3-FP8 es la version cuantizada en FP8 con bloques de 128x128 del modelo IteraCoder-9B-v3, desarrollado por IteraCompute sobre la base de Qwen/Qwen3.5-9B. Se trata de un modelo de lenguaje y vision orientado a generacion de codigo, uso de herramientas y conversacion, con 9.653.104.368 parametros segun los metadatos del Hub. La cuantizacion reduce el peso del modelo a 11.54 GiB, un 35.8% menos que en BF16, manteniendo un SQNR de 31.55 dB y un 72.22% de Pass@1 segun el autor.

La relevancia de esta version radica en que permite desplegar un modelo de casi 10.000 millones de parametros en GPU de consumo mediante vLLM o sglang, sin salir del ecosistema transformers. La licencia Apache 2.0 facilita su adopcion comercial, y el pipeline image-text-to-text indica soporte multimodal entrada de imagen y texto.

La informacion publicada en el Hub es escasa en cuanto a detalles de entrenamiento, idiomas y benchmarks completos, por lo que varios campos de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5-9B (tag qwen3_5); detalles de capas no disponibles |
| Parametros totales | 9.653.104.368 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 blockwise 128x128 (unica variante publicada en este repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, vLLM, sglang) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion FP8 blockwise de IteraCoder-9B-v3, cuyo modelo base declarado es Qwen/Qwen3.5-9B. El tag `qwen3_5` y la arquitectura de referencia indican una familia transformer con soporte multimodal (pipeline image-text-to-text). Los metadatos del Hub confirman `transformers` como libreria y `safetensors` como formato, y el autor indica compatibilidad con vLLM y sglang.

Segun la model card, IteraCompute emplea un pipeline de tres etapas consistente en rsLoRA+ SFT, seguido de ORPO y de Online GRPO-RLVR, descrito en el repositorio `iteracoder-4b-adaptive`. No se detallan en la informacion disponible el numero de tokens de preentrenamiento, la composicion del dataset ni los procesos de RLHF o DPO especificos de esta variante. La cuantizacion FP8 reduce el tamano a 11.54 GiB frente a BF16, con una perdida medida de 31.55 dB de SQNR y un 72.22% de Pass@1 reportado por el autor.

## Capacidades

- Generacion de codigo y tareas de programacion, con etiqueta explicita `coding`.
- Uso de herramientas y function calling, segun el tag `tool-use`.
- Razonamiento multi-paso y soporte de agentes, coherente con el pipeline de RLVR del ecosistema.
- Conversacion multi-turno, segun el tag `conversational`.
- Capacidad multimodal entrada de imagen y texto (pipeline image-text-to-text).
- Compatibilidad con endpoints, vLLM y sglang (tags `endpoints_compatible`, `vllm`, `sglang`).
- Modo de razonamiento con etiquetas think, mencionado indirectamente en los modelos hermanos de la familia IteraCoder.
- Idiomas distintos del ingles: no disponibles.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede autocompletar, refactorizar y explicar codigo en un flujo interactivo, aprovechando su entrenamiento especifico en tareas de codigo y su capacidad conversacional.
- Generacion de codigo en pipelines de CI/CD: gracias al soporte de tool calling, puede invocarse para generar tests, parches o scripts a partir de descripciones e integrarse en pasos automatizados.
- Agentes autonomos sobre repositorios: el tag `tool-use` y el pipeline de RLVR sugieren capacidad para encadenar acciones y llamadas a herramientas, util en tareas de resolucion de incidencias.
- Analisis de capturas y documentacion tecnica: al aceptar imagen y texto, puede extraer informacion de diagramas, pantallas de error o documentacion escaneada para generar codigo o diagnosticos.
- Atencion al cliente tecnica: un modelo de 9.000 millones de parametros con soporte conversacional es adecuado para respuestas de primer nivel en dominios acotados con licencia comercial permisiva.
- Evaluacion y generacion de codigo en entornos con recursos limitados: la version FP8 de 11.54 GiB cabe en GPUs consumer de 16-24 GB, lo que permite desplegar el modelo en estaciones de trabajo locales.
- Prototipado rapido de endpoints OpenAI-compatibles: la compatibilidad con vLLM y sglang permite montar un servicio HTTP local sin infraestructura de gran escala.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los reportados por el autor en la model card: 72.22% de Pass@1 para esta version FP8, frente al modelo base IteraCoder-9B-v3 sin datos explicitos de comparacion en la misma ficha. No se han publicado resultados detallados de MMLU, HumanEval, GSM8K u otros benchmarks en la informacion disponible.

| Metrica | IteraCoder-9B-v3-FP8 | Notas |
|---|---|---|
| Pass@1 | 72.22% | Reportado por el autor |
| SQNR | 31.55 dB | Frente a BF16 |
| Reduccion de tamano | -35.8% | Frente a BF16 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 11.54 GiB de pesos, mas overhead de activaciones y KV cache. Con `--gpu-memory-utilization 0.90` segun la model card.
- GPU recomendadas: A100 40GB, H100 80GB, L40S, RTX 4090 24GB y RTX 3090 24GB. En GPUs de 16GB el margen puede ser ajustado segun la longitud de contexto.
- Cabe en GPU consumer: si, en 24GB con holgura; en 16GB con cuantizaciones adicionales no publicadas.
- Opciones de despliegue: vLLM (comando publicado: `vllm serve IteraCompute/IteraCoder-9B-v3-FP8 --dtype bfloat16 --gpu-memory-utilization 0.90`), sglang y transformers. No se publican versiones GGUF de esta variante FP8 concretas en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| IteraCoder-9B-v3-FP8 | 9.653.104.368 | No disponible | Apache 2.0 | Hugging Face | Pass@1 72.22% reportado, FP8, 11.54 GiB |
| IteraCoder-9B-v2 | No disponible | No disponible | No disponible | Hugging Face y GGUF | Pass@1 91.7%, 5.43 GiB GGUF (8 GB GPU) segun modelo hermano |
| IteraCoder-27B-v3 | No disponible | No disponible | No disponible | Hugging Face y GGUF | Pass@1 86.1%, 15.84 GiB GGUF (24 GB GPU) |
| Qwen/Qwen3.5-9B | 9B (familia) | No disponible | No disponible | Hugging Face | Modelo base declarado |

No se dispone de datos de comparacion con otros modelos de la misma categoria fuera del ecosistema IteraCompute en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no publica evaluaciones de sesgo.
- Riesgo de alucinacion: no cuantificado en la model card; el proceso de cuantizacion FP8 con 31.55 dB de SQNR y 72.22% de Pass@1 sugiere cierta degradacion frente al modelo BF16 equivalente, aunque no se detalla.
- Limitaciones de contexto e idioma: no disponibles; no se especifican idiomas ni longitud de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe respetar la licencia del modelo base Qwen/Qwen3.5-9B, cuyos terminos no se detallan en la informacion.
- La model card contiene contenido promocional del ecosistema IteraCompute (API, IteraBot y modelos hermanos) que no afecta tecnicamente al modelo pero debe interpretarse con cautela.
- No se publican datos de latencia, throughput ni evaluaciones independientes.
- El pipeline image-text-to-text implica soporte multimodal, pero no se detalla la resolucion, el procesador de imagen ni el tokenizador.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-9B-v3-FP8
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-9B-v3
- Modelo base subyacente: https://huggingface.co/Qwen/Qwen3.5-9B
- Sitio de IteraCompute: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- Documentacion de API: https://iteracompute.com/docs.html
- IteraBot: https://iteracompute.com/harness/
- Repositorio de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Repositorio de pipeline de entrenamiento: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Repositorio de skills y MCP: https://github.com/IteraCompute/agent-skills-mcp
- Coleccion de la familia IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Modelo hermano IteraCoder-9B-v2: https://huggingface.co/IteraCompute/IteraCoder-9B-v2
- Modelo hermano IteraCoder-27B-v3: https://huggingface.co/IteraCompute/IteraCoder-27B-v3
