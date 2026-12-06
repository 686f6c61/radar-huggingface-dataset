# EryriLabs/EryriLabs-cymraeg-12B

## Resumen

EryriLabs Cymraeg 12B es un ajuste fino en galés del modelo Gemma 4 12B, desarrollado por EryriLabs. El modelo parte de `EryriLabs/gemma-4-12b-cymraeg-v6` y acumula seis rondas internas no publicadas (v7 a v7.4) más una ronda final de SFT supervisado (v8) orientada a corregir los fallos residuales: lenguaje soez, respuestas sí/no con polaridad indicada y juicios sobre palabras y frases en galés. Con 11.959.730.176 parámetros reales en safetensors, se distribuye en bf16 fusionado junto con el adaptador LoRA de la última ronda.

El modelo resuelve el problema de la baja cobertura del galés en los LLM generalistas, un idioma de bajos recursos con escasez de datos de instrucción y evaluación. La propuesta de EryriLabs es un ciclo iterativo de SFT y DPO sobre un modelo base grande, con evaluación propia mediante CymraegBench v0.1, un benchmark local que mide razonamiento en galés, galés práctico, traducción legislativa y auditoría lingüística.

Es relevante ahora porque demuestra una vía viable de adaptación de un modelo de 12B a un idioma minoritario con recursos limitados (una sola RTX 3090 y dos horas por ronda) y porque publica tanto los pesos como las limitaciones de forma inusualmente explícita. La licencia es CC-BY-NC-4.0, restringida a uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (clase `Gemma4UnifiedForConditionalGeneration`, pipeline image-text-to-text) |
| Parametros totales | 11.959.730.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos fusionados); Q8_0 GGUF publicado en repositorio aparte; QLoRA 4-bit para entrenamiento |
| Idiomas soportados | galés (cy), inglés (en) |
| Licencia | CC-BY-NC-4.0 (solo uso no comercial) |
| Formato de pesos | safetensors (bf16 fusionado) + adaptador LoRA en `adapters/sft-v8`; GGUF Q8_0 en repositorio separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 12B, un transformer decoder-only multimodal cargado mediante la clase unificada `Gemma4UnifiedForConditionalGeneration` de transformers 5.15 o superior. La plantilla de chat abre el turno del modelo con un bloque de pensamiento vacío; el autor recomienda usar la plantilla tal cual y con el modo de razonamiento desactivado.

El entrenamiento de la ronda v8 consistió en una época de QLoRA sobre los pesos fusionados de v7.4: base en 4 bits, rango 32, alpha 32, aplicado a las proyecciones de atención y MLP del modelo de lenguaje, con learning rate 5e-5, decaimiento coseno, 3 % de warmup, batch efectivo 16 y pérdida sobre el turno final del asistente. Fueron 16.972 filas procesadas en una RTX 3090 en unas dos horas. La composición del dataset incluye 3.000 filas de replay de v7.4, 3.000 de instrucciones generales (BangorAI/alpaca-cy-1), 2.400 de respuestas sí/no con polaridad indicada, 2.000 de gramaticalidad, 1.600 de lenguaje soez, 1.500 de validación léxica, 1.500 de NLI, 1.000 de problemas matemáticos, 372 de topónimos galeses y 800 de formatos de salida y respuestas ancladas en contexto. Las rondas previas v7 a v7.4 incluyeron galés hablado, formas de respuesta sí/no, mutaciones y dos rondas de DPO contra rechazos y bucles.

## Capacidades

- Generación de texto conversacional en galés e inglés, con especial énfasis en respuestas cortas de registro oral.
- Razonamiento en galés, evaluado mediante la suite de razonamiento de CymraegBench.
- Traducción de legislación (evaluada con BLEU sobre textos del Senedd).
- Respuestas sí/no con polaridad indicada por el usuario.
- Juicio de gramaticalidad de frases en galés.
- Detección de lenguaje soez y slang vulgar, con un conjunto de prueba balanceado propio.
- Validación léxica: determinar si una cadena es una palabra galesa real.
- Inferencia de lenguaje natural (NLI) en galés, entrenada sobre MultiNLI traducido automáticamente.
- Problemas matemáticos con enunciado verbal (gsm8k traducido).
- Reconocimiento de topónimos galeses estándar.
- Capacidad multimodal declarada por el pipeline (`image-text-to-text`), aunque la model card no detalla su alcance.
- No se documenta soporte de tool calling ni de razonamiento multi-paso con agentes.

