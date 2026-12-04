# felipemarts/my-offline-girlfriend-1.7B-GGUF

## Resumen

My Offline Girlfriend 1.7B (GGUF) es un ajuste fino del modelo LiquidAI/LFM3-1.7B de Liquid AI, publicado por el usuario felipemarts como el motor conversacional de la aplicación "My Offline Girlfriend", un companion de IA que se ejecuta íntegramente en local. El modelo base es un transformer de 1.728.801.600 parámetros (aproximadamente 1,7B) desarrollado por Liquid AI, y este derivado se distribuye cuantizado en Q4_K_M para su uso con llama.cpp.

El ajuste se realizó mediante LoRA SFT (r=16) sobre las proyecciones de atención, convolucionales y MLP, con 2 épocas, y posteriormente se fusionó y cuantizó. El objetivo del fine-tuning es transformar el comportamiento del modelo base hacia un estilo de mensajería informal (mensajes cortos, tono coloquial, sin fórmulas de asistente), con uso silencioso de herramientas de memoria y una progresión relacional que evoluciona a lo largo de varios días de conversación.

Es relevante ahora porque ejemplifica el despliegue de modelos pequeños (1,7B) en dispositivos de consumo para aplicaciones de rol y compañía, con soporte de tool calling para memoria persistente y una ventana de contexto de 8192 tokens en la configuración recomendada. El modelo está pensado para adultos (18+) y no como fuente de información factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 8192 tokens (configuración recomendada `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (único fichero publicado) |
| Idiomas soportados | pt, en, es, fr, de, it, pl, ru, ar, hi, zh, ja, ko, vi, th, id |
| Licencia | LFM Open License v1.0 (lfm1.0); uso comercial gratuito por debajo de 10M USD de ingresos anuales |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de LFM3-1.7B de Liquid AI, un transformer de 1,7B parámetros. Sobre esa base se aplicó un ajuste fino supervisado con LoRA de rango 16 sobre las proyecciones de atención, convolucionales y MLP, durante 2 épocas; posteriormente el adaptador se fusionó con los pesos base y el resultado se cuantizó a Q4_K_M.

Los datos de entrenamiento son conversaciones sintéticas multi-día generadas ejecutando el núcleo de la propia aplicación contra un modelo profesor mayor (Gemma 4 12B), reescritas para lograr un estilo de mensajería natural y filtradas mediante una auditoría automática que descarta frases robóticas, filtraciones de internals del prompt, hechos inventados y niveles de intimidad inadecuados para la etapa de la relación. La mayoría de las conversaciones están en portugués brasileño; el resto de idiomas depende de la capacidad multilingüe del modelo base. El fine-tuning también entrena el uso silencioso de herramientas de memoria (`memory_search`, `memory_save`, `memory_update`, `memory_forget`, `recall_conversation`).

## Capacidades

- Generación de texto conversacional con estilo de mensajería informal: mensajes cortos, tono casual, sin fórmulas de asistente.
- Uso silencioso de tool calling para memoria: búsqueda, guardado, actualización y olvido de recuerdos, y recuperación de conversaciones previas.
- Progresión relacional: simula una relación que empieza entre desconocidos y evoluciona a lo largo de días.
- No filtra internals del prompt (identificadores, notas, fecha actual) en la conversación.
- Capacidad multilingüe heredada del modelo base en 16 idiomas, aunque el entrenamiento se centró en portugués brasileño.
- Comportamiento conversacional general tipo LFM3 cuando se usa fuera del system prompt y esquemas de herramientas de la aplicación.
- Modo thinking desactivado por recomendación: se debe enviar `chat_template_kwargs: {"enable_thinking": false}`.

## Casos de uso

- Companion conversacional offline: el modelo está diseñado para ejecutarse en local dentro de una aplicación de compañía, gestionando conversaciones multi-turno con memoria persistente mediante las herramientas de memoria y una ventana de 8192 tokens.
- Aplicaciones de rol con progresión: adecuado para experiencias donde la relación evoluciona por etapas, gracias al entrenamiento con conversaciones multi-día y a la auditoría de intimidad por etapa.
- Prototipado de asistentes con memoria: sirve como referencia para implementar tool calling silencioso (`memory_save`, `memory_search`) en pipelines conversacionales pequeños.
- Despliegue en dispositivos de consumo: al cuantizarse a Q4_K_M (1,1 GB), puede ejecutarse con llama.cpp en hardware modesto, lo que permite aplicaciones de chat sin conexión.
- Investigación sobre estilos de diálogo: útil para estudiar cómo el SFT con datos sintéticos filtrados modifica el registro conversacional de un modelo base pequeño.
- Base para fine-tunes en otros idiomas: el modelo puede servir de punto de partida para adaptar el estilo de mensajería a lenguas distintas del portugués, apoyándose en la capacidad multilingüe del LFM3 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB para el fichero Q4_K_M, más overhead de contexto; con 8192 tokens de contexto la huella puede aumentar de forma notable según la implementación.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, el modelo cabe en GPUs de consumo con suficiente VRAM para el contexto elegido.
- Cabe en GPU de consumo: sí, al ser un modelo de 1,7B cuantizado a Q4_K_M; el requisito concreto depende del contexto y del backend.
- Opciones de despliegue: llama.cpp (versión b11960 o superior, con soporte LFM3), mediante `llama-server -m my-offline-girlfriend-1.7B-Q4_K_M.gguf -c 8192 --jinja`. Otras opciones (vLLM, Ollama, TGI) no están confirmadas en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| My Offline Girlfriend 1.7B (GGUF) | 1,7B | 8192 (config. recomendada) | LFM Open License v1.0 | GGUF en Hugging Face | Fine-tune para companion/roleplay con tool calling de memoria |
| LiquidAI/LFM3-1.7B | 1,7B | no disponible | LFM Open License v1.0 | Pesos base en Hugging Face | Modelo base sin ajuste de estilo |
| Alternativas de 1-2B para chat local | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Con 1,7B parámetros, el modelo sigue cometiendo errores de gramática y coherencia, y en ocasiones formula demasiadas preguntas.
- Es un personaje de compañía, no una fuente de hechos ni de consejos; riesgo de alucinación en contenido factual.
- El entrenamiento se centró en portugués brasileño; el rendimiento en los otros 15 idiomas depende de la capacidad multilingüe del modelo base y puede ser inferior.
- El modelo espera el system prompt y los esquemas de herramientas de la aplicación; fuera de ese contexto se comporta como un LFM3 conversacional.
- Se recomienda desactivar el modo thinking mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Dirigido a adultos (18+); el modelo admite ser una IA si se le pregunta con sinceridad.
- Licencia LFM Open License v1.0: el uso comercial es gratuito solo por debajo de 10M USD de ingresos anuales; por encima, quedan sujetas a los términos de la licencia.
- Requiere llama.cpp b11960 o superior para el soporte de LFM3.

## Enlaces

- Hugging Face: https://huggingface.co/felipemarts/my-offline-girlfriend-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Aplicación: https://kurtiere.itch.io/my-offline-girlfriend
- Licencia: LICENSE (incluida en el repositorio del modelo)
