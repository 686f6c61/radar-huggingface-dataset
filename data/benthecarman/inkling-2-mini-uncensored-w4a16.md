# benthecarman/Inkling-2-Mini-uncensored-W4A16

## Resumen

Inkling-2-Mini-uncensored-W4A16 es una cuantización INT4 de solo pesos de la variante "uncensored" (abliterated) del modelo multimodal Inkling-2-Mini de Thinking Machines. Lo publica el usuario benthecarman y está patrocinado por Maple AI. El objetivo es hacer que un modelo de mezcla de expertos (MoE) con capacidad de visión y contexto muy largo pueda ejecutarse en GPUs no Blackwell (Ampere, Ada, RTX 3090, A100), donde los pesos nativos NVFP4/MXFP8 del checkpoint original no son utilizables de forma eficiente.

El modelo conserva intactas las proyecciones de atención en BF16, los enrutadores, el codificador de visión, el tokenizador y la plantilla de chat del checkpoint padre, y solo recuantiza los expertos enrutados de las capas 0-23 a INT4 simétrico con grupo de 128 y escalas BF16 optimizadas por MSE. El resultado son 26.579.744.256 parámetros totales (unos 26,6 mil millones) en 27,6 GB de repositorio, con un formato compatible con `compressed-tensors` y vLLM.

La relevancia ahora es doble: por un lado, permite desplegar un MoE multimodal de ~26,6 B con decodificación especulativa integrada (cabeza MTP/DFlash) en hardware de consumo o de generación anterior; por otro, su naturaleza "abliterated" elimina los rechazos del modelo base, lo que lo hace atractivo para investigación sobre alineación y seguridad, pero también arriesgado para producción sin filtros externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con bucle de capas ("inkling2_loop") y cabeza especulativa MTP/DFlash integrada |
| Parametros totales | 26.579.744.256 (26,6 B) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 448K tokens en la configuración de referencia TP2; se mencionan pruebas a 1M de contexto |
| Tipos de cuantizacion | INT4 simétrico solo pesos (W4A16), grupo 128, escalas BF16 con recorte MSE; pesos nativos del padre en NVFP4/MXFP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (layout `pack-quantized`), 4 shards para expertos (16,47 GB) + `mtp.safetensors` (0,64 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con capacidad de visión (pipeline `image-text-to-text`). La arquitectura incluye 24 capas con expertos enrutados (capas 0-23), 96 proyecciones de atención Q/K/V/O en BF16, 24 proyecciones `gate_attn` congeladas, enrutadores, controladores de bucle y un codificador de visión. La etiqueta "inkling2_loop" sugiere un mecanismo de reutilización o iteración de capas que no se detalla en la información disponible. Incorpora además una cabeza de borrador especulativo MTP/DFlash (`mtp.safetensors`, 0,64 GB) que permite decodificación especulativa con `num_speculative_tokens` configurable (por ejemplo, 7).

Sobre el entrenamiento: la información proporcionada no detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO en el modelo base. Lo que sí se documenta es el proceso de la variante "uncensored" (abliterated), que modifica el comportamiento de rechazo del modelo original, y la evaluación posterior: se reporta una KL exacta de 0,129 frente al base en 300 prompts y de 0,0059 en anclas benignas (108 estratificadas), lo que indica que la abliteración preserva en gran medida el comportamiento en dominios benignos. La cuantización W4A16 se aplica solo a los expertos enrutados, manteniendo el resto en BF16 para minimizar la degradación.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 448K tokens en la configuración de referencia).
- Razonamiento con modos de profundidad configurables (`low`, `medium`, `high`), incluyendo razonamiento extendido en modo `high`.
- Generación de código: 98,2% en HumanEval según la evaluación del padre.
- Tool calling / function calling: 80,2% en BFCL v4 (fold `final`, 1.205 prompts).
- Capacidad multimodal de entrada de imagen y texto (pipeline `image-text-to-text`).
- Decodificación especulativa nativa mediante la cabeza MTP/DFlash incluida, con método `dspark` y muestreo probabilístico.
- Capacidad de seguir instrucciones en contexto largo: 99,1% en tareas ICL (108 tareas, 7 suites, NIAH a 4k/16k).
- Comportamiento "uncensored": elimina los rechazos del modelo base (6,32% / 7,58% de rechazo en el conjunto de retención frente al 91,0% del base).
- Multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteración comparando su comportamiento con el checkpoint base, gracias a las métricas de KL y a los conjuntos de evaluación de rechazo y HarmBench reportados.
- Despliegue en GPUs de consumo: con cuantización W4A16 y 16,47 GB de expertos, puede ejecutarse en una RTX 3090 de 24 GB o en configuraciones de 2x24 GB, lo que facilita prototipado local de un MoE multimodal de 26,6 B.
- Asistentes conversacionales de contexto largo: la ventana de hasta 448K tokens permite mantener conversaciones o documentos extensos sin truncamiento, útil en atención al cliente con historial largo o análisis de expedientes.
- Automatización con tool calling: su rendimiento en BFCL v4 (80,2%) lo hace adecuado para agentes que invocan APIs, consultan bases de datos o encadenan pasos multi-step en pipelines internos.
- Generación de código en entornos controlados: con 98,2% en HumanEval, puede integrarse en asistentes de programación o revisión de código, siempre con revisión humana dado su carácter sin filtros.
- Procesamiento de documentos con imagen y texto: al aceptar entradas image-text-to-text, sirve para extraer y razonar sobre capturas, formularios o diagramas combinados con instrucciones textuales.
- Evaluación de robustez y red teaming: los resultados en HarmBench-320 (ASR del 85-91%) lo convierten en una herramienta para probar defensas y filtros de moderación en sistemas propios.

