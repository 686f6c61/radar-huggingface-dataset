# ambitionmagician/drbrentallenjensen-virology

## Resumen

`drbrentallenjensen-virology` es un modelo de generacion de texto especializado en virologia, publicado por el autor independiente ambitionmagician (Dr. Brent Allen Jensen, Radical Blueprinting Research). Se construye a partir de SmolLM3-3B de Hugging Face TB, al que se ha fusionado un adaptador especializado en virologia y posteriormente se ha cuantizado a GGUF en formato Q4_K_M. El resultado es un modelo de 3.075.098.624 parametros (3,07 B) con una ventana de contexto heredada del modelo base, orientado a consultas educativas sobre estructura viral, ciclos de replicacion, respuesta inmune del huesped y consideraciones de seguridad.

El problema que aborda es la disponibilidad de un asistente de estudio de virologia que funcione completamente en local, sin dependencia de la nube ni creacion de cuenta, ejecutable en hardware de consumo. El repositorio ocupa 1,9 GB y se distribuye bajo licencia Apache-2.0, lo que facilita su uso comercial y su integracion en herramientas de terceros. Es relevante ahora porque demuestra un patron de especializacion low-cost: partir de un modelo abierto pequeno, fusionar un adaptador de dominio y publicar el GGUF listo para Ollama o llama.cpp.

El autor lo presenta explicitamente como una demo gratuita, con un "Pro kit" de pago que anade una biblioteca de referencia offline y ejemplos resueltos. La unica metrica de rendimiento publicada es un delta de +0,7065 de F1 medio sobre conjuntos de tokens (token-set F1) frente al modelo base en un examen held-out de virologia propio, medido con ejercicios plantillados dentro de la distribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B); detalles de atencion no disponibles en la informacion proporcionada |
| Parametros totales | 3.075.098.624 (3,07 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de SmolLM3-3B) |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM3-3B, un transformer decoder-only de 3.075.098.624 parametros. Sobre ese modelo base se ha fusionado un adaptador especializado en virologia ("Virology specialist adapter merged in"), y el resultado se ha convertido a GGUF con cuantizacion Q4_K_M. No se proporcionan detalles sobre el numero de tokens de entrenamiento del adaptador, la composicion del dataset de virologia, ni si se emplearon tecnicas de RLHF o DPO.

La unica innovacion tecnica documentada es el propio proceso de especializacion y empaquetado: adaptador de dominio fusionado en el modelo base y distribucion como GGUF de 1,9 GB compatible con Ollama y llama.cpp. El autor reporta una mejora de +0,7065 de F1 medio sobre conjuntos de tokens frente al modelo base en su examen de virologia held-out, compuesto por ejercicios plantillados dentro de la distribucion; el propio autor advierte que una puntuacion de examen no garantiza el comportamiento en campo.

## Capacidades

- Generacion de texto conversacional en ingles sobre temas de virologia: estructura viral, ciclos de replicacion, respuesta inmune del huesped y consideraciones de seguridad.
- Explicacion de conceptos a distintos niveles de profundidad, comparacion de opciones y resolucion de ejemplos paso a paso.
- Generacion de preguntas tipo examen y modo de repaso (quiz) para estudio.
- Redaccion de preguntas dirigidas a un experto humano.
- Ejecucion offline en hardware de consumo, sin conexion a la nube ni cuenta.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con runners de llama.cpp y Ollama.
- No hay informacion disponible sobre tool calling, function calling, capacidades de agente, razonamiento multi-paso, vision, audio o modo thinking.

## Casos de uso

- Repaso de examenes de virologia: el modelo puede generar preguntas y explicar las respuestas en sesiones de estudio, aprovechando el adaptador de dominio para cubrir estructura viral y ciclos de replicacion.
- Consulta de campo sin conectividad: al ejecutarse en local con Ollama o llama.cpp, permite consultar conceptos basicos de virologia en entornos sin internet, como laboratorios aislados o trabajo de campo.
- Apoyo a la lectura de informes de brotes: puede explicar terminos y mecanismos de transmision presentes en un informe, siempre que el usuario verifique los datos criticos contra fuentes primarias.
- Material didactico de apoyo: generacion de explicaciones introductorias y ejemplos resueltos para cursos de biologia o salud publica, con revision posterior por parte del docente.
- Borrador de preguntas para especialistas: ayuda a un estudiante o profesional no especialista a formular preguntas precisas antes de consultar a un experto.
- Prototipado de asistentes especializados: sirve como base para desarrolladores que quieran evaluar el patron de fusionar un adaptador de dominio en un modelo de 3 B y desplegarlo en GGUF con llama.cpp o Ollama.
- Integracion en pipelines locales de documentacion tecnica: generacion de resumenes o glosarios de terminos virologicos en entornos con requisitos de privacidad, sin enviar datos a servicios externos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Examen de virologia held-out (token-set F1 medio, delta frente al modelo base) | +0,7065 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. La unica metrica reportada es el delta de F1 sobre un examen propio de ejercicios plantillados dentro de la distribucion, medido por el autor; no se dispone de la puntuacion absoluta ni de la comparacion con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2 a 3 GB con la cuantizacion Q4_K_M publicada (archivo de 1,9 GB), mas el overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM; no se requieren aceleradores de datacenter como A100 o H100, aunque el modelo puede ejecutarse en ellos.
- Cabe en GPU consumer: si, en tarjetas tipo GTX 1650 de 4 GB en adelante, RTX 3050, RTX 3060, RTX 4060 y superiores; tambien puede ejecutarse en CPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-virology`), llama.cpp y cualquier runner compatible con GGUF; el tag `endpoints_compatible` indica compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-virology | 3,07 B | No disponible | Delta de +0,7065 de F1 en examen propio de virologia | Apache-2.0 | GGUF en Hugging Face y Ollama |
| HuggingFaceTB/SmolLM3-3B (modelo base) | 3 B | No disponible en la informacion proporcionada | Referencia base del delta reportado | Apache-2.0 | Hugging Face |
| Otros especialistas de dominio basados en SmolLM3-3B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se han identificado en la informacion proporcionada otros modelos especializados equivalentes en virologia con los que contrastar.

## Limitaciones y advertencias

- El propio autor advierte de que es un modelo pequeno de demostracion que "puede ser fluido y equivocado"; cualquier dato critico debe verificarse contra fuentes primarias.
- No sustituye el juicio de un profesional licenciado, la normativa vigente ni procedimientos de sitio; no debe usarse como fuente de decision clinica o sanitaria.
- Riesgo de alucinacion en contenido cientifico y sanitario: al ser un modelo de 3 B cuantizado a Q4_K_M, la precision factual no esta garantizada.
- Solo soporta ingles; no hay informacion sobre capacidades multilingues.
- La metrica reportada (+0,7065 de F1) procede de ejercicios plantillados dentro de la distribucion, por lo que no garantiza generalizacion a consultas reales fuera de ese formato.
- No se dispone de informacion sobre sesgos conocidos, longitud de contexto efectiva ni comportamiento en tareas de razonamiento complejo.
- Licencia Apache-2.0: permite uso comercial, pero el autor ofrece un "Pro kit" de pago con biblioteca de referencia y ejemplos resueltos cuyos terminos no se detallan.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-virology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-virology
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Pro kit (Gumroad): https://drbrentallenjensen.gumroad.com/l/rrqlih
