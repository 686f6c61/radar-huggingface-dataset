# Hanish/quill-mini

## Resumen

Quill Mini es un ajuste fino del modelo LFM3-1.7B de Liquid AI, desarrollado por Hanish Keloth para la aplicación LocalQuill. Se trata de un asistente conversacional diseñado específicamente para ejecutarse en el propio teléfono del usuario (on-device), sin depender de la nube. Su propósito principal es gestionar herramientas de productividad personal —recordatorios, eventos de calendario, alarmas, temporizadores, clima, búsqueda web, llamadas y notas— respondiendo en el idioma del usuario.

El modelo parte de la arquitectura de LFM3-1.7B, con 1.728.801.600 parámetros, y se ha adaptado mediante un ajuste fino LoRA en tres etapas que posteriormente se fusionó en los pesos finales. Mantiene el formato de chat y la plantilla del modelo base, e incorpora un formato específico de llamada a herramientas basado en bloques XML con etiquetas think vacías, lo que indica que el razonamiento está desactivado en cada turno.

La relevancia de Quill Mini radica en su enfoque práctico: es un modelo pequeño (1,73B parámetros) optimizado para inferencia local en dispositivos móviles, con soporte para 17 idiomas (incluyendo hindi, maratí, chino, español, francés, alemán, japonés, coreano, portugués, árabe, italiano, ruso, indonesio, vietnamita, tailandés y polaco), y con un conjunto de herramientas predefinidas que cubren las necesidades típicas de un asistente personal. Su licencia LFM Open License v1.0 permite su uso, aunque con condiciones específicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de LFM3-1.7B de Liquid AI) |
| Parametros totales | 1.728.801.600 (1,73B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 a 32.768 tokens, según la memoria del teléfono |
| Tipos de cuantizacion | Q4_K_M (GGUF) disponible; otras no especificadas |
| Idiomas soportados | 17: en, hi, mr, zh, es, fr, de, ja, ko, pt, ar, it, ru, id, vi, th, pl |
| Licencia | LFM Open License v1.0 (other) |
| Formato de pesos | safetensors (transformers) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Quill Mini se basa en LFM3-1.7B, un transformer de 1,73B parámetros desarrollado por Liquid AI. El ajuste fino se realizó mediante LoRA en tres etapas, que posteriormente se fusionaron en los pesos finales. No se especifica el número exacto de tokens de entrenamiento ni la composición detallada del dataset, pero la model card indica que todos los datos de entrenamiento son sintéticos y creados específicamente para LocalQuill, sin utilizar conversaciones reales de usuarios.

La innovación técnica principal es la adaptación del formato de llamada a herramientas para que coincida con el que utilizan las aplicaciones LocalQuill en iOS y Android. El modelo mantiene la plantilla de chat de LFM3, pero introduce un formato específico con bloques `<tool_call>` y `<parameter=...>` para los argumentos, y utiliza etiquetas think vacías para desactivar el razonamiento en cada turno. Además, se ha entrenado con el diseño de prompt de la aplicación de iPhone (herramientas al principio del sistema) y se planea añadir filas con el diseño de Android (herramientas al final). No se mencionan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en 17 idiomas, incluyendo español, hindi, maratí, chino, árabe y otros.
- Llamada a herramientas (tool calling) con argumentos estructurados, incluyendo fechas y horas calculadas a partir de la hora mostrada en el prompt.
- Gestión de herramientas específicas: `set_reminder`, `add_event`, `set_alarm`, `set_timer`, `get_weather`, `search_web`, `open_page`, `call_contact`, `connect_account`, `create_routine`, `memory_write`, `memory_get`, y herramientas planificadas como `handoff_to_computer`, `ask_cloud` y `ask_user`.
- Capacidad de formular una pregunta corta cuando falta un detalle necesario, en lugar de adivinar.
- Indicación explícita cuando una solicitud requiere la web, el ordenador del usuario o Quill Smart, con herramientas de derivación.
- Soporte de conversaciones multi-turno con contexto de hasta 32.768 tokens (dependiendo de la memoria del dispositivo).
- No está diseñado para razonamiento largo, código, matemáticas complejas ni decisiones médicas, legales o financieras.

## Casos de uso

- Asistente personal en el móvil: el modelo gestiona recordatorios, alarmas, temporizadores y eventos de calendario directamente en el dispositivo, sin conexión a la nube, gracias a su tamaño reducido y a las herramientas integradas.
- Consulta del clima y búsqueda web: puede obtener el clima de una ciudad o realizar búsquedas web mediante las herramientas `get_weather` y `search_web`, integrándose con la aplicación para mostrar resultados.
- Gestión de notas y memoria personal: utiliza `memory_write` y `memory_get` para guardar y recuperar notas sobre el usuario, permitiendo un asistente que recuerda preferencias y datos relevantes entre sesiones.
- Llamadas y conexiones: puede iniciar llamadas a contactos (`call_contact`) o comenzar el inicio de sesión en sitios web (`connect_account`), siempre pasando por la pantalla de confirmación del teléfono.
- Creación de rutinas: mediante `create_routine`, el modelo puede configurar rutinas automatizadas (por ejemplo, encadenar acciones como poner una alarma y enviar un recordatorio) adaptadas a las necesidades del usuario.
- Asistencia multilingüe: al soportar 17 idiomas, puede atender a usuarios de diversas regiones en su lengua materna, incluyendo hindi, maratí, chino, español, árabe y otros, lo que lo hace adecuado para aplicaciones globales.
- Derivación a servicios externos: cuando la solicitud supera sus capacidades (por ejemplo, preguntas que requieren razonamiento complejo o datos actualizados), puede usar `handoff_to_computer` o `ask_cloud` (planificadas) para pasar la tarea al ordenador del usuario o a Quill Smart.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa 1,10 GB, por lo que se necesita al menos 1,5-2 GB de RAM/VRAM para cargar el modelo y gestionar el contexto.
- GPU recomendadas: al ser un modelo de 1,73B parámetros, puede ejecutarse en GPU de consumo como RTX 3060, RTX 4060, RTX 4090, así como en GPUs integradas de portátiles y teléfonos móviles modernos.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM (por ejemplo, GTX 1050 Ti, RTX 3050, etc.). También puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (versión v1.1.0 o superior) con el archivo GGUF, usando `llama-server` con `--jinja` y `--reasoning off`; también es compatible con transformers (safetensors). No se mencionan vLLM, Ollama o TGI, pero al ser un GGUF es probable que funcione con Ollama.
- Latencia y throughput estimados: no disponibles. Al ser un modelo pequeño y cuantizado, se espera una latencia baja en dispositivos móviles, pero no se proporcionan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Quill Mini | 1,73B | 4.096-32.768 | LFM Open License v1.0 | Hugging Face (GGUF y safetensors) |
| LFM3-1.7B (base) | 1,73B | No disponible | LFM Open License v1.0 | Hugging Face |
| Otros modelos pequeños (p. ej., Qwen2.5-1.5B, Phi-2) | 1,5-2,7B | 32.768 (Qwen2.5) | Apache 2.0 / MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo para Quill Mini frente a alternativas. La comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- No está diseñado para decisiones médicas, legales o financieras; el modelo base también desaconseja su uso en codificación agéntica y razonamiento complejo multi-paso.
- Riesgo de alucinación: al ser un modelo pequeño, puede generar información incorrecta o inventar datos, especialmente en temas que no se le han proporcionado.
- Limitaciones de contexto: la ventana de contexto depende de la memoria del teléfono (4.096 a 32.768 tokens), lo que puede ser insuficiente para conversaciones muy largas o documentos extensos.
- Limitaciones de idioma: aunque soporta 17 idiomas, la calidad puede variar; el maratí no se incluyó en las pruebas de la versión 2 (4.293 casos en 16 idiomas).
- Restricciones de licencia: la LFM Open License v1.0 puede imponer condiciones para uso comercial; es necesario revisar el archivo LICENSE para conocer los términos exactos.
- El modelo está entrenado para el formato específico de LocalQuill y las herramientas definidas; su uso fuera de ese ecosistema puede requerir adaptaciones.
- No se han publicado benchmarks que permitan evaluar su rendimiento objetivo frente a otros modelos.

## Enlaces

- [Hugging Face: Hanish/quill-mini](https://huggingface.co/Hanish/quill-mini)
- [Modelo base: LiquidAI/LFM3-1.7B](https://huggingface.co/LiquidAI/LFM3-1.7B)
- [Licencia LFM Open License v1.0](https://huggingface.co/Hanish/quill-mini/blob/main/LICENSE)
