# ambitionmagician/drbrentallenjensen-marine-biology

## Resumen

Marine Biology Specialist (Demo) es un modelo de lenguaje especializado en biologia marina, desarrollado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) y publicado bajo el identificador `ambitionmagician/drbrentallenjensen-marine-biology`. Se trata de un ajuste fino (fine-tune) del modelo base HuggingFaceTB/SmolLM3-3B, con un adaptador especializado fusionado y cuantizado en formato GGUF Q4_K_M de aproximadamente 1,9 GB.

El modelo esta disenado para responder preguntas en ingles sobre vida marina, desde plancton hasta ballenas, en hardware de consumo y sin conexion a la nube. Su propuesta de valor es un asistente de estudio offline para biologia marina, orientado a identificacion de grupos marinos, redes troficas y planificacion de actividades educativas.

Es relevante como ejemplo de especializacion ligera de un modelo de 3B parametros mediante adaptadores y cuantizacion, pensado para despliegue local con Ollama o llama.cpp. El autor lo presenta explicitamente como una demo gratuita, diferenciandola de una version "Pro" de pago con mayor modelo y biblioteca de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de SmolLM3-3B; detalles especificos no disponibles) |
| Parametros totales | 3B (segun modelo base SmolLM3-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM3-3B como base y aplica un adaptador especializado en biologia marina que posteriormente se fusiona en los pesos del modelo. El resultado se cuantiza a GGUF Q4_K_M, con un tamano de archivo de aproximadamente 1,9 GB. No se dispone de informacion detallada sobre la arquitectura interna de SmolLM3-3B en la documentacion proporcionada, ni sobre el numero de tokens de entrenamiento del adaptador, la composicion del dataset o si se emplearon tecnicas de RLHF o DPO.

El autor reporta una "sealed exam receipt" con un delta de +0,7355 en F1 medio por conjuntos de tokens (mean token-set F1) sobre el modelo base en un examen de biologia marina retenido. El propio autor advierte que se trata de ejercicios plantillados en distribucion (templated in-distribution drills) y que una puntuacion de simulacro no garantiza rendimiento en campo.

## Capacidades

- Generacion de texto en ingles sobre temas de biologia marina.
- Identificacion de grupos marinos (desde plancton hasta ballenas).
- Explicacion de conceptos y redes troficas.
- Comparacion de opciones y resolucion de ejemplos paso a paso.
- Generacion de preguntas tipo examen y simulacros de evaluacion.
- Redaccion de preguntas para consultar a un experto real.
- Ejecucion offline en hardware ordinario, sin nube ni cuenta.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Estudio academico de biologia marina: el modelo actua como companero de estudio que explica conceptos de forma sencilla, compara grupos taxonomicos y resuelve ejemplos paso a paso, aprovechando su especializacion en el dominio.
- Preparacion de examenes: permite generar preguntas tipo test y simulacros sobre contenido de biologia marina, util para estudiantes que necesitan practicar sin conexion.
- Uso en campo sin conectividad: al ejecutarse offline con Ollama o llama.cpp en un portatil, puede consultarse en embarcaciones, zonas costeras o vuelos donde no hay internet.
- Planificacion de actividades educativas: ayuda a docentes a disenar lecciones sobre pozas de marea o acuarios, y a redactar preguntas para expertos.
- Identificacion de grupos marinos: como apoyo de referencia rapida para aficionados que quieren orientarse sobre grupos de organismos marinos.
- Redaccion de preguntas para consultar a especialistas: el modelo puede ayudar a formular preguntas precisas antes de contactar con un biologo profesional.

## Benchmarks y rendimiento

El unico dato de rendimiento publicado es la puntuacion del autor en su examen retenido de biologia marina: delta de +0,7355 en F1 medio por conjuntos de tokens sobre el modelo base. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Evaluacion | Resultado | Notas |
|---|---|---|
| Examen de biologia marina (retenido) | Delta +0,7355 mean token-set F1 vs. base | Ejercicios plantillados en distribucion; no garantiza rendimiento en campo |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB en cuantizacion Q4_K_M (archivo de ~1,9 GB mas overhead de contexto).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM; tambien funciona en CPU.
- Cabe en GPU consumer: si, en tarjetas como GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-marine-biology`) y cualquier runner compatible con llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Marine Biology Specialist (Demo) | 3B | no disponible | Apache-2.0 | GGUF en HF y Ollama |
| HuggingFaceTB/SmolLM3-3B (base) | 3B | no disponible | Apache-2.0 | HF |
| Otros especialistas de dominio de ~3B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento con alternativas especializadas en biologia marina.

## Limitaciones y advertencias

- El autor advierte explicitamente que es un modelo demo pequeno y que "puede ser fluido y estar equivocado" (can be fluent and wrong).
- Riesgo de alucinacion: el propio autor recomienda verificar cualquier dato critico contra fuentes primarias.
- No sustituye el juicio profesional licenciado, la normativa vigente ni los procedimientos de campo.
- El unico benchmark reportado proviene de ejercicios plantillados en distribucion, por lo que no garantiza rendimiento en uso real.
- Soporte limitado al ingles.
- Longitud de contexto no documentada.
- Licencia Apache-2.0: permite uso comercial, pero el modelo se presenta como demo gratuita frente a una version Pro de pago del autor.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-marine-biology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-marine-biology
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
