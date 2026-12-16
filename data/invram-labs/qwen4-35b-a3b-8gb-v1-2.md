# InVRAM-Labs/Qwen4-35B-A3B-8GB-v1.2

## Resumen

InVRAM-Labs/Qwen4-35B-A3B-8GB-v1.2 es una cuantizacion agresiva a 2 bits del modelo MoE Qwen/Qwen4-35B-A3B (35.000 millones de parametros totales, 3.000 millones activos por token) desarrollada por InVRAM Labs. Su objetivo es ejecutar un modelo MoE de 35B completamente en VRAM de GPUs de consumo de 8-12 GB, sin offload de expertos a CPU ni tablas externas de conocimiento, mediante un unico fichero binario `.g8d` de 9,26 GB que ocupa 7,98 GiB en GPU.

El modelo se distribuye con el runner propietario `invram-run` (v0.2.4, con patente pendiente) y expone endpoints compatibles con OpenAI (`/v1/chat/completions`) y Anthropic (`/v1/messages`), orientandose a agentes de programacion y contextos largos. Segun las mediciones del autor en una RTX 3060 de 12 GB, alcanza 108,4 tok/s en JSON y 96,2 tok/s en codigo gracias a decodificacion especulativa MTP nativa (5,00 tok/step y 4,18 tok/step respectivamente).

La relevancia actual radica en que demuestra que un MoE de 35B puede caber en GPUs de gama media-baja con cuantizacion de 2 bits, aunque con una perdida de perplejidad notable (12,11 frente a 8,72 en BF16) y una tasa de acierto estricta del 76-80 % en el benchmark AgentSmoke-50 del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base: Qwen4-35B-A3B) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | No disponible como cifra oficial; se reportan pruebas con contexto de 8K (12.755 tokens en prefill) |
| Tipos de cuantizacion | 2 bits (formato propietario `.g8d`); el autor menciona ediciones alternativas en 8D y FP4 KV |
| Idiomas soportados | No disponible |
| Licencia | qwen4-apache2-invram-binary (licencia "other" con enlace a invram.ai) |
| Formato de pesos | `.g8d` (binario propietario, 9,26 GB), consumido por `invram-run` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token, lo que permite un coste computacional por token equivalente a un modelo denso de 3B. Sobre esa base, InVRAM Labs aplica una cuantizacion a 2 bits empaquetada en un unico fichero `.g8d` de 9,26 GB (7,98 GiB en VRAM). El autor indica que el checkpoint es autocontenido y no requiere la tabla "Engram" externa de 10+ GB en CPU RAM que si usan otras ediciones de la misma familia.

La innovacion tecnica destacada es el runner `invram-run`, que habilita decodificacion especulativa MTP nativa (multi-token prediction) con tasas de aceptacion de 5,00 tok/step en JSON (68,9 %) y 4,18 tok/step en codigo (59,0 %), ademas de sparse CUDAGraphs. No se proporcionan datos sobre el proceso de cuantizacion (calibracion, metodo exacto, perdida de calidad por capa) ni sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO), por lo que esos datos figuran como no disponibles.

## Capacidades

