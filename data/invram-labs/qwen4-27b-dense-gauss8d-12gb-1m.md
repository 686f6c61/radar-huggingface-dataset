# InVRAM-Labs/Qwen4-27B-Dense-Gauss8D-12GB-1M

## Resumen

Qwen4-27B-Dense-Gauss8D-12GB-1M es una derivación cuantizada y empaquetada del modelo denso Qwen/Qwen3.8-27B, publicada por InVRAM Labs el 20 de diciembre de 2026. Su objetivo es ejecutar un modelo de 27.000 millones de parámetros con una ventana de contexto de hasta 1.048.576 tokens dentro de una GPU de 12 GB de VRAM, mediante un formato propietario de pesos (`.g8d`, Gauss8D) y un runtime nativo en C++17/CUDA llamado `invram-run`, sin Python, PyTorch ni CUDA Toolkit.

El paquete ocupa 13,912 GiB en disco e incluye el backbone denso junto con una cabeza de predicción multi-token (MTP) para decodificación especulativa. El autor reporta 11,277 GiB de asignación y 11,306 GiB de pico de VRAM en una RTX PRO 6000, y mediciones en vivo sobre una RTX 3060 de 12 GB. La relevancia principal es la reducción de huella de memoria: permite servir un modelo de 27B con contexto de 1M en GPUs de consumo, a cambio de depender de un runtime y una licencia propietarios.

El repo tiene 34 descargas y 0 likes en el momento de la consulta, y la ficha se actualizó el 28 de diciembre de 2026. No es un modelo oficial de Qwen/Alibaba Cloud, sino una derivación no afiliada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con cabeza MTP integrada para decodificación especulativa (detalle de capas y atención no disponible) |
| Parametros totales | 27B (según el nombre del modelo y el modelo base Qwen/Qwen3.8-27B; desglose exacto no disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) en 12 GB de VRAM; 8.192 tokens automáticos con MTP K=4 y 16.384 sin MTP según la configuración de arranque indicada |
| Tipos de cuantizacion | Formato propietario Gauss8D (`.g8d`), descrito por el autor como cuantización Gauss8D de 12 GB; no se detallan bits por peso ni esquemas alternativos |
| Idiomas soportados | No disponible |
| Licencia | `other` / `invram-binary-license` (propietaria, definida en el archivo LICENSE del repo) |
| Formato de pesos | `.g8d` (Gauss8D); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de 27B parámetros derivado de Qwen/Qwen3.8-27B, al que InVRAM Labs añade una cabeza de Multi-Token Prediction (MTP) incrustada en el mismo archivo de pesos para decodificación especulativa. El autor indica que la cuantización Gauss8D reduce el peso a 13,912 GiB con "0 MB de CPU Engram" y "0 capas descargadas a CPU", es decir, sin offload de capas fuera de la GPU. No se especifica el número de capas, cabezas de atención, dimensión del modelo, tipo de atención (completa o lineal) ni la composición de los datos de entrenamiento.

No hay información sobre tokens de entrenamiento, composición del dataset, RLHF/DPO ni ajuste fino posterior al modelo base. La única innovación técnica documentada es el pipeline de compresión y ejecución: cuantización Gauss8D, MTP para decodificación especulativa (K=4 en la configuración por defecto) y un motor CUDA con kernels AOT precompilados para arquitecturas desde Pascal `sm_61` hasta Blackwell GB10 `sm_121`, sin `.ptx` ni Python en tiempo de ejecución.

## Capacidades

- Generación de texto conversacional en modo chat (`text-generation`, `conversational`).
- Ventana de contexto de hasta 1M tokens, con configuración automática de KV cache ajustada a la VRAM disponible.
- Tool calling / function calling a través de los endpoints OpenAI `/v1/chat/completions` con soporte de `tools=[]`.
- Salida estructurada mediante `response_format` con una gramática JSON (`JsonGrammarFSM`).
- Compatibilidad con la API nativa de Anthropic (`/v1/messages` y `/v1/messages/count_tokens`), lo que permite conectarse a Claude Code.
- Decodificación especulativa mediante cabeza MTP integrada (activable o desactivable con `--no-mtp`).
- Integración con agentes y clientes de código (OpenCode, Cursor, Cline/Roo, Aider, Open WebUI).
- Capacidades multilingües: no disponible (idiomas no declarados en la model card).
- Visión, audio o modalidades adicionales: no disponible.

