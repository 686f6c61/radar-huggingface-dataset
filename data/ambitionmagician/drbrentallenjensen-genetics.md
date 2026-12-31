# ambitionmagician/drbrentallenjensen-genetics

## Resumen

Genetics Specialist (Demo) es un modelo de generacion de texto especializado en genetica, derivado de HuggingFaceTB/SmolLM3-3B mediante un adaptador del autor fusionado sobre el modelo base y cuantizado en GGUF Q4_K_M. Lo publica el investigador independiente Brent Allen Jensen (Radical Blueprinting Research) bajo licencia Apache-2.0 en el repositorio `ambitionmagician/drbrentallenjensen-genetics` de Hugging Face.

El problema que aborda es el acceso a un asistente conversacional de genetica que funcione completamente en local, sin dependencia de la nube, para tareas de estudio y consulta (patrones de herencia, variacion genetica, biologia molecular, interpretacion de informes de ADN). Con 3.075.098.624 parametros y un archivo GGUF de aproximadamente 1,9 GB, puede ejecutarse en hardware de consumo mediante Ollama o cualquier runtime compatible con llama.cpp.

Es relevante ahora por su enfoque de especializacion vertical sobre un modelo pequeno: el autor reporta una mejora de +0,7057 de F1 medio por conjunto de tokens sobre el modelo base en su examen interno de genetica (ejercicios plantillados en distribucion). Se trata, segun la propia model card, de un modelo de demostracion gratuito, con un kit Pro de pago asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de HuggingFaceTB/SmolLM3-3B; no se detalla en la informacion disponible) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM3-3B, un transformer de aproximadamente 3.075 millones de parametros. Sobre ese modelo base el autor ha fusionado un adaptador especializado en genetica y ha generado el resultado en formato GGUF con cuantizacion Q4_K_M (un archivo de unos 1,9 GB). La model card no detalla la arquitectura interna mas alla de la herencia del base, ni el tipo de adaptador (LoRA u otro), ni la composicion exacta del conjunto de datos de especializacion.

Tampoco se documentan el numero de tokens de entrenamiento, si se emplearon tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal u otras). El unico dato de evaluacion aportado por el autor es una "prueba sellada": una mejora de +0,7057 de F1 medio por conjunto de tokens sobre el modelo base en un examen de genetica retenido, compuesto por ejercicios plantillados en distribucion. El propio autor advierte que esa puntuacion de ejercicios no garantiza el rendimiento en casos reales.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`, etiqueta `conversational`).
- Explicacion de conceptos de genetica: genes, herencia, variacion genetica y biologia molecular.
- Resolucion de problemas de herencia y recorrido de ejemplos paso a paso.
- Ayuda para estudiar: explicaciones simplificadas, comparaciones entre opciones y generacion de preguntas de examen.
- Redaccion de preguntas para consultar a un especialista real.
- Funcionamiento completamente offline en hardware convencional, sin requisito de registro ni conexion a la nube.
- Compatible con endpoints.
- Tool calling / function calling: no disponible en la informacion.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Estudio de genetica para estudiantes: el modelo actua como companero de estudio explicando conceptos en lenguaje sencillo y caminando ejemplos resueltos; es adecuado por su especializacion y porque funciona sin conexion en bibliotecas o aulas sin red.
- Preparacion de examenes: permite generar preguntas tipo test y ejercicios de herencia a partir de los temas que se le indiquen, sirviendo como refuerzo antes de una prueba.
- Interpretacion inicial de informes de ADN: el usuario puede pegar fragmentos de un informe y pedir explicaciones sobre variantes o terminos; el modelo ofrece una primera orientacion como ayuda de lectura, no como diagnostico.
- Consulta en entornos sin red: en trabajo de campo, vuelos o zonas con conectividad limitada, el modelo responde dudas de genetica desde un archivo de 1,9 GB ejecutado con `ollama run ambitionmagician/drbrentallenjensen-genetics`.
- Apoyo a docentes: ayuda a redactar preguntas de practica, comparaciones entre conceptos y ejemplos adaptados al nivel del alumnado.
- Union de un kit de referencia offline: combina el modelo con una biblioteca de referencia local y ejemplos resueltos (el kit Pro del autor) para estudio sin dependencias externas.
- Prototipado de asistentes verticales: los desarrolladores pueden partir de este GGUF para integrarlo en un asistente local mediante llama.cpp u Ollama y evaluar la viabilidad de especializaciones de dominio sobre modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de evaluacion es el aportado por el autor:

| Evaluacion | Metrica | Resultado |
|---|---|---|
| Examen de genetica interno (retenido, ejercicios plantillados en distribucion) | F1 medio por conjunto de tokens | +0,7057 sobre el modelo base |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa aproximadamente 1,9 GB, por lo que se necesitan del orden de 2-3 GB de memoria (VRAM o RAM dedica) para cargar pesos y contexto, segun el largo de la ventana de contexto.
- GPU recomendadas: no disponibles en la informacion; por tamano, el modelo cabe en GPU de consumo de gama media y en CPU con cuantizacion Q4_K_M.
- Compatibilidad con GPU de consumo: si; con 1,9 GB en Q4_K_M entra en RTX 3060, RTX 4060, RTX 4090 y similares, y puede ejecutarse tambien en CPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-genetics`) y cualquier runner compatible con llama.cpp; el repositorio es compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ambitionmagician/drbrentallenjensen-genetics` | 3.075.098.624 | No disponible | +0,7057 F1 medio/tokens sobre el base en examen interno de genetica | Apache-2.0 | Hugging Face y Ollama (GGUF) |
| `HuggingFaceTB/SmolLM3-3B` (modelo base) | 3.075.098.624 | No disponible | Base de referencia del examen interno | Apache-2.0 (segun el modelo publicado) | Hugging Face |
| Otros especialistas de dominio GGUF sobre SmolLM3 | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El propio autor declara que es un modelo de demostracion pequeno que "puede ser fluido y estar equivocado"; no debe usarse como sustituto del juicio de un profesional titulado.
- Riesgo de alucinacion: no debe emplearse para diagnostico clinico, asesoramiento medico ni decisiones con consecuencias legales o sanitarias sin verificacion en fuentes primarias.
- La prueba interna reportada se basa en ejercicios plantillados en distribucion; el autor advierte de que esa puntuacion no garantiza el rendimiento en casos reales.
- Solo soporta ingles; no hay informacion sobre otros idiomas.
- Longitud de contexto no documentada, lo que limita la planificacion de aplicaciones con ventanas largas.
- No hay informacion sobre tool calling, capacidades de agente ni multimodalidad.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y avisos; la model card del autor no impone restricciones adicionales, aunque menciona un kit Pro de pago y solicita donaciones (sin efecto sobre la licencia).
- Uso en produccion: al no haber benchmarks publicos independientes, conviene realizar evaluaciones propias sobre el dominio objetivo antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-genetics
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-genetics
- Modelo base: HuggingFaceTB/SmolLM3-3B (disponible en Hugging Face)
- Kit Pro del autor: https://drbrentallenjensen.gumroad.com/l/cijyru
