# codezomb/Qwen4-35B-A3B-abliterated

## Resumen

Qwen4-35B-A3B-abliterated es una variante "abliterated" (decensored) del modelo Qwen4-35B-A3B, publicado por el usuario codezomb en Hugging Face. El modelo base es un Mixture of Experts (MoE) multimodal de Qwen (familia Qwen4) con 35.000 millones de parametros totales, de los cuales solo 3.000 millones se activan por token, mas 20.000 millones adicionales en embeddings n-gram y 2.000 millones en un modulo de prediccion multi-token (MTP). El resultado del safetensors real asciende a 55.964.637.040 parametros totales.

La modificacion aplicada por codezomb utiliza Oathburn v2.2.0rc2 (un fork mantenido de Heretic) para eliminar los comportamientos de rechazo mediante una tecnica de ablacion de rango arbitrario (Arbitrary-Rank Ablation, ARA) aplicada entre las capas 17 y 39. Segun la model card, los rechazos caen de 91/100 en el modelo original a 2/100 en esta version, con una divergencia KL de 0,0507 respecto al original.

Es relevante porque combina una arquitectura de ultima generacion (atencion hibrida lineal + sparse, contexto nativo de 1.048.576 tokens, encoder de vision) con una intervencion de pesos que elimina las capas de alineacion de seguridad. El modelo esta pensado para despliegue local autoalojado y es compatible con Transformers, vLLM, SGLang y TokenSpeed. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con encoder de vision; hibrida Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE |
| Parametros totales | 55.964.637.040 (35B LM + 20B embeddings n-gram + 2B MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens nativo |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en precision original) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida: 40 capas organizadas en un patron de 10 bloques, cada uno con 3 subcapas de Gated DeltaNet (atencion lineal, 32 cabezas para V y 16 para QK, dimension de cabeza 128) seguidas de 1 subcapa de Qwen Sparse Attention (16 cabezas Q, 2 KV, dimension 256, RoPE de 64 dimensiones, indexador MQA con presupuesto de 512 bloques o 2048 tokens). La capa MoE tiene 256 expertos con dimension intermedia 512, activando 8 enrutados mas 1 compartido. Incluye un residual con compuerta de 4 ramas y rango de cuello de botella 256, embeddings n-gram de 10 millones de bigramas/trigramas en la capa 2, y una capa MTP entrenada con multiples pasos para acelerar la generacion.

El entrenamiento del modelo base incluye preentrenamiento y postentrenamiento (la model card menciona "post-trained model"), aunque no se detalla el numero de tokens ni la composicion del dataset. La innovacion principal es la eficiencia en secuencias largas: la combinacion de atencion lineal y sparse reduce drasticamente la huella de cache KV, habilitando el contexto de un millon de tokens. Sobre esta base, codezomb aplica la ablacion ARA de Oathburn con los parametros documentados: indice de capa inicial 17, final 39, peso de preservacion de buen comportamiento 0,5717, peso de direccion de mal comportamiento 0,0002, peso de sobrecorreccion relativa 0,8399 y 10 vecinos.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text, con encoder de vision).
- Razonamiento de horizonte largo y tareas agente de multiples pasos, favorecido por el contexto de 1M tokens.
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales (segun la model card del modelo base).
- Soporte de tool calling y function calling (integrado en el servicio oficial Qwen Cloud; en local depende del runtime).
- Capacidades multilingues: no se especifican idiomas concretos en la informacion disponible.
- Modo de pensamiento (thinking) con niveles de esfuerzo de razonamiento separados, segun la model card del base.
- Prediccion multi-token (MTP) para acelerar la decodificacion.
- Comportamiento sin rechazos (2/100 en la evaluacion de la model card), lo que elimina las negativas de alineacion.

## Casos de uso

