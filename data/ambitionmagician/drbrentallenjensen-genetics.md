# ambitionmagician/drbrentallenjensen-genetics

## Resumen
Genetics Specialist (Demo) es un modelo de generacion de texto especializado en genetica, desarrollado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Se construye a partir del modelo base HuggingFaceTB/SmolLM3-3B, al que se le ha fusionado un adaptador especializado en genetica y se ha cuantizado a GGUF Q4_K_M.

El modelo resuelve la necesidad de un asistente de estudio y referencia offline para genetica: herencia, variacion genetica, biologia molecular y lectura de informes de ADN, sin depender de la nube. Con 3.075.098.624 parametros y un tamano de repositorio de 1.9 GB, esta pensado para ejecutarse en hardware de consumo cotidiano mediante llama.cpp u Ollama.

Su relevancia radica en el enfoque de especializacion mediante adaptadores sobre un modelo pequeno (3B), lo que permite obtener un asistente de dominio acotado con un coste de inferencia muy bajo y sin requisitos de conectividad. El autor reporta una mejora de +0.7057 en F1 medio de token-set sobre el modelo base en un examen de genetica propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de HuggingFaceTB/SmolLM3-3B) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo parte de HuggingFaceTB/SmolLM3-3B, un transformer de 3.075.098.624 parametros. Sobre ese base se ha fusionado un adaptador especializado en genetica (adapter merged in) y el resultado se ha cuantizado a GGUF Q4_K_M, con un peso de repositorio de aproximadamente 1.9 GB.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento del adaptador, la composicion del dataset de genetica utilizado, ni sobre si hubo etapas de RLHF o DPO. El autor reporta una evaluacion propia ("sealed exam receipt") con un delta de +0.7057 de F1 medio de token-set sobre el modelo base en un examen de genetica de su autoria, con ejercicios templados en distribucion; el propio autor advierte que una puntuacion de drill no garantiza rendimiento en campo.

## Capacidades
- Generacion de texto en ingles con enfoque en genetica.
- Explicacion de conceptos de genetica, herencia y biologia molecular.
- Resolucion de problemas de herencia y comparacion de opciones.
- Ayuda para interpretar informes de ADN (como apoyo de estudio, no diagnostico).
- Generacion de ejemplos resueltos y preguntas tipo examen.
- Funcionamiento completamente offline, sin dependencia de nube ni registro.
- Conversacional (tag `conversational` en el Hub).
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible.
- Capacidades multimodales (vision, audio): no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso
- Estudio de genetica offline: el modelo puede explicar conceptos de herencia y variacion genetica en sesiones conversacionales sin conexion, util en aulas, laboratorios de campo o vuelos donde no hay internet.
- Preparacion de examenes: generar preguntas tipo test y ejercicios resueltos sobre patrones de herencia y biologia molecular, con la ventaja de ejecutarse en un portatil con llama.cpp u Ollama.
- Apoyo en la lectura de informes de ADN: ayudar a un usuario a entender terminologia y conceptos presentes en un informe genetico, siempre como apoyo de estudio y no como sustituto de un profesional licenciado.
- Comparacion de opciones geneticas: pedir al modelo que contraste dos hipotesis o dos mecanismos hereditarios y explique sus diferencias con ejemplos.
- Redaccion de preguntas para un experto: el modelo puede ayudar a formular preguntas concretas y bien estructuradas para consultar a un genetista o asesor profesional.
- Docencia y material didactico: generar borradores de explicaciones sencillas y ejemplos para clases introductorias de genetica en ingles.
- Despliegue en entornos con restricciones de privacidad: al ser offline y con licencia Apache-2.0, puede integrarse en flujos locales donde no se permite enviar datos a servicios en la nube.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de evaluacion reportado por el autor es un delta de +0.7057 de F1 medio de token-set sobre el modelo base en un examen de genetica propio, con ejercicios templados en distribucion; el autor indica explicitamente que esa puntuacion no constituye una garantia de rendimiento en campo.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 2-3 GB en cuantizacion Q4_K_M (peso del archivo ~1.9 GB mas overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM; tambien valido en CPU.
- Cabe en GPU consumer: si, en tarjetas como RTX 3050, RTX 3060, RTX 4060, RTX 4090 o superiores; tambien en Apple Silicon con memoria unificada.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-genetics`), llama.cpp y cualquier runner compatible con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Genetics Specialist (Demo) | 3.075.098.624 | no disponible | Delta +0.7057 F1 token-set vs base en examen propio | Apache-2.0 | GGUF en Hugging Face y Ollama |
| HuggingFaceTB/SmolLM3-3B (base) | 3.075.098.624 | no disponible | Referencia base del delta reportado | no disponible en la informacion | Hugging Face |
| Alternativas especializadas en genetica de 3B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros modelos especializados de genetica no esta disponible en la informacion proporcionada; el unico punto de referencia claro es el modelo base SmolLM3-3B, sobre el que el autor reporta la mejora del adaptador.

## Limitaciones y advertencias
- El propio autor advierte que es un modelo demo pequeno: "puede ser fluido y equivocado" (can be fluent and wrong).
- Riesgo de alucinacion en contenido cientifico: el autor recomienda verificar cualquier dato critico contra fuentes primarias.
- No es sustituto del juicio de un profesional licenciado, de normativa vigente ni de procedimientos de sitio.
- Idiomas: solo ingles (`en`); no hay soporte multilingue declarado.
- Longitud de contexto: no disponible en la informacion proporcionada.
- La evaluacion reportada se basa en ejercicios templados en distribucion, no en una validacion de campo independiente.
- Licencia Apache-2.0: permite uso comercial, pero el modelo se distribuye como demo gratuita y el autor ofrece un "Pro kit" de pago con biblioteca de referencia offline.
- No se declaran capacidades de tool calling, agentes multi-paso ni multimodalidad.

## Enlaces
- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-genetics
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-genetics
- Pro kit (Gumroad): https://drbrentallenjensen.gumroad.com/l/cijyru
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
