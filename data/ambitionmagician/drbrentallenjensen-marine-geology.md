# ambitionmagician/drbrentallenjensen-marine-geology

## Resumen

El modelo `ambitionmagician/drbrentallenjensen-marine-geology` es un ajuste especializado en geología marina publicado por el investigador independiente Brent Allen Jensen (Radical Blueprinting Research). Parte de SmolLM3-3B de Hugging Face y se distribuye como cuantización GGUF Q4_K_M en un único archivo de aproximadamente 1,9 GB, pensado para ejecutarse en local sin depender de la nube.

La especialización se consigue fusionando un adaptador (el autor indica que se ha integrado un adaptador de geología marina en el modelo base y luego se ha cuantizado). Según la model card, el ajuste produce una ganancia de +0,6983 en F1 de conjunto de tokens (token-set F1) sobre el modelo base en un examen interno de geología marina con preguntas plantilladas dentro de la distribución. Esta cifra procede del propio autor y de un conjunto de evaluación propio, no de benchmarks públicos.

Su relevancia práctica es acotada: se trata de una demo pequeña (3B parámetros) publicada bajo Apache-2.0 y compatible con Ollama y llama.cpp, útil para consultas introductorias de geología marina en entornos offline. No aporta arquitectura nueva ni resultados verificables en benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B); detalles internos del adaptador no disponibles |
| Parametros totales | 3.075.098.624 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (la del modelo base no se detalla en el repo) |
| Tipos de cuantizacion | GGUF Q4_K_M (única publicada en el repo) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 1,9 GB |
| Modelo base | HuggingFaceTB/SmolLM3-3B |
| Pipeline | text-generation (conversacional) |
| Descargas / likes | 588 descargas, 0 likes (a 30-12-2026) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM3-3B, un transformer decoder-only de aproximadamente 3.075 millones de parámetros. El modelo publicado no es un entrenamiento desde cero: el autor indica que ha fusionado (merged) un adaptador de dominio de geología marina sobre el modelo base y ha convertido el resultado a GGUF Q4_K_M. No se detallan en la información disponible el número de tokens de entrenamiento del adaptador, la composición del dataset, la técnica exacta de ajuste (LoRA, SFT, DPO u otras) ni si hubo etapas de RLHF.

La única métrica de entrenamiento declarada es un "recibo de examen sellado" (sealed exam receipt): una mejora de +0,6983 de media en token-set F1 frente al modelo base en un examen retenido de geología marina compuesto por ejercicios plantillados dentro de la distribución. El propio autor advierte que la puntuación en ese examen no garantiza el rendimiento en campo. No hay evidencia de innovaciones técnicas propias del modelo.

## Capacidades

- Generación de texto conversacional en inglés sobre conceptos de geología marina: cuencas oceánicas, procesos costeros y formas del relieve submarino.
- Explicaciones introductorias de un tema, comparaciones entre alternativas, ejemplos resueltos paso a paso y formulación de preguntas.
- Soporte de conversación multi-turno en el sentido genérico del pipeline `text-generation` con formato conversacional, sin especificaciones de contexto verificadas.
- Ejecución completamente offline mediante llama.cpp u Ollama.
- No se documenta soporte de tool calling, function calling, uso de agentes, modo de razonamiento explícito (thinking), visión, audio ni matemáticas avanzadas.
- Capacidad multilingüe limitada al inglés declarado; no se documentan otros idiomas.
- No se documentan las etiquetas think ni modos de pensamiento encadenado.

## Casos de uso

- Consulta de conceptos introductorios en aula o estudio: el modelo sirve para explicar definiciones de cañones submarinos, dorsales o procesos de erosión costera en un portátil sin conexión.
- Preparación de exámenes: por su entrenamiento con ejercicios plantillados, puede generar preguntas y respuestas de repaso sobre geología marina, siempre con verificación posterior por parte del estudiante.
- Apoyo en salidas de campo sin cobertura: al ejecutarse con Ollama o llama.cpp en local, es utilizable en embarcaciones o zonas remotas para consultas rápidas de terminología.
- Borrador de preguntas para especialistas: ayuda a redactar cuestiones concretas antes de consultar a un geólogo marino o a un técnico de hidrografía.
- Formación de personal auxiliar en estudios de playa, puerto o levantamientes batimétricos: actúa como compañero de estudio para repasar procedimientos generales.
- Filtrado previo de consultas en un flujo de trabajo: como modelo Q4_K_M de 1,9 GB puede desplegarse como primer escalón para clasificar o reformular preguntas de geología marina antes de enviarlas a un modelo mayor.
- Documentación y glosarios: generación de borradores de material divulgativo o glosarios introductorios que después revisa un profesional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks públicos (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única métrica reportada por el autor es la siguiente, sobre un examen interno propio no publicado:

| Evaluacion | Modelo base (SmolLM3-3B) | Este modelo | Delta |
|---|---|---|---|
| Examen de geología marina del autor (token-set F1 medio) | no disponible | no disponible | +0,6983 |

No se han aportado valores absolutos de F1 ni detalles del conjunto de evaluación, por lo que la cifra no es comparable con benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2 a 2,5 GB en Q4_K_M (archivo de 1,9 GB más overhead de contexto y runtime).
- Cabe en prácticamente cualquier GPU consumer reciente (RTX 3060, RTX 4060, RTX 4090, Apple Silicon con 8 GB o más) y en CPU con al menos 4 GB de RAM libre.
- GPU recomendadas para servidor: no aplica; un modelo de 3B en Q4_K_M está sobredimensionado para A100/H100, que lo ejecutarían sin aprovecharse.
- Despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-marine-geology`) y cualquier runner compatible con llama.cpp; también viable en vLLM o TGI si se reconvierte a safetensors, aunque el repo solo publica GGUF.
- Latencia y throughput estimados: no disponibles; no se proporcionan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-marine-geology | 3,075 B | no disponible | +0,6983 token-set F1 sobre base en examen propio | Apache-2.0 | GGUF en HF y Ollama |
| HuggingFaceTB/SmolLM3-3B | 3 B | no disponible en la información | referencia del ajuste | Apache-2.0 | safetensors en HF |
| Otros modelos especializados en ciencias de la Tierra del mismo tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con alternativas especializadas en geología marina no está disponible en la información proporcionada. El modelo base SmolLM3-3B es el único punto de referencia verificable.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al derivar de SmolLM3-3B, hereda los sesgos del modelo base y de sus datos de entrenamiento, no evaluados en esta ficha.
- Riesgo de alucinación: el propio autor advierte explícitamente de que "puede ser fluido y estar equivocado" y recomienda verificar cualquier dato crítico en fuentes primarias.
- Ámbito restringido: es una demo de dominio, no un sustituto de juicio profesional, normativa vigente ni procedimientos de sitio.
- Métrica de evaluación débil: el único dato de rendimiento es un delta de F1 en datos plantillados dentro de la distribución, sin valores absolutos ni evaluación externa.
- Idioma: solo inglés declarado; no hay garantía de calidad en castellano.
- Contexto: la longitud de contexto no está documentada en el repo; conviene verificarla antes de usarlo en tareas que requieran ventanas largas.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo hereda las condiciones del base; no se declaran restricciones adicionales.
- El autor promociona un "Pro kit" de pago y direcciones criptográficas de donación en la model card; no afecta a la licencia del modelo, pero conviene tenerlo en cuenta al evaluar la documentación.
- Publicado en diciembre de 2026, con 588 descargas y 0 likes; poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-marine-geology
- Demo en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-marine-geology
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- "Pro kit" del autor (Gumroad): https://drbrentallenjensen.gumroad.com/l/mrwjjj