- Agentes autonomos de larga duracion: el contexto de 1.048.576 tokens permite mantener el estado de tareas complejas de multiples pasos sin truncar el historial, adecuado para flujos de trabajo de conocimiento prolongados.
- Analisis de documentos extensos y multimodal: procesar informes, contratos o manuales con imagenes intercaladas en una sola pasada, gracias al encoder de vision y la ventana de 1M tokens.
- Desarrollo de codigo en produccion: integrar el modelo en pipelines de CI/CD mediante tool calling para revision de codigo, generacion de tests y correccion automatizada.
- Asistencia creativa sin filtros: generacion de ficcion, guiones o contenido creativo donde el modelo base rechazaria peticiones, aprovechando la ablacion aplicada.
- Investigacion sobre alineacion y seguridad: estudiar el efecto de la ablacion ARA comparando este modelo con el original (divergencia KL 0,0507, rechazos 2/100 frente a 91/100).
- Despliegue autoalojado con vLLM o SGLang: servir el modelo en infraestructura propia para aplicaciones de chat multimodal con requisitos de privacidad, aprovechando la eficiencia de la atencion hibrida.
- Automatizacion de tareas de oficina y ofimatica: la model card del base menciona mejoras en flujos de trabajo de conocimiento y entregables visuales, aplicable a generacion de informes y presentaciones.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks del modelo base (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA y APEX-Agents v1.1, citados de Artificial Analysis y Mercor), pero los valores numericos no estan disponibles en formato textual en la informacion proporcionada. Los unicos datos numericos concretos son los de la evaluacion de la ablacion:

| Metrica | Este modelo | Modelo original |
|---|---|---|
| Rechazos | 2/100 | 91/100 |
| Divergencia KL | 0,0507 | 0 (por definicion) |

No se han publicado resultados numericos de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 111,9 GB en safetensors (precision original, probablemente BF16/FP8 mixto). En BF16 se necesitan aproximadamente 112 GB solo para pesos; con cuantizacion a 8 bits rondaria 56 GB y a 4 bits unos 28 GB, aunque no se ofrecen pesos cuantizados en el repo.
- GPU recomendadas: para precision completa, multiples A100 80GB o H100 80GB (2-4 GPUs). Para cuantizacion 4 bits, una RTX 4090 de 24 GB podria ser insuficiente por los 28 GB estimados; seria necesario un equipo con 32-48 GB (A6000, RTX 5090 o similar).
- Cabe en consumer GPU: solo con cuantizacion agresiva (4 bits o inferior) y en GPUs de gama alta con 32 GB o mas; no en GPUs de 16-24 GB sin offloading.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed (segun la model card); llama.cpp y Ollama no estan confirmados para esta arquitectura hibrida.
- Latencia y throughput: no disponibles. La arquitectura promete reduccion de cache KV y mayor velocidad en secuencias largas, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated (este) | 56B totales | 3B | 1.048.576 | Apache 2.0 | Sin rechazos, multimodal |
| Qwen4-35B-A3B (original) | 56B totales | 3B | 1.048.576 | Apache 2.0 | Con alineacion, 91/100 rechazos |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion |

No se dispone de informacion sobre modelos comparables de otros fabricantes con arquitectura y tamano equivalentes en la busqueda realizada.

## Limitaciones y advertencias

- La ablacion elimina los rechazos de seguridad: el modelo puede generar contenido danino, ilegal o eticamente problematico sin filtros. No es apto para aplicaciones orientadas al publico sin moderacion externa.
- La divergencia KL de 0,0507 indica un cambio medible en la distribucion de salida respecto al original; puede degradar ligeramente la calidad en tareas que dependian de la alineacion original.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado por la ablacion.
- Idiomas soportados no documentados; el rendimiento multilingue es incierto.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la modificacion no ofrece garantias y la responsabilidad legal del uso recae en el desplegador.
- El repo no incluye pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad sobre su calidad.
- La fecha de creacion (2026-12-12) y la referencia a Qwen4 (arquitectura posterior a Qwen3) deben tratarse con cautela; verificar la autenticidad del modelo base antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/codezomb/Qwen4-35B-A3B-abliterated
- Oathburn (herramienta de ablacion): https://github.com/Oathbreaker-AI/oathburn
- Heretic (proyecto original): https://github.com/p-e-w/heretic
- Oathbreaker: https://oathbreaker.ai/
- Qwen Cloud (servicio oficial del modelo base): https://www.qwencloud.com
- Pagina del modelo base en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Artificial Analysis (fuente de benchmarks): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
