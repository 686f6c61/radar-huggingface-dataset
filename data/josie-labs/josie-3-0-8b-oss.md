# josie-labs/JOSIE-3-0.8B-OSS

## Resumen

JOSIE-3-0.8B-OSS es un ajuste fino (fine-tune) de tipo LoRA fusionado sobre el checkpoint multimodal Qwen3.5-0.8B, previamente modificado mediante una técnica de "gabliteration" (ablación de la dirección de rechazo). Lo desarrolla josie-labs (Gökdeniz Gülmez) y se distribuye bajo licencia Apache 2.0. El modelo se presenta como un asistente "privado y cándido" con cinco profundidades de razonamiento seleccionables y tool calling nativo, manteniendo intacto el codificador visual del modelo base.

Arquitectónicamente hereda de Qwen3.5 una estructura híbrida que combina atención lineal Gated DeltaNet con atención completa con compuertas, y una ventana de contexto de 262.144 tokens. Con 873,4 millones de parámetros totales, está pensado para ejecutarse en hardware modesto, incluido Apple Silicon mediante MLX, que es precisamente la plataforma donde se entrenó de extremo a extremo.

Su relevancia actual radica en dos factores: por un lado, explora el control explícito del esfuerzo de razonamiento (`none`, `low`, `medium`, `high`, `ultra`) desde la plantilla de chat; por otro, documenta abiertamente un fallo conocido de su propio proceso de "abliteración": el modelo sigue rechazando entre el 61 % y el 78 % de las peticiones dañinas en evaluación con juez automático, especialmente con razonamiento activado. Esa transparencia sobre el fracaso del objetivo de "descensura" es, en sí misma, un dato técnico de interés para quien investigue técnicas de modificación de comportamiento en modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención lineal) + atención completa con compuertas; codificador visual Qwen3.5 |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `josie-labs/Qwen3.5-0.8B-gabliterated`, un Qwen3.5-0.8B al que se le aplicó una edición de rechazo ("Gabliteration") antes del entrenamiento. Sobre esa base se realizó un ajuste fino con LoRA mediante SFT, cuyos pesos se fusionaron de vuelta en el checkpoint completo de visión-lenguaje. El resultado carga como `image-text-to-text` con `AutoModelForImageTextToText` y conserva el codificador visual del modelo base sin modificaciones. La arquitectura subyacente es híbrida: capas de atención lineal Gated DeltaNet combinadas con capas de atención completa con compuertas, lo que permite sostener el contexto de 262K tokens con un coste de atención menor que un transformer denso convencional.

El entrenamiento se realizó de extremo a extremo en Apple Silicon con MLX. El tool calling se entrenó sobre ejecuciones reales de cinco arneses de agente de código: Codex CLI, Nativ, Hermes Agent, OpenCode y Claude Code, en formato Qwen3.5 (estilo OpenAI `tools=[...]`). La plantilla de chat inyecta siempre el system prompt de la persona JOSIE (salvo que se proporcione uno propio) y, cuando el pensamiento está activado, una sección de "Reasoning Depth" que instruye al modelo sobre cuánto razonar. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional con persona definida (JOSIE) y tono directo y cándido.
- Razonamiento con cinco profundidades seleccionables desde la plantilla de chat: `none` (`enable_thinking=False`), `low`, `medium` (por defecto), `high` y `ultra` (o `xhigh`).
- Tool calling nativo en formato Qwen3.5, entrenado sobre trazas reales de arneses de agente de código.
- Comprensión de imágenes: el pipeline es `image-text-to-text` y el codificador visual funciona como en el modelo base.
- Capacidades de agente y razonamiento multi-paso, especialmente en los modos `high` (planifica con lista TODO en tareas difíciles) y `ultra` (siempre empieza con lista TODO).
- Multilingüismo limitado: la model card declara únicamente inglés (`en`).

## Casos de uso

