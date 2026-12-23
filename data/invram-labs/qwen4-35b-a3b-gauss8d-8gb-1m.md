# InVRAM-Labs/Qwen4-35B-A3B-Gauss8D-8GB-1M

## Resumen

InVRAM-Labs/Qwen4-35B-A3B-Gauss8D-8GB-1M es una cuantización agresiva a 2 bits del modelo MoE Qwen4-35B-A3B de Qwen, empaquetada en un único fichero binario propietario `.g8d` de 9,26 GB. Su objetivo declarado es ejecutar el modelo completo (35B parámetros totales, 3B activos por token) íntegramente en VRAM en tarjetas consumer de 12 GB como la RTX 3060, con un footprint de pesos de 7,978 GiB y sin offload de expertos a CPU.

El modelo está orientado a agentes de código y contexto largo: la model card reporta 108,4 tok/s en decodificación JSON y 96,2 tok/s en código sobre una RTX 3060, con decodificación especulativa MTP nativa y una ventana de contexto anunciada de 1.048.576 tokens mediante paginación de KV cache a RAM del host. La relevancia actual reside en que permite servir un MoE de 35B en hardware de gama de entrada, aunque con pérdidas de calidad medibles frente a BF16 y con un formato y runner propietarios.

La distribución se realiza exclusivamente mediante la librería `invram-run` (v0.2.12+), con pesos firmados Ed25519 y licencia personalizada `qwen4-apache2-invram-binary`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de Qwen4-35B-A3B |
| Parámetros totales | 35B |
| Parámetros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (1M), con KV cache paginada a RAM del host |
| Tipos de cuantización | 2 bits (formato propietario Gauss8D, `.g8d`) |
| Idiomas soportados | no disponible |
| Licencia | `qwen4-apache2-invram-binary` (licencia personalizada, "other") |
| Formato de pesos | `.g8d` (binario propietario de InVRAM; no safetensors ni GGUF) |
| Tamaño en disco | 9,259 GB (fichero único) |
| Footprint en VRAM | 7,978 GiB |
| Librería de inferencia | `invram-run` v0.2.12+ (Patent Pending) |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del MoE Qwen4-35B-A3B, no un modelo entrenado desde cero. La arquitectura subyacente es un transformer con mezcla de expertos de 35B parámetros totales y 3B activos por token. InVRAM aplica su esquema propietario "Gauss8D" a 2 bits, que según la model card reduce el checkpoint a 9,26 GB manteniendo los 35B de pesos MoE en VRAM.

La innovación técnica destacada es el runner `invram-run`, que combina decodificación especulativa MTP nativa (reporta 5,00 tok/step en JSON con 68,9% de aceptación y 4,18 tok/step en código con 59,0% de aceptación), sparse CUDAGraphs y una KV cache por niveles que derrama páginas frías a RAM del host para sostener contextos de hasta 1M tokens en tarjetas de 8-12 GB. No se dispone de información sobre el dataset de entrenamiento del modelo base, ni sobre si hubo RLHF o DPO, ni sobre el número de tokens de entrenamiento.

## Capacidades

- Generación de texto en modo chat y completado, con pipeline `text-generation`.
- Razonamiento y tareas de agente multi-paso: la model card reporta 50/50 en tasa libre de bucles en el benchmark AgentSmoke-50.
- Generación de código y edición con diffs unificados: 96,2 tok/s en decodificación de código; los diffs multi-hunk son el principal punto débil (38/50 estricto con MTP=1, 40/50 con MTP=0).
- Tool calling y salida JSON estructurada: 10/10 en tareas JSON y 10/10 en tareas de parada del benchmark AgentSmoke-50.
- Grounding y conversaciones multi-turno: 9/10 en cada categoría en AgentSmoke-50.
- Contexto largo de hasta 1M tokens con recall exacto tipo needle a 8K (1.298,6 tok/s de prefill, 9,82 s de TTFT).
- Compatibilidad con clientes OpenAI (`/v1/chat/completions`) y Anthropic (`/v1/messages`) mediante SSE local, lo que permite conectarlo a Claude Code, Cline/Roo, Aider, Cursor, Hermes y Open WebUI.
- Capacidades multilingües: no disponible.
- Visión, audio o modo pensamiento: no disponible en la información proporcionada.

