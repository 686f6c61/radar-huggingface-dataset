# litert-community/K2-Horizon-7B

## Resumen

K2-Horizon-7B LiteRT-LM es una conversión cuantizada del modelo IFM/K2-Horizon-7B publicada por la comunidad litert-community para ejecutarse con LiteRT-LM en la GPU de Mac con Apple silicon o en la CPU de equipos Linux x86-64. Se distribuye un único fichero `.litertlm` autónomo, sin necesidad de infraestructura de servidor ni de frameworks de inferencia adicionales. El modelo base es un transformer de 7.000 millones de parámetros orientado a generación de texto con modo de razonamiento previo a la respuesta: el modelo "piensa" antes de contestar y emite ese razonamiento por un canal separado.

Su relevancia práctica reside en el despliegue local. Frente a un checkpoint de unos 14 GB en precisión nativa y una ventana de contexto de 524.288 tokens, esta conversión reduce el peso a 4,74 GB (variante `int4_light`) o 6,66 GB (variante completa) y recorta el contexto a 4.032 y 4.096 tokens respectivamente, lo que permite inferencia en portátiles con GPU integrada. En un Apple M5 Max la variante pequeña alcanza 87,3 tokens de respuesta por segundo y la grande 70,0.

La contrapartida es un alcance de idioma limitado al inglés, una ventana de contexto muy reducida respecto al modelo original y un soporte de tool calling documentado solo para la variante `int4_light` en CPU Linux.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base IFM/K2-Horizon-7B); no se detalla si es denso o MoE |
| Parametros totales | 7B (según el nombre del modelo base; no se publica desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.032 tokens (`int4_light`) / 4.096 tokens (variante completa); el checkpoint original soporta 524.288 |
| Tipos de cuantizacion | int4 (`K2-Horizon-7B_int4_light.litertlm`, 4,74 GB) y una variante de mayor precision cuantizada (`K2-Horizon-7B.litertlm`, 6,66 GB) |
| Idiomas soportados | en (solo inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada del checkpoint IFM/K2-Horizon-7B, con relación `base_model_relation: quantized`. La model card no documenta la arquitectura interna más allá de tratarse de un modelo de 7B para generación de texto; no se especifican número de capas, tipo de atención, ni si emplea mezcla de expertos. Tampoco se publican datos sobre el conjunto de entrenamiento, el número de tokens vistos, la composición del corpus ni si se aplicó RLHF o DPO.

La innovación destacada en la conversión es el modo de razonamiento: el modelo genera un bloque de pensamiento antes de la respuesta, y LiteRT-LM lo entrega por un canal independiente (`part.channels`). La versión 0.21.0 de LiteRT-LM gestiona esto con la opción `filter_channel_content_from_kv_cache` activada por defecto, que rebobina la caché KV y rehace la fase de prefill; aun así, la plantilla de chat de ambos ficheros reescribe el pensamiento en el contexto, por lo que en conversaciones multiturno el razonamiento previo sigue consumiendo ventana.

## Capacidades

- Generación de texto en inglés con razonamiento previo a la respuesta en un canal separado (etiquetas think gestionadas por LiteRT-LM).
- Razonamiento aritmético y resolución de problemas paso a paso; la model card muestra como ejemplo un cálculo de duración de un trayecto que el modelo resuelve correctamente tanto en GPU Apple como en CPU Linux.
- Soporte de tool calling / function calling, documentado explícitamente para `K2-Horizon-7B_int4_light.litertlm` en la CPU de un equipo Linux.
- Streaming de respuesta por partes (`send_message_stream`), necesario en interfaces de chat.
- Integración con interfaz OpenAI-compatible mediante `litert-lm serve` y conexión con Open WebUI.
- Multilingüe: no; la model card declara únicamente inglés.

## Casos de uso

- Asistente local en portátil Mac sin conexión a internet: con 4,74 GB en disco y ejecución sobre la GPU de Apple silicon, el modelo permite tener un asistente conversacional completo sin enviar datos a la nube.
- Herramientas de línea de comandos con razonamiento: el ejemplo de la model card (calcular la duración de un viaje) ilustra un uso típico de asistente de escritorio que explica sus pasos antes de responder.
- Automatización con tool calling en servidores Linux x86-64: la variante `int4_light` soporta llamadas a funciones en CPU, lo que permite integrar el modelo en scripts y agentes locales sin GPU.
- Construcción de prototipos de agentes de un solo paso: la combinación de razonamiento previo y function calling encaja en flujos donde el modelo decide qué herramienta invocar y luego redacta la respuesta.
- Demo de LiteRT-LM en entornos educativos: el modelo serve como caso de estudio de despliegue con un solo fichero y una API OpenAI-compatible, con Open WebUI como frontal.
- Inferencia en el borde y entornos sin GPU: al existir una variante de 6,66 GB que corre en CPU Linux, se puede desplegar en servidores o estaciones de trabajo modestas para tareas de generación de texto breves.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos numéricos aportados son de velocidad de inferencia:

| Medición | Entorno | Valor |
|---|---|---|
| Tokens de respuesta por segundo, `int4_light` | Apple M5 Max, GPU, LiteRT-LM 0.21.0 | 87,3 tok/s |
| Tokens de respuesta por segundo, variante completa | Apple M5 Max, GPU, LiteRT-LM 0.21.0 | 70,0 tok/s |
| Tiempo de respuesta a una pregunta corta | Intel Xeon E5-2620 v3, CPU, `int4_light` | 23 minutos |

## Requisitos de hardware

- Disco: 4,74 GB para `K2-Horizon-7B_int4_light.litertlm`; 6,66 GB para `K2-Horizon-7B.litertlm`. Con Open WebUI y dependencias, unos 13 GB en total.
- Memoria/VRAM: no se publica una cifra explícita; por el tamaño de los ficheros, el ajuste requiere al menos el tamaño del fichero más la caché KV para 4.032 tokens.
- GPU recomendadas: Apple silicon con GPU (validado en M5 Max con macOS 27.3.1 y M4 Max con macOS 27.0). No hay validación documentada en GPU bajo Linux ni en Windows.
- CPU: Linux x86-64 (probado en un Intel Xeon E5-2620 v3). La variante `int4_light` no se ha probado en la CPU de un Mac.
- Despliegue: LiteRT-LM 0.21.0 (requiere Python 3.11 o superior; comprobado con 3.13 y 3.14 en Mac y 3.12 en Linux), más `huggingface_hub` para la descarga. Modo servidor con `litert-lm serve` y frontal opcional Open WebUI 0.14.3 con entorno OpenAI-compatible en `http://localhost:9379/v1`.
- Latencia y throughput: 87,3 y 70,0 tok/s en M5 Max GPU; 23 minutos por pregunta corta en un Xeon E5-2620 v3 en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Observaciones |
|---|---|---|---|---|---|
| IFM/K2-Horizon-7B (original) | 7B | 524.288 | no disponible en la información | checkpoint estándar | Mismo modelo sin cuantizar; contexto 128 veces mayor |
| litert-community/K2-Horizon-7B (esta ficha) | 7B | 4.032–4.096 | apache-2.0 | `.litertlm` | Un solo fichero; pensamiento en canal separado |
| Otros modelos 7B para LiteRT-LM | no disponible | no disponible | no disponible | `.litertlm` | No se aportan datos de modelos comparables en la información disponible |

## Limitaciones y advertencias

- Contexto muy reducido: 4.032 o 4.096 tokens compartidos entre entrada y respuesta, frente a los 524.288 del checkpoint original. La model card indica que un prompt de 7.514 tokens detiene la ejecución con error.
- En conversaciones multiturno, los pensamientos previos permanecen en el contexto y lo consumen aunque `filter_channel_content_from_kv_cache` esté activado, porque la plantilla de chat los reescribe. Se recomienda iniciar una conversación nueva para cada tema.
- Solo inglés: no hay soporte declarado de otros idiomas, lo que impide su uso en atención al cliente en castellano o tareas multilingües sin validación previa.
- Riesgo de alucinación: no se aportan evaluaciones de fidelidad ni benchmarks; el modo de razonamiento no garantiza corrección de los hechos.
- Sesgos: no se publica información sobre datos de entrenamiento, filtrado ni mitigaciones de sesgo del modelo base.
- Cobertura de plataformas incompleta: no validado en Windows, ni en GPU bajo Linux, ni la variante `int4_light` en CPU de Mac.
- Tool calling documentado únicamente para `int4_light` en CPU Linux; el resto de combinaciones no está verificado.
- En Open WebUI, la model card advierte de que las generaciones auxiliares de títulos, etiquetas y preguntas de seguimiento deben desactivarse, y que durante el razonamiento puede verse solo un cursor parpadeante.
- Licencia Apache 2.0 en el repositorio de la conversión; no se indica en la información disponible qué licencia tiene el checkpoint base IFM/K2-Horizon-7B, dato a verificar antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/K2-Horizon-7B
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Open WebUI: https://github.com/open-webui/open-webui
- uv (gestor de paquetes y ejecución): https://docs.astral.sh/uv/