- Generacion de texto en modo chat y completado, con salida compatible con formatos JSON.
- Soporte de tool calling y function calling mediante los endpoints OpenAI y Anthropic del runner.
- Capacidad de agente multi-turno y multi-paso: el benchmark AgentSmoke-50 reporta 10/10 en tareas JSON, 10/10 en parada (stop), 9/10 en grounding y 9/10 en multi-turno.
- Razonamiento y generacion de codigo: 96,2 tok/s en decodificacion de codigo y capacidad de generar diffs unificados (aunque los multi-hunk son el principal punto debil).
- Contexto largo: el autor reporta prefill de 8K a 1.298,6 tok/s con needle recall exacto en una prueba de 12.755 tokens.
- Integracion con agentes de programacion (Claude Code, Cline/Roo, Aider, Cursor, Open WebUI) a traves del servidor local.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Agente de programacion local en estaciones de trabajo con GPU de 12 GB: el modelo se sirve en `http://127.0.0.1:8088` con API compatible con Anthropic y OpenAI, permitiendo conectar Claude Code, Cline o Aider sin depender de la nube; la ventana de 8K y el rendimiento de 96 tok/s en codigo son adecuados para edicion asistida de ficheros y generacion de parches.
- Generacion de JSON estructurado para pipelines de automatizacion: con 108,4 tok/s en JSON y 10/10 en tareas JSON del AgentSmoke-50, el modelo es apto para extraer entidades, rellenar esquemas o producir respuestas de API en un servicio local sin coste por token.
- Asistente de codigo en entornos air-gapped o con requisitos de privacidad: al ejecutarse 100 % en VRAM local con un unico fichero firmado con Ed25519, encaja en entornos donde no se permite enviar codigo a APIs externas.
- Prototipado de agentes multi-turno y tool calling: los 9/10 en multi-turno y grounding del benchmark del autor lo hacen util para validar flujos de agente (busqueda, llamadas a herramientas, parada controlada) antes de pasar a un modelo mayor.
- Analisis de documentos de hasta ~8K tokens con needle recall: el prefill de 1.298 tok/s y el recall exacto reportado permiten resumir o responder preguntas sobre contratos, informes o ficheros de configuracion en local.
- Servidor de inferencia para desarrollo de aplicaciones: el runner expone SSE compatible con OpenAI y Anthropic, de modo que un equipo puede desarrollar contra un endpoint local sin cambiar el codigo de cliente al migrar a produccion.
- Evaluacion comparativa de cuantizaciones: al ser un checkpoint autocontenido con metricas publicadas (perplejidad WT2-8K, AgentSmoke-50, TriviaQA-100), sirve como referencia para medir el impacto de la cuantizacion a 2 bits frente a la edicion de 12 GB (Gauss8D-12GB-1M).

## Benchmarks y rendimiento

| Metrica | Resultado (RTX 3060 12 GB) | Notas |
|---|---|---|
| JSON decode speed (MTP nativo) | 108,4 tok/s | 5,00 tok/step, 68,9 % aceptacion |
| Code decode speed (MTP nativo) | 96,2 tok/s | 4,18 tok/step, 59,0 % aceptacion |
| Prefill 8K (12.755 tokens) | 1.298,6 tok/s | 9,82 s TTFT, needle recall exacto |
| Perplejidad WT2-8K | 12,1138 | Techo BF16: 8,7197 |
| Top-1 agreement WT2-8K | 72,77 % | Frente a BF16 |
| AgentSmoke-50 loop-free | 50/50 (100 %) | Sin bucles infinitos |
| AgentSmoke-50 no-diff | 38/40 (95,0 %) | 10/10 JSON, 10/10 stop, 9/10 grounding, 9/10 multi-turno |
| AgentSmoke-50 estricto | 40/50 (80,0 %) con MTP=0 / 38/50 (76,0 %) con MTP=1 | Los diffs unificados multi-hunk son el principal hueco |
| TriviaQA-100 (sin Engram) | 20/100 (20,0 %) | 37,8 s de tiempo total |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son mediciones del propio autor en hardware fisico y con su runner.

## Requisitos de hardware