## Casos de uso

- Agente de código local en estación de trabajo: el modelo se sirve con `invram-run serve` en el puerto 8088 y se conecta a Claude Code o Cline/Roo mediante la API compatible con Anthropic/OpenAI. Es adecuado porque cabe en una RTX 3060 de 12 GB con ~4 GiB de headroom para el escritorio y el contexto, y mantiene 96,2 tok/s en código.
- Asistente de edición con parches unificados: para tareas de refactorización de un solo hunk o cambios acotados, el modelo genera diffs con 95% de éxito en tareas no-diff de AgentSmoke-50. No es recomendable para diffs multi-hunk grandes, donde la tasa estricta cae al 76-80%.
- Automatización de pipeline con salida JSON: con 10/10 en tareas JSON y 5,00 tok/step por decodificación especulativa, es apto para extracción estructurada y validación de esquemas en CI/CD sin depender de la nube.
- Análisis de repositorios y documentos largos: la ventana de 1M tokens con KV cache paginada a RAM permite cargar codebases o contratos extensos en una sola pasada, siempre que el host disponga de 16-32 GB de RAM.
- Servicio de atención al cliente multi-turno en local: 9/10 en tareas multi-turno de AgentSmoke-50 y compatibilidad con endpoints OpenAI permiten desplegar un chatbot sobre hardware de gama de entrada sin coste de API.
- Prototipado de agentes con tool calling en entornos air-gapped: al ser un fichero único firmado Ed25519 y no requerir tabla Engram externa, encaja en entornos sin conexión donde no se puede descargar un checkpoint de ~70 GB en BF16.
- Evaluación comparativa de cuantizaciones: útil como referencia para medir la degradación de perplejidad (12,1138 en WT2-8K frente a 8,7197 en BF16) y el impacto en tareas de agente antes de decidir entre la edición de 8 GB y la de 12 GB.

## Benchmarks y rendimiento

Resultados medidos por el autor en una RTX 3060 de 12 GB con `invram-run` v0.2.3+/v0.2.4 y flags por defecto:

| Benchmark | Resultado | Notas |
|---|---|---|
| JSON decode (MTP nativo) | 108,4 tok/s | 5,00 tok/step, 68,9% aceptación |
| Code decode (MTP nativo) | 96,2 tok/s | 4,18 tok/step, 59,0% aceptación |
| Prefill 8K (12.755 tokens) | 1.298,6 tok/s | 9,82 s TTFT, recall exacto |
| WT2-8K perplejidad | 12,1138 | Techo BF16: 8,7197 |
| WT2-8K top-1 agreement | 72,77% | Frente a BF16 |
| AgentSmoke-50 loop-free | 50/50 (100,0%) | 0 bucles infinitos |
| AgentSmoke-50 no-diff | 38/40 (95,0%) | 10/10 JSON, 10/10 Stop, 9/10 Grounding, 9/10 Multi-Turn |
| AgentSmoke-50 estricto (MTP=0) | 40/50 (80,0%) | — |
| AgentSmoke-50 estricto (MTP=1) | 38/50 (76,0%) | Diffs multi-hunk como principal carencia |
| TriviaQA-100 (zero-Engram) | 20/100 (20,0%) | 37,8 s de tiempo total |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni GPQA-Diamond para esta edición concreta en la información disponible. La model card menciona 58,1% en GPQA-Diamond para la edición de 12 GB (v1.1.5), no para esta.

## Requisitos de hardware

