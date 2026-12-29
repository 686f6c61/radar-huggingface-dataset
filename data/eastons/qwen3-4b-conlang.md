# EastonS/qwen3-4b-conlang

## Resumen
EastonS/qwen3-4b-conlang es un ajuste fino (fine-tuning) de Qwen/Qwen3-4B orientado a la traducción de lenguas inventadas (conlangs) a partir de una gramática y un glosario proporcionados en el propio prompt, resolviendo problemas de traducción en contexto (translation puzzles) mediante razonamiento paso a paso. El modelo, publicado por EastonS con licencia Apache 2.0 y pipeline text-generation, cuenta con 4.022.468.096 parámetros según los metadatos del Hub y un tamaño de repositorio de 8,1 GB en formato safetensors compatible con transformers.

Su relevancia radica en que un modelo de 4.000 millones de parámetros consigue un 24,8 % de exactitud (exact-match) en el benchmark de 240 puzzles de Conlang Translation Puzzles, frente a cifras declaradas de 4 % para GPT-5.4 mini y 13 % para Claude Haiku 4.5, y un 26,2 % en 2.176 puzzles nuevos, frente al 3,0 % del Qwen3-4B base (más de siete veces más). Según el autor, su aprendizaje por refuerzo (RL) se entrenó en el modelo hermano de 1,7B y se trasladó después a este modelo mayor.

El modelo está orientado a respuestas cortas (alrededor de 400 tokens incluyendo razonamiento, según la model card) y se utiliza mediante chat template de Qwen3, con muestreo recomendado de temperature 0,6, top_p 0,95 y top_k 20.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3-4B) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | en (inglés; el prompt de la demo está en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers, text-generation-inference) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del Qwen3-4B base, un transformer causal de 4.022 millones de parámetros, y sobre él se ha aplicado un ajuste fino especializado en traducción de conlangs. Los tags del Hub indican técnicas de knowledge transfer y distillation, y la model card describe que el entrenamiento por refuerzo se realizó sobre un modelo de 1,7B (la serie Qtwen3-1.7B Conlang v3) y posteriormente se transfirió al modelo de 4B.

Los datos de entrenamiento proceden del dataset EastonS/conlang-translation-puzzles, compuesto por puzzles gramaticales de lenguas inventadas. No se detalla en la información disponible el número de tokens, la composición exacta del dataset ni la técnica de RL concreta (algoritmo, función de recompensa o preferencias). Las etiquetas think propias de Qwen3 aparecen en las respuestas del modelo, que razona paso a paso antes de emitir la traducción final dentro de una etiqueta answer.

## Capacidades
- Razonamiento paso a paso sobre reglas gramaticales inventadas (word order, afijos, concordancia, negación, preguntas, posesión, relativas).
- Traducción de lenguas construidas a partir de una gramática y un glosario dados en el prompt (in-context learning).
- Generación de texto y conversación en inglés con chat template de Qwen3.
- Modo de razonamiento visible (etiquetas think) con salida estructurada en etiquetas answer.
- Descubrimiento de reglas gramaticales a partir de ejemplos y aplicación consistente de las mismas.
- Capacidad de transferencia a lenguas nuevas no vistas durante el entrenamiento, según las métricas declaradas sobre puzzles nuevos.
- No se documentan capacidades de tool calling, function calling, visión, audio ni agentes en la información proporcionada.

## Casos de uso
- Evaluación de razonamiento lingüístico en benchmarks: el modelo está entrenado específicamente para resolver puzzles de traducción de lenguas inventadas, por lo que sirve como referencia frente a modelos generalistas en la tarea de inferir reglas gramaticales desde el contexto.
- Investigación en lingüística computacional: permite generar análisis paso a paso de morfosintaxis inventada, útil para estudiar cómo los modelos pequeños generalizan a sistemas gramaticales nuevos.
- Diseño de juegos y experiencias interactivas con lenguas ficticias: el modelo puede traducir frases en idiomas construidos para videojuegos o narrativas interactivas a partir del glosario que el propio creador suministra.
- Automatización de notas de documentación para conlangs: dado un corpus de ejemplo y un glosario reducido, puede producirlas en inglés dentro de un pipeline de generación de contenido lingüístico.
- Generación de material educativo y ejercicios: el modelo puede resolver puzzles de gramática y explicar el razonamiento, lo que resulta apropiado para crear ejemplos corregidos en cursos de lingüística o traducción.
- Fine-tuning posterior y transferencia de conocimiento: al ser un modelo de 4B con licencia Apache 2.0, se puede utilizar como base para otros ajustes de dominio lingüístico o de razonamiento simbólico.
- Prototipos de análisis de lenguajes de dominio reducido: su capacidad de inferir reglas a partir de ejemplos y un glosario es aplicable a validación de sintaxis o formatos textuales propios en entornos controlados.