- VRAM estimada para inferencia: 7,98 GiB de pesos en GPU (fichero en disco de 9,26 GB). El autor recomienda GPUs de 10-12 GB o mas para dejar margen de KV cache y contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 5070 (gama consumer de 12 GB); en GPUs de 8 GB dedicadas los pesos caben pero sin margen para display ni contexto largo.
- Cabe en GPU consumer: si, en tarjetas de 10-12 GB; en 8 GB solo en modo headless y con contexto muy reducido.
- Opciones de despliegue: exclusivamente `invram-run` v0.2.4 (pip install invram-run), que sirve endpoints OpenAI y Anthropic por SSE. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `.g8d` es propietario, por lo que no son compatibles.
- Latencia y throughput estimados: 108,4 tok/s en JSON y 96,2 tok/s en codigo en RTX 3060; TTFT de 9,82 s para 12.755 tokens de prefill (1.298,6 tok/s). No hay datos para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InVRAM-Labs/Qwen4-35B-A3B-8GB-v1.2 | 35B MoE (3B activos) | 8K probado | AgentSmoke-50 estricto 76-80 %, ppl WT2-8K 12,11 | qwen4-apache2-invram-binary | Hugging Face, runner propietario |
| InVRAM-Labs/Qwen4-35B-A3B-Gauss8D-12GB-1M (v1.1.5) | 35B MoE (3B activos) | 1M (segun nombre) | AgentSmoke-50 50/50 (100 %), GPQA-Diamond 58,1 %, TriviaQA 57-59 %, 70-85 tok/s | Licencia InVRAM | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (3B activos) | No disponible | No disponible en la informacion | Apache 2.0 (segun nombre de licencia derivada) | Hugging Face |
| DeepSeek-V4.1-Flash-1214-MaxCrush-96GB | 748B MoE | 1M (FP4 KV) | 84-99 tok/s en RTX PRO 6000 | Licencia InVRAM | Hugging Face |

La comparativa directa con modelos de otros fabricantes del mismo tamano no esta disponible en la informacion proporcionada. Frente a la edicion Gauss8D-12GB-1M de la misma familia, esta version sacrifica calidad (AgentSmoke-50 estricto 76-80 % frente a 100 %, TriviaQA 20 % frente a 57-59 %) a cambio de menor huella (7,98 GiB frente a 10,76 GiB) y mayor velocidad (108,4 frente a 70-85 tok/s).

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion a 2 bits: la perplejidad WT2-8K es 12,11 frente a 8,72 en BF16, con solo 72,77 % de acuerdo top-1; esto implica degradacion medible en tareas de conocimiento y generacion abierta.
- Conocimiento factual muy limitado sin tabla Engram: TriviaQA-100 cae al 20 %, por lo que no es adecuado para preguntas factuales sin contexto.
- Diffs unificados multi-hunk: principal debilidad en tareas de agente de codigo; el AgentSmoke-50 estricto baja al 76-80 % frente al 100 % de la edicion de 12 GB.
- Licencia restrictiva: `qwen4-apache2-invram-binary` con enlace a invram.ai; no es una licencia open source estandar y las condiciones de uso comercial no estan detalladas en la informacion disponible. Requiere revision legal antes de produccion.
- Dependencia de un runner propietario: el formato `.g8d` solo lo consume `invram-run` (patente pendiente), lo que limita la portabilidad, el soporte comunitario y la inspeccion del modelo.
- Contexto: solo se han verificado pruebas de 8K tokens; no hay confirmacion de la longitud maxima soportada.
- Idiomas: no se especifican; no se puede asumir buen rendimiento multilingue.
- Riesgo de alucinacion: la combinacion de cuantizacion agresiva y ausencia de tabla de conocimiento incrementa el riesgo en tareas factuales.
- Datos de rendimiento procedentes del propio autor y de un unico hardware (RTX 3060 12 GB); no hay verificacion independiente.
- El modelo se publico el 15 de diciembre de 2026 con 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia de uso en produccion ni comunidad de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/InVRAM-Labs/Qwen4-35B-A3B-8GB-v1.2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edicion Gauss8D-12GB-1M: https://huggingface.co/InVRAM-Labs/Qwen4-35B-A3B-Gauss8D-12GB-1M
- Edicion DeepSeek-V4.1-Flash-1214-MaxCrush-96GB: https://huggingface.co/InVRAM-Labs/DeepSeek-V4.1-Flash-1214-MaxCrush-96GB
- Web del autor: https://invram.ai
- Runner invram-run: https://pypi.org/project/invram-run/
- Benchmark agent-smoke-50: https://github.com/invram-labs/agent-smoke-50
- Enlace de licencia: https://invram.ai
- Contacto enterprise: enterprise@invram.ai
