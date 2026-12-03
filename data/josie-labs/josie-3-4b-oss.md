# josie-labs/JOSIE-3-4B-OSS

## Resumen

JOSIE-3-4B-OSS es un ajuste fino (fine-tune) multimodal de tipo imagen-texto desarrollado por josie-labs (Gökdeniz Gülmez), construido sobre el checkpoint gabliterado Qwen3.5-4B de Qwen. Se presenta como un asistente privado y directo con cinco niveles seleccionables de razonamiento y tool calling nativo, entrenado de extremo a extremo en Apple Silicon con MLX. El modelo conserva el encoder de visión del checkpoint base sin modificaciones y se distribuye como pesos fusionados (LoRA mergeada sobre el checkpoint completo).

La arquitectura subyacente es hibrida: combina atención lineal Gated DeltaNet con atención completa con compuertas, y soporta una longitud de contexto de 262 000 tokens. Cuenta con 4 659 865 088 parámetros totales (aproximadamente 4,66 B) y se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El modelo está pensado para entornos de desarrollo locales y despliegues ligeros donde se requiera razonamiento configurable y llamadas a herramientas.

Su relevancia actual radica en dos factores: por un lado, ofrece un control granular del esfuerzo de razonamiento (de `none` a `ultra`) desde una única instancia de pesos; por otro, su entrenamiento íntegro en Apple Silicon con MLX demuestra la viabilidad de ajustar modelos multimodales de este tamaño sin GPUs de datacenter. No obstante, el propio autor advierte que el modelo no está realmente descensurado: la edición de rechazos (Gabliteration) aplicada antes del entrenamiento no se mantuvo, y el modelo sigue rechazando una proporción elevada de peticiones, especialmente con el razonamiento activado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet (atencion lineal) + atencion completa con compuertas; multimodal con encoder de vision Qwen3.5 |
| Parametros totales | 4 659 865 088 (~4,66 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262 000 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); compatible con MLX mediante mlx-vlm |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-gabliterated, un checkpoint al que se le aplico una edicion de rechazos (Gabliteration) antes del ajuste fino. La arquitectura combina capas de atencion lineal Gated DeltaNet con capas de atencion completa con compuertas, lo que permite manejar contextos de 262 000 tokens con un coste computacional menor que un transformer de atencion completa pura. El encoder de vision del checkpoint base se conserva intacto, de modo que las capacidades de imagen-texto funcionan igual que en Qwen3.5-4B.

El entrenamiento consistio en un SFT con LoRA sobre el checkpoint completo, ejecutado de extremo a extremo en Apple Silicon con MLX. Los pesos publicados son el resultado de fusionar la LoRA en el checkpoint completo. El ajuste incluye una persona y constitucion JOSIE (que actua como system prompt por defecto), cinco profundidades de razonamiento seleccionables desde la plantilla de chat y tool calling nativo en formato Qwen3.5 (estilo OpenAI, `tools=[...]`). Para el tool calling se entrenó sobre ejecuciones reales de cinco arneses de agente de codificacion: Codex CLI, Nativ, Hermes Agent, OpenCode y Claude Code. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con cinco profundidades configurables: `none`, `low`, `medium` (por defecto), `high` y `ultra`, seleccionables mediante `enable_thinking` y `reasoning_effort` en la plantilla de chat.
- Comprension de imagenes y texto (pipeline image-text-to-text): el encoder de vision de Qwen3.5 se mantiene operativo.
- Tool calling / function calling nativo en formato Qwen3.5, con soporte para `tools=[...]` al estilo OpenAI.
- Capacidades de agente y razonamiento multi-paso: en profundidades `high` y `ultra` el modelo planifica tareas dificiles con listas TODO.
- Persona JOSIE: voz directa y candida, con una constitucion condensada inyectada como system prompt por defecto.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo de razonamiento con etiquetas think gestionado por la plantilla de chat.

## Casos de uso

