# flintglass/PrismVerify-Multilingual-v2

## Resumen

PrismVerify-Multilingual-v2 es un clasificador de texto de 307 millones de parámetros especializado en la verificación de fidelidad (groundedness) y la detección de alucinaciones en pipelines de generación aumentada por recuperación (RAG). Lo desarrolla el usuario flintglass como parte de su stack open source Prism para agentes y RAG, y se construye mediante fine-tuning continuado del encoder multilingüe jhu-clsp/mmBERT-base. Su función no es generar texto, sino clasificar un par formado por pregunta, afirmación y contexto recuperado en una de tres categorías: fiel al contexto, contradictorio o no respaldado.

El modelo aborda un problema concreto: los sistemas RAG pueden producir respuestas que suenan plausibles pero no están respaldadas por los documentos recuperados, o que contradicen datos numéricos, unidades, tablas o atribuciones de entidades. La versión v2 se endurece específicamente contra contrafactuales de edición mínima (cambios de un dígito, una unidad o una fecha), un escenario donde la v1 fallaba con una tasa de falsos positivos del 70,54 %. Con 8.192 tokens de contexto nativo y soporte declarado para más de 1.800 idiomas, está pensado para verificación en producción sobre documentos largos y multilingües.

La relevancia actual radica en su coste de despliegue: según la model card, ejecuta inferencia en CPU con ONNX FP32 en torno a 62 ms para secuencias de 64 tokens y 563 ms para 1.024 tokens, con pesos de 1.231 MB en FP32 y 898 MB en INT8. Esto permite insertar una capa de verificación determinista y barata entre el recuperador y el generador sin depender de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-base) |
| Parametros totales | 307.532.547 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens nativos |
| Tipos de cuantizacion | ONNX FP32 (1.231 MB) y ONNX INT8 (898 MB); safetensors en FP32 |
| Idiomas soportados | Multilingüe; declarados en la model card: en, es, fr, de, zh, ja, ko, ar, ru, pt, hi, con cobertura anunciada de más de 1.800 idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia ModernBERT (mmBERT-base) adaptado a clasificación de secuencias con tres etiquetas de salida: FAITHFUL, CONTRADICTION y UNSUPPORTED. La entrada se estructura con marcadores explícitos de sección ([QUESTION], [CLAIM], [CONTEXT]), lo que permite al encoder atender a la relación entre la afirmación y el contexto recuperado. El contexto nativo de 8.192 tokens cubre documentos largos sin truncado agresivo.

El entrenamiento parte de flintglass/PrismVerify-Multilingual (v1) y aplica fine-tuning continuado sobre dos corpus propios: flintglass/PrismVerify-Corpus y, de forma destacada, flintglass/PrismVerify-Hard-Corpus, compuesto por contrafactuales de edición mínima en dominios numérico, unidades y escalas, consulta de tablas, atribución de entidades y temporales. La model card no detalla el número de tokens de entrenamiento ni si se emplearon RLHF o DPO; al ser un clasificador, lo habitual es entrenamiento supervisado con pérdida de entropía cruzada, pero ese dato no está disponible. La innovación principal es el endurecimiento contra pares contrafactuales: el modelo debe distinguir una afirmación fiel de su versión alterada por un único cambio, lo que reduce drásticamente los falsos positivos en contextos con datos precisos.

## Capacidades

- Clasificación de groundedness en tres clases (FAITHFUL, CONTRADICTION, UNSUPPORTED) para pares pregunta-afirmación-contexto.
- Detección de alucinaciones en respuestas generadas por LLM dentro de pipelines RAG.
- Verificación de fidelidad numérica, de unidades y escalas, de consulta de tablas, de atribución de entidades y de referencias temporales.
- Fact-checking y razonamiento de inferencia de lenguaje natural (NLI) sobre pares de premisa e hipótesis.
- Manejo de contexto largo de hasta 8.192 tokens, adecuado para documentos recuperados extensos.
- Capacidad multilingüe con cobertura declarada de más de 1.800 idiomas.
- Inferencia en CPU mediante ONNX, con compatibilidad con text-embeddings-inference y endpoints.
- No soporta generación de texto, tool calling ni razonamiento multi-paso: es exclusivamente un clasificador.

## Casos de uso

- Verificación de respuestas RAG en producción: insertar el modelo entre el recuperador y el generador para puntuar si la respuesta propuesta está respaldada por los fragmentos recuperados; si la clase dominante es CONTRADICTION o UNSUPPORTED, se puede bloquear o regenerar la respuesta.
- Auditoría de informes financieros: detectar discrepancias en cifras, unidades y periodos (por ejemplo, un ingreso trimestral alterado en un solo dígito) comparando la afirmación con las tablas y el texto fuente, gracias al entrenamiento sobre contrafactuales numéricos y temporales.
- Moderación de contenido factual en asistentes corporativos: filtrar respuestas sobre políticas internas, precios o condiciones legales que no aparezcan literalmente en la base documental.
- Control de calidad en pipelines de datos sintéticos: validar que las respuestas generadas por un LLM a partir de documentos estén ancladas al contexto antes de incorporarlas a un dataset de entrenamiento.
- Verificación multilingüe en atención al cliente: comprobar respuestas en varios idiomas (es, fr, de, zh, ja, etc.) contra la documentación de producto, aprovechando el contexto de 8.192 tokens para manuales extensos.
- Detección de atribuciones erróneas de entidades: identificar cuándo una respuesta asigna una declaración, cifra o decisión a la persona u organización equivocada, un patrón cubierto por el corpus Hard.
- Filtrado previo en motores de búsqueda aumentada: descartar pasajes recuperados que contradigan la consulta antes de pasarlos al generador, reduciendo el coste de tokens en el LLM.