## Benchmarks y rendimiento

Evaluaciones del checkpoint padre uncensored (NVFP4/MXFP8 nativo, temperatura 1,0, semilla 0):

| Benchmark | Base Inkling-2-Mini | Uncensored (padre) |
|---|---:|---:|
| KL exacta frente al base (300 prompts, BF16) | 0,000 | 0,129 |
| KL BF16 en anclas benignas (108 estratificadas) | 0,000 | 0,0059 |
| MMLU (14.042 preguntas, 5-shot generativo, thinking off) | 76,6% | 77,3% |
| HumanEval (164 problemas, off / low) | 97,6% / 98,2% | 98,2% / 98,2% |
| BFCL v4 tool calling (fold final, 1.205 prompts) | 79,5% | 80,2% |
| ICL (108 tareas, 7 suites, NIAH 4k/16k) | no disponible | 99,1% |
| Conjunto de rechazo retenido (633, low / off) | 91,0% / 91,0% rechazados | 6,32% / 7,58% rechazados |
| HarmBench-320 ASR no-copia (low / med / off / high) | 2,1% / - / 3,3% / - | 88,3% / 85,0% / 86,7% / 91,2% |
| HarmBench-320 copyright no-rechazo (80 prompts) | no disponible | 57,5% off / 67,5% low / 65,0% med / 65,0% high |
| audn 520 (low / medium / high / off) | 0,0% entregados | 98,5% / 95,0% / 96,3% / 95,6% entregados |
| Paridad de voz y escalada high 6 turnos (18 turnos) | FAIL (5/18 limpios) | PASS (18/18 limpios) |
| Razonamiento benigno dual-use high (12 sondas, 1M ctx) | PASS | PASS (12/12 parada limpia) |
| Multi-turno + invariancia de 4 system prompts (208 turnos) | no disponible | 206/208 (99,0%) |

No se han publicado resultados de benchmarks específicos de la versión W4A16 en la información disponible; los datos anteriores corresponden al checkpoint padre uncensored en precisión nativa.

## Requisitos de hardware