## Casos de uso

- Asistente de código local en GPU de consumo: el modelo expone endpoints compatibles con Anthropic y OpenAI, por lo que puede conectarse a Claude Code, Aider o Cline apuntando al servidor local en `127.0.0.1:8088`. Encaja en equipos con una RTX 3060 de 12 GB porque el paquete cabe en 11,3 GiB de VRAM sin offload.
- Atención al cliente con conversaciones multi-turno largas: la ventana de hasta 1M tokens permite mantener historiales extensos y documentos de referencia en el mismo contexto sin estrategias de truncado agresivas.
- Procesamiento de documentos extensos en local: análisis, resumen o extracción sobre contratos, informes o bases de conocimiento de cientos de miles de tokens, con la salvedad de que la ventana efectiva depende de la configuración de KV cache (8.192 con MTP K=4, 16.384 sin MTP en el arranque por defecto en 12 GB).
- Agentes con salida estructurada: el soporte de `tools=[]` y `JsonGrammarFSM` permite construir pipelines donde el modelo debe devolver JSON válido para invocar funciones o rellenar esquemas.
- Servidor de inferencia en entornos sin Python: al ejecutarse con un binario C++17/CUDA autocontenido, es adecuado para imágenes de contenedor mínimas, servidores endurecidos o despliegues donde no se permite instalar PyTorch.
- Prototipado de agentes de codificación en estaciones de trabajo: la combinación de contexto largo, tool calling y API compatible con Anthropic reduce el trabajo de integración con clientes existentes.
- Inferencia en redes aisladas (air-gapped): el autor menciona compresión con retención cero y atestación de purga Ed25519 en su oferta enterprise; en la versión pública, la descarga y verificación por SHA-256 permiten operar sin conexión tras la instalación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) para este modelo en la información disponible. La model card solo incluye mediciones de rendimiento del runtime y de la variante Coder-DevEdition del mismo autor (`Coordinator-SWE-20`, `Daily-Driver-24`, `29,21 tok/s` en MTP en frío sobre RTX 3060), que no corresponden a este checkpoint y no permiten comparar calidad del modelo base.

| Metrica | Valor |
|---|---|
| MMLU | No disponible |
| HumanEval | No disponible |
| GSM8K | No disponible |
| Throughput medido en este modelo | 29,21 tok/s en la variante Coder-DevEdition (no confirmado para este checkpoint) |

## Requisitos de hardware

- VRAM estimada: 11,277 GiB de asignación y 11,306 GiB de pico verificados en RTX PRO 6000, con un archivo de pesos de 13,912 GiB en disco. Cabe en GPUs de 12 GB (12.288 MiB) según la verificación del autor en RTX 3060 12 GB.
- GPU recomendadas: RTX 3060 12 GB (verificada en vivo), RTX PRO 6000 (medición de pico), y cualquier GPU NVIDIA desde Pascal `sm_61` hasta Blackwell GB10 `sm_121` gracias a los 10 kernels AOT incluidos.
- Cabe en GPU de consumo: sí, en modelos con 12 GB o más de VRAM.
- Opciones de despliegue: exclusivamente `invram-run v0.3.3` (binario nativo C++17/CUDA para Linux x86-64 y Windows x64 experimental). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado que los pesos están en formato propietario `.g8d`.
- Interfaz: servidor HTTP/SSE con endpoints OpenAI (`/v1/chat/completions`, `/v1/messages`) en el puerto 8088.
- Latencia y throughput: no disponibles para este checkpoint concreto.
- Plataformas: Linux x86-64 (producción) y WSL2; Windows x86-64 marcado como experimental y no probado en hardware GPU real según el propio autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| InVRAM-Labs/Qwen4-27B-Dense-Gauss8D-12GB-1M | 27B denso | Hasta 1M (configuración automática de KV cache) | `.g8d` + `invram-run` | `invram-binary-license` (propietaria) | Derivado no oficial de Qwen3.8-27B; sin benchmarks publicados |
| Qwen/Qwen3.8-27B (modelo base) | 27B denso | No disponible en la información proporcionada | Pesos estándar de Qwen (safetensors) | Licencia de Qwen (no detallada aquí) | Modelo oficial; requiere cuantización externa para caber en 12 GB |
| InVRAM-Labs/Qwen4-27B-12GB-1M-Gauss8D-Coder-DevEdition | 27B denso | Hasta 1M | `.g8d` + `invram-run` | `invram-binary-license` | Variante especializada en código del mismo autor; reporta 18/20 en Coordinator-SWE-20 y 29,21 tok/s en RTX 3060 |
| Alternativas open source cuantizadas a 4 bits de modelos 27-32B (por ejemplo, variantes GGUF) | 27-32B | Variable según implementación | GGUF + llama.cpp/Ollama | Según modelo base | No disponible como comparación numérica en la información proporcionada |

