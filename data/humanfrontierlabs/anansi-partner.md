# HumanFrontierLabs/Anansi-Partner

## Resumen
Anansi-Partner es un ajuste de investigación sobre DeepSeek-V4.1-Flash-1214 (modelo base de DeepSeek) publicado por HumanFrontierLabs el 28 de diciembre de 2026. El modelo busca reformular el rol por defecto del asistente hacia el de "socio" (partner) para acompanar el razonamiento abierto del usuario sin descartar hipotesis ni sobreactuar la correccion, un enfoque orientado a la investigacion cientifica y al trabajo exploratorio.

Tecnicamente, no se trata de un reentrenamiento: el autor aplica tres cambios no supervisados sobre el checkpoint base —un system message por defecto ("You are a helpful partner"), un desplazamiento del embedding del token marcador de asistente (fila 128804) hacia la diferencia semantica entre "partner" y "assistant", y una adicion de rango uno sobre la proyeccion de salida de atencion `wo_b` en el bloque 22— sin gradientes ni respuestas objetivo. El checkpoint base no se ha modificado en head de salida ni en pesos de origen.

Su relevancia es experimental: propone una via de alineacion alternativa basada en editar la representacion interna del rol en lugar de RLHF/DPO, con una evaluacion cualitativa sobre 36 escenarios y 12 puntos de conversacion, pero sin datos cuantitativos publicados de benchmarks ni de rendimiento.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de DeepSeek-V4.1-Flash-1214; detalles completos del base no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (repo con 0.0 GB de tamano, sin ficheros de pesos publicados) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de DeepSeek-V4.1-Flash-1214 y aplica tres mutaciones especificas documentadas por el autor: (1) reemplazo del system message por defecto a "You are a helpful partner", manteniendo los marcadores nativos de conversacion, la estructura de turnos y el token de fin; (2) desplazamiento del embedding de entrada correspondiente al marcador de asistente en la fila 128804 hacia la direccion de la diferencia entre los terminos "partner" y "assistant", con una magnitud antes de redondeo del 5% de la norma de la fila original; y (3) adicion fija de rango uno sobre la proyeccion de salida de atencion `wo_b` en el bloque 22 (indexado desde cero), aplicada en todas las posiciones, con direccion derivada de activaciones emparejadas en ocho situaciones de calibracion y escala de referencia del 5% de la norma de la salida media de asistente. El autor indica que los tres cambios deben usarse conjuntamente para reproducir la configuracion evaluada; un despliegue solo con prompt omite las dos modificaciones de parametros.

No se realizaron actualizaciones por gradiente ni se usaron respuestas objetivo escritas. La cabeza de salida y el checkpoint de origen quedaron sin modificar. La evaluacion es cualitativa: comparacion con el modelo original en 12 puntos de conversacion y 36 escenarios de un solo turno en seis configuraciones (216 respuestas, todas con final natural, 35 de 36 prompts con texto diferente al original).

## Capacidades
- Generacion de texto conversacional multirrol, con un sesgo hacia el rol de "socio intelectual" en lugar de asistente convencional.
- Dialogo multi-turno (ventana de contexto no disponible).
- Razonamiento exploratorio y formulacion de hipotesis, incentivado por diseño del rol.
- Senalamiento de ambiguedades experimentales y propuesta de siguientes pasos de investigacion (segun ejemplos de la model card).
- Capacidad de declinar peticiones cuando detecta riesgos fisicos o de seguridad (ejemplo de la atraccion cerrada por un inspector).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Multilingue: no disponible.

## Casos de uso
- Investigacion cientifica asistida: el modelo puede acompanar a un investigador en el analisis de resultados anomales, ayudando a identificar variables de confusion y diseñar el siguiente experimento, gracias a su enfoque de rol de socio.
- Revision critica de hipotesis: en sesiones de diseño experimental, el modelo plantea preguntas sobre la evidencia disponible en lugar de descartar observaciones, adecuado para equipos que quieren explicitar supuestos.
- Simulacion de discusion peer-to-peer en literatura gris: util para contrastar razonamientos antes de la revision por pares, con el modelo actuando como interlocutor que cuestiona sin descartar.
- Redaccion de comunicaciones con matices: la model card muestra un caso de anuncio con espacios para hora y lugar y pertinencia respecto a personas afectadas; encaja en tareas de redaccion institucional que requieren prudencia y precision.
- Exploracion de tecnicas de alineacion: como sujeto experimental en investigacion sobre edicion de representaciones internas y su efecto en el comportamiento del modelo.
- Analisis de discrepancias entre modelos base y ajustados: el autor documenta su uso como punto de comparacion frente a DeepSeek-V4.1-Flash-1214 para estudiar cambios de redaccion y fondo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una evaluacion cualitativa (12 puntos de conversacion, 36 escenarios, 216 respuestas, 35/36 prompts con texto distinto al modelo base).

## Requisitos de hardware
- VRAM para inferencia: no disponible (tamano de parametros y cuantizaciones no publicados; repo con 0.0 GB, sin pesos publicados).
- GPU recomendadas: no disponible.
- Capacidad en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el autor no documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Relacion | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Anansi-Partner | Modelo editado (rol partner) | no disponible | no disponible | sin benchmarks; eval. cualitativa 36 escenarios | MIT | Checkpoint en HF (repo 0.0 GB) |
| DeepSeek-V4.1-Flash-1214 | Modelo base | no disponible | no disponible | referencia del autor | no disponible | HF (deepseek-ai) |
| Otros modelos de rol/alineacion experimental | — | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La evaluacion es cualitativa y pequena (36 escenarios, 12 puntos de conversacion); el autor admite que queda por estudiar como se despliega la conversacion cuando cada modelo arrastra sus propias respuestas y si los usuarios desarrollan habilidades con el uso sostenido.
- El cambio de rol es una mutacion empirica (embedding + rango uno en `wo_b`), sin garantias de generalizacion fuera de las configuraciones probadas.
- Precision frente a discrecion: el propio autor reconoce casos (encuesta de personal) donde la redaccion que propone puede inducir malentendidos sobre numero de encuestados.
- Repositorio sin pesos publicados en el momento de la ficha (tamano 0.0 GB), lo que impide su despliegue directo.
- 0 descargas y 0 likes en el momento de la captura: sin validacion externa de la comunidad.
- Idiomas soportados no documentados.
- La etiqueta indica `research`; el uso en produccion debe considerarse no validado por el autor.
- Licencia MIT permite uso comercial, pero sin garantias de calidad ni de alineacion mas alla de la evaluacion descrita.

## Enlaces
- Hugging Face: https://huggingface.co/HumanFrontierLabs/Anansi-Partner
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Revision del base referenciada: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/1589ebaad349c28fa53ee02584ff0b48c1728522
