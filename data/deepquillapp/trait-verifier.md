# deepquillapp/trait-verifier

## Resumen

DeepQuill trait verifier es un modelo de clasificación de texto desarrollado por DeepQuill, un proyecto centrado en herramientas de análisis literario local. Se trata de un ajuste fino (fine-tune) del modelo Laya de Convai Innovations, que combina un encoder ModernBERT-large con una cabeza de decisión tipada. Su función concreta es verificar afirmaciones sobre rasgos de personajes extraídas automáticamente de obras de ficción: para cada afirmación (personaje objetivo, campo, valor, cita y pasaje), el modelo responde cuatro preguntas binarias de forma independiente.

El modelo resuelve un problema muy específico dentro de un pipeline de extracción de información literaria: filtrar falsos positivos generados por un extractor local antes de que lleguen al usuario. Frente a usar un LLM generativo como verificador, la propuesta de DeepQuill es un clasificador compacto de 1.880 millones de parámetros que decide con cuatro etiquetas tipadas (aboutTarget, lasting, literal, asserted) y que solo conserva la afirmación si las cuatro pasan.

Es relevante por su enfoque de eficiencia y trazabilidad: se distribuye en ONNX con cuantización weight-only de 8 bits, tiene licencia Apache 2.0, y su conjunto de entrenamiento es completamente público (3.760 afirmaciones etiquetadas sobre novelas de dominio público de 1894–1930 más pasajes sintéticos contemporáneos). Su rendimiento declarado en keep-F1 supera ampliamente tanto a un verificador basado en Qwen3-4B como a la ausencia de verificación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT-large con cabeza de decisión tipada (typed-decision head) |
| Parámetros totales | 1.881.825.088 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona límites de secuencia en `verifier_config.json` sin especificarlos) |
| Tipos de cuantización | Weight-only 8-bit (MatMulNBits) en ONNX; activaciones en fp32; también se distribuye en GGUF |
| Idiomas soportados | no disponible (entrenado presumiblemente en inglés, no declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.w8.onnx`), GGUF; tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo parte de Laya (convaiinnovations/laya), un encoder ModernBERT-large al que se le añade una cabeza de decisión tipada. En lugar de generar texto, el modelo formula cuatro preguntas de sí/no sobre cada afirmación de rasgo de personaje: si la afirmación es sobre el personaje objetivo (aboutTarget), si describe un atributo duradero y no un estado momentáneo (lasting), si es literal y no figurada (literal), y si la narración la afirma explícitamente (asserted). La afirmación se conserva solo cuando las cuatro respuestas son positivas.

El entrenamiento se realizó exclusivamente con datos públicos: 3.760 afirmaciones etiquetadas procedentes de la salida real del extractor sobre novelas de dominio público estadounidense de 1894–1930 (Project Gutenberg), complementadas con pasajes contemporáneos sintéticos escritos para el propósito. La model card afirma explícitamente que el modelo nunca se entrenó con manuscritos de usuarios. No se detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO; al ser un clasificador, lo esperable es entrenamiento supervisado con etiquetas binarias. La cuantización weight-only de 8 bits con activaciones en fp32 garantiza que el resultado de una afirmación no dependa del lote con el que se procese, una propiedad relevante para reproducibilidad en producción.

## Capacidades

- Clasificación binaria tipada: responde cuatro preguntas independientes de sí/no por afirmación (aboutTarget, lasting, literal, asserted).
- Verificación de afirmaciones sobre rasgos de personajes en textos de ficción, con cita y pasaje de contexto.
- Decisión agregada: conserva la afirmación solo si las cuatro preguntas pasan.
- Inferencia determinista por lote: las activaciones en fp32 evitan dependencia del batching.
- Despliegue en ONNX Runtime y en formato GGUF.
- No es un modelo generativo: no produce texto libre, no hace tool calling, no soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no declaradas; los datos de entrenamiento son en inglés.
- Sin capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Filtrado de extracción de rasgos en análisis literario: integrado tras un extractor local, el modelo descarta afirmaciones que no son sobre el personaje, que describen estados momentáneos, que son figuradas o que la narración no afirma, reduciendo el ruido antes de mostrar resultados al usuario.
- Herramientas de escritura y edición de ficción: un asistente puede comprobar si una ficha de personaje generada automáticamente está respaldada por el texto, con la ventaja de que el verificador es un clasificador compacto y no un LLM generativo.
- Construcción de bases de conocimiento de personajes: al conservar solo afirmaciones literales y duraderas, el modelo produce atributos estables y citables para fichas de personajes en proyectos de humanidades digitales.
- Procesamiento por lotes de corpus de dominio público: con 1.880 millones de parámetros y cuantización de 8 bits, permite verificar miles de afirmaciones sobre novelas de Gutenberg en hardware modesto, algo inviable con un LLM verificador de mayor tamaño.
- Evaluación de pipelines de extracción: sirve como componente de referencia para medir la precisión de extractores de atributos, ya que su salida es determinista y su conjunto de entrenamiento es público y reproducible.
- Moderación de calidad en plataformas de contenido conversacional: el tag `conversational` sugiere su uso para validar afirmaciones sobre personajes en contextos de chat o narrativa interactiva, donde la coherencia de los rasgos es importante.
- Investigación en clasificación con cabezas tipadas: como ejemplo de arquitectura de decisión multi-etiqueta sobre un encoder ModernBERT, útil para estudiar alternativas a verificadores generativos.

## Benchmarks y rendimiento

La model card reporta resultados en keep-F1 sobre conjuntos de validación sin libros ni personajes compartidos con el entrenamiento:

| Conjunto de prueba | Este modelo | Verificador LLM Qwen3-4B | Sin verificador |
|---|---|---|---|
| Afirmaciones de dominio público de los años 1920 (524) | 0,75 | 0,32 | 0,45 |
| Afirmaciones de manuscritos contemporáneos (157) | 0,88 | 0,24 | 0,45 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, lo cual es coherente con que el modelo sea un clasificador especializado y no un modelo de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.880 millones de parámetros en 8 bits, los pesos ocupan aproximadamente 1,9 GB; con activaciones en fp32 y overhead de ONNX Runtime, cabe holgadamente en GPUs de 4–6 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona bien en RTX 3060, RTX 4060, RTX 4090, A100 y H100 (en estas últimas el rendimiento estará limitado por el tamaño del lote y la CPU de preprocesado más que por la GPU).
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para lotes pequeños.
- Opciones de despliegue: ONNX Runtime (formato principal), llama.cpp/Ollama mediante el GGUF distribuido, y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un encoder de 1.880 millones de parámetros con cuantización de 8 bits, se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepQuill trait verifier | 1.880 M | no disponible | Clasificación tipada de afirmaciones sobre personajes | Apache 2.0 | Hugging Face (ONNX, GGUF) |
| Qwen3-4B como verificador (referencia de la model card) | 4.000 M (aprox.) | no disponible | Verificación generativa | no disponible en la información | no disponible en la información |
| Laya (modelo base) | no disponible | no disponible | Encoder ModernBERT-large con cabeza tipada | no disponible en la información | Hugging Face |

La comparación directa con Qwen3-4B solo está disponible en términos de keep-F1 en los dos conjuntos de prueba de la model card (0,75 frente a 0,32 y 0,88 frente a 0,24). No se dispone de datos de otros clasificadores comparables en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: solo responde las cuatro preguntas definidas; no sirve como modelo de propósito general ni como generador de texto.
- Dominio limitado: entrenado sobre novelas de dominio público estadounidense de 1894–1930 y pasajes sintéticos contemporáneos; su comportamiento en otros géneros, épocas o idiomas no está validado.
- Idiomas: no se declaran idiomas soportados; los datos de entrenamiento son en inglés, por lo que el rendimiento en castellano es incierto.
- Riesgo de sesgo: los corpus de Gutenberg de esa época reflejan sesgos culturales y de representación propios del periodo; el modelo podría heredar patrones de lo que considera un rasgo "afirmado" o "duradero".
- Riesgo de alucinación: al ser un clasificador, no genera contenido, pero puede producir falsos positivos o negativos en la verificación, lo que afectaría a la calidad del pipeline que lo integra.
- Dependencia del contexto: la decisión depende de la cita y el pasaje proporcionados; pasajes truncados o mal segmentados pueden degradar el resultado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Laya puede tener condiciones adicionales que conviene revisar antes de producción.
- Trazabilidad de la evaluación: los benchmarks reportados son los de la propia model card y no han sido replicados de forma independiente en la información disponible.
- Advertencia de producción: el modelo está pensado como componente de filtrado, no como fuente de verdad; conviene mantener una etapa de revisión humana en flujos sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deepquillapp/trait-verifier
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- Sitio del desarrollador: https://deepquill.app
- Project Gutenberg (origen de los datos de entrenamiento): https://www.gutenberg.org
