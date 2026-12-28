# ambitionmagician/drbrentallenjensen-cybersecurity

## Resumen

`ambitionmagician/drbrentallenjensen-cybersecurity` es un modelo especializado en ciberseguridad defensiva publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Se construye sobre el modelo base `HuggingFaceTB/SmolLM3-3B` (3.075.098.624 parámetros), al que se ha fusionado un adaptador de especialización en ciberseguridad y posteriormente se ha cuantizado a GGUF Q4_K_M (1,9 GB).

El modelo está orientado a responder preguntas sobre estrategias defensivas, modelado de amenazas, conceptos básicos de cifrado, respuesta a incidentes y endurecimiento de sistemas. Su propuesta principal es el despliegue totalmente local y offline en un PC estándar, sin dependencia de servicios en la nube ni de cuentas de usuario, lo que lo hace adecuado para estudio, preparación de certificaciones y consulta en entornos sin conectividad.

Se distribuye como edición demo gratuita bajo licencia Apache-2.0, con soporte para ejecución mediante Ollama o cualquier runtime compatible con llama.cpp. El autor declara una mejora de +0,7781 de F1 medio sobre el modelo base en un examen de ciberseguridad propio con preguntas plantilladas en distribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de SmolLM3-3B; detalles de capas y atención no disponibles) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (única versión publicada) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`) |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB/SmolLM3-3B`, un transformer de 3.075.098.624 parámetros. Sobre ese base se ha fusionado un adaptador de especialización en ciberseguridad desarrollado por el autor, y el resultado se ha cuantizado a GGUF en formato Q4_K_M, con un tamaño de repositorio de 1,9 GB.

La model card no detalla la composición del dataset de especialización, el número de tokens de entrenamiento ni si se emplearon técnicas de ajuste como RLHF, DPO o SFT. El autor reporta una "sealed exam receipt" con una mejora de +0,7781 en F1 medio de conjuntos de tokens sobre el modelo base en un examen de ciberseguridad propio, compuesto por ejercicios plantillados en distribución. El propio autor advierte que esta puntuación de examen no constituye garantía de rendimiento en campo.

## Capacidades

- Generación de texto conversacional en inglés sobre temas de ciberseguridad defensiva.
- Explicación de conceptos: estrategias de defensa, modelado de amenazas, fundamentos de cifrado, respuesta a incidentes y buenas prácticas de endurecimiento.
- Resolución de preguntas conceptuales y comparación de opciones técnicas.
- Elaboración de ejemplos trabajados paso a paso.
- Generación de preguntas tipo examen y simulacros de evaluación.
- Redacción de preguntas para consultar a un experto humano.
- Ejecución offline sin servicios en la nube ni cuentas de usuario.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Endurecimiento de red doméstica: el modelo puede guiar la configuración de segmentación, reglas de firewall y buenas prácticas de contraseñas y actualizaciones en un hogar, al ejecutarse localmente sin exponer datos de la red a terceros.
- Preparación de certificaciones de ciberseguridad: sirve como compañero de estudio para generar preguntas tipo examen, explicar conceptos de forma sencilla y repasar comparativas entre controles o tecnologías.
- Consulta en campo sin conectividad: al funcionar offline en un portátil con Ollama, es utilizable en auditorías, viajes o entornos aislados donde no hay acceso a internet.
- Formación y concienciación interna: permite redactar explicaciones en lenguaje llano sobre amenazas comunes (phishing, ransomware, ingeniería social) para material de formación de empleados no técnicos.
- Borrador de preguntas para escalar a un experto: ayuda a estructurar dudas técnicas concretas antes de consultar a un profesional certificado, reduciendo el coste de la consulta.
- Apoyo a la respuesta a incidentes en fase de triaje conceptual: puede orientar sobre pasos iniciales de contención y recogida de evidencias, siempre como referencia y no como sustituto de procedimientos aprobados.
- Estudio de fundamentos de cifrado: explica diferencias entre cifrado simétrico y asimétrico, usos de TLS y gestión de claves a nivel introductorio.

## Benchmarks y rendimiento

El autor reporta un único dato propio, no comparable con benchmarks públicos estándar:

| Evaluación | Resultado |
|---|---|
| Examen de ciberseguridad propio (delta sobre SmolLM3-3B, F1 medio de conjuntos de tokens) | +0,7781 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El propio autor califica la métrica como ejercicios plantillados en distribución y advierte de que no garantiza rendimiento en campo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-2,5 GB con la cuantización GGUF Q4_K_M publicada (archivo de 1,9 GB más overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 y superiores; incluso en equipos sin GPU dedicada mediante inferencia en CPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-cybersecurity`), llama.cpp y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-cybersecurity | 3,075 B | no disponible | Ciberseguridad defensiva (adaptador fusionado) | Apache-2.0 | Hugging Face, Ollama |
| HuggingFaceTB/SmolLM3-3B (base) | 3,075 B | no disponible | Generalista | Apache-2.0 | Hugging Face |
| Modelos generalistas de ~3B (p. ej. familia Llama 3.2 3B) | ~3 B | no disponible en esta ficha | Generalista | Licencia propia del proveedor | Hugging Face |

El modelo se diferencia del base únicamente por el adaptador de especialización y la cuantización GGUF Q4_K_M. Frente a modelos generalistas del mismo tamaño, su ventaja declarada es el enfoque temático en ciberseguridad defensiva y el despliegue offline; su desventaja es el alcance restringido al inglés y la ausencia de benchmarks públicos comparables.

## Limitaciones y advertencias

- Modelo pequeño (3B): el propio autor advierte de que "puede ser fluido y estar equivocado"; el riesgo de alucinación en detalles técnicos de ciberseguridad es relevante.
- No sustituye el juicio de un profesional licenciado, la normativa vigente ni los procedimientos del sitio; debe usarse como ayuda de estudio y referencia.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- La métrica de mejora (+0,7781 F1) proviene de un examen propio con preguntas plantilladas en distribución, no de benchmarks independientes.
- No se documentan sesgos conocidos ni composición del dataset de especialización.
- La licencia Apache-2.0 permite uso comercial, pero no se ofrece garantía alguna sobre la exactitud del contenido.
- Es una edición demo gratuita; no se indica si existe una versión completa con más capacidades.
- No hay información sobre longitud de contexto, lo que limita la planificación de despliegues con conversaciones largas.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-cybersecurity
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-cybersecurity
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
