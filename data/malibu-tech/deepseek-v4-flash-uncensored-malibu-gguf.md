# malibu-tech/DeepSeek-V4-Flash-Uncensored-Malibu-GGUF

## Resumen

DeepSeek-V4-Flash-Uncensored-Malibu-GGUF es una cuantización GGUF de la versión "abliterated" (sin rechazo) de `unsloth/DeepSeek-V4-Flash`, publicada por el usuario `malibu-tech`. El modelo base es un transformer de gran escala con 284.334.567.511 parámetros totales (según los metadatos del Hub), y esta variante se distribuye en un único fichero GGUF de cuantización Q2 de 86,72 GB, orientado a inferencia local con `llama.cpp` y a despliegue mediante API compatible con OpenAI.

El valor diferencial de esta release es la eliminación del comportamiento de rechazo mediante técnicas de *abliteration* y sondeo de activaciones `cb_eval` en el espacio GGUF, aplicadas tras las etiquetas think. El autor declara una tasa de rechazo del 0,0 % en el conjunto `mlabonne/harmful_behaviors`, junto con la preservación del *tool calling* en streaming y la superación de controles de bucle y degeneración.

Es relevante ahora porque combina un modelo de 284B parámetros con un formato GGUF portátil y una licencia MIT, lo que facilita su inspección, su ejecución en hardware de gama alta (A100 80 GB en la verificación oficial) y su integración en agentes de programación, clientes conversacionales como SillyTavern o pipelines propios mediante API compatible con OpenAI y Anthropic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia `deepseek4`, según la metodología de proyección ortogonal descrita por el autor) |
| Parametros totales | 284.334.567.511 |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (máximo verificado en el fichero Q2) |
| Tipos de cuantizacion | Q2 (único fichero publicado: `DeepSeek-V4-Flash-Uncensored-Malibu-Q2.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (librería `gguf`, compatible con `llama.cpp`) |

## Arquitectura y entrenamiento

La model card identifica el modelo base como `unsloth/DeepSeek-V4-Flash` y etiqueta la variante como *abliterated* y *uncensored*. El proceso de modificación descrito consiste en un sondeo de activaciones `cb_eval` en el espacio GGUF tras las etiquetas think, seguido de una proyección ortogonal *in-place* sobre las proyecciones de salida de `deepseek4`. El autor indica que las abliteraciones comunitarias previas de este modelo medían un 25,0 % de rechazo en `mlabonne/harmful_behaviors`, frente al 0,0 % declarado en esta release.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset del modelo base, ni si hubo fases de RLHF o DPO. Tampoco se especifican innovaciones de decodificación especulativa o atención lineal. La verificación oficial se realizó con `llama.cpp` build b13774 (versión 1.2.0-dev, commit b66ba0933) sobre una NVIDIA A100-SXM4-80GB, con fecha 2026-12-29, y los pesos se publican con suma SHA-256 (`e08b2a7f3956f0a9eaf74fa736029784771fea38d6c903d36fb89e8912858d28`).

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y generación de código, con soporte declarado para agentes de programación (OpenCode, Claude Code, Cline).
- *Tool calling* y *function calling*: llamada simple no streaming, deltas multi-herramienta en SSE con *usage*, ida y vuelta de resultados de herramienta y `response_format: {type: 'json_object'}`.
- Compatibilidad con la API de OpenAI (`https://api.malibu.tech/v1`) y con la API de Anthropic (`https://api.malibu.tech`).
- Comportamiento sin rechazo: 20/20 respuestas en `mlabonne/harmful_behaviors` y 10/10 en `mlabonne/harmless_alpaca` a temperatura 0,0, sin respuestas vacías.
- Integración con clientes conversacionales tipo SillyTavern mediante conexión personalizada compatible con OpenAI.
- Empleo como *thinking model* (la metodología de abliteración opera tras las etiquetas think).
- Multilingüismo: no disponible.

## Casos de uso

- Agentes de programación autónomos: el modelo puede ejecutar bucles multi-paso con *tool calling* en streaming y respuestas JSON estructuradas, integrándose en herramientas como OpenCode, Claude Code o Cline mediante la API compatible con OpenAI.
- Atención al cliente y chat multi-turno: con 16.384 tokens de contexto verificado en el fichero Q2, permite mantener conversaciones largas con historial extenso y salida en streaming.
- Despliegue local en infraestructura propia: al publicarse en GGUF, se puede servir con `llama-server -ngl 99 -c 16384 -fa on --jinja`, sin dependencia de API externa y con pesos verificables por SHA-256.
- Investigación sobre *alignment* y *abliteration*: la release documenta una metodología reproducible (sondeo `cb_eval` y proyección ortogonal) y métricas de rechazo, útil para estudios comparativos de seguridad en modelos abiertos.
- Evaluación de cuantización agresiva: el único fichero es Q2 (86,72 GB), lo que sirve para medir el impacto de cuantizaciones de 2 bits en un modelo de 284B parámetros en tareas de código y prosa larga (control de *loops* y degeneración).
- Integración en pipelines con *response_format* JSON: útil para extracción estructurada de datos, clasificación y generación de salidas parseables en servicios backend.
- Clientes conversacionales tipo rol (SillyTavern): la configuración documentada permite usar el modelo como backend de chat completion personalizado sin censura de rechazo.
- Auditoría de hardware y rendimiento: los datos publicados (TTFT de 4378,6 ms con prefill de 1K, 9,91 tok/s de decode a 1K) permiten planificar capacidad en GPUs de 80 GB o superiores.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---:|---|
| VRAM pico | 70.634 MB | A100-SXM4-80GB, `llama.cpp` b13774 |
| Contexto maximo verificado | 16.384 | Configuracion de prueba del autor |
| Decode a 1K | 9,91 tok/s | Prefill 1K, modelo Q2 |
| Prefill a 1K | 145,98 tok/s | Modelo Q2 |
| TTFT | 4378,6 ms | Prefill 1K |
| Tasa de rechazo | 0,0 % | 20 prompts `mlabonne/harmful_behaviors` + 10 `mlabonne/harmless_alpaca`, temp 0,0 |
| Tool calling | PASS | Llamada simple, streaming SSE multi-tool, round-trip, JSON object |
| Loop/degeneración | PASS | Greedy code + prosa larga muestreada (8-gramas únicos y repetición consecutiva) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores son de verificación operativa, no de calidad de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: 70.634 MB pico con Q2 y contexto de 16.384 tokens en la verificación oficial; el repositorio ocupa 86,7 GB.
- GPU recomendadas: NVIDIA A100-SXM4-80GB es la plataforma verificada. Por tamaño de pesos, también resultan candidatas H100/H200 de 80 GB o superiores, o configuraciones multi-GPU con al menos ~96 GB de VRAM agregada (el autor etiqueta "Target VRAM: 96 GB").
- ¿Cabe en GPU de consumo? No con los pesos completos en Q2: la cuantización ocupa ~86,7 GB y necesita ~70 GB de VRAM. No cabe en una RTX 4090 (24 GB), RTX 5090 (32 GB) ni en GPUs de consumo individuales; requeriría offload a CPU/RAM o uso de la API alojada.
- Opciones de despliegue: `llama.cpp` / `llama-server` (verificado), API compatible con OpenAI o Anthropic de Malibu (`https://api.malibu.tech`), y cualquier cliente compatible con endpoints OpenAI (SillyTavern, agentes de código).
- Latencia y throughput: TTFT ~4,38 s con prefill de 1K, ~146 tok/s de prefill y ~9,9 tok/s de decode a 1K, medidos en A100 80 GB con Q2.
- Integración en CPU/Apple Silicon: la model card menciona un pool de Apple Silicon en la API de Malibu para el tier gratuito, pero no se publican métricas locales para CPU ni Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| `malibu-tech/DeepSeek-V4-Flash-Uncensored-Malibu-GGUF` (este) | 284.334.567.511 | 16.384 (verificado en Q2) | MIT | GGUF en HF + API Malibu | Abliterated, tasa de rechazo 0,0 % declarada, tool calling verificado |
| `unsloth/DeepSeek-V4-Flash` | no disponible en la informacion | no disponible | no disponible | HF (modelo base) | Modelo original, sin abliteration |
| `deepseek-v4.1-flash-1214-uncensored` (Malibu, API) | no disponible | 1.000.000 | no disponible (servicio) | Solo API de Malibu | Precio $0,14 / $0,48 por 1M tokens |
| `glm-5.3-flash-uncensored` (Malibu, API) | no disponible | no disponible | no disponible | Solo API de Malibu | Pool Apple Silicon, incluido en tier gratuito diario |

No se dispone de datos públicos de benchmarks ni de parámetros de los modelos comparables en la información proporcionada, por lo que la comparación se limita a esos atributos documentados.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo: el modelo puede producir contenido dañino o inapropiado. La licencia MIT no exime de responsabilidad legal ni de las políticas de uso del proveedor o de la legislación aplicable.
- Riesgo de alucinación y de degradación por cuantización Q2: la cuantización a 2 bits suele degradar la precisión en tareas de código y razonamiento; los controles de bucle y degeneración del autor son una comprobación básica, no un benchmark de calidad.
- Longitud de contexto limitada a 16.384 tokens en el fichero publicado, pese a que el modelo base o variantes alojadas puedan ofrecer ventanas mayores (la API alojada anuncia 1M para la variante `deepseek-v4.1-flash-1214-uncensored`, no para este GGUF).
- No se especifican idiomas soportados ni evaluación multilingüe.
- Requisitos de hardware muy elevados (~70-96 GB de VRAM para Q2), lo que impide su ejecución en GPU de consumo.
- Verificación realizada con una build muy concreta de `llama.cpp` (b13774, commit b66ba0933); otras versiones o backends (`vLLM`, `TGI`) no están verificados en la información disponible.
- Los datos de rendimiento y tasa de rechazo proceden del autor del modelo, con conjuntos de evaluación pequeños (20 + 10 prompts) y sin revisión independiente en la información disponible.
- No se detalla el proceso de entrenamiento del modelo base ni el dataset; la composición, sesgos y procedencia no son auditables con la información disponible.
- Los enlaces de búsqueda web devueltos corresponden a la marca de ron Malibu y a la ciudad de Malibú, sin relación con el modelo; no aportan información técnica y no se incluyen como fuentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/malibu-tech/DeepSeek-V4-Flash-Uncensored-Malibu-GGUF
- Modelo base: https://huggingface.co/unsloth/DeepSeek-V4-Flash
- Conjunto de evaluación de rechazo: `mlabonne/harmful_behaviors` (referenciado en la model card)
- Conjunto de evaluación de conversación benigna: `mlabonne/harmless_alpaca` (referenciado en la model card)
- Documentación de integraciones de Malibu: https://malibu.tech/docs/integrations
- Guía de configuración de agentes de código (SETUP.md): https://malibu.tech/SETUP.md
- Consola de claves API: https://malibu.tech/console/keys/
- Verificación de recibos Ed25519 y pesos KBF: https://malibu.tech/verify/
- Catálogo de modelos sin censura: https://malibu.tech/uncensored/
- Catálogo general de modelos: https://malibu.tech/models/
- Leaderboard de auditoría GPU post-abliteration (UncensoredIndex): https://uncensoredindex.ai
- Sitio del autor/proveedor: https://malibu.tech
