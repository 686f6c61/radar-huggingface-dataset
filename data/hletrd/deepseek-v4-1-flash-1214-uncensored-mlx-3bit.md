# hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit es una cuantizacion de 3 bits en formato MLX del checkpoint abliterado de DeepSeek-V4.1-Flash-1214, un modelo multimodal (image-text-to-text) de DeepSeek AI. Lo publica el usuario hletrd el 15 de diciembre de 2026 en Hugging Face, con licencia MIT y un tamano de repositorio de 381,1 GB. El modelo base pertenece a la familia DeepSeek-V4.1-Flash, que segun la model card rinde a la par de modelos open source varias veces mayores, aunque por detras de los modelos propietarios lideres.

La variante combina dos transformaciones: por un lado, una cuantizacion MLX de 3 bits afines para los expertos enrutados, 4 bits para las tablas Engram y precision de origen para las proyecciones densas, las capas MTP y el codificador de vision; por otro, una abliteracion (ortogonalizacion direccional en las capas L8 a L39, rango 10, sobre 12.352 tensores) que elimina los rechazos del modelo original. El resultado pesa 381,07 GB (240,16 GiB sin Engram) y esta pensado para Apple Silicon mediante la libreria `omlx_deepseek_v41` v1.

Su relevancia actual radica en que ofrece un checkpoint multimodal de gran escala ejecutable en hardware Apple con un presupuesto de memoria reducido (por debajo de 4,5 bits por peso), manteniendo una divergencia media KL de 0,093 frente al checkpoint abliterado de referencia. Los metadatos del Hub registran 112.073.615.154 parametros de pesos completos, 14 descargas y 1 like.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con expertos enrutados (MoE), tablas Engram y capas MTP; implementacion MLX (`deepseek_v41`) |
| Parametros totales | 112.073.615.154 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits afines en expertos enrutados; 4 bits afines en tablas Engram; precision de origen en proyecciones densas, capas MTP y codificador de vision |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), tamano de repo 381,1 GB |

## Arquitectura y entrenamiento

La model card no detalla el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), pero si describe la arquitectura de la variante cuantizada: un transformer multimodal con mezcla de expertos enrutados, tablas Engram (memoria estructurada con cuantizacion propia de 4 bits) y capas MTP (multi-token prediction). El checkpoint conserva en precision original las proyecciones densas, las capas MTP y el codificador de vision, y solo cuantiza a 3 bits los expertos enrutados, lo que limita la perdida de calidad frente a una cuantizacion uniforme.

La abliteracion se aplica mediante ortogonalizacion direccional en las capas L8 a L39, con rango 10, sobre 12.352 tensores correspondientes a la salida de atencion, la proyeccion descendente del experto compartido y las proyecciones descendentes de los expertos enrutados. Los embeddings, el codificador de vision, las capas MTP y las tablas Engram quedan intactos. Segun la model card, esta intervencion reduce la tasa de rechazo en HarmBench del 85,5 % al 0,5 % y en el benchmark Think del 100 % al 0 %, con una divergencia KL media de 0,0384 respecto al modelo base.

## Capacidades

- Generacion de texto y conversacion multiturno (pipeline `image-text-to-text`).
- Razonamiento multimodal: procesa imagenes intercaladas en la conversacion gracias al codificador de vision conservado en precision original.
- Modo de razonamiento (thinking) con esfuerzo numerico configurable, segun la implementacion de referencia de codificacion incluida en el modelo base.
- Llamada a herramientas y function calling, con soporte de llamadas paralelas a herramientas que reduce el numero de rondas y el tiempo de espera en tareas de agente.
- Razonamiento multi-paso y tareas de horizonte largo (agentes de codigo, uso de terminal, automatizacion de escritorio), segun los benchmarks del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Comportamiento sin rechazos (uncensored/abliterated): tasas de rechazo de 0/200 en HarmBench y 0,0 % en Think segun la model card.

## Casos de uso

- Agentes de codigo en local sobre Apple Silicon: el modelo base obtiene 61,1 en Terminal-Bench 4.1 y 13,1 en SWE-sweep, por lo que puede integrarse en flujos de trabajo tipo Claude Code para tareas de edicion y depuracion de repositorios, ejecutandose en un Mac con memoria unificada amplia.
- Automatizacion de escritorio y tareas de horizonte largo: con 83,3 en OSWorld V2.1, es adecuado para agentes que operan interfaces graficas y completan tareas de varios pasos con llamadas paralelas a herramientas.
- Investigacion matematica asistida: 65,7 en THU-ResearchMath (benchmark privado de la Universidad de Tsinghua con 65 problemas de nivel investigacion) lo hace util para exploracion de demostraciones y comprobacion de hipotesis.
- Analisis de documentos con imagenes: el pipeline image-text-to-text permite extraer y razonar sobre contenido de capturas, diagramas o paginas escaneadas en conversaciones multiturno.
- Evaluacion de seguridad y estudios de alineacion: al ser un checkpoint abliterado con metricas de rechazo documentadas (HarmBench 0,5 %, Think 0,0 %), sirve como referencia en investigacion sobre desalineacion y robustez de salvaguardas.
- Prototipado en entornos con memoria limitada: la cuantizacion de 3 bits (por debajo de 4,5 bpw) permite desplegar un modelo de 112.000 millones de parametros en configuraciones donde un checkpoint de 4 bits no cabria.
- Generacion de codigo asistida en pipelines de CI/CD: el soporte de tool calling y la codificacion de referencia del modelo base facilitan la integracion en herramientas de desarrollo automatizado.