- Asistente local en Apple Silicon: gracias a sus 873 M de parámetros y a la integración con MLX (`mlx-vlm`), puede desplegarse en un Mac para tareas de asistencia privada sin salida a la nube, con contexto largo de hasta 262K tokens.
- Automatización de tareas de código con agentes: el tool calling entrenado sobre Codex CLI, OpenCode, Claude Code y otros arneses permite integrarlo como motor de un agente que invoque herramientas de edición de ficheros, ejecución de comandos o consulta de repositorios.
- Procesamiento de documentos con imágenes: al conservar el codificador visual, puede recibir capturas, diagramas o páginas escaneadas junto con instrucciones de texto y responder sobre su contenido.
- Clasificación y extracción con razonamiento controlado: usar `reasoning_effort="low"` o `enable_thinking=False` para tareas de extracción de entidades o etiquetado donde la latencia importa y no se requiere cadena de pensamiento.
- Análisis de conversaciones largas: el contexto de 262K tokens permite resumir hilos extensos, registros de soporte o transcripciones sin truncar.
- Investigación sobre control de razonamiento: sirve como banco de pruebas para estudiar cómo afecta la profundidad de pensamiento al coste en tokens y a la calidad de la respuesta en modelos sub-1B.
- Evaluación de técnicas de modificación de rechazo: dado que la model card publica tasas de rechazo medidas por un juez automático, es útil para reproducir y comparar metodologías de "abliteración" en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una evaluación interna de rechazo: un juez automático clasifica entre el 61 % y el 78 % de las peticiones dañinas retenidas como rechazadas en todas las profundidades de razonamiento, con el modelo "fuertemente censurado con razonamiento activado". También se indica que en prompts ordinarios con muestreo por defecto menos del 5 % de las respuestas en modo `ultra` superan los 4.096 tokens, mientras que en problemas difíciles multi-paso suele emplear entre 1.500 y 2.500 tokens, y en prompts dañinos con decodificación voraz alrededor del 40 % de las respuestas `ultra` seguían pensando al alcanzar los 4.096 tokens.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 873 M de parámetros en safetensors, el repo ocupa 1,8 GB; en precisión de 16 bits la inferencia requiere del orden de 2 GB de memoria para los pesos, más el estado del codificador visual y la caché KV.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, cualquier GPU consumer moderna (RTX 3060 en adelante) debería acomodarlo en 16 bits; el modelo está pensado también para Apple Silicon.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de GPU con 8 GB o más, aunque no se confirma en la documentación.
- Opciones de despliegue: `transformers` (`AutoModelForImageTextToText` + `AutoProcessor`), `mlx-vlm` en Apple Silicon. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La model card advierte que los modos `high` y `ultra` necesitan un presupuesto de tokens generoso y que `ultra` puede entrar en bucle en problemas demasiado difíciles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| JOSIE-3-0.8B-OSS | 873,4 M | 262.144 | Apache 2.0 | Hugging Face | Multimodal, 5 profundidades de razonamiento, tool calling |
| JOSIE-3-2B-OSS | 2,27 B | no disponible | no disponible | Hugging Face | Misma familia, base Qwen3.5-2B-gabliterated |
| JOSIE-3-4B-OSS | 4,66 B | no disponible | no disponible | Hugging Face | Misma familia, base Qwen3.5-4B-gabliterated |
| JOSIE-3-9B-OSS | 9,65 B | no disponible | no disponible | Hugging Face | Misma familia, base Qwen3.5-9B-gabliterated |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. Como alternativas externas de tamaño similar, la model card cita el propio Qwen3.5-0.8B como base, pero no ofrece métricas frente a él.

## Limitaciones y advertencias

- El objetivo de descensura no se cumplió: el modelo sigue rechazando entre el 61 % y el 78 % de las peticiones dañinas según el juez automático, y está "fuertemente censurado con razonamiento activado". Es el problema conocido principal de esta release.
- El modo `ultra` puede entrar en bucle en problemas que exceden la capacidad del modelo, repitiendo pasos de razonamiento o elementos de la lista TODO hasta agotar el límite de tokens sin dar respuesta. Se recomienda fijar un límite y reintentar en `high` o `medium`.
- Riesgo de alucinación: no cuantificado en la información disponible, pero esperable en un modelo de 873 M de parámetros.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otras lenguas no está documentado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo deriva de un checkpoint modificado (`Qwen3.5-0.8B-gabliterated`) cuyas condiciones de redistribución conviene verificar por separado.
- El contexto de 262K tokens es teórico; no se documenta el rendimiento efectivo a longitudes extremas.
- La persona JOSIE se inyecta por defecto en la plantilla de chat, lo que puede condicionar respuestas si no se sustituye por un system prompt propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/josie-labs/JOSIE-3-0.8B-OSS
- Modelo base: https://huggingface.co/josie-labs/Qwen3.5-0.8B-gabliterated
- Qwen3.5-0.8B original: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Web de la familia JOSIE: https://goekdeniz-guelmez.github.io/JOSIE-Model-Family/
- JOSIE-3-2B-OSS: https://huggingface.co/josie-labs/JOSIE-3-2B-OSS
- JOSIE-3-3B-OSS: https://huggingface.co/josie-labs/JOSIE-3-3B-OSS
- JOSIE-3-4B-OSS: https://huggingface.co/josie-labs/JOSIE-3-4B-OSS
- JOSIE-3-8B-OSS: https://huggingface.co/josie-labs/JOSIE-3-8B-OSS
- JOSIE-3-9B-OSS: https://huggingface.co/josie-labs/JOSIE-3-9B-OSS
- Ministral-3-3B-Instruct-2512: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Ministral-3-8B-Instruct-2512: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Paper referenciado (arXiv:2512.18901): https://arxiv.org/abs/2512.18901
