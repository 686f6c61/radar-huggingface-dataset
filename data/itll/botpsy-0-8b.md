# ITLL/BotPsy-0.8B

## Resumen
BotPsy-0.8B es un modelo de lenguaje causal de 0,8B parámetros desarrollado por Tether AI Research (Tether Data, S.A. de C.V.) y publicado bajo el identificador ITLL/BotPsy-0.8B en Hugging Face. Se trata de un fine-tuning de Qwen3.5-0.8B orientado específicamente a tool calling y flujos agénticos, diseñado para despliegue on-device y en dispositivos edge. Su propuesta de valor es clara: doblar la capacidad agéntica de su modelo base manteniendo un tamaño reducido.

El modelo emplea la arquitectura híbrida de Qwen3.5, que combina Gated DeltaNet con atención con compuertas, y se distribuye en formato safetensors BF16, con versiones GGUF (BF16, Q8_0 y Q4_K_M) en un repositorio hermano. Soporta modo de razonamiento (etiquetas think) y está entrenado para actuar como asistente personal que invoca herramientas en dominios como búsqueda web, viajes, comercio, operaciones de negocio, control de dispositivos, gestión de archivos, calendario y mensajería. Su relevancia actual radica en que, según los datos del autor, supera a modelos de hasta 1,2B parámetros en seis benchmarks de uso de herramientas y agentes, e incluso a Qwen3.5-2B-Think en cinco de ellos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet + atención con compuertas (arquitectura Qwen3.5) |
| Parametros totales | 852.985.920 (0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (repositorio principal); BF16, Q8_0 y Q4_K_M GGUF en repositorio hermano |
| Idiomas soportados | Inglés (recomendado); etiqueta de idioma: en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio separado |

## Arquitectura y entrenamiento
BotPsy-0.8B se construye sobre Qwen3.5-0.8B, un modelo causal con arquitectura híbrida que combina capas de Gated DeltaNet (un mecanismo de atención lineal recurrente) con capas de atención con compuertas. Según la model card, el modelo se utiliza en modo solo texto, aunque la etiqueta del pipeline en el Hub incluye image-text-to-text. El modelo base tiene 852.985.920 parámetros y se distribuye en BF16.

El entrenamiento consistió en un fine-tuning del modelo base Qwen3.5-0.8B orientado a tool calling y comportamiento agéntico. La model card indica que todos los modelos evaluados se ejecutaron en modo thinking con un harness de evaluación compartido, y que BotPsy se sirvió desde los pesos BF16 con vLLM. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es el propio proceso de especialización: el modelo mejora simultáneamente en uso de herramientas (BFCL v4 de 23,4 a 44,0) y en seguimiento de instrucciones (IFEval de 59,7 a 90,8), sin degradar el conocimiento general (MMLU-Pro de 41,6 a 48,9).

## Capacidades
- Generación de texto conversacional en inglés con modo de razonamiento (thinking mode, activable con `enable_thinking=True`).
- Tool calling y function calling: invocación de herramientas externas con esquemas de funciones.
- Comportamiento agéntico multi-paso: planificación y ejecución de tareas encadenadas.
- Capacidad de abstención: el modelo está entrenado para rechazar la llamada a herramientas cuando ninguna es apropiada (puntuación de 86,1 en las pruebas de alucinación de BFCL v4).
- Seguimiento de instrucciones reforzado (IFEval 90,8; IFBench 55,9).
- Razonamiento general y conocimiento (GPQA Diamond 38,1; MMLU-Pro 48,9).
- Conversaciones multi-turno con cumplimiento de políticas estrictas (τ²-bench telecom 82,5).
- Dominios de aplicación declarados: búsqueda web e investigación, viajes y estilo de vida, comercio y finanzas, operaciones de negocio y atención al cliente, control de dispositivos y vehículos, archivos y documentos, calendario, correo y mensajería.

## Casos de uso
- Asistente personal on-device: el modelo está diseñado para ejecutarse en dispositivos edge y gestionar tareas cotidianas mediante invocación de herramientas (calendario, correo, archivos), aprovechando su tamaño de 0,8B para caber en hardware con recursos limitados.
- Atención al cliente automatizada multi-turno: en τ²-bench telecom obtiene 82,5, por delante de Qwen3.5-2B-Think (69,3), lo que lo hace adecuado para conversaciones largas con cumplimiento de políticas y actuación en nombre del cliente.
- Agentes de búsqueda e investigación web: con BrowseComp-Plus (4,5 frente a 2,8 de Qwen3.5-2B-Think), puede orquestar búsquedas y síntesis de resultados en flujos de investigación sencillos.
- Automatización de comercio y finanzas: sus puntuaciones multi-paso en comercio y servicios (58,3, la más alta de los modelos probados) lo respaldan para flujos transaccionales con múltiples pasos y llamadas a APIs.
- Control de dispositivos y sistemas: en gestión de dispositivos y sistemas obtiene 46,1 (frente a 31,9 del siguiente mejor), útil para agentes que operan ajustes, archivos o comandos del sistema.
- Pipelines de function calling en producción: al soportar tool calling con abstención fiable (86,1 en pruebas de alucinación), puede integrarse como router de herramientas en backends donde deba decidir cuándo invocar y cuándo responder directamente.
- Prototipado rápido de agentes en local: con versiones GGUF Q4_K_M y Q8_0 para llama.cpp y el SDK QVAC, permite iterar en flujos agénticos sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

Todos los modelos evaluados en modo thinking con un harness compartido; BotPsy servido desde pesos BF16 con vLLM.

| Benchmark | BotPsy-0.8B | Qwen3.5-0.8B-Think (base, 1×) | Qwen3.5-2B-Think (2,5×) | LFM2.5-1.2B-Think (1,5×) | MiniCPM5-1B-Think (1,25×) |
|---|---|---|---|---|---|
| BFCL v4 | **44,0** | 23,4 | 37,7 | 28,1 | 22,8 |
| ACEBench | **58,7** | 30,1 | 55,4 | 39,4 | 24,5 |
| τ-bench | **51,5** | 23,2 | 46,5 | 6,5 | 28,8 |
| Claw-Eval | 46,5 | 39,3 | **48,9** | 31,6 | 31,0 |
| BrowseComp-Plus | **4,5** | 1,9 | 2,8 | 0,2 | 0,8 |
| ToolSandbox | **64,6** | 30,5 | 41,2 | 45,7 | 28,1 |
| IFEval | 90,8 | 59,7 | no disponible | no disponible | no disponible |
| IFBench | 55,9 | 22,0 | no disponible | no disponible | no disponible |
| GPQA Diamond | 38,1 | 33,2 | no disponible | no disponible | no disponible |
| MMLU-Pro | 48,9 | 41,6 | no disponible | no disponible | no disponible |
| τ²-bench (telecom) | 82,5 | no disponible | 69,3 | no disponible | no disponible |
| BFCL v4 multi-turno | 46,1 | 7,5 | 23,8 | no disponible | no disponible |
| BFCL v4 alucinación | 86,1 | no disponible | no disponible | no disponible | no disponible |
| ACEBench special cases | 51,3 | 13,7 | no disponible | no disponible | no disponible |

## Requisitos de hardware
- VRAM estimada para inferencia: en BF16, los pesos de 0,8B ocupan aproximadamente 1,7 GB, por lo que la inferencia cabe en GPUs con 4 GB o más de VRAM; en GGUF Q4_K_M el peso se reduce a una fracción de ese tamaño (valor exacto no disponible).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para despliegue en servidor, A100 o H100 sobran para este tamaño.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM; también en CPU mediante llama.cpp con cuantización Q4_K_M.
- Opciones de despliegue: vLLM (usado por el autor para evaluación), llama.cpp (GGUF BF16, Q8_0, Q4_K_M), SDK QVAC y transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BFCL v4 | ACEBench | τ-bench | Licencia |
|---|---|---|---|---|---|---|
| BotPsy-0.8B | 0,8B | no disponible | 44,0 | 58,7 | 51,5 | Apache 2.0 |
| Qwen3.5-0.8B-Think | 0,8B | no disponible | 23,4 | 30,1 | 23,2 | no disponible |
| Qwen3.5-2B-Think | 2B | no disponible | 37,7 | 55,4 | 46,5 | no disponible |
| LFM2.5-1.2B-Think | 1,2B | no disponible | 28,1 | 39,4 | 6,5 | no disponible |
| MiniCPM5-1B-Think | 1B | no disponible | 22,8 | 24,5 | 28,8 | no disponible |

BotPsy-0.8B lidera en cinco de los seis benchmarks agénticos frente a modelos de hasta 2,5 veces su tamaño, con la única excepción de Claw-Eval, donde Qwen3.5-2B-Think lo supera (48,9 frente a 46,5).

## Limitaciones y advertencias
- El propio autor advierte de que, por su tamaño reducido, el modelo comete errores y es más adecuado para tareas de dificultad baja a media.
- Idioma: está entrenado y recomendado para inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación: aunque obtiene 86,1 en las pruebas de abstención de BFCL v4, sigue siendo un modelo de 0,8B y puede generar llamadas a herramientas incorrectas o respuestas inexactas en dominios fuera de su entrenamiento.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, pero al derivar de Qwen3.5-0.8B hereda los del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Caveat para producción: la model card no especifica la longitud de contexto soportada, dato crítico para planificar flujos multi-turno largos; conviene verificarlo antes de desplegar en escenarios con conversaciones extensas.
- La etiqueta del Hub incluye image-text-to-text, pero la model card indica que el modelo se usa en modo solo texto; no debe asumirse capacidad de visión.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ITLL/BotPsy-0.8B
- Repositorio de GGUF: https://huggingface.co/qvac/BotPsy-0.8B-GGUFs
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Blog post de BotPsy: https://huggingface.co/blog/qvac/botpsy
- Colección BotPsy: https://huggingface.co/collections/qvac/botpsy
- Licencia: https://huggingface.co/qvac/BotPsy-0.8B/blob/main/LICENSE
- Tether AI Research: https://tether.io/
