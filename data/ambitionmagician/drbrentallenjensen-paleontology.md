# ambitionmagician/drbrentallenjensen-paleontology

## Resumen
Paleontology Specialist es un modelo de generacion de texto en ingles, derivado de SmolLM3-3B de Hugging Face, especializado en paleontologia mediante un adaptador fusionado y cuantizado en GGUF Q4_K_M. Lo publica el autor ambitionmagician, atribuido en la model card al investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research), y se distribuye como demostracion gratuita bajo licencia Apache-2.0.

El modelo resuelve consultas sencillas sobre identificacion de fosiles, organismos antiguos, contextos de tiempo profundo, extinciones y evolucion, con respuestas concisas y ejecucion offline en estaciones de trabajo convencionales. Su relevancia practica es el despliegue local sin nube ni registro, orientado a estudio, docencia y trabajo de campo.

Tecnicamente es un transformer de 3.075.098.624 parametros (aproximadamente 3,07 mil millones), con ventana de contexto no disponible en la informacion proporcionada, pesos GGUF de unos 1,9 GB y compatibilidad con runners de llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base SmolLM3-3B con adaptador especializado fusionado) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo parte de HuggingFaceTB/SmolLM3-3B y aplica un adaptador de especializacion en paleontologia que se fusiona en los pesos base antes de cuantizar a GGUF Q4_K_M. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La model card reporta una "sealed exam receipt" con un delta de +0,6974 de F1 medio sobre conjuntos de tokens respecto al modelo base, medido en un examen held-out de paleontologia con ejercicios templados in-distribution. El propio autor advierte que una puntuacion de simulacro no garantiza el rendimiento en campo.

## Capacidades
- Generacion de texto conversacional en ingles, orientada a consultas de paleontologia.
- Identificacion y explicacion de fosiles, organismos antiguos, extinciones y evolucion.
- Comparacion de opciones y recorrido de ejemplos resueltos paso a paso.
- Generacion de preguntas tipo quiz para preparacion de examenes.
- Redaccion de preguntas para consultar a un experto humano.
- Funcionamiento offline en cualquier estacion de trabajo estandar, sin conexion a la nube ni registro.
- Compatibilidad con endpoints y con runners de llama.cpp y Ollama.
- Soporte de tool calling, agentes multi-paso, vision, audio o modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso
- Identificacion preliminar de hallazgos fosiles en campo: el modelo ofrece interpretaciones concisas de un fosil encontrado y su contexto, ejecutandose en local sin conexion en portatiles convencionales.
- Apoyo a docencia y museos: permite planificar visitas, preparar lecciones y generar preguntas de estudio sobre evolucion y extinciones.
- Preparacion de examenes: genera quizzes y recorridos de ejemplos resueltos para repasar antes de una prueba.
- Asistencia en trabajo de campo sin cobertura: al funcionar offline, se usa en excavaciones, aviones o zonas sin internet.
- Borrador de preguntas para especialistas: ayuda a formular preguntas tecnicas que luego se dirigen a un paleontologo humano.
- Estudio comparativo de conceptos: compara dos hipotesis o dos organismos antiguos con explicaciones sencillas.
- Integracion en pipelines locales de texto: al ser GGUF compatible con llama.cpp y Ollama, puede servir como asistente de referencia en herramientas internas sin salida a la nube.

## Benchmarks y rendimiento
La unica metrica publicada en la informacion disponible es la del examen held-out del autor:

| Metrica | Resultado |
|---|---|
| Delta de F1 medio sobre conjuntos de tokens frente al modelo base (examen held-out de paleontologia, ejercicios templados in-distribution) | +0,6974 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,9 GB de pesos en GGUF Q4_K_M, con overhead adicional segun el runner y la longitud de contexto (valor exacto no disponible).
- GPU recomendadas: no disponible; el autor indica que funciona en cualquier estacion de trabajo estandar.
- Cabe en GPU de consumo: si, al tratarse de una cuantizacion Q4_K_M de unos 1,9 GB, es apta para GPUs de consumo con al menos esa capacidad de VRAM (modelos concretos no disponibles).
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-paleontology`) y cualquier runner compatible con llama.cpp; tambien aparece la etiqueta endpoints_compatible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Paleontology Specialist (este modelo) | 3.075.098.624 | no disponible | Delta F1 +0,6974 sobre base en examen propio | Apache-2.0 | GGUF en Hugging Face y Ollama |
| SmolLM3-3B (modelo base) | 3B (aproximado) | no disponible | Referencia base del examen del autor | no disponible en la informacion | Hugging Face |
| Otros especialistas GGUF de ~3B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El autor advierte explicitamente que es un modelo pequeno de demostracion y que "puede ser fluido y estar equivocado"; recomienda verificar todo dato critico con fuentes primarias.
- Riesgo de alucinacion: reconocido por el autor; no debe usarse como sustituto del juicio de un profesional titulado, de normativas vigentes ni de procedimientos de sitio.
- Limitacion de idioma: solo ingles; no se declara soporte multilingue.
- Limitacion de contexto: la longitud de contexto no esta disponible en la informacion proporcionada.
- La puntuacion del examen held-out procede de ejercicios templados in-distribution y no garantiza rendimiento en campo.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de la licencia (atribucion y avisos), si bien el modelo se presenta como demo gratuita y existe un "Pro kit" de pago con biblioteca de referencia offline.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Caveat de produccion: al ser un modelo de 3B cuantizado a Q4_K_M, la precision puede degradarse respecto al base en tareas fuera del dominio de paleontologia.

## Enlaces
- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-paleontology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-paleontology
- Pro kit (Gumroad): https://drbrentallenjensen.gumroad.com/l/mpzpzu
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
