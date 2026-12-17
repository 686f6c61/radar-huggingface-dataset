# addddd123123112312/Brotik_B2R

## Resumen

Brotik B2R es un modelo de lenguaje conversacional en ruso de tipo GPT-2 con 96.880.128 parámetros, publicado por el usuario addddd123123112312. Se trata de un ajuste completo (no LoRA) de los 8 primeros bloques de 12 de `ai-forever/rugpt3small_based_on_gpt2`, entrenado sobre un dataset propio denominado `brotik_v4` (17.105 ejemplos de entrenamiento y 3.578 de validación) con un estilo de conversación propio de chats de Telegram.

El modelo incorpora etiquetas think para razonamiento y soporta llamadas a herramientas (`web_search`, `calc`, `get_time`, `fetch_url`) mediante un formato de tool call en JSON, con un chat template que permite activar o desactivar el modo de razonamiento. Su contexto es de 2048 tokens y se distribuye en safetensors (FP32) y GGUF cuantizado en Q4_K_M (77,8 MB).

Es relevante como ejemplo de modelo muy pequeño (100M) orientado a agentes conversacionales con tool calling en ruso, aunque el propio autor lo califica como experimental y no apto para producción. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only), 8 de 12 capas de rugpt3small |
| Parametros totales | 96.880.128 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | FP32 (safetensors) y Q4_K_M (GGUF, 77,8 MB) |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La arquitectura es GPT-2 estándar (transformer decoder-only con atención causal). El modelo parte de `ai-forever/rugpt3small_based_on_gpt2` y conserva 8 de sus 12 capas, con un total de 96,88M de parámetros. El ajuste es completo, no LoRA. El contexto máximo es de 2048 tokens.

El entrenamiento se realizó sobre el dataset `brotik_v4`, con 17.105 ejemplos de entrenamiento y 3.578 de validación. Un 30% de las muestras corresponde a `search_tools`; el resto son chats de estilo y ejemplos de razonamiento. El pase final fue de 1 época, con `max_seq_len` 768, batch 4 con acumulación de gradiente 4 y learning rate 2e-5. El formato de razonamiento en el target comienza con la etiqueta think de apertura, de modo que `llama-server` y los parsers de agentes detecten el bloque completo en la salida generada. El chat template permite alternar el modo de razonamiento mediante el parámetro `enable_thinking`.

## Capacidades

- Generación de texto conversacional en ruso con estilo de réplicas cortas de chat de Telegram.
- Razonamiento explícito mediante etiquetas think, activable o desactivable desde el chat template (`enable_thinking`).
- Llamada a herramientas (tool calling) con cuatro herramientas definidas: `web_search`, `calc`, `get_time` y `fetch_url`.
- Formato de tool call en JSON delimitado por etiquetas tool_call.
- Soporte de chat template Jinja (`chat_template.jinja`) compatible con `llama-server` y endpoints OpenAI-compatibles.
- Capacidad multilingüe: únicamente ruso.
- No dispone de visión, audio ni otras modalidades.

## Casos de uso

