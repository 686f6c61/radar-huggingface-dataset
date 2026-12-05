# darioooooo0o/ctxprune-small

## Resumen

ctxprune-small es un clasificador de tokens de 140,6 millones de parámetros desarrollado por darioooooo0o (usuario de Hugging Face, autor también del paquete `ctxprune`) que tiene como objetivo comprimir texto antes de que lo lea un modelo de lenguaje grande. En lugar de generar resúmenes, el modelo **elimina** las palabras y fragmentos menos relevantes de la entrada, de modo que el texto resultante ocupa aproximadamente la mitad de tokens pero conserva la información que un agente o un LLM necesita para responder. Se presenta como sucesor de LLMLingua-2 de Microsoft, pero entrenado específicamente con el tipo de texto que consumen los agentes: salidas de herramientas (JSON, logs, trazas de pila, diffs, listados de directorios), código, documentos y conversaciones.

El modelo se construye sobre `jhu-clsp/mmBERT-small`, un encoder ModernBERT multilingüe, y se distribuye como `token-classification` con pesos en safetensors y ONNX (fp32 e int8). Su rasgo diferencial es que reconstruye el texto a partir de spans completos del original, de manera que identificadores, rutas, URLs, direcciones IP y versiones nunca se parten ni se reespacian, un problema conocido de LLMLingua-2. Además, incluye un modo `protect` que garantiza que ningún identificador se elimine, algo crítico en salidas de herramientas y logs.

Es relevante ahora porque el coste y la latencia de los agentes basados en LLM dependen en gran medida del tamaño del contexto que se les inyecta; comprimir la salida de herramientas antes de pasarla al modelo reduce tokens de entrada sin requerir un modelo generativo auxiliar. La licencia Apache-2.0 y el entrenamiento con datos permisivos (frente a las etiquetas CC BY-NC-SA de LLMLingua-2) facilitan su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base mmBERT-small) para token classification |
| Parametros totales | 140.642.306 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX fp32, ONNX int8; pesos PyTorch en safetensors |
| Idiomas soportados | multilingual, en, de, fr, es, pt, it, nl, pl, ru, zh, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT (variante `mmBERT-small` de jhu-clsp) adaptado a clasificación de tokens binaria: para cada token de la entrada predice si debe conservarse o eliminarse. La compresión se materializa reconstruyendo el texto a partir de los spans de tokens conservados, lo que preserva la integridad de identificadores y evita la tokenización fragmentada. El paquete `ctxprune` ofrece backends ONNX (por defecto, int8 en CPU, sin PyTorch) y PyTorch, y el modelo se distribuye con archivos ONNX incluidos.

El entrenamiento se realizó sobre un conjunto de datos que la model card enumera: `SWE-bench/SWE-smith-trajectories`, `nebius/SWE-rebench-openhands-trajectories`, `Agent-Ark/Toucan-1.5M`, `codeparrot/github-code-clean`, `HuggingFaceFW/fineweb-edu`, `HuggingFaceFW/fineweb-2` y `OpenAssistant/oasst2`. No se detalla el número total de tokens ni la composición exacta por fuente. Las etiquetas de entrenamiento fueron generadas por un lector Qwen3.8-27B, según la model card. No se menciona RLHF ni DPO; el objetivo es supervisado a nivel de token. La innovación destacable es el modo `protect` (y `protect="auto"` en la versión 0.4 del paquete), que fuerza la conservación de identificadores, y la reconstrucción por spans completos.

## Capacidades

- Compresión extractiva de texto: elimina tokens poco relevantes y reconstruye el texto con spans completos del original.
- Preservación de identificadores: IDs, rutas, URLs, IPs, versiones y números se mantienen intactos; con `protect=True` se garantiza que no se elimine ninguno.
- Procesamiento de salidas de herramientas: JSON, logs, trazas de pila, diffs y listados de directorios.
- Compresión de código y de documentos.
- Compresión de conversaciones (chat).
- Multilingüe: inglés, alemán, francés, español, portugués, italiano, neerlandés, polaco, ruso, chino y japonés.
- Compresión consciente de la consulta (`protect="auto"` con `query`), que conserva texto técnico relevante para la pregunta.
- Integración con agentes de código (Claude Code, Codex, Hermes, Pi, OpenCode, dsh) mediante hooks sin modelo.
- Integraciones con LangChain y LlamaIndex, servidor HTTP local (`ctxprune serve`) y uso en navegador con transformers.js.
- No es un modelo generativo: no produce texto nuevo ni razona; su única función es clasificar tokens para comprimir.

## Casos de uso

- Compresión de salidas de herramientas en agentes de código: antes de inyectar un log de tests o un diff en el contexto del LLM, `ctxprune.prune(tool_output, keep=0.5, protect=True)` reduce aproximadamente a la mitad los tokens conservando IDs, rutas y números de línea. Es adecuado porque el modelo está entrenado con trayectorias de SWE-bench y SWE-rebench.
- Reducción de coste en pipelines RAG: comprimir documentos recuperados antes de pasarlos al generador disminuye tokens de entrada; conviene usar `protect="auto"` con la consulta para no perder pasajes relevantes.
- Atención al cliente con contexto largo: comprimir historiales de conversación multi-turno y documentación de soporte antes de enviarlos al LLM, manteniendo nombres de producto, números de pedido y versiones.
- Procesamiento de logs en producción: un pipeline que recibe logs de aplicación puede comprimirlos en CPU (ONNX int8, ~93 ms por chunk de 500 tokens) antes de enviarlos a un sistema de análisis o a un LLM de diagnóstico.
- Integración en agentes de terminal: los hooks de `ctxprune install --all` reducen el contexto de Claude Code, Codex u OpenCode sin usar el modelo, mientras que el modelo se emplea en la API de poda de tokens.
- Despliegue en el navegador: la demo con transformers.js permite comprimir texto localmente sin subir datos a un servidor, útil para entornos con requisitos de privacidad.
- Preprocesado en servidores HTTP: `ctxprune serve` expone un endpoint `POST localhost:8719/compress` para que otros servicios compriman texto antes de llamar al LLM.