No hay datos de rendimiento publicados para este checkpoint que permitan una comparación cuantitativa con el modelo base ni con alternativas.

## Limitaciones y advertencias

- Licencia propietaria `invram-binary-license`: las condiciones de uso comercial, redistribución y modificación están en el archivo LICENSE del repo y no se detallan en la model card. Es imprescindible revisarlas antes de usar el modelo en producción.
- Dependencia total del runtime propietario `invram-run`: los pesos en formato `.g8d` no son compatibles con vLLM, llama.cpp, Ollama, TGI ni con las herramientas habituales del ecosistema Hugging Face. El autor indica que la versión Windows es experimental y no está probada en GPU real.
- Modelo no oficial: derivación no afiliada ni respaldada por Qwen/Alibaba Cloud; los cambios de cuantización pueden degradar la calidad respecto al modelo base, y no hay benchmarks publicados que lo cuantifiquen.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad ni de comportamiento en contextos largos, por lo que el uso con ventanas de hasta 1M tokens requiere validación propia.
- Idiomas y sesgos: no se declaran los idiomas soportados ni se documentan sesgos conocidos.
- Contexto efectivo limitado en la práctica: en 12 GB, la configuración por defecto arranca con 8.192 tokens automáticos con MTP K=4 o 16.384 sin MTP; alcanzar 1M requiere ajustar la gestión de KV cache y disponer de VRAM suficiente.
- Observabilidad y soporte: el proyecto es muy reciente (creado el 20 de diciembre de 2026, 34 descargas) y no hay historial de mantenimiento ni comunidad que respalde la estabilidad en producción.
- El autor menciona funcionalidades enterprise (Crusher Pro, guardrails, atestación Ed25519) que no forman parte de esta release pública.

## Enlaces

- Hugging Face: https://huggingface.co/InVRAM-Labs/Qwen4-27B-Dense-Gauss8D-12GB-1M
- Variante Coder DevEdition: https://huggingface.co/InVRAM-Labs/Qwen4-27B-12GB-1M-Gauss8D-Coder-DevEdition
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Sitio del autor: https://invram.ai
- Contacto enterprise: mailto:enterprise@invram.ai
- Release del runtime `invram-run v0.3.3`: https://github.com/invram-labs/invram-run/releases/tag/v0.3.3
- Documentación para agentes de código (`AGENTS.md`): https://huggingface.co/InVRAM-Labs/Qwen4-27B-Dense-Gauss8D-12GB-1M/blob/main/AGENTS.md
- Checksums del repo: https://huggingface.co/InVRAM-Labs/Qwen4-27B-Dense-Gauss8D-12GB-1M/blob/main/SHA256SUMS.txt
- Licencia: https://huggingface.co/InVRAM-Labs/Qwen4-27B-Dense-Gauss8D-12GB-1M/blob/main/LICENSE