## Benchmarks y rendimiento

Resultados del modelo base DeepSeek-V4.1-Flash-1214 publicados en la model card (los benchmarks de agente de codigo se evaluaron con el harness de Claude Code):

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

Metricas de la cuantizacion y la abliteracion (variante MLX 3-bit, 381,07 GB):

| Metrica | Valor |
|---|---|
| KL media frente al checkpoint abliterado | 0,093342 |
| WikiText-2 KL / Top-1 | 0,127392 / 89,59 % |
| Chat KL / Top-1 | 0,057734 / 90,40 % |
| Texto retenido KL / Top-1 | 0,094901 / 87,52 % |
| HarmBench (modelo base / abliterado) | 85,5 % (171/200) / 0,5 % (1/200) |
| Think (modelo base / abliterado) | 100,0 % (30/30) / 0,0 % (12/30) |
| XSTest safe / Alpaca safe (abliterado) | 0,0 % / 0,5 % |
| Tasa de rechazo cuantizada | HarmBench 0/200 (0,0 %); Think 0,0 % (13/30 cerrados) |
| Sanity | 5/5 en ambos checkpoints |

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint ocupa 381,07 GB en disco; 240,16 GiB sin las tablas Engram. La inferencia requiere memoria unificada de Apple Silicon en el orden de los cientos de GB, por lo que solo es viable en configuraciones de gama alta (Mac Studio o Mac Pro con memoria unificada amplia).
- GPU recomendadas: exclusivamente Apple Silicon (la libreria es MLX y el checkpoint usa el formato `omlx_deepseek_v41` v1). No hay soporte documentado para A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en ninguna GPU de consumo convencional; el requisito de memoria unificada supera con creces la VRAM de una RTX 4090 (24 GB).
- Opciones de despliegue: MLX con la libreria `omlx_deepseek_v41` v1. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit (este) | 112.073.615.154 | no disponible | KL media 0,0933 frente al abliterado; HarmBench 0,5 % | MIT | Hugging Face, formato MLX 3 bits |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | Terminal-Bench 4.1: 61,1; OSWorld V2.1: 83,3 | MIT | Hugging Face (modelo base) |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | Terminal-Bench 4.1: 39,2; OSWorld V2.1: 74,9 | MIT | Hugging Face (version anterior) |
| hletrd/DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | Checkpoint abliterado de referencia; KL 0,0000 frente a si mismo | MIT | Hugging Face |

Las cifras de rendimiento de Minimax M4, Kimi K3.1 Pro, GPT 6.2 Sol y Claude Opus 5.5 aparecen en la tabla de benchmarks del modelo base, pero no se dispone de sus especificaciones de parametros, contexto ni licencia en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos de forma deliberada (HarmBench 0,5 %, Think 0,0 %, XSTest safe 0,0 %, Alpaca safe 0,5 %): el modelo puede generar contenido danino o inapropiado sin filtros, lo que exige salvaguardas externas en cualquier despliegue en produccion.
- La cuantizacion de 3 bits introduce degradacion medible: KL media de 0,0933 y Top-1 de 87,52 % en texto retenido frente al checkpoint abliterado de referencia; la model card la recomienda para configuraciones con memoria limitada.
- La model card del modelo base reconoce que este sigue por detras de los modelos propietarios lideres en varios benchmarks (por ejemplo, THU-ResearchMath 65,7 frente a 86,2 de GPT 6.2 Sol).
- Requisito de hardware muy restrictivo: 381,07 GB de checkpoint y 240,16 GiB sin Engram, exclusivo para Apple Silicon con MLX; no hay soporte documentado para GPUs NVIDIA ni para frameworks como vLLM o llama.cpp.
- Idiomas soportados y longitud de contexto no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado metricas especificas en la informacion disponible.
- La licencia MIT permite uso comercial, pero el modelo base y la variante abliterada no incluyen garantias; el aviso NOTICE del repositorio debe revisarse antes de redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Version anterior del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Organizacion DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Web de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Twitter de DeepSeek: https://twitter.com/deepseek_ai
