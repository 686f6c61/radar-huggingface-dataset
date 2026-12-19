# Lenny123pei/my-jarvis-ai

## Resumen

`Lenny123pei/my-jarvis-ai` no es un modelo de lenguaje entrenado, sino un repositorio de Hugging Face que contiene una aplicación Gradio (`app.py`) para desplegar un asistente conversacional con personalidad de mayordomo británico ("JARVIS"). La aplicación no incluye pesos propios: actúa como cliente HTTP contra el endpoint `router.huggingface.co/v1/chat/completions` y delega la inferencia en el modelo `Qwen/Qwen2.5-7B-Instruct`, autenticándose mediante la variable de entorno `HF_TOKEN`.

El interés del repositorio es, por tanto, el de una plantilla o demo de integración, no el de un modelo evaluable. No hay información sobre arquitectura propia, datos de entrenamiento, cuantizaciones ni benchmarks. Cualquier evaluación técnica del comportamiento real del asistente debe remitirse al modelo subyacente (Qwen2.5-7B-Instruct) y a los parámetros de generación fijados en el código (`max_tokens: 500`, historial truncado a los últimos 8 turnos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de aplicación Gradio; la inferencia se delega en `Qwen/Qwen2.5-7B-Instruct` vía API |
| Parametros totales | No disponible (el modelo subyacente Qwen2.5-7B-Instruct tiene 7,6 mil millones, dato del modelo referenciado, no del repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el repositorio; el historial se trunca a los últimos 8 turnos de conversación |
| Tipos de cuantizacion | No disponible (no se distribuyen pesos) |
| Idiomas soportados | No disponibles (el prompt de sistema está en inglés) |
| Licencia | No disponible |
| Formato de pesos | No disponible (no contiene pesos; solo código Python) |

## Arquitectura y entrenamiento

El repositorio contiene un único script Gradio que define una función `jarvis(message, history)` y la expone mediante `gr.ChatInterface`. La función construye una lista de mensajes en formato chat: un mensaje `system` con la instrucción de personalidad, hasta 8 pares usuario/asistente del historial y el mensaje actual del usuario. A continuación realiza una petición POST a `https://router.huggingface.co/v1/chat/completions` con `Authorization: Bearer $HF_TOKEN`, `model: "Qwen/Qwen2.5-7B-Instruct"`, `max_tokens: 500` y un timeout de 60 segundos.

No hay entrenamiento, ajuste fino, RLHF ni innovación técnica en el repositorio. La única lógica relevante es el truncado del historial a 8 turnos y la gestión de errores, que devuelve un mensaje de disculpa con la excepción capturada. La interfaz usa el tema `Soft` con tono `cyan` y un chatbot de 450 píxeles de alto.

## Capacidades

- Conversación multi-turno en inglés con personalidad definida por prompt de sistema (mayordomo británico, tratamiento de "Sir").
- Generación de texto libre delegada al modelo remoto Qwen2.5-7B-Instruct.
- Gestión de errores de red y de autenticación (mensaje si falta `HF_TOKEN`).
- No implementa tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento propios.
- No implementa visión, audio ni otras modalidades.
- No hay capacidades multilingües declaradas; el prompt de sistema y la interfaz están en inglés.

## Casos de uso

- Demo pública de asistente conversacional: desplegar el Space en Hugging Face permite mostrar un chatbot funcional en minutos, siempre que se configure `HF_TOKEN` en los secretos del Space.
- Plantilla de integración con la Inference API: el código sirve como ejemplo mínimo de llamada al router de Hugging Face con formato de mensajes chat y manejo de historial.
- Prototipado de personalidades por prompt: el mensaje `system` es el único punto de configuración del comportamiento, por lo que es adecuado para experimentar con tonos y estilos sin reentrenar.
- Base para añadir herramientas: el bucle de mensajes es sencillo y extensible para incorporar function calling si se cambia el modelo remoto por uno que lo soporte.
- Pruebas de latencia y límites de la API: el timeout de 60 segundos y `max_tokens: 500` permiten medir el comportamiento del router bajo carga ligera.
- Educación sobre despliegue Gradio: el script ilustra el patrón `gr.ChatInterface` con función externa y gestión de secretos, útil en talleres y tutoriales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica en local; la inferencia ocurre en los servidores de Hugging Face mediante el router.
- GPU recomendadas: no aplica; el Space puede ejecutarse en CPU, ya que solo realiza peticiones HTTP.
- Cabe en cualquier máquina capaz de ejecutar Gradio (CPU, contenedor pequeño); no requiere GPU de consumo.
- Opciones de despliegue: Hugging Face Spaces (Gradio), ejecución local con `python app.py` y `HF_TOKEN` en el entorno, o contenedor Docker con Gradio.
- Latencia y throughput: no disponibles; dependen del router de Hugging Face y del modelo Qwen2.5-7B-Instruct, con timeout configurado de 60 segundos por petición.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo, por lo que no hay comparación directa con modelos de la misma categoría. Como referencia, el modelo subyacente configurado es `Qwen/Qwen2.5-7B-Instruct`, pero el repositorio no aporta datos propios para comparar.

## Limitaciones y advertencias

- No contiene pesos ni artefactos de modelo: no es evaluable como modelo de lenguaje.
- Depende por completo de `HF_TOKEN` y de la disponibilidad del router de Hugging Face; sin conexión o sin token, la aplicación no responde.
- El historial se trunca a 8 turnos, lo que limita la coherencia en conversaciones largas.
- `max_tokens` fijado en 500 puede cortar respuestas extensas.
- No hay licencia declarada en el repositorio, lo que impide asumir permisos de uso comercial o redistribución.
- El prompt de sistema instruye a no afirmar acciones que no puede realizar, pero no hay verificación programática; el riesgo de alucinación es el del modelo subyacente.
- No hay tests, documentación de configuración ni control de versiones del modelo remoto; un cambio en el router o en el modelo referenciado altera el comportamiento sin aviso.
- El texto de la model card incluye emojis y formato decorativo; no afecta a la funcionalidad, pero no sigue convenciones de documentación técnica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lenny123pei/my-jarvis-ai
- Modelo subyacente referenciado: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Endpoint utilizado: https://router.huggingface.co/v1/chat/completions
- Documentación de Gradio: https://www.gradio.app/docs
