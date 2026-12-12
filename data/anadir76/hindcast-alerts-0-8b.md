# anadir76/hindcast-alerts-0.8b

## Resumen

Hindcast alerts 0.8B es un modelo de lenguaje de pequeno tamano (752 millones de parametros) afinado por el desarrollador independiente anadir76 para generar textos meteorologicos breves dentro de la aplicacion iOS Hindcast (EverWeather). Parte del modelo base Qwen/Qwen3.5-0.8B y se distribuye cuantizado en 4 bits con la libreria MLX, lo que permite ejecutarlo directamente en el dispositivo (on-device) mediante MLX Swift, sin depender de servidores externos.

El modelo resuelve un problema muy concreto: transformar listas estructuradas de alertas meteorologicas oficiales (NWS, MeteoAlarm, ECCC y otras fuentes) y datos de pronostico en textos cortos en ingles de nivel B1, con salida en JSON de claves fijas. Cubre cinco tareas de la app: resumen de alertas, resumen diario ("Today brief"), texto por etapa de un viaje, historia "on this day" y nota de confianza del pronostico.

Su relevancia reside en el enfoque: un modelo diminuto, cuantizado y ejecutado localmente para una tarea acotada y verificable, con comprobaciones posteriores en la app que descartan respuestas con cifras o peligros no presentes en la entrada. La licencia Apache 2.0 facilita su reutilizacion, aunque el alcance esta limitado al ingles y a un dominio muy especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; detalles de la arquitectura base no disponibles en la informacion proporcionada) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group size 32 (unico formato publicado) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, cuantizado 4-bit) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-0.8B, un transformer de 0,8 mil millones de parametros. Sobre esa base se aplico un fine-tune LoRA de rango 32 en todas las capas lineales, seguido de fusion de los adaptadores y cuantizacion a 4 bits con group size 32. El resultado se empaqueta para MLX, lo que permite inferencia en hardware Apple (iPhone, iPad, Mac).

Los datos de entrenamiento combinan conjuntos de alertas de servicios oficiales (NWS, MeteoAlarm, ECCC y otras fuentes) para la tarea de resumen de alertas, y entradas generadas por generadores meteorologicos simples que cubren multiples climas, estaciones y ambos sistemas de unidades para el resto de tareas. Las respuestas fueron producidas por un modelo local mayor (Qwen3.6-35B-A3B), con una segunda pasada del mismo modelo para rechazar respuestas incorrectas y comprobaciones de codigo que descartan salidas con numeros o peligros ausentes en la entrada. No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto meteorologico breve en ingles de nivel B1, orientado a lectura rapida.
- Salida estructurada en JSON con claves fijas (`summary`, `days`, `advice`, `used`, `brief`, `note`).
- Resumen conjunto de varias alertas meteorologicas y explicacion de su significado combinado.
- Generacion de consejos practicos (1 a 3 por dia) a partir de alertas y pronostico.
- Redaccion de textos por etapa de viaje y parrafos historicos "on this day".
- Nota de confianza del pronostico basada en la coincidencia entre modelos meteorologicos.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Resumen de alertas en aplicacion movil: el modelo recibe la lista de alertas activas de un lugar y genera un texto que explica que significan en conjunto, integrado en la pantalla de alertas de la app Hindcast.
- Briefing diario del tiempo: produce de 2 a 5 frases sobre el dia y la noche, incluyendo alertas y sensacion termica, como resumen de inicio de la aplicacion.
- Asistencia en planificacion de viajes: genera el texto meteorologico de cada etapa de un viaje a partir de los dias correspondientes, sirviendo de base para la lista de equipaje que elabora la app.
- Contenido editorial "on this day": redacta un parrafo sobre el tiempo en una fecha concreta en anos pasados, reutilizable como contenido de engagement dentro de la app.
- Nota de confianza del pronostico: explica en lenguaje llano cuanto coinciden los modelos meteorologicos en la temperatura maxima prevista, ayudando al usuario a calibrar la fiabilidad.
- Inferencia on-device en iOS: al ejecutarse con MLX Swift en el telefono, permite generar estos textos sin conexion y sin enviar datos meteorologicos a servidores externos.
- Prototipado de asistentes meteorologicos especializados: sirve como referencia para quien quiera construir un modelo de dominio acotado con salida JSON verificable sobre una base Qwen pequena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 1,9 GB en cuantizacion 4-bit; la inferencia requiere del orden de 1 a 2 GB de memoria unificada, segun el runtime y el contexto.
- GPU recomendadas: el formato publicado es MLX, pensado para Apple Silicon (serie M) y dispositivos iOS/iPadOS; no se distribuyen pesos GGUF ni safetensors en precision completa para GPU NVIDIA.
- Cabe en hardware de consumo: si, en iPhone, iPad y Mac con chip Apple; no se documenta soporte para GPU de consumo NVIDIA en el formato actual.
- Opciones de despliegue: MLX y MLX Swift (unico runtime documentado). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|---|
| Hindcast alerts 0.8B | 752 M | no disponible | en | Apache 2.0 | safetensors MLX 4-bit | Dominio meteorologico, on-device |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | multilingue (segun modelo base) | no disponible en la informacion | safetensors | Proposito general |
| Qwen3.6-35B-A3B (generador de datos) | 35 B (MoE) | no disponible | no disponible | no disponible | no disponible | Proposito general, usado para sintetizar respuestas |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha entrenado ni evaluado en castellano ni otros idiomas.
- Dominio muy restringido: fuera de las tareas meteorologicas previstas, la calidad no esta garantizada.
- Riesgo de alucinacion mitigado parcialmente por comprobaciones en la app, que descartan respuestas con numeros o peligros no presentes en la entrada; si la comprobacion falla, la respuesta no se muestra.
- No debe usarse como unica fuente para decisiones de seguridad; la model card indica leer siempre el texto oficial de la alerta.
- Unico formato publicado: MLX 4-bit; no hay pesos en precision completa ni GGUF, lo que limita su uso fuera del ecosistema Apple.
- No se documentan sesgos especificos, pero al derivar de un modelo base general y entrenarse con fuentes oficiales de varios paises, puede reflejar sesgos de esas fuentes.
- No se especifican la longitud de contexto ni el numero de tokens de entrenamiento, lo que dificulta evaluar su comportamiento con entradas largas.
- Uso comercial permitido por la licencia Apache 2.0, sujeta a las condiciones de la licencia del modelo base Qwen3.5-0.8B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anadir76/hindcast-alerts-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