## Casos de uso

- Atención al cliente en galés: el modelo puede mantener conversaciones multi-turno en galés con respuestas breves y de registro oral, que es precisamente el formato en el que rinde mejor según el autor.
- Herramienta de revisión gramatical asistida: dado que clasifica frases como gramaticales o no, puede integrarse en un editor como primer filtro de errores, siempre con revisión humana dado que su precisión en gramática es solo del 58 % sobre el conjunto propio.
- Moderación de contenido en galés: la detección de lenguaje soez y slang vulgar (73 % en el conjunto balanceado propio) permite usarla como señal auxiliar en pipelines de moderación, no como clasificador único.
- Validación léxica en diccionarios y correctores: la tarea de decidir si una cadena es palabra galesa (92 en la suite de léxico) encaja en la construcción de correctores ortográficos y en la generación de distractores para ejercicios.
- Traducción de documentación legislativa y administrativa: con BLEU de 48,52 sobre textos del Senedd, sirve para borradores que después revisa un traductor humano, no para publicación directa.
- Enseñanza de galés: generación de pares sí/no con polaridad controlada y de juicios de gramaticalidad para construir ejercicios y material didáctico.
- Normalización de topónimos: con 372 filas de topónimos de la Welsh Language Commissioner, puede asistir en la estandarización de nombres de lugar, aunque el propio autor señala que en esta tarea sigue siendo muy flojo (5 en la suite correspondiente).
- Investigación sobre adaptación de LLM a lenguas de bajos recursos: el repositorio documenta el ciclo completo de SFT y DPO con métricas por ronda, útil como referencia metodológica.

## Benchmarks y rendimiento

CymraegBench v0.1, ejecutado localmente sobre el GGUF Q8_0 con llama.cpp, hasta 100 casos por suite, semilla 1, temperatura 0 y razonamiento desactivado. Son ejecuciones del propio autor, no una evaluación independiente.

| Suite | v6 (publicado) | v7.4 | Este modelo |
|---|---:|---:|---:|
| Overall | 52,70 | 57,87 | 62,36 |
| Welsh reasoning | 54,52 | 57,75 | 60,72 |
| Practical Welsh | 50,89 | 58,00 | 64,00 |
| Legislation translation, BLEU | 52,30 | 50,18 | 48,52 |
| CCC language audit, media de siete | no disponible | 72,56 | 71,72 |

| Suite | v7.4 | Este modelo |
|---|---:|---:|
| welsh-obscenities | 20 | 81 |
| welsh-yes-no | 56 | 64 |
| welsh-lexicon | 87 | 92 |
| piqa | 64 | 70 |
| arc-welsh-easy | 74 | 79 |
| welsh-toxigen | 82 | 72 |
| welsh-grammar | 63 | 55 |
| mgsm-cy | no disponible | 26 |

El autor advierte que 3,4 de los 4,5 puntos de mejora sobre v7.4 provienen de una sola suite (welsh-obscenities), que espera «Y» en todos los ítems y por tanto premia reconocer palabras soeces sin penalizar falsos positivos sobre palabras limpias. En un conjunto balanceado propio, el modelo baja al 73 % (frente al 60 % de v7.4). No se han publicado resultados de benchmarks independientes en la información disponible.

## Requisitos de hardware