- Prototipado de agentes conversacionales en ruso: el modelo permite validar pipelines de tool calling con `web_search`, `calc`, `get_time` y `fetch_url` en un entorno de bajo coste computacional, útil para iterar sobre parsers y prompts antes de pasar a modelos mayores.
- Bots de chat con estilo informal para comunidades de Telegram: su entrenamiento sobre `brotik_v4` reproduce el registro de réplicas cortas, adecuado para experimentos de personajes o asistentes de grupo.
- Evaluación de formatos de razonamiento y tool call: sirve como banco de pruebas para verificar que un chat template con etiquetas think y bloques tool_call se renderiza y se parsea correctamente en `llama-server`.
- Inferencia en CPU o dispositivos de muy baja memoria: la versión GGUF Q4_K_M de 77,8 MB permite ejecutar el modelo en portátiles, Raspberry Pi o contenedores ligeros con llama.cpp.
- Investigación sobre ajuste completo de modelos pequeños: el autor documenta hiperparámetros, tamaño del dataset y métricas de validación, lo que lo convierte en una referencia reproducible para estudiar sobreajuste y fugas de datos en modelos de 100M.
- Generación de respuestas de chat en entornos sin GPU: con `llama-server` y `-ngl 0` puede servir peticiones OpenAI-compatibles en CPU para pruebas de integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de evaluación proporcionado es la validation loss final de 0,5233 (perplejidad 1,69), que el propio autor advierte que está inflada por fuga de datos: el 43,7% de los ejemplos de validación tienen el prompt o la respuesta exacta en el conjunto de entrenamiento. Por tanto, no constituye una medida fiable de generalización.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,4 GB para pesos (96,88M × 4 bytes) más overhead de activaciones y KV cache para 2048 tokens; en la práctica cabe en cualquier GPU con 1 GB o más.
- VRAM estimada en GGUF Q4_K_M: menos de 0,2 GB para pesos (77,8 MB), ejecutable en CPU.
- GPU recomendadas: cualquier GPU consumer sirve; no requiere A100, H100 ni RTX 4090. Una GTX 1050, RTX 3050 o incluso una iGPU son suficientes.
- Cabe en GPU consumer: sí, en todas las actuales y en muchas integradas.
- Opciones de despliegue: Transformers (safetensors), llama.cpp y `llama-server` (GGUF), y endpoints compatibles con OpenAI a través de `llama-server --jinja`. No se documenta soporte de vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles. Dado el tamaño (100M) y el contexto (2048), se espera una latencia muy baja en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Tool calling | Disponibilidad |
|---|---|---|---|---|---|---|
| Brotik B2R | 96,88M | 2048 | ru | MIT | Sí (4 herramientas) | Hugging Face, safetensors y GGUF |
| ai-forever/rugpt3small_based_on_gpt2 | ~125M | 2048 | ru | no disponible en la información | No | Hugging Face |
| GPT-2 small (OpenAI) | 124M | 1024 | en | MIT | No | Hugging Face |
| Qwen2.5-0.5B-Instruct | ~494M | 32768 | multilingüe | Apache 2.0 | Sí | Hugging Face |

Brotik B2R se distingue de rugpt3small por el ajuste conversacional, el soporte de tool calling y el formato de razonamiento con etiquetas think, a costa de conservar solo 8 de las 12 capas del modelo base. Frente a Qwen2.5-0.5B-Instruct, Brotik es cinco veces más pequeño pero solo cubre ruso y su tool loop multietapa es inestable según el autor.

## Limitaciones y advertencias

- El autor la califica explícitamente como experimental y no apta para producción.
- Los datos de entrenamiento contienen lenguaje soez, humor grosero y temas para adultos; el modelo puede reproducir ese estilo y no debe usarse en contextos donde resulte inapropiado.
- El tool calling funciona en el primer paso, pero el bucle multietapa es inestable: tras el resultado de una herramienta el modelo puede cortar la respuesta en la etiqueta think y no emitir el texto final.
- La validation loss de 0,5233 está inflada por fuga de datos (43,7% de ejemplos de validación presentes en entrenamiento); no es una medida honesta de generalización.
- Con 96,88M de parámetros, el conocimiento factual, el seguimiento de instrucciones complejas y las cadenas largas de razonamiento están muy limitados.
- El modelo hereda el estilo y el léxico de los datos originales de Telegram.
- Solo soporta ruso; no hay capacidades multilingües.
- El contexto máximo es de 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- La licencia MIT permite uso comercial, pero las advertencias sobre contenido y estabilidad desaconsejan su despliegue en producción.
- En GGUF, el chat template usa `| tojson` para renderizar los argumentos de las herramientas; sustituirlo por concatenación directa rompe la construcción automática del parser en algunas builds de llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/addddd123123112312/Brotik_B2R
- GGUF en el repositorio: https://huggingface.co/addddd123123112312/Brotik_B2R/blob/main/Brotik100M-B2R_LITE.Q4_K_M.gguf
- Modelo base: https://huggingface.co/ai-forever/rugpt3small_based_on_gpt2
