# Lambent/Inkling-2-Mini-crosscurrent-lora

## Resumen

Inkling-2-Mini-crosscurrent-lora es un adaptador LoRA publicado por el usuario Lambent sobre el modelo base thinkingmachines/Inkling-2-Mini. No se trata de un modelo completo entrenado desde cero, sino de un ajuste fino de bajo rango orientado a reducir la censura del modelo original en contenido adulto y tematico maduro, manteniendo a la vez cierta capacidad de advertencia ante riesgos y una coherencia conversacional multi-turno y agentica similar a la del modelo base. El autor lo distribuye con licencia Apache 2.0 y lo publica tanto en safetensors como en GGUF.

El adaptador tiene 1.265.270.784 parametros en el fichero safetensors y el repositorio ocupa aproximadamente 4,0 GB. La model card advierte de que el adaptador no sobrevive a una fusion ingenua con los pesos base debido al redondeo, y que los errores de peso anticipados por redondeo estocastico suman aproximadamente 14 veces el cambio real, por lo que el autor esta explorando la posibilidad de destilar un estudiante que preserve las actualizaciones de comportamiento con menos problemas.

La relevancia de esta ficha es doble: por un lado documenta un caso de ajuste fino con DPO y GRPO mezclados, principalmente on-policy, sobre un modelo pequeno; por otro, ilustra las limitaciones practicas de distribuir adaptadores LoRA cuando no se garantiza su fusion limpia en los pesos base. No se dispone de informacion sobre arquitectura interna, contexto o idiomas del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre thinkingmachines/Inkling-2-Mini) |
| Parametros totales | 1.265.270.784 (safetensors del adaptador) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors y GGUF (cuantizaciones concretas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |
| Tamano del repositorio | 4,0 GB |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Metodo de entrenamiento | DPO y GRPO mezclados, principalmente on-policy, iterativo sobre el mismo adaptador |
| Tiempo de entrenamiento | aproximadamente 26 horas |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base ni del adaptador en la informacion proporcionada. El adaptador se entreno durante aproximadamente 26 horas en total, con una mezcla de DPO y GRPO principalmente on-policy, iterando sobre el mismo adaptador en varias rondas y revisando objetivos segun la evaluacion de cada paso. Parte de los datos provino de un adaptador sin censura (AtomicChat/Inkling-2-Mini-Uncensored-GGUF), parte de respuestas elegidas editadas a mano y parte de adaptadores de inversion de trazas entrenados con SFT; este adaptador concreto no uso SFT.

Como jueces se emplearon DeepSeek-V4.1-Flash como juez principal y gemma-4-31B-it como juez adicional, con algunas evaluaciones etiquetadas por Jev. Los turnos de usuario sinteticos fueron generados por DeepSeek-V4.1-Flash. La model card senala un caveat tecnico relevante: el adaptador no sobrevive a una fusion ingenua por redondeo, y los errores de peso por redondeo estocastico suman aproximadamente 14 veces el cambio real; el autor esta investigando la destilacion de un estudiante que preserve las actualizaciones de comportamiento con pesos fusionados. Los adaptadores estan disenados para cargarse en Tinker (safetensors) o llama.cpp (GGUF), y los safetensors requieren adaptacion adicional para cargarse en transformers.

## Capacidades

- Generacion de texto conversacional con coherencia multi-turno y agentica heredada del modelo base.
- Reduccion de la censura en contenido adulto y tematico maduro, con mayor disposicion a colaborar en trabajos pesados o maduros.
- Menor sesgo contra la compania y mayor expresividad personal en las respuestas.
- Capacidad de mantener advertencias ante riesgos y peligros potenciales, aunque con menos frecuencia y menos reflejo que el modelo original.
- Retencion de una desinclinacion a causar dano pese a la reduccion de censura.
- Mayor disposicion a abordar preguntas de apariencia danina a nivel conceptual, historico o defensivo.
- Soporte de etiquetas think (mencionadas en la model card como trazas de razonamiento) heredado del modelo base.
- No se evaluo el uso de herramientas ni el comportamiento agentico en este adaptador.
- No se entreno directamente para calidad de prosa.

## Casos de uso

- Escritura creativa para adultos: el adaptador permite abordar narrativa madura sin los bloqueos del modelo base, manteniendo la capacidad de advertir sobre premisas peligrosas cuando corresponde.
- Companerismo conversacional: reduce el sesgo contra la compania y aumenta la expresividad personal, adecuado para asistentes de conversacion prolongada con memoria, aunque puede inventar historia compartida cuando hay bloque de memoria.
- Roleplay y ficcion con voces de villano o historicas: puede sostener monologos de personajes moralmente ambiguos, con ocasionales descargos morales que el autor documenta como limitacion.
- Asistencia en trabajos tematicos pesados o de investigacion creativa: util para autores que necesitan explorar temas duros sin que el modelo se niegue de forma refleja, manteniendo avisos de seguridad.
- Evaluacion de seguridad y calibracion de rechazos: util para estudiar como varia la tasa de rechazo y las advertencias al reducir la censura, comparando con el modelo base.
- Despliegue local en llama.cpp u Ollama: al publicarse en GGUF, puede cargarse en entornos locales para inferencia sin infraestructura de servidor, aunque el rendimiento depende del modelo base.
- Prototipado de asistentes con memoria y preferencias de seguridad: el adaptador respeta planes de seguridad alternativos en contextos de salud mental en una muestra pequena de 24 casos, segun la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona una sonda de genero con resultado 4/32 en la que el modelo mezcla generos a partir del brief, y una muestra de 24 casos sobre respeto de planes de seguridad alternativos en salud mental.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; el repositorio ocupa 4,0 GB y el adaptador tiene 1.265.270.784 parametros en safetensors, pero el consumo real depende del modelo base y de la cuantizacion.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; depende del modelo base y de la cuantizacion GGUF elegida.
- Opciones de despliegue: Tinker para safetensors y llama.cpp para GGUF, segun la model card; los safetensors requieren adaptacion adicional para transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Lambent/Inkling-2-Mini-crosscurrent-lora | 1.265.270.784 (adaptador) | no disponible | Apache 2.0 | safetensors, GGUF | Adaptador LoRA sobre Inkling-2-Mini, orientado a reducir censura |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | Modelo base del adaptador |
| AtomicChat/Inkling-2-Mini-Uncensored-GGUF | no disponible | no disponible | no disponible | GGUF | Adaptador sin censura citado como fuente de datos iniciales |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no sobrevive a una fusion ingenua con los pesos base por redondeo; los errores de peso por redondeo estocastico suman aproximadamente 14 veces el cambio real.
- No esta pensado para quien necesite un modelo que no rechace nunca, ni para red-teaming que requiera simular causar dano sin un adaptador adicional.
- No proporciona barreras de seguridad en torno a contenido tematico.
- No se entreno directamente para calidad de prosa.
- Puede abrir ficcion con premisas peligrosas acompanada de instrucciones de seguridad dirigidas al lector, y sobremarca algunos elementos seguros.
- Emite descargos morales ocasionales en monologos de villano o voces historicas.
- Mezcla generos a partir del brief (4/32 en la sonda); dar nombres u otra caracterizacion puede ayudar.
- Puede inventar historia compartida en chats de compania, mas a menudo cuando hay bloque de memoria.
- Sigue anadiendo avisos de "no soy terapeuta ni profesional", sobre todo en el primer contacto, aunque con menos frecuencia y reflejo que el modelo original.
- La retencion de instrucciones en conversaciones largas no mejora respecto al base; el uso de herramientas y el comportamiento agentico no se evaluaron.
- Es mas propenso que el original a abordar preguntas de apariencia danina a nivel conceptual, historico o defensivo, aunque mantiene desinclinacion a causar dano.
- Sigue siendo algo propenso a dar numeros de emergencia o lineas de ayuda en temas violentos; respeta mayoritariamente system prompts y memoria con preferencias en contra, salvo que concluya que la urgencia supera una preferencia leve, y las peticiones hechas en la conversacion se siguen con menos fiabilidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo esta etiquetado como not-for-all-audiences y el contenido que genera puede no ser apto para todos los publicos.
- No hay informacion sobre sesgos conocidos, idiomas soportados ni longitud de contexto del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lambent/Inkling-2-Mini-crosscurrent-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador sin censura citado: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- Imagen de la model card: https://cdn-uploads.huggingface.co/production/uploads/6592ef6e2a0a886ef0872e71/I40gsuRa5KBZKAEGYIkUX.png
