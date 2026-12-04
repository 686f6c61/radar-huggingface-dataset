# alexc09/PhoneAgent-1.7B-LiteRT

## Resumen

PhoneAgent-1.7B-LiteRT es la distribución en formato `.litertlm` del modelo PhoneAgent-1.7B, un ajuste fino mediante LoRA de LiquidAI/LFM3-1.7B orientado a la ejecución de tareas de asistente personal directamente en el teléfono. Lo publica el usuario alexc09 y su propósito es acotado: interpretar peticiones en lenguaje natural ("Catch me up", "Reply to Sam that I'm running late") y resolverlas invocando herramientas sobre los datos locales del dispositivo (correo, SMS, WhatsApp, llamadas, buzón de voz, calendario, contactos, recordatorios y notas).

La relevancia técnica reside en el empaquetado: los pesos están convertidos al runtime LiteRT-LM de Google para inferencia on-device en CPU, con una cuantización mixta int4/int8 que reduce el archivo a 1.355 MiB y permite un turno de agente real de unas 3.100-3.600 fichas con un pico de unos 3,3 GiB de RAM a contexto de 4.096 fichas. El modelo base LFM3-1.7B aporta la arquitectura compacta y el ajuste LoRA añade el comportamiento de tool calling sobre 18 herramientas telefónicas.

