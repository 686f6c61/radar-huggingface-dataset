# madrisight/madrimed1.5-OWQ-3bit

## Resumen

Madrimed1.5-OWQ-3bit es una version cuantizada a 3 bits del modelo multimodal medico Madrimed1.5-2B, desarrollado por madrisight. Se trata de un modelo vision-lenguaje basado en la arquitectura Qwen3VLForConditionalGeneration, orientado a tareas de medical VQA (preguntas y respuestas sobre imagenes medicas), con un backbone de lenguaje de 28 capas y un codificador visual de 24 bloques.

La version OWQ-3bit aplica tecnicas de cuantizacion consciente de valores atipicos (Outlier-Aware Weight Quantization) en precision mixta: comprime las capas lineales del modelo de lenguaje a 3 bits con un 1% de columnas mantenidas en FP16, mientras que el codificador visual, los mergers multimodales, los embeddings y el lm_head permanecen en precision completa para preservar detalles diagnosticos finos.

Es relevante porque permite desplegar un modelo medico multimodal de ~1.590 millones de parametros en hardware con recursos limitados (GPU consumer, Apple Silicon o CPU), reduciendo el peso del repositorio a 2,7 GB con una anchura efectiva de 3,38 bits por peso en las capas cuantizadas, sin sacrificar la rama visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3VLForConditionalGeneration) con backbone de lenguaje de 28 capas y codificador visual de 24 bloques |
| Parametros totales | 1.589.948.416 (~1,59 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits (OWQ, precision mixta: 3-bit + 1% FP16 en columnas sensibles a Hessian), group_size=128, escalas asimetricas por grupo, actorder=True, MSE clipping |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (uint8 empaquetado a 3 bits + submatrices FP16 densas) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3VLForConditionalGeneration, un modelo vision-lenguaje compuesto por un codificador visual de 24 bloques y un backbone de lenguaje de 28 capas. En esta version cuantizada, las capas lineales del lenguaje (`model.language_model.layers[0..27]`) se comprimen a 3 bits mediante OWQ, mientras que el codificador visual (`model.visual.blocks[0..23]`), los mergers (`visual.merger`, `deepstack_merger_list`), los embeddings y el `lm_head` se mantienen en FP16.

El metodo OWQ identifica las columnas de entrada mas sensibles a la cuantizacion mediante la matriz Hessiana de activaciones de calibracion (H = 2X^T X), puntuando cada columna con lambda_j = H_jj * ||W_:,j - Q(W_:,j)||_2^2. El 1% de columnas mas sensibles se permuta al final del orden de eliminacion de Cholesky de GPTQ y se mantiene en FP16 como buffer absorbente de error, mientras el 99% restante se cuantiza a 3 bits. El empaquetado es exacto (8 valores en 3 bytes uint8 sin bits desperdiciados). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes medicas.
- Respuesta a preguntas visuales (medical VQA): descripcion de hallazgos clinicos, interpretacion de radiografias y otras imagenes diagnosticas.
- Soporte de conversaciones multi-turno mediante plantilla de chat (chat template).
- Procesamiento conjunto image-text-to-text con alineacion multimodal via vision mergers y DeepStack.
- Capacidad de ejecucion en CUDA, Apple Silicon MPS y CPU.
- No se documentan capacidades de tool calling, function calling, agentes ni modo thinking en la informacion disponible.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Investigacion en medical VQA: evaluacion comparativa de modelos vision-lenguaje en tareas de preguntas y respuestas sobre imagenes clinicas, usando el modelo como referencia cuantizada.
- Experimentos de compresion de modelos: analisis del impacto de la cuantizacion OWQ a 3 bits en la calidad de respuestas multimodales frente al modelo base en FP16.
- Prototipado en hardware consumer: despliegue en GPU de gama media o Apple Silicon para pruebas de concepto de asistencia radiologica, aprovechando el peso reducido (~2,7 GB) y la opcion de mantener pesos empaquetados en RAM.
- Educacion medica: generacion de descripciones de hallazgos en imagenes de ejemplo para material docente, siempre con supervision humana y sin uso diagnostico.
- Benchmarking de cuantizacion en dominios especializados: comparacion de tecnicas (OWQ, GPTQ, AWQ) sobre un modelo medico con rama visual sensible.
- Desarrollo de pipelines de inferencia multimodal: integracion en entornos de investigacion con `transformers` y la libreria `metalliger` para evaluar latencia y consumo de memoria en distintos modos de carga (`merge_weights=True/False`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una imagen comparativa externa (grafico de comparacion de Madrimed 1.5 3-bit OWQ) pero no se proporcionan cifras numericas en el texto.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 2,7 GB en disco; con `merge_weights=False` los pesos se mantienen empaquetados a 3 bits en memoria (~1,6 B parametros a 3,38 bits/peso mas las capas FP16 no cuantizadas), reduciendo el pico de RAM frente a la reconstruccion a FP16.
- Con `merge_weights=True` los pesos se reconstruyen a FP16 nativo al cargar, lo que incrementa el uso de memoria (~3,2 GB solo de pesos FP16) pero permite inferencia mas rapida con kernels estandar.
- GPU recomendadas: no se especifican modelos concretos; por tamano, cabe en GPU consumer como RTX 3060 12 GB, RTX 4070, RTX 4090, y en Apple Silicon via MPS.
- Cabe en GPU consumer y en CPU, segun la model card (soporta CUDA, MPS y CPU).
- Opciones de despliegue: `transformers` con la libreria `metalliger` (`load_owq_model`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Madrimed1.5-OWQ-3bit | ~1,59 B | No disponible | 3-bit OWQ mixta | Apache 2.0 | Hugging Face |
| Madrimed1.5-2B (base) | ~2 B | No disponible | FP16/BF16 | Apache 2.0 | Hugging Face |
| Qwen3-VL (familia base) | No disponible | No disponible | Multiples | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: no es un dispositivo medico certificado y no debe emplearse para diagnostico clinico, triaje ni decisiones de tratamiento.
- La precision de la cuantizacion a bajo bit depende de la cobertura de calibracion; el rendimiento puede degradarse en modalidades de imagen poco representadas durante la calibracion (domain shift).
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: inherente a modelos de lenguaje; en dominio medico el riesgo es critico y requiere supervision experta.
- Idioma: solo ingles segun la model card; el rendimiento en castellano no esta garantizado.
- Longitud de contexto: no disponible, lo que limita la planificacion de casos de uso con entradas largas.
- Dependencia de una libreria externa (`metalliger`) para cargar el modelo; no hay soporte documentado en frameworks de inferencia estandar como vLLM o llama.cpp.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la advertencia de uso investigacion y no dispositivo medico prevalece para aplicaciones clinicas.

## Enlaces

- Hugging Face: https://huggingface.co/madrisight/madrimed1.5-OWQ-3bit
- Modelo base: https://huggingface.co/madrisight/madrimed1.5-2B
- Libreria metalliger: https://github.com/krrish-v/metalliger
- Grafico comparativo: https://raw.githubusercontent.com/krrish-v/all_huggingface/main/model_evaluation/madrimed1.53bit_OWQ_comp.png