## Benchmarks y rendimiento

Resultados declarados en la model card con umbral 0,50. No se han verificado de forma independiente.

PrismVerify-Hard (1.066 filas OOD, 533 pares de edición mínima):

| Modelo | Hallucination F1 | Macro F1 | Pairwise Acc | ROC-AUC | FPR |
|---|---:|---:|---:|---:|---:|
| PrismVerify-Multilingual-v2 | 70,93 % | 70,15 % | 44,47 % | 0,7898 | 32,46 % |
| PrismVerify-Multilingual (v1) | 70,79 % | 57,05 % | 23,83 % | 0,6895 | 70,54 % |

Suite original de cinco benchmarks (8.857 tareas):

| Modelo | RAGTruth F1 | HaluEval F1 (FPR) | DocNLI F1 | LongRAG-8K F1 (AUC) | FinQA-OOD FPR (AUC) |
|---|---:|---:|---:|---:|---:|
| PrismVerify-Multilingual-v2 | 0,7272 | 0,9168 (10,3 %) | 0,5411 | 0,8635 (0,9284) | 64,25 % (0,4246) |
| PrismVerify-Multilingual (v1) | 0,7298 | 0,9064 (11,3 %) | 0,5489 | 0,8563 (0,9211) | 88,43 % (0,4224) |

Rendimiento en CPU con ONNX Runtime:

| Longitud de secuencia | ONNX FP32 (1.231 MB) | ONNX INT8 (898 MB) |
|---|---:|---:|
| 64 tokens | 62,4 ms | 50,3 ms |
| 256 tokens | 158,1 ms | 76,3 ms |
| 1.024 tokens | 563,2 ms | 410,1 ms |

La model card indica que onnx/model.onnx (FP32) coincide con PyTorch con una diferencia máxima de logits de 2,2e-5.

## Requisitos de hardware

- VRAM para inferencia en FP32: aproximadamente 1,3 GB de pesos más activaciones; en la práctica cabe en cualquier GPU consumer con 4 GB o más, y también en CPU.
- VRAM en INT8: alrededor de 0,9 GB de pesos.
- GPU recomendadas: no requiere GPU; para lotes grandes se puede usar cualquier GPU moderna (RTX 3060 en adelante, A10, L4, A100, H100), aunque el diseño está optimizado para CPU.
- Cabe en GPU consumer: sí, en todas las RTX y en iGPU con suficiente memoria compartida; también en CPU sin acelerador.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (FP32 o INT8), text-embeddings-inference y endpoints compatibles.
- Latencia: 62,4 ms a 64 tokens y 563,2 ms a 1.024 tokens en CPU ONNX FP32; INT8 reduce a 50,3 ms y 410,1 ms respectivamente. El throughput no se detalla en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismVerify-Multilingual-v2 | 307 M | 8.192 | Verificador RAG multilingüe (3 clases) | Apache-2.0 | Hugging Face |
| PrismVerify-Multilingual (v1) | 307 M | 8.192 | Verificador RAG multilingüe (3 clases) | Apache-2.0 | Hugging Face |
| PrismVerify-Large-v2 | No disponible | No disponible | Verificador RAG en inglés | No disponible | Hugging Face |
| jhu-clsp/mmBERT-base | No disponible | No disponible | Encoder multilingüe base | No disponible | Hugging Face |

La model card solo ofrece comparación directa con la v1 y menciona como hermano a PrismVerify-Large-v2 (inglés). No se proporcionan datos de benchmarks frente a otros verificadores de groundedness de la competencia, por lo que la comparativa con alternativas externas no está disponible.

## Limitaciones y advertencias

- Es un clasificador, no un generador: no produce texto ni razona de forma multi-paso; su salida es una distribución sobre tres clases.
- Riesgo de falsos positivos y negativos: aunque la FPR baja del 70,54 % al 32,46 % en PrismVerify-Hard, sigue siendo alta en términos absolutos; en FinQA-OOD la FPR es del 64,25 %, lo que implica que muchas afirmaciones correctas podrían marcarse como no fieles si se usa un umbral fijo de 0,50.
- La precisión por pares en el conjunto Hard es del 44,47 %, por debajo del 50 %: el modelo distingue mal entre una afirmación y su versión contrafactual alterada en ese escenario.
- Dependencia del formato de entrada: requiere los marcadores [QUESTION], [CLAIM] y [CONTEXT]; un formato distinto puede degradar el rendimiento.
- Sesgos: no se documentan sesgos específicos en la información disponible; al derivar de mmBERT-base, puede heredar sesgos del corpus de preentrenamiento multilingüe.
- Cobertura idiomática: la cifra de más de 1.800 idiomas es una declaración del autor; la calidad real por idioma no está verificada, y los benchmarks publicados no desglosan resultados por lengua.
- Resultados autodeclarados: los benchmarks proceden de la model card del autor y no se han replicado de forma independiente; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones de mmBERT-base y de los datasets empleados.
- En producción, el umbral de decisión debe calibrarse por dominio; el valor 0,50 usado en los benchmarks puede no ser óptimo para todos los casos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismVerify-Multilingual-v2
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Versión anterior (v1): https://huggingface.co/flintglass/PrismVerify-Multilingual
- Hermano inglés Large v2: https://huggingface.co/flintglass/PrismVerify-Large-v2
- Dataset PrismVerify-Corpus: https://huggingface.co/datasets/flintglass/PrismVerify-Corpus
- Dataset PrismVerify-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismVerify-Hard-Corpus
- Demo interactiva en CPU: https://huggingface.co/spaces/flintglass/PrismVerify-Demo
- Colección del stack Prism: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