## Benchmarks y rendimiento
Datos declarados por el autor en el model-index de la model card (no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Translating invented languages | Conlang Translation Puzzles, 240-puzzle benchmark | Exact-match accuracy (%) | 24,8 |
| Translating invented languages | Conlang Translation Puzzles, 2.176 new puzzles | Exact-match accuracy (%) | 26,2 |

Comparativas citadas en la model card (sin fila en el model-index):

| Modelo | 240-puzzle benchmark | 2.176 puzzles nuevos |
|---|---|---|
| Este modelo (qwen3-4b-conlang) | 24,8 % | 26,2 % |
| Qwen3-4B base | No disponible | 3,0 % |
| Qwen3-1.7B Conlang v3 | No disponible | 19,7 % |
| GPT-5.4 mini | 4 % | No disponible |
| GPT-5.4 nano | 1 % | No disponible |
| Claude Haiku 4.5 | 13 % | No disponible |

En el texto de la model card se cita también un 24,0 % "on new puzzles" frente a 3,0 % del Qwen3-4B base, cifra ligeramente distinta del 26,2 % registrado en el model-index para los 2.176 puzzles nuevos.

## Requisitos de hardware
- VRAM estimada: no disponible en la información proporcionada; con 4.022 millones de parámetros en safetensors, el repositorio pesa 8,1 GB, lo que orienta sobre el tamaño en pesos de alta precisión.
- GPUs recomendadas: no disponible; no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible; no se indica.
- Opciones de despliegue: librería transformers (AutoModelForCausalLM, con dtype="auto" y device_map="auto" en el ejemplo de la model card) y compatibilidad declarada con text-generation-inference y endpoints compatibles.
- Parámetros de generación sugeridos: max_new_tokens=2048, do_sample=True, temperature=0,6, top_p=0,95, top_k=20.
- Latencia y throughput: no disponible; la model card indica respuestas de unos 400 tokens incluyendo razonamiento, sin medir latencia.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento en puzzles | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EastonS/qwen3-4b-conlang | 4.022.468.096 | No disponible | 24,8 % (240 puzzles) / 26,2 % (2.176 nuevos) | apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B (base) | ~4B | No disponible | 3,0 % (2.176 nuevos) | No disponible en la información | Hugging Face |
| EastonS/qwen3-1.7b-conlang-v3 | ~1,7B | No disponible | 19,7 % (2.176 nuevos) | No disponible en la información | Hugging Face |
| GPT-5.4 mini | No disponible | No disponible | 4 % (240 puzzles) | Propietaria | API |
| Claude Haiku 4.5 | No disponible | No disponible | 13 % (240 puzzles) | Propietaria | API |

La principal diferencia frente a los generalistas citados es el entrenamiento específico en puzzles gramaticales; frente al Qwen3-4B base, la ganancia declarada supera el factor 7 en puzzles nuevos.

## Limitaciones y advertencias
- Sesgos: no se documentan; el entrenamiento y los idiomas de salida se centran en inglés (tag language: en).
- Alucinación: el modelo debe inferir gramáticas inventadas a partir de pocos ejemplos, por lo que puede aplicar reglas incorrectas o crear traducciones plausibles no derivadas del glosario; la tasa de exact-match del 24,8-26,2 % implica que la mayoría de las respuestas no coinciden exactamente.
- Cobertura de idiomas: no se declara soporte multilingüe más allá del inglés; las lenguas construidas tratadas son inventadas por el autor del dataset.
- Licencia: Apache 2.0, permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-4B no detalladas en la información.
- Caveat de verificación: los resultados de benchmarks están marcados como no verificados (verified: false) en el model-index y proceden del propio autor.
- Advertencia de contexto y despliegue: no se indica la longitud de contexto soportada ni datos de rendimiento/throughput en producción.
- Uso responsable: al ser un modelo especializado de bajo tráfico en el Hub (0 descargas, 0 likes en el momento de la consulta), falta validación independiente en entornos reales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/EastonS/qwen3-4b-conlang
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de puzzles: https://huggingface.co/datasets/EastonS/conlang-translation-puzzles
- Hermano pequeño: https://huggingface.co/EastonS/qwen3-1.7b-conlang-v3
- Demo en vivo (1.7B v2): https://huggingface.co/spaces/EastonS/read-an-invented-language
- Código: https://github.com/EastonSell/conlang-rl
- Benchmark en Kaggle: https://www.kaggle.com/benchmarks/tasks/eastonsell/conlang-translation-puzzles
- Imágenes de la model card: https://huggingface.co/EastonS/qwen3-4b-conlang/resolve/main/images/banner-light.png, https://huggingface.co/EastonS/qwen3-4b-conlang/resolve/main/images/banner-dark.png, https://huggingface.co/EastonS/qwen3-4b-conlang/resolve/main/images/results-light.png, https://huggingface.co/EastonS/qwen3-4b-conlang/resolve/main/images/results-dark.png