El modelo está entrenado y evaluado únicamente en inglés, con licencia lfm1.0 (no comercial por defecto, ver limitaciones) y un diseño de seguridad explícito: nunca envía mensajes ni realiza llamadas por sí mismo, sino que prepara borradores o abre la aplicación correspondiente a la espera de la confirmación del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base LiquidAI/LFM3-1.7B, ajuste LoRA fusionado en los pesos) |
| Parametros totales | 1,7 mil millones (heredados de LFM3-1.7B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 16.384 fichas por defecto en el archivo; 8.192 recomendado por el autor; KV cache dimensionada para 32.771 fichas; nada por encima de 16.384 probado |
| Tipos de cuantizacion | int4 en bloques de 32 sobre las proyecciones gate/up del MLP, int8 por canal en el resto de pesos, activaciones en float32; el repositorio base ofrece también GGUF para llama.cpp y pesos en precisión completa |
| Idiomas soportados | inglés (`en`) |
| Licencia | lfm1.0 (etiquetada como `other` en Hugging Face, con `license_name: lfm1.0`) |
| Formato de pesos | `.litertlm` (LiteRT-LM); el repositorio base `alexc09/PhoneAgent-1.7B` contiene safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un transformer decoder-only de 1,7 mil millones de parámetros, sobre el que se aplica un ajuste fino LoRA que posteriormente se fusiona en los pesos y se convierte al formato LiteRT-LM. El conjunto de entrenamiento son 4.000 conversaciones publicadas en el dataset `alexc09/PhoneAgent-data`, centradas en el uso de 18 herramientas telefónicas: `search`, `get_item`, `list_cal_events`, `create_cal_event`, `move_cal_event`, `lookup_contact`, `draft_reply`, `draft_message`, `create_reminder`, `list_reminders`, `complete_reminder`, `forward_item`, `call`, `remember`, `forget`, `set_timer`, `open_directions` y `update_reminder`. El modelo rinde mejor cuando se le proporcionan exactamente esas definiciones de herramientas.

La innovación principal no está en la arquitectura sino en el despliegue: la conversión a LiteRT-LM incluye los grafos del modelo, el tokenizador, los tokens de parada y la plantilla de chat en un único archivo, con firmas de ejecución separadas (`prefill_128` y `decode`) que permiten reducir a más de la mitad el pico de RAM si solo se carga el grafo pequeño de prefill. El autor recomienda abrir el motor con `max_num_tokens=8192`, `selected_signatures=["prefill_128", "decode"]` y decodificación greedy (`top_k=1`), ya que el sampler por defecto del archivo no es greedy. No se documenta en la información disponible el uso de RLHF o DPO, ni el volumen de tokens de entrenamiento más allá de las 4.000 conversaciones.

## Capacidades

- Generación de texto conversacional orientada a tareas de asistente personal en inglés.
- Tool calling y function calling con 18 herramientas predefinidas de telefonía; las llamadas se devuelven como texto con la estructura `<tool_call>` / `<function=NAME>` / `<parameter=ARG>`.
- Búsqueda y recuperación sobre datos locales del dispositivo: correo, SMS, WhatsApp, llamadas, buzón de voz, contactos, recordatorios y notas.
- Redacción de borradores de respuesta y de mensajes nuevos, y reenvío de elementos.
- Gestión de calendario: listar, crear y mover eventos, con confirmación del usuario para altas y modificaciones.
- Gestión de recordatorios y temporizadores: crear, listar, completar y actualizar recordatorios; fijar temporizadores.
- Memoria persistente sencilla mediante las herramientas `remember` y `forget`.
- Apertura de aplicaciones del sistema: marcador para llamadas y aplicación de mapas para indicaciones.
- Modo de razonamiento (thinking) implementado mediante etiquetas think, pero desactivado por defecto con `enable_thinking=False`; el modelo fue entrenado y evaluado sin él.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni matemáticas avanzadas.

## Casos de uso

- Asistente de correo en el propio teléfono: el modelo busca en el buzón con `search` y `get_item`, resume los mensajes relevantes y prepara un borrador con `draft_reply` que el usuario revisa y envía manualmente. El contexto de 8.192 fichas permite incluir varios hilos en una sola petición.
- Respuesta rápida a mensajería: ante una petición como "responde a Sam que llego tarde", localiza el contacto con `lookup_contact` y genera un borrador con `draft_message` o `draft_reply`; el envío queda siempre en manos del usuario.
- Resumen diario del dispositivo ("Catch me up"): combina llamadas a `list_cal_events`, `list_reminders` y búsquedas en correo y mensajes para producir un resumen del día en un único turno de agente.
- Gestión de agenda por voz o texto: crea y mueve eventos de calendario con `create_cal_event` y `move_cal_event`, con confirmación explícita del usuario antes de aplicar cambios.
- Recordatorios y temporizadores: crea recordatorios con `create_reminder`, los marca como completados con `complete_reminder` y fija temporizadores con `set_timer`, operaciones que el modelo aplica directamente según la model card.
- Navegación y llamadas: abre la aplicación de mapas con `open_directions` o el marcador con `call`, dejando la acción final al toque del usuario, lo que encaja con requisitos de seguridad en movilidad.
- Memoria de preferencias del usuario: usa `remember` y `forget` para guardar datos recurrentes (por ejemplo, contactos frecuentes o rutinas) y recuperarlos en conversaciones posteriores.
- Integración en aplicaciones Android o Linux embebido con LiteRT-LM: el archivo `.litertlm` autocontenido simplifica el despliegue en CPU sin dependencias de servidor, con un pico de RAM de unos 3,3 GiB a 4k de contexto.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Test propio del autor (138 tareas held-out), int4-int8 en LiteRT-LM | 111/138 |
| Mismo modelo en precisión completa sobre GPU con vLLM | 116/138 |
| Diferencia frente a precisión completa | -5 tareas (dentro del ruido: menos de ~12 tareas es dos errores estándar) |
| RAM pico del proceso del motor, contexto 4.096, turno de 3.100-3.600 fichas | 3.277 MiB |
| RAM pico del proceso del motor, contexto 8.192, mismo turno | 3.543 MiB |
| Tamano del archivo `PhoneAgent-1.7B-int4-int8.litertlm` | 1.355 MiB |

Las puntuaciones se midieron con LiteRT-LM 0.20.0 sobre CPU Linux x86-64 con 4 hilos, decodificación greedy, contexto de 16.384 fichas y todas las firmas cargadas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: unos 3,3 GiB de RAM pico a contexto de 4.096 fichas y unos 3,5 GiB a 8.192 fichas, medidos sobre el proceso del motor con solo `prefill_128` y `decode` cargados; la memoria de la aplicación anfitriona se suma aparte.
- Inferencia en CPU: el backend probado es CPU con 4 hilos; no se documenta backend GPU para este archivo.
- GPU recomendadas: no aplica para el formato `.litertlm`; para los pesos en precisión completa del repositorio base se puede usar vLLM sobre GPU, pero no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- ¿Cabe en GPU de consumo? El modelo de 1,7B en cuantizaciones de 4 bits cabe holgadamente en GPUs de consumo de 8 GB o más, pero el formato distribuido aquí está pensado para CPU on-device, no para GPU.
- Opciones de despliegue: LiteRT-LM 0.20.0 o superior (runtime recomendado para este repositorio); llama.cpp con los GGUF del repositorio base; vLLM con los pesos completos para evaluación en GPU.
- Latencia y throughput: no disponibles de forma numérica; la model card indica que la decodificación es varias veces más lenta con contexto de 16k que con 8k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhoneAgent-1.7B-LiteRT | 1,7B | 16.384 (8.192 recomendado) | Asistente telefónico con 18 herramientas, on-device | lfm1.0 | Hugging Face, formato `.litertlm` |
| LiquidAI/LFM3-1.7B (base) | 1,7B | no disponible en la información | Modelo generalista pequeño | licencia de LiquidAI (no verificada aquí) | Hugging Face |
| alexc09/PhoneAgent-1.7B (repo base) | 1,7B | mismo modelo | Mismo ajuste fino en safetensors y GGUF | lfm1.0 | Hugging Face |

No se dispone en la información proporcionada de datos de benchmarks comparables con otros modelos de asistente on-device (por ejemplo, variantes pequeñas de Gemma, Phi o Qwen en formato móvil), por lo que la comparación cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Idioma: entrenado y evaluado únicamente en inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Dependencia de las herramientas: funciona mejor con exactamente las 18 definiciones de herramientas del entrenamiento; con esquemas distintos o adicionales el comportamiento puede degradarse.
- Modo thinking desactivado: el modelo fue entrenado y probado con `enable_thinking=False`; activar el razonamiento mediante etiquetas think no está validado.
- Contexto: aunque el archivo declara 16.384 fichas y la KV cache está dimensionada para 32.771, nada por encima de 16.384 fue probado y la tarea más larga del conjunto de test ronda las 5.300 fichas; el autor recomienda 8.192.
- Sampler: el sampler por defecto del archivo no es greedy; hay que forzar `top_k=1` para reproducir los resultados publicados.
- BOS: el runtime añade el token BOS y rechaza prompts que empiecen por él; hay que eliminar el BOS inicial que escriba la plantilla de chat.
- Licencia: lfm1.0, etiquetada como `other`; conviene revisar los términos de LiquidAI antes de cualquier uso comercial, ya que las licencias LFM suelen restringir el uso comercial sin acuerdo aparte.
- Seguridad de acciones: el modelo no envía mensajes ni realiza llamadas por sí mismo, pero sí crea o mueve eventos de calendario y modifica recordatorios y notas con confirmación; una integración mal diseñada podría omitir esas confirmaciones.
- Alucinación: no se documentan tasas de alucinación; en tareas de recuperación sobre datos del dispositivo, una búsqueda mal formulada puede devolver resultados vacíos o irrelevantes.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y las fechas de creación y actualización son recientes; no hay evidencia de uso en producción.
- Memoria: el pico de RAM medido corresponde solo al motor; aplicaciones móviles con otros componentes en memoria pueden superar los límites de dispositivos de gama media.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexc09/PhoneAgent-1.7B-LiteRT
- Repositorio base con pesos completos y GGUF: https://huggingface.co/alexc09/PhoneAgent-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/alexc09/PhoneAgent-data
- Modelo base LiquidAI/LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Licencia del modelo base: archivo `LICENSE` en el repositorio de Hugging Face
