# JPQ24/Granite-4.1-3B-MI-Q4_K_M-GGUF

## Resumen

Granite-4.1-3B-MI-Q4_K_M-GGUF es una cuantización GGUF en Q4_K_M del modelo base ibm-granite/granite-4.1-3b de IBM, publicada por el usuario JPQ24. El modelo original es un transformer denso de aproximadamente 3.400 millones de parámetros (3.402.836.480 según los pesos en safetensors), orientado a generación de texto conversacional y tareas de instrucciones. Esta versión concreta aplica una técnica de compresión propia del autor denominada "3-Domain Mutual Information" (MI), que combina dominios de ciencia, sentido común y agentic para proteger un subconjunto de neuronas durante la cuantización.

La relevancia de esta ficha radica en que no se trata de una cuantización estándar de llama.cpp, sino de un proceso con preacondicionamiento y blindaje de neuronas que el autor documenta con métricas propias (tinyBenchmarks, IFEval y una evaluación OOD). El resultado es un archivo GGUF de unos 2,2 GB que puede ejecutarse en hardware de consumo, con licencia Apache 2.0 heredada del modelo base.

Es importante subrayar que la información disponible sobre el modelo base (arquitectura exacta, longitud de contexto, idiomas y datos de entrenamiento) no está incluida en la model card de esta cuantización, por lo que varios campos de la ficha se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de ibm-granite/granite-4.1-3b; detalles no disponibles en la información proporcionada) |
| Parámetros totales | 3.402.836.480 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (GGUF), con tensores de embedding/output atados preservados en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 2,2 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de IBM perteneciente a la familia Granite 4.1, con aproximadamente 3.400 millones de parámetros. La model card de esta cuantización no detalla la composición del dataset de entrenamiento original, el número de tokens, ni si hubo etapas de RLHF o DPO; esos datos corresponden al modelo base y no se reproducen aquí.

La innovación técnica documentada por el autor de la cuantización es el proceso de compresión "3-Domain Mutual Information (Science + Common Sense + Agentic) neuron shielding" con "PPL-guarded preconditioning". Según la model card, se protegieron 468.198 de 1.003.520 neuronas del núcleo (46,7%) y se preacondicionaron 78 de 80 secciones. Además, los tensores de embedding y output atados de Granite se mantuvieron en precisión Q8_0 en lugar de Q4_K_M. El autor reporta que la versión comprimida en PyTorch obtuvo 4/4 en su evaluación OOD, mientras que el GGUF final Q4_K_M obtuvo 3/4 (75,0%).

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones, según los resultados de IFEval reportados (70,73% de media estricta en un subconjunto de 100 prompts).
- Razonamiento de sentido común y comprensión lectora, evidenciado por las puntuaciones en tinyWinogrande, tinyArc y tinyHellaswag.
- Capacidades orientadas a agentes, dado que el proceso de cuantización incluye el dominio "Agentic" entre los tres dominios de protección de neuronas.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el ecosistema GGUF (Ollama, llama.cpp).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo: al ser un GGUF Q4_K_M de 2,2 GB, puede cargarse en llama.cpp u Ollama para asistentes conversacionales en local sin GPU dedicada de gama alta.
- Prototipado rápido de aplicaciones conversacionales: el formato GGUF y la compatibilidad con endpoints permiten integrar el modelo en servicios HTTP de prueba con mínima infraestructura.
- Evaluación de técnicas de cuantización: sirve como caso de estudio para investigadores que quieran comparar el blindaje de neuronas por información mutua frente a cuantizaciones Q4_K_M estándar.
- Asistentes de instrucciones en entornos con recursos limitados: los resultados de IFEval (75,46% a nivel de instrucción en modo estricto) lo hacen adecuado para tareas de seguimiento de instrucciones simples en dispositivos de consumo.
- Tareas de razonamiento de sentido común en pipelines de clasificación o respuesta a preguntas: las puntuaciones en tinyArc y tinyWinogrande indican un rendimiento aceptable para tareas de comprensión básica.
- Experimentación con agentes ligeros: el dominio agentic incluido en el proceso de cuantización sugiere que el autor lo orientó a flujos de agente, aunque no se documentan herramientas específicas ni formatos de function calling.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card, evaluados sobre `model-Q4_K_M.gguf` con `lm-evaluation-harness` + `llama-cpp-python` (CUDA):

| Benchmark | Métrica | Puntuación |
|---|---|---|
| tinyWinogrande | acc_norm,none | 67,38% |
| tinyArc | acc_norm,none | 62,72% |
| tinyHellaswag | acc_norm,none | 65,02% |
| Media (3 tareas) | — | 65,04% |
| IFEval (100 prompts) | Prompt-level strict | 66,00% |
| IFEval (100 prompts) | Instruction-level strict | 75,46% |
| IFEval (100 prompts) | Strict average | 70,73% |
| IFEval (100 prompts) | Prompt-level loose | 67,00% |
| IFEval (100 prompts) | Instruction-level loose | 76,07% |
| IFEval (100 prompts) | Loose average | 71,54% |

Evaluación OOD del autor:

| Etapa | Puntuación OOD |
|---|---|
| PyTorch comprimido | 4/4 (100,0%) |
| GGUF Q4_K_M final | 3/4 (75,0%) |

No se han publicado en la información disponible resultados de benchmarks estándar completos (MMLU, HumanEval, GSM8K) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con el archivo Q4_K_M de 2,2 GB, más overhead de contexto y caché KV.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para carga completa; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores pueden ejecutarlo con holgura. También puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, en la mayoría de GPU modernas con 4 GB o más de VRAM (RTX 3050/3060/4060 y superiores).
- Opciones de despliegue: llama.cpp, Ollama (la model card incluye un Modelfile de ejemplo), llama-cpp-python, y servidores compatibles con endpoints GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Granite-4.1-3B-MI-Q4_K_M-GGUF (este) | 3,40 B | No disponible | Apache 2.0 | GGUF Q4_K_M | Cuantización con blindaje MI; 65,04% media tinyBenchmarks |
| ibm-granite/granite-4.1-3b (base) | 3,40 B | No disponible | Apache 2.0 | Safetensors | Modelo original sin cuantizar; referencia para comparar la pérdida por cuantización |
| Otras cuantizaciones Q4_K_M de Granite 4.1 3B | 3,40 B | No disponible | Apache 2.0 | GGUF Q4_K_M | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni del proceso de cuantización.
- Riesgo de alucinación inherente a los modelos de 3B parámetros; no se reportan evaluaciones de fidelidad factual.
- La evaluación OOD del autor se basa en solo 4 casos, lo que supone una muestra muy pequeña y poco representativa.
- Los benchmarks tinyBenchmarks son estimaciones IRT++ sobre subconjuntos reducidos, no resultados completos de los benchmarks originales.
- IFEval se evaluó sobre un subconjunto de 100 prompts, no sobre el conjunto completo.
- La longitud de contexto y los idiomas soportados no están documentados en esta ficha; conviene consultar la model card del modelo base antes de usarlo en producción.
- Aunque la licencia es Apache 2.0, el proceso de cuantización con blindaje de neuronas es una técnica propietaria del autor y no se detalla su implementación completa.
- El repositorio tiene pocas descargas (224) y cero likes, por lo que carece de validación comunitaria amplia.
- El tag `endpoints_compatible` sugiere compatibilidad con endpoints, pero no se especifica qué API concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JPQ24/Granite-4.1-3B-MI-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
