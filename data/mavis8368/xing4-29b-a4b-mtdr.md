# mavis8368/Xing4-29B-A4B-MTDR

## Resumen

Xing4-29B-A4B-MTDR es un modelo de lenguaje especializado en la reescritura de instrucciones en diálogos multiturno para pantallas centrales de domótica (smart home central displays). Lo desarrolla el usuario mavis8368 como un fine-tuning del modelo base XingChen-AGI/Xing4.0-29B-A4B, y su función es tomar el historial de conversación más la última intervención del usuario y generar una instrucción normalizada, completa y ejecutable para esa última intervención.

El problema que resuelve es concreto: en un diálogo de domótica el usuario habla con elipsis, referencias implícitas y expresiones ambiguas ("ponlo más alto", "lo de antes", "apágalo"), y los módulos posteriores de reconocimiento de intención, relleno de slots y control de dispositivos necesitan una instrucción limpia. Este modelo actúa como módulo de preprocesado dentro de una pipeline mayor, preservando la intención original del usuario mientras resuelve ambigüedad, completa información omitida y estandariza la expresión.

El nombre indica una arquitectura de mezcla de expertos (MoE) con 29B de parámetros nominales y A4B de parámetros activos. El recuento real de safetensors es de 31.215.033.008 parámetros totales. La licencia es Apache 2.0 y el modelo está orientado a servir en línea con requisitos estrictos de latencia y concurrencia. El idioma declarado en la model card es únicamente chino (zh).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la denominacion A4B del nombre; detalles internos no disponibles |
| Parametros totales | 31.215.033.008 (segun safetensors); 29B nominales |
| Parametros activos | A4B segun el nombre del modelo; cifra exacta no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; se menciona compatibilidad con tecnicas de cuantizacion a nivel de despliegue |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; requiere trust_remote_code y codigo personalizado (custom_code) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna. Por el identificador y la etiqueta del modelo base se trata de un transformer con mezcla de expertos, con aproximadamente 31.200 millones de parametros totales y un subconjunto activo del orden de 4B por token (A4B). El modelo es un fine-tuning del base XingChen-AGI/Xing4.0-29B-A4B, orientado a la tarea de reescritura de instrucciones en dominios de domótica.

No se publican datos sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF, DPO u otras técnicas de alineación. La model card sí indica que el ajuste está optimizado para el cumplimiento preciso de restricciones de reescritura ("strong instruction following") y para manejar reglas de reescritura configurables en tiempo de ejecución, incluyendo compatibilidad entre reglas conflictivas de distintos dominios de capacidad. No se documentan innovaciones de decodificación ni mecanismos de atención específicos.

## Capacidades

- Reescritura de instrucciones multiturno: genera una instrucción normalizada y completa para el turno actual a partir del historial y la última intervención del usuario.
- Resolución de referencias, elipsis y ambigüedad entre turnos, manteniendo la intención original del usuario.
- Configuración dinámica de reglas de reescritura en tiempo de ejecución, sin reentrenamiento, mediante system prompts, esquemas JSON/YAML, configuración a nivel de API u objetos de política por dominio.
- Resolución de conflictos entre reglas de distintos dominios y escenarios, con estrategias de prioridad, especificidad, recencia y seguridad primero.
- Seguimiento de instrucciones estrictas para cumplir restricciones de reescritura.
- Diseño orientado a baja latencia y alta concurrencia para servir en línea.
- Capacidades multilingües: limitadas al chino según la model card.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Preprocesado en pipelines de domótica: el modelo se coloca antes del reconocimiento de intención y del relleno de slots para convertir intervenciones ambiguas en instrucciones ejecutables, reduciendo errores aguas abajo.
- Control de dispositivos por voz en pantallas centrales: normaliza órdenes como subir el volumen, apagar una luz o cambiar de canal resolviendo referencias del historial conversacional.
- Consultas de información en el hogar: transforma preguntas elípticas ("¿cuánto queda?") en consultas completas y parseables para el módulo de consulta.
- Gestión de agenda y recordatorios: completa información omitida (fecha, hora, destinatario) a partir del contexto de turnos anteriores antes de crear el evento.
- Reproducción multimedia: estandariza peticiones de reproducción, pausa, cambio de fuente o de dispositivo de salida para que el planificador las ejecute sin ambigüedad.
- Automatización del hogar: convierte reglas y escenas descritas en lenguaje natural en instrucciones normalizadas que el motor de automatización puede interpretar.
- Aplicación de políticas de cumplimiento: inyecta reglas de seguridad o conformidad por dominio para que la reescritura respete restricciones específicas del escenario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31.200 millones de parametros, en FP16/BF16 se necesitan aproximadamente 62 GB solo para pesos, mas KV cache y overhead; el repo ocupa 62,4 GB, coherente con pesos en precision de 16 bits.
- En cuantizacion de 8 bits, el peso se reduce a unos 31 GB; en 4 bits, a unos 16-18 GB, aunque no se confirman formatos GGUF oficiales.
- GPU recomendadas: A100 80 GB o H100 para precision completa sin offload; A100 40 GB o L40S con cuantizacion; multiples RTX 4090 (24 GB) para reparto por tensor.
- Cabe en GPU de consumo solo con cuantizacion agresiva y posible offload; una unica RTX 4090 de 24 GB no es suficiente en FP16.
- Opciones de despliegue: transformers con trust_remote_code y device_map="auto"; la model card menciona compatibilidad con batching, KV cache y cuantizacion a nivel de runtime, pero no confirma soporte específico de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el modelo esta disenado para baja latencia y alta concurrencia, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base XingChen-AGI/Xing4.0-29B-A4B comparte arquitectura MoE y licencia, pero se desconoce su rendimiento frente a este fine-tuning.

| Modelo | Parametros totales | Contexto | Licencia | Especializacion |
|---|---|---|---|---|
| Xing4-29B-A4B-MTDR | 31,2B (MoE, ~4B activos) | no disponible | Apache 2.0 | Reescritura de dialogo en domotica |
| XingChen-AGI/Xing4.0-29B-A4B | 29B nominales (MoE) | no disponible | no disponible | Modelo base generalista |
| Alternativas de reescritura de consultas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para reescritura de instrucciones en dominios de domótica; su uso fuera de ese ambito no esta validado.
- Idioma limitado al chino; no se garantiza comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinacion al completar informacion omitida: puede introducir detalles no presentes en el historial si las reglas de reescritura no lo restringen.
- No apto para decisiones de seguridad critica sin barreras adicionales, ni para asesoramiento legal, medico o financiero.
- Requiere proteccion a nivel de sistema para escenarios con requisitos de privacidad o seguridad certificados.
- La resolucion de conflictos entre reglas depende de la implementacion de produccion; la model card no fija un esquema exacto.
- Requiere trust_remote_code y codigo personalizado, lo que implica revisar el codigo remoto antes de ejecutarlo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales no verificadas.
- No se documentan benchmarks, por lo que el rendimiento real en produccion debe validarse con evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mavis8368/Xing4-29B-A4B-MTDR
- Modelo base: https://huggingface.co/XingChen-AGI/Xing4.0-29B-A4B