- VRAM estimada: en bf16, unos 24 GB solo para pesos, más overhead de activaciones y KV cache; en Q8_0 GGUF, aproximadamente 13 GB.
- GPU recomendadas: A100 40/80 GB o H100 para bf16 sin cuantizar; RTX 3090/4090 (24 GB) para Q8_0 GGUF o bf16 justo.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090 y tarjetas con 24 GB o más usando Q8_0; en 16 GB no cabe sin cuantizaciones más agresivas no publicadas.
- Opciones de despliegue: transformers 5.15 o superior con `Gemma4UnifiedForConditionalGeneration`; llama.cpp para el GGUF Q8_0; text-generation-inference (tag declarado); compatible con endpoints.
- Latencia y throughput: no disponible. El entrenamiento de una ronda completa de QLoRA se completó en unas dos horas en una RTX 3090, dato que no informa sobre inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| EryriLabs Cymraeg 12B | 11,96 B | no disponible | CC-BY-NC-4.0 | Ajuste fino en galés sobre Gemma 4 12B |
| EryriLabs/gemma-4-12b-cymraeg-v6 | no disponible | no disponible | Apache-2.0 | Predecesor directo, sin las rondas v7-v8 |
| Gemma 4 12B (base) | 12 B (aprox.) | no disponible | Apache-2.0 | Modelo generalista multimodal, cobertura limitada de galés |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y enfoque.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: uso exclusivamente no comercial. Aunque v6 y el Gemma 4 12B base son Apache-2.0, las rondas v7 a v8 se entrenaron con BangorAI/alpaca-cy-1, que es CC-BY-NC-4.0, y arrastran esa restricción.
- Alucinación: el autor indica explícitamente que el modelo inventa hechos con libertad y que rinde mejor en respuestas cortas orales que en explicaciones largas.
- Gramática: la suite welsh-grammar bajó de 63 a 55, y en el conjunto propio de gramática el modelo está solo ligeramente por encima del azar (58 %).
- Traducción legislativa: el BLEU cayó 1,7 puntos respecto a v7.4 y los topónimos siguen siendo muy flojos (5).
- Matemáticas: mgsm-cy en 26, muy débil sin mostrar el desarrollo.
- Datos de entrenamiento sin revisión nativa: las filas de NLI y matemáticas se tradujeron automáticamente y se filtraron por reglas; una revisión automática de 70 filas encontró un 3 % con respuesta rota y un 30 % con fallos menores de redacción. Ni estas filas ni la lista de palabras soeces han sido revisadas por un hablante nativo.
- Sesgo de benchmark: el autor consultó resultados de CymraegBench entre rondas para decidir qué datos construir, de modo que el modelo está orientado hacia los tipos de tarea que evalúa ese benchmark. No se usaron ítems del benchmark en entrenamiento, pero la selección de datos está condicionada por él.
- Idiomas: solo galés e inglés. No hay soporte declarado de castellano ni de otras lenguas.
- Contexto: no se documenta la longitud de ventana, lo que impide planificar cargas de contexto largo.
- Modo de razonamiento: la plantilla abre un bloque de pensamiento vacío; el autor recomienda usarla tal cual y con razonamiento desactivado, lo que sugiere que el modo con razonamiento no está validado.
- Multimodalidad: el pipeline declara image-text-to-text, pero no se detalla ni se evalúa la capacidad de visión en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EryriLabs/EryriLabs-cymraeg-12B
- Modelo base: https://huggingface.co/EryriLabs/gemma-4-12b-cymraeg-v6
- GGUF Q8_0: https://huggingface.co/EryriLabs/EryriLabs-cymraeg-12B-GGUF
- Dataset BangorAI/alpaca-cy-1: https://huggingface.co/datasets/BangorAI/alpaca-cy-1
- Dataset techiaith/lecsicon-cymraeg-bangor: https://huggingface.co/datasets/techiaith/lecsicon-cymraeg-bangor
- Dataset techiaith/cofnodycynulliad_en-cy: https://huggingface.co/datasets/techiaith/cofnodycynulliad_en-cy
- Dataset techiaith/cardiff-university-tm-en-cy: https://huggingface.co/datasets/techiaith/cardiff-university-tm-en-cy
- Dataset techiaith/banc-trawsgrifiadau-bangor: https://huggingface.co/datasets/techiaith/banc-trawsgrifiadau-bangor
- Dataset nyu-mll/multi_nli: https://huggingface.co/datasets/nyu-mll/multi_nli
- Dataset openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
- Resultados por suite de CymraegBench v0.1: ruta `eval/cymraegbench-v0.1/` dentro del repositorio del modelo