## Benchmarks y rendimiento

Los datos publicados en la model card (no verificados de forma independiente):

| Benchmark | ctxprune-small | LLMLingua-2-large | Kompress-v2-base | Notas |
|---|---|---|---|---|
| QA exacta (SQuAD v2 + HotpotQA), 50% tokens | 51,5% | no disponible en esta comparación | 36,5% | 400 preguntas, lector Qwen3.8-27B; IC de la diferencia +10,5 a +19,5 |
| QA exacta (agent-text set), 50% tokens | 68,8% | 53,4% | no disponible | Lector independiente DeepSeek V4 Flash |
| Supervivencia de identificadores (30 salidas de herramientas, 50% conservado) | 99,6% con `protect`; 45,8% sin `protect` | 94,6% (large); 72,9% (base) | no disponible | IDs, rutas, versiones, URLs y números verbatim |
| Latencia por chunk de 500 tokens en CPU | ~102 ms (ONNX fp32); ~93 ms (int8) | ~600 ms (large) | no disponible | — |

La model card indica además que, a igual proporción de tokens conservados, la precisión de QA es +15 puntos superior a LLMLingua-2-large al 50% y +21 puntos al 33%, con ganancias en salidas de herramientas, texto de agente y código, pero que en prosa web multilingüe LLMLingua-2-large sigue siendo mejor.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 140,6 M de parámetros; en fp32 ocupa unos 0,56 GB y en int8 unos 0,14 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; el backend ONNX int8 está pensado para CPU. Con GPU, cualquier RTX 3060 o superior es más que suficiente.
- Cabe en GPU consumer: sí, en todas, e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: `ctxprune` (ONNX con onnxruntime, o PyTorch con `ctxprune[torch]`), servidor HTTP `ctxprune serve`, transformers.js en navegador, integraciones LangChain y LlamaIndex, y hooks de agentes sin modelo.
- Latencia y throughput: ~102 ms por chunk de 500 tokens en CPU con ONNX fp32 y ~93 ms con int8, según la model card. No se publica throughput agregado ni latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ctxprune-small | 140,6 M | no disponible | Clasificador de tokens extractivo, entrenado para salidas de herramientas y agentes | Apache-2.0 | Hugging Face, ONNX incluido, paquete `ctxprune` |
| LLMLingua-2-large | no disponible en la información | no disponible | Clasificador de tokens extractivo (XLM-RoBERTa large) | Etiquetas de entrenamiento CC BY-NC-SA | Hugging Face, paquete LLMLingua |
| LLMLingua-2-base | no disponible en la información | no disponible | Clasificador de tokens extractivo (XLM-RoBERTa base) | Etiquetas de entrenamiento CC BY-NC-SA | Hugging Face, paquete LLMLingua |
| Kompress-v2-base | no disponible en la información | no disponible | Compresor de contexto | no disponible | Hugging Face |

La comparación se basa en los datos de la model card; no se dispone de evaluación independiente de los tres modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no responde preguntas ni razona; solo elimina tokens. La calidad final depende del lector LLM que consuma el texto comprimido.
- Sin `protect=True`, el modelo puede eliminar identificadores: en la evaluación de la model card solo sobrevivió el 45,8% de IDs sin protección, frente al 99,6% con ella. Es obligatorio activarlo para salidas de herramientas y logs.
- En prosa web multilingüe, LLMLingua-2-large obtiene mejores resultados según la propia model card; el modelo está optimizado para texto de agentes, código y documentos técnicos.
- Riesgo de pérdida de información: al ser extractivo, puede eliminar matices, negaciones o contexto relevante si el clasificador se equivoca; conviene validar la tasa de conservación (`keep`) en cada caso de uso.
- Sesgos: no se documentan sesgos específicos; al entrenarse con código de GitHub, FineWeb, FineWeb-2 y OASST2, puede heredar sesgos de esas fuentes.
- Idiomas: aunque la lista incluye once idiomas, no se publican métricas por idioma; el rendimiento en idiomas distintos del inglés no está cuantificado.
- Longitud de contexto: no disponible; el uso se plantea por chunks (la latencia se mide en chunks de 500 tokens).
- Licencia Apache-2.0 para los pesos, pero conviene revisar las licencias de los datasets de entrenamiento si se redistribuye el modelo.
- Las cifras de benchmarks proceden de la model card del autor y no de una evaluación independiente; deben tomarse como indicativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darioooooo0o/ctxprune-small
- Demo en el navegador (Space): https://huggingface.co/spaces/darioooooo0o/ctxprune
- Repositorio del paquete ctxprune: https://github.com/riceharvest/ctxprune
- Changelog de ctxprune: https://github.com/riceharvest/ctxprune/blob/main/CHANGELOG.md
- Documentación de benchmarks de identificadores: https://github.com/riceharvest/ctxprune/blob/main/docs/bench/llmlingua_facts.md
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- LLMLingua-2 (modelo comparable): https://huggingface.co/microsoft/llmlingua-2-xlm-roberta-large-meetingbank
- Issue upstream de LLMLingua sobre detección de tokenizer: https://github.com/microsoft/LLMLingua/issues/261
- Perfil del autor en X: https://x.com/imdariotoo