- VRAM para pesos: 7,978 GiB, con los 35B de pesos MoE al 100% en GPU y 0,0 GiB de offload de expertos a CPU.
- GPU recomendadas de 12 GB: RTX 3060, RTX 4070, RTX 5070, con ~4,0 GiB de VRAM libre para escritorio, contexto largo y MTP especulativo.
- GPU de 8 GB: el modelo cabe en VRAM (7,978 GiB), pero en tarjetas con compositor de escritorio se recomienda una de 10-12 GB o superior para dejar headroom de KV cache.
- Contexto de 1M: requiere 16-32 GB de RAM del host para el derrame de páginas frías de KV cache.
- Despliegue: exclusivamente mediante `invram-run` (v0.2.12+); no hay soporte de vLLM, llama.cpp, Ollama ni TGI para el formato `.g8d`.
- Latencia y throughput: 108,4 tok/s en JSON, 96,2 tok/s en código, 1.298,6 tok/s de prefill a 8K y 9,82 s de TTFT, medidos en RTX 3060 de 12 GB.
- Instalación: `pip install -U invram-run`, descarga con `hf download` y arranque con `invram-run serve --model ./qwen4-8gb-v1.2/Qwen4-35B-A3B-8GB-v1.2.g8d --port 8088`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| InVRAM Qwen4-35B-A3B-Gauss8D-8GB-1M (este) | 35B totales / 3B activos | 1M | `.g8d` 2-bit | `qwen4-apache2-invram-binary` | 108,4 tok/s JSON; AgentSmoke-50 estricto 76-80% |
| InVRAM Qwen4-35B-A3B-Gauss8D-12GB-1M (v1.1.5) | 35B totales / 3B activos | 1M | `.g8d` | `qwen4-apache2-invram-binary` | 70-85 tok/s; AgentSmoke-50 50/50; GPQA-Diamond 58,1%; TriviaQA 57-59% |
| Qwen/Qwen4-35B-A3B (base, BF16) | 35B totales / 3B activos | no disponible | safetensors | no disponible | Perplejidad WT2-8K 8,7197 (~70 GB en disco) |

La comparativa con alternativas fuera del ecosistema InVRAM (por ejemplo, cuantizaciones GGUF de Qwen4-35B-A3B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Degradación de calidad medible: la perplejidad en WT2-8K sube de 8,7197 (BF16) a 12,1138, y la tasa de acierto top-1 frente a BF16 cae al 72,77%. Es una cuantización de 2 bits, no lossless.
- Conocimiento factual muy limitado en modo zero-Engram: 20/100 en TriviaQA-100. Para tareas que dependan de conocimiento enciclopédico conviene usar la edición de 12 GB con tabla Engram en CPU.
- Diffs multi-hunk: la tasa estricta en AgentSmoke-50 baja al 76-80%, con los diffs unificados multi-hunk como principal carencia frente a la edición de 12 GB (50/50).
- Formato y runner propietarios: los pesos `.g8d` solo se cargan con `invram-run`, una librería marcada como "Patent Pending"; no hay interoperabilidad con vLLM, llama.cpp, Ollama ni TGI, lo que introduce dependencia de un proveedor único.
- Licencia personalizada: `qwen4-apache2-invram-binary` no es Apache 2.0 estándar pese al nombre; las condiciones comerciales deben consultarse en invram.ai antes de usarlo en producción.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingüe más allá del inglés sin verificación propia.
- Contexto de 1M dependiente de RAM del host: sin 16-32 GB de RAM el derrame de KV cache puede provocar degradación de latencia o fallos.
- Sesgos conocidos: no documentados en la información disponible; al heredar el comportamiento del modelo base, aplican los sesgos del mismo.
- Riesgo de alucinación: no cuantificado en la model card; el 20% en TriviaQA sugiere que el modelo puede inventar hechos cuando no tiene la información en el contexto.
- Advertencia de integridad: los pesos están firmados con Ed25519; verificar la firma antes de servir en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/InVRAM-Labs/Qwen4-35B-A3B-Gauss8D-8GB-1M
- Edición de 12 GB (v1.1.5): https://huggingface.co/InVRAM-Labs/Qwen4-35B-A3B-Gauss8D-12GB-1M
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web del proveedor: https://invram.ai
- Paquete `invram-run` en PyPI: https://pypi.org/project/invram-run/
- Benchmark AgentSmoke-50: https://github.com/invram-labs/agent-smoke-50
- Contacto enterprise: enterprise@invram.ai
