# ambitionmagician/drbrentallenjensen-forensic-science

## Resumen

El modelo `ambitionmagician/drbrentallenjensen-forensic-science` es un ajuste fino (fine-tuning) especializado en ciencia forense y criminalística, publicado por el autor independiente ambitionmagician (Dr. Brent Allen Jensen, Radical Blueprinting Research). Se construye sobre `HuggingFaceTB/SmolLM2-1.7B-Instruct`, un transformer de 1.711.376.384 parámetros con ventana de contexto de 8.192 tokens, y se distribuye únicamente en formato GGUF cuantizado (Q4_K_M) para ejecución local sin conexión a Internet.

El problema que aborda es disponer de un asistente offline para estudiar documentación de escenas del crimen, huellas dactilares, nociones básicas de ADN, toxicología, balística, indicios traza, conceptos de patología forense y cadena de custodia. La relevancia práctica radica en que un modelo de 1,7B en Q4_K_M ocupa alrededor de 1.056 MB y puede ejecutarse en un ordenador personal con Ollama, llama.cpp o LM Studio, lo que reduce la dependencia de servicios en la nube y suscripciones.

El autor reporta una evaluación sobre un examen propio de 80 preguntas (separado antes del entrenamiento) con una mejora de token-F1 de 0,3451 frente a 0,2858 del modelo base (delta +0,0593) y una reducción de la NLL de la respuesta de referencia de 2,2851 a 1,8797. El propio autor advierte que la distribución del examen es sintética y que el delta debe interpretarse como evidencia de que el ajuste tuvo efecto, no como garantía de rendimiento en problemas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2) |
| Parametros totales | 1.711.376.384 (1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base; no se especifica en la ficha) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tamano del repositorio: 1,1 GB; Q4_K_M de unos 1.056.609.344 bytes) |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB/SmolLM2-1.7B-Instruct` y se ajusta mediante LoRA con rango 64, alpha 128, longitud de secuencia 768, batch efectivo 8, learning rate 8e-5 con schedule coseno y 300 pasos, entrenado en GPU T4 con cuantización NF4 y sin checkpoints intermedios. Posteriormente, el adaptador se fusiona con el modelo base y se cuantiza a GGUF Q4_K_M. El conjunto de entrenamiento consta de 2.240 pares de instrucción curados, dedicados exclusivamente al dominio de ciencia forense, momento en el que el autor indica que no mezcla materias en un mismo adaptador.

La innovación técnica es de proceso y de despliegue más que arquitectónica: fijación del dominio con un adaptador único, evaluación en un conjunto retenido antes del entrenamiento (80 preguntas) y publicación únicamente en una cuantización orientada a CPU y a GPUs de consumo. Los datos de entrenamiento son pares de instrucción curados por el autor; no se informa de tokens totales, composición detallada del dataset ni de uso de RLHF o DPO, aunque el modelo base ya es una versión "Instruct", Por tanto, el ajuste hereda esa alineación previa. La evaluación de la calidad de las respuestas se hace mediante token-F1 y NLL en lugar de métricas estándar de benchmarks.

## Capacidades

- Generación de texto conversacional especializada en ciencia forense y criminalística: documentación de escenas del crimen, huellas dactilares, nociones básicas de ADN, toxicología, balística, indicios traza, conceptos de patología forense y cadena de custodia.
- Respuestas en lenguaje llano con declaración explícita de límites, pensadas como compañero de estudio y primer borrador de análisis.
- Formato conversacional (etiqueta `conversational` en el Hub).
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe; los idiomas soportados figuran como no disponibles.
- No se documenta modo de razonamiento (etiquetas think), visión ni audio.
- Integración compatible con endpoints en el Hub (`endpoints_compatible`).

## Casos de uso

- Estudio offline de ciencia forense: el autor plantea el modelo como compañero de estudio sobre manuales y capítulos de criminalística, ejecutándolo en local sin nube ni cuenta; es adecuado porque el dominio está acotado y la cuantización Q4_K_M caduca por ejecutarse en hardware modesto.
- Borradores de documentación de escena del crimen: el modelo redacta y ordena primeras versiones de procedimientos o notas, que después revisa un profesional; es útil como primer borrador, no como informe final.
- Repaso de la cadena de custodia: conversación guiada sobre las etapas y la documentación necesaria en cada paso, útil como material de formación o autoevaluación.
- Preparación de preguntas de laboratorio: generación de ejercicios y explicaciones sobre toxicología, balística o indicios traza para prácticas de laboratorio y laboratorios docentes.
- Apoyo a la enseñanza en un aula sin acceso a Internet: despliegue en un ordenador del centro o en una máquina portátil mediante Ollama (`ollama run ambitionmagician/drbrentallenjensen-forensic-science`) para demostraciones en aula.
- Primer filtro de consultas en un flujo offline: con la cuantización Q4_K_M en llama.cpp o LM Studio, el modelo puede responder preguntas conceptuales frecuentes hasta que el usuario consulte la referencia acreditada.
- Integración con una biblioteca RAG: el autor ofrece un kit pago con fragmentos y embeddings para fundamentar las respuestas en material de referencia offline mediante búsqueda; el modelo base actúa como interfaz conversacional sobre ese contexto.

## Benchmarks y rendimiento

Evaluación propia del autor, con 80 preguntas sintéticas retenidas antes del entrenamiento (el modelo base se reporta como referencia):

| Metrica | Especialista | Modelo base | Delta |
|---|---|---|---|
| Token-F1 | 0,3451 | 0,2858 | +0,0593 |
| NLL de respuesta de referencia | 1,8797 | 2,2851 | -0,4054 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica que el umbral de publicación del delta es +0,05 y que el conjunto de evaluación es de distribución sintética.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,1 GB para el fichero de pesos Q4_K_M (1.056.609.344 bytes) más la memoria de contexto y el estado de KV; en la práctica encaja en 2-4 GB de memoria total si se deja margen.
- GPUs recomendadas: no se especifican en la información disponible; el autor entrenó sobre una T4 (NF4). Por el tamaño, encaja en tarjetas consumer de 4-8 GB, como GTX 1650, RTX 3050, RTX 3060 o RTX 4060.
- Cabe en GPU consumer y en CPU: la cuantización Q4_K_M está pensada para ejecución local; también puede ejecutarse solo en CPU con llama.cpp.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-forensic-science`), llama.cpp y LM Studio; los tags del Hub incluyen `endpoints_compatible`. No se informa de despliegue con vLLM ni TGI.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ambitionmagician/drbrentallenjensen-forensic-science` | 1,7B | no disponible | Token-F1 0,3451 y NLL 1,8797 en examen propio de 80 preguntas | Apache 2.0 | GGUF en Hugging Face; 0 descargas y 0 likes |
| `HuggingFaceTB/SmolLM2-1.7B-Instruct` (modelo base) | 1,7B | no disponible en la información proporcionada | Token-F1 0,2858 y NLL 2,2851 en el mismo examen | Apache 2.0 | Disponible en Hugging Face; ampliamente usado |
| Otros especialistas forenses de ambito similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoría (especialistas forenses) no está disponible en la información proporcionada. Frente al modelo base, el especialista obtiene un token-F1 +0,0593 mayor y una NLL -0,4054 menor en el examen sintético reportado, con las mismas restricciones de licencia.

## Limitaciones y advertencias

- El autor lo etiqueta explícitamente como "ayuda educativa y de investigación"; no constituye asesoramiento legal y no sustituye la consulta de fuentes primarias.
- Riesgo de alucinación: el autor advierte que "un especialista compacto puede ser fluido y equivocado"; cualquier dato que vaya a usarse debe verificarse con fuentes primarias o protocolos de laboratorio acreditados.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Idiomas soportados: no disponibles; no hay garantía de calidad fuera del inglés (el entrenamiento se describe en inglés).
- Contexto: la longitud de contexto no se documenta en la ficha; la evaluación se entrenó con secuencias de 768 tokens, lo que sugiere que las respuestas y el contexto largos no son su punto fuerte.
- Evaluación: el examen de 80 preguntas es de distribución sintética y generado por el propio autor; la mejora de +0,0593 no es garantía de rendimiento en problemas reales.
- Licencia: Apache 2.0, sin restricciones de uso comercial documentadas, pero con la recomendación del autor de no usar el modelo como base de decisiones forenses reales sin validación.
- Estado de adopción: 0 descargas y 0 likes en el Hub en el momento de la ficha; no hay comunidad ni mantenimiento verificable.
- La versión "Pro Kit" con biblioteca RAG offline y embeddings es un producto separado de pago en Gumroad, no incluido en los pesos publicados.
- La model card contiene direcciones para donaciones (Bitcoin y Ethereum) dirigidas al autor; no afectan al uso del modelo, pero conviene saber que la ficha no es un producto de una organización formal.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-forensic-science
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Pro Kit en Gumroad: https://drbrentallenjensen.gumroad.com/l/lhetum
- Ejecución con Ollama: `ollama run ambitionmagician/drbrentallenjensen-forensic-science`