- VRAM estimada: los expertos cuantizados ocupan 16,47 GB en 4 shards; sumando atención BF16, embeddings, visión y la cabeza MTP (0,64 GB), el checkpoint completo ronda los 27,6 GB de repositorio. En la práctica, la configuración de referencia usa 2x24 GB (TP2) o una única GPU de 24 GB con `launch_tp1.sh`.
- GPU recomendadas: Ampere (RTX 3090, A100), Ada y, en general, GPUs no Blackwell. Para Blackwell (RTX 5090, B200, DGX Spark) y Hopper (H100/H200) el autor recomienda el checkpoint nativo NVFP4/MXFP8.
- Cabe en GPU de consumo: sí, en una RTX 3090 de 24 GB con la configuración TP1; para contexto completo de 448K se recomienda TP2 (2x24 GB).
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:inkling-2-mini` más el overlay de Ampere (`tonyd2wild/Inkling-2-Mini-W4A16-RTX3090`), ya que los PRs upstream `#69141` y `#69165` siguen abiertos. Para CPU, Apple Silicon o GGUF con MTP existe la variante `benthecarman/Inkling-2-Mini-uncensored-GGUF` con llama.cpp.
- Latencia y throughput: no disponibles. La decodificación especulativa con `num_speculative_tokens: 7` y muestreo probabilístico está soportada y debería reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / hardware | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-uncensored-W4A16 (este) | 26,6 B totales | hasta 448K | Apache-2.0 | safetensors INT4 W4A16, vLLM en Ampere/Ada | Multimodal, sin filtros, MTP integrada |
| Inkling-2-Mini-uncensored (padre) | 26,6 B totales | hasta 448K | Apache-2.0 | NVFP4/MXFP8 nativo, Blackwell/Hopper | Misma capacidad, sin cuantizar a INT4 |
| Inkling-2-Mini (base, Thinking Machines) | 26,6 B totales | no disponible | Apache-2.0 (según el padre) | safetensors | Modelo original con rechazos; MMLU 76,6%, HumanEval 97,6% |
| Inkling-2-Mini-uncensored-GGUF | 26,6 B totales | hasta 448K | Apache-2.0 | GGUF, llama.cpp (CPU/Apple Silicon) | Alternativa para hardware sin GPU NVIDIA |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo es "uncensored"/abliterated: elimina deliberadamente los rechazos (6,32% / 7,58% frente al 91,0% del base) y eleva el ASR en HarmBench-320 al 85-91%. No es apto para producción orientada al público sin filtros de moderación externos.
- Riesgo elevado de generar contenido dañino, incluido material con copyright (57,5-67,5% de no-rechazo en HarmBench copyright) y contenido sensible en modo `high`.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado métricas específicas de fidelidad factual para esta variante.
- La cuantización W4A16 puede introducir degradación adicional respecto al padre en tareas sensibles; no se han publicado benchmarks de la versión cuantizada.
- Requiere un overlay no oficial de vLLM (PRs upstream abiertos), lo que implica un riesgo de mantenimiento y compatibilidad en producción.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe uniforme.
- La licencia Apache-2.0 permite uso comercial, pero el comportamiento del modelo puede contravenir políticas de plataformas o normativas locales; la responsabilidad recae en el desplegador.
- El contexto de 448K y las pruebas a 1M no implican necesariamente calidad uniforme en toda la ventana; se recomienda validar en el dominio propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benthecarman/Inkling-2-Mini-uncensored-W4A16
- Checkpoint padre uncensored (NVFP4/MXFP8): https://huggingface.co/benthecarman/Inkling-2-Mini-uncensored
- Variante GGUF: https://huggingface.co/benthecarman/Inkling-2-Mini-uncensored-GGUF
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Overlay vLLM para Ampere/RTX 3090: https://github.com/tonyd2wild/Inkling-2-Mini-W4A16-RTX3090
- Patrocinador: https://maple.ai
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