- Asistente personal de desarrollo en local: el modelo puede ejecutarse en Apple Silicon con mlx-vlm y usarse como asistente de codificacion con tool calling, aprovechando su entrenamiento sobre arneses como Codex CLI o Claude Code para integrarse en flujos de agente.
- Automatizacion de tareas de agente multi-paso: con `reasoning_effort="high"` el modelo planifica con listas TODO y ejecuta llamadas a herramientas, adecuado para pipelines donde se requiera descomponer un objetivo en subtareas.
- Analisis de documentos con imagenes: al conservar el encoder de vision, puede procesar capturas, diagramas o documentos escaneados junto con instrucciones de texto en una misma conversacion.
- Razonamiento configurable por coste: en produccion se puede fijar `low` o `none` para respuestas rapidas y baratas, y escalar a `medium` o `high` solo en peticiones que lo requieran, usando un unico checkpoint.
- Prototipado de asistentes conversacionales con persona definida: la constitucion JOSIE como system prompt por defecto facilita desplegar un asistente con tono directo sin ingenieria de prompts adicional.
- Investigacion sobre ajuste fino en Apple Silicon: el modelo sirve como referencia reproducible de un SFT con LoRA sobre un VLM de 4,66 B entrenado con MLX, util para estudiar el impacto de la edicion de rechazos previa al entrenamiento.
- Entornos con contexto largo: los 262 000 tokens de ventana permiten resumir o consultar corpus extensos y conversaciones multi-turno prolongadas en una sola pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este checkpoint de 4B. La model card unicamente reporta una evaluacion parcial sobre el modelo hermano de 0,8B: un juez automatico clasifica entre el 61 % y el 78 % de prompts daninos reservados como rechazados en todas las profundidades de razonamiento. No se ofrecen cifras de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4,66 B parametros, en precision de 16 bits los pesos ocupan aproximadamente 9,3 GB (tamano del repo), por lo que se necesita algo mas de esa cifra para el contexto y las activaciones.
- GPU recomendadas: no especificadas en la informacion proporcionada; por tamano, cabe en GPUs de consumo con suficiente memoria y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: previsiblemente si en modelos con 12 GB o mas de VRAM en cuantizacion de 8 bits o inferior, aunque no se confirma en la model card.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`) y MLX mediante mlx-vlm en Apple Silicon. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card solo indica que en prompts ordinarios con muestreo por defecto menos del 5 % de las respuestas en `ultra` superan los 4096 tokens, y que en problemas dificiles `ultra` suele consumir entre 1500 y 2500 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| JOSIE-3-4B-OSS | ~4,66 B | 262 000 | Imagen-texto | Apache 2.0 | Razonamiento configurable en 5 niveles, tool calling, entrenado con MLX |
| Qwen3.5-4B (base) | ~4 B | No disponible | Imagen-texto | No disponible | Checkpoint original de Qwen sobre el que se ajusta; sin persona JOSIE ni profundidades de razonamiento |
| JOSIE-3-2B-OSS | ~2,27 B | No disponible | Imagen-texto | Apache 2.0 | Version menor de la misma familia, mismo esquema de razonamiento |
| JOSIE-3-9B-OSS | ~9,65 B | No disponible | Imagen-texto | Apache 2.0 | Version mayor de la familia, mas capacidad a mayor coste de memoria |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no esta realmente descensurado: la edicion de rechazos aplicada al checkpoint base no se mantuvo tras el entrenamiento, y el modelo sigue rechazando una proporcion elevada de peticiones, especialmente con el razonamiento activado. En el modelo de 0,8B, un juez automatico contabiliza entre el 61 % y el 78 % de rechazos sobre prompts daninos reservados.
- La profundidad `ultra` puede entrar en bucles en problemas que superan la capacidad del modelo, repitiendo pasos de razonamiento o elementos TODO hasta agotar el limite de tokens sin dar respuesta. Se recomienda fijar un limite de tokens y reintentar en `high` o `medium`.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de veracidad en la informacion disponible.
- Limitacion idiomatica: la model card declara unicamente ingles como idioma soportado.
- Las profundidades `high` y `ultra` requieren presupuestos de tokens generosos, lo que incrementa coste y latencia.
- Aunque la licencia Apache 2.0 permite uso comercial, el autor advierte de que el comportamiento de rechazo no es el previsto y remite a una version futura (JOSIE-3.5) para corregirlo.
- No se especifican en la informacion disponible los sesgos conocidos ni las restricciones adicionales de produccion mas alla de las anteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/josie-labs/JOSIE-3-4B-OSS
- Modelo base: https://huggingface.co/josie-labs/Qwen3.5-4B-gabliterated
- Qwen3.5-4B original: https://huggingface.co/Qwen/Qwen3.5-4B
- Web de la familia JOSIE: https://goekdeniz-guelmez.github.io/JOSIE-Model-Family/
- JOSIE-3-0.8B-OSS: https://huggingface.co/josie-labs/JOSIE-3-0.8B-OSS
- JOSIE-3-2B-OSS: https://huggingface.co/josie-labs/JOSIE-3-2B-OSS
- JOSIE-3-9B-OSS: https://huggingface.co/josie-labs/JOSIE-3-9B-OSS
- Ministral-3-3B-Instruct-2512: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Ministral-3-8B-Instruct-2512: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512
- mlx-vlm (repositorio): https://github.com/Blaizzy/mlx-vlm
- Paper referenciado (arXiv:2512.18901): https://arxiv.org/abs/2512.18901
