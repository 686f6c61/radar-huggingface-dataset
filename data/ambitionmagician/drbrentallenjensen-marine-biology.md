# ambitionmagician/drbrentallenjensen-marine-biology

## Resumen

`ambitionmagician/drbrentallenjensen-marine-biology` es un modelo de lenguaje especializado en biología marina, desarrollado por Brent Allen Jensen (Radical Blueprinting Research) como versión demo gratuita. Se construye mediante la fusión de un adaptador especializado sobre el modelo base HuggingFaceTB/SmolLM3-3B y su posterior cuantización a GGUF en formato Q4_K_M, con un tamaño de repositorio de 1,9 GB. El modelo está orientado a la generación de texto conversacional en inglés sobre taxonomía marina, ciclos de vida, interacciones ecológicas, adaptaciones fisiológicas y conservación.

Su relevancia radica en dos aspectos: por un lado, demuestra el patrón de especialización de modelos pequeños mediante adaptadores fusionados y cuantización para ejecución local; por otro, su enfoque en funcionamiento completamente offline, sin dependencia de la nube ni de cuentas de usuario, lo que lo hace adecuado para uso en campo o entornos sin conectividad. El modelo cuenta con 3.075.098.624 parámetros totales y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de SmolLM3-3B; tipo transformer no confirmado en la información proporcionada) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible indica que el modelo parte de HuggingFaceTB/SmolLM3-3B como modelo base, sobre el cual se fusiona un adaptador especializado en biología marina. El resultado se cuantiza a GGUF en formato Q4_K_M, generando un artefacto de aproximadamente 1,9 GB. No se detalla en la model card la arquitectura interna del modelo base (aunque SmolLM3-3B es un transformer de 3B parámetros), ni el número de tokens de entrenamiento del adaptador, ni la composición del dataset.

El autor reporta una métrica de evaluación propia denominada "sealed exam receipt" con un delta de +0,7355 en F1 medio de conjuntos de tokens (mean token-set F1) sobre el modelo base en un examen de biología marina de retención propia. El propio autor advierte que se trata de ejercicios templados dentro de la distribución y que una puntuación en drills no constituye una garantía de rendimiento en campo. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Generación de texto conversacional en inglés sobre biología marina.
- Identificación y explicación de grupos marinos (taxonomía).
- Explicación de ciclos de vida, redes tróficas e interacciones ecológicas.
- Descripción de adaptaciones fisiológicas de organismos marinos.
- Discusión de cuestiones de conservación marina.
- Explicación simplificada de conceptos, comparación de opciones y resolución de ejemplos trabajados.
- Generación de preguntas tipo cuestionario para estudio y preparación de exámenes.
- Redacción de preguntas para consultar a un experto humano.
- Funcionamiento completamente offline, sin dependencia de la nube ni de cuentas de usuario.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Estudio autónomo de biología marina: el modelo actúa como compañero de estudio que explica conceptos, compara opciones y resuelve ejemplos trabajados, útil para estudiantes que preparan exámenes de taxonomía o ecología marina.
- Preparación de cuestionarios: el modelo puede generar preguntas de examen y autoevaluaciones sobre grupos marinos, ciclos de vida y redes tróficas, aprovechando su especialización en el dominio.
- Uso en campo sin conectividad: al ejecutarse offline mediante Ollama o llama.cpp, permite consultar información sobre organismos marinos en embarcaciones, zonas costeras o entornos sin cobertura de red.
- Apoyo a docentes: ayuda a planificar lecciones sobre mareas, acuarios o ecosistemas marinos, y a redactar preguntas para invitar a un experto real.
- Redacción de preguntas para expertos: el modelo puede ayudar a formular preguntas bien estructuradas para consultar a un biólogo marino profesional, actuando como borrador previo.
- Referencia rápida de conservación: ofrece explicaciones introductorias sobre preocupaciones de conservación marina, siempre como punto de partida que debe verificarse contra fuentes primarias.
- Asistente de estudio en vuelo o viaje: al no requerir conexión, puede usarse en aviones o desplazamientos para repasar conceptos de biología marina.

## Benchmarks y rendimiento

El autor reporta una única métrica propia en la model card:

| Metrica | Resultado |
|---|---|
| Delta de F1 medio de conjuntos de tokens sobre el modelo base (examen de biología marina de retención propia, drills templados en distribución) | +0,7355 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El propio autor advierte que la métrica reportada corresponde a ejercicios templados dentro de la distribución y no constituye una garantía de rendimiento en campo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,9 GB para el archivo GGUF Q4_K_M, más el overhead del runtime (en torno a 2-3 GB en total según el runner).
- GPU recomendadas: no se especifican en la información disponible; por el tamaño del modelo, cualquier GPU consumer con al menos 4 GB de VRAM debería ser suficiente.
- Cabe en GPU consumer: sí, en tarjetas con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060 y superiores).
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-marine-biology`), llama.cpp y cualquier runner compatible con GGUF. La model card menciona compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-marine-biology | 3.075.098.624 | No disponible | Delta +0,7355 F1 en examen propio | Apache-2.0 | Hugging Face, Ollama |
| HuggingFaceTB/SmolLM3-3B (modelo base) | ~3B | No disponible | Referencia base del delta reportado | No disponible en la información | Hugging Face |
| Otros especialistas de dominio de ~3B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base declarado, ya que no se dispone de datos sobre alternativas especializadas comparables en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que es un modelo demo pequeño que "puede ser fluido y estar equivocado"; recomienda verificar cualquier dato crítico contra fuentes primarias.
- No es un sustituto del juicio profesional licenciado, de la normativa vigente ni de los procedimientos de campo.
- La métrica de evaluación reportada proviene de drills templados en distribución, no de una evaluación independiente en campo.
- Solo soporta inglés; no se documenta soporte multilingüe.
- No se documenta la longitud de contexto, lo que limita la planificación de conversaciones largas.
- Riesgo de alucinación inherente a modelos de 3B parámetros, especialmente en datos taxonómicos o de conservación.
- La licencia Apache-2.0 permite uso comercial, pero el modelo se ofrece como demo gratuita y no se documentan garantías de calidad para producción.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-marine-biology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-marine-biology
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
