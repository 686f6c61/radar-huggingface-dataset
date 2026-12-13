# algorithm-intelligence-llc/BOGO-LFM2.5-24B-A2B-FinQA

## Resumen

BOGO-LFM2.5-24B-A2B-FinQA es un ajuste fino completo de LiquidAI/LFM2.5-24B-A2B, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 24.000 millones de parámetros totales y aproximadamente 2.000 millones activos por token, desarrollado por Algorithm Intelligence LLC. El modelo está especializado en responder preguntas sobre documentos financieros (formularios 10-K, informes anuales y similares) mediante la generación de programas ejecutables en el formato del dataset FinQA, en lugar de respuestas en prosa. Su propósito declarado no es solo resolver FinQA, sino demostrar la viabilidad técnica de BOGO, el optimizador de memoria eficiente de Algorithm Intelligence, que permite el ajuste fino de todos los parámetros de un modelo de 24B en una única GPU NVIDIA A100 de 80 GB.

El modelo base LFM2.5-24B-A2B emplea una arquitectura híbrida de Liquid AI que combina capas convolucionales y de atención, con un diseño MoE que activa solo una fracción de los parámetros por token. El ajuste fino se realizó sobre el split de entrenamiento de FinQA (6.251 preguntas) durante una sola época, sin adaptadores ni parámetros congelados, y el resultado se distribuye en formato safetensors con los pesos completos del modelo.

La relevancia de esta ficha reside en dos aspectos: por un lado, ofrece un caso concreto de especialización de un modelo MoE de gran tamaño en una tarea de razonamiento numérico sobre tablas financieras; por otro, documenta con cifras verificables (memoria pico, throughput, coste por millón de tokens) un método de entrenamiento que reduce drásticamente los requisitos de hardware frente a AdamW estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida (lfm2_moe, capas convolucionales y de atención) |
| Parámetros totales | 23.971.585.280 (≈24,0B) |
| Parámetros activos | ≈2B por token |
| Longitud de contexto | 16.384 tokens (configuración recomendada de servicio con vLLM) |
| Tipos de cuantización | no disponible (el repo contiene pesos BF16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | en (inglés) |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0) |
| Formato de pesos | safetensors (BF16, 47,9 GB) |

## Arquitectura y entrenamiento

El modelo base LFM2.5-24B-A2B es un transformer híbrido con arquitectura MoE: combina capas convolucionales con capas de atención y activa aproximadamente 2.000 millones de parámetros por token de los 24.000 millones totales. El ajuste fino es un full fine-tune: todos los parámetros fueron actualizados, sin LoRA ni módulos congelados, sobre el split de entrenamiento de FinQA (6.251 preguntas, commit `0f16e28`, licencia MIT). No se mezclaron otros datos; los splits de validación y test no se usaron en entrenamiento. El último paso parcial dejó 11 preguntas sin leer.

La innovación técnica principal no está en el modelo sino en el procedimiento de entrenamiento: BOGO, el optimizador de memoria eficiente de Algorithm Intelligence, permitió completar el ajuste en una sola A100 de 80 GB con un pico de memoria GPU de 78.583 MiB (96% de la tarjeta) según `nvidia-smi`, y 68,1 GB de asignación pico del propio trainer. Como referencia, AdamW con estado de optimizador en 8 bits se queda sin memoria en el primer paso en la misma tarjeta con un tercio del batch. El entrenamiento procesó 6,95 millones de tokens en 520 pasos de 12 preguntas, a una tasa sostenida de 6.052 tokens por segundo (0,115 USD por millón de tokens a 2,50 USD/hora). La época completa supuso 19 minutos de pasos; el trabajo total en arranque en caliente, 28 minutos (1,18 USD), incluyendo la evaluación previa a la subida.

Un detalle relevante para el despliegue: la plantilla de chat del modelo base abre cada respuesta con su etiqueta de razonamiento y no tiene interruptor para desactivarla. Este ajuste fino fue entrenado para escribir el programa directamente tras esa etiqueta, de modo que una respuesta estilo FinQA es el programa solo, sin razonamiento ni etiqueta de cierre. En otras clases de preguntas el modelo sigue razonando primero, como el base.

## Capacidades

- Generación de programas ejecutables en el dominio FinQA: operaciones `add`, `subtract`, `multiply`, `divide`, `exp`, `greater`, `table_max`, `table_min`, `table_sum`, `table_average`, con argumentos numéricos, constantes `const_N` y referencias `#k` a pasos anteriores.
- Razonamiento numérico sobre tablas financieras: extrae valores de tablas representadas como filas separadas por saltos de línea y celdas unidas por ` | `.
- Respuesta directa sin cadena de razonamiento para preguntas FinQA (15 tokens por respuesta frente a ~3.080 del modelo base).
- Conservación del razonamiento del modelo base en preguntas de otros dominios (el modelo sigue razonando primero fuera de FinQA).
- Capacidades generales heredadas del base: generación de texto conversacional, razonamiento y matemáticas en inglés.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el formato de programa con referencias `#k` permite composición de pasos dentro de una respuesta, pero no se describe uso agéntico.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: modo de respuesta directa (sin razonamiento) inducido por el ajuste fino para el formato FinQA.

## Casos de uso

- Extracción automatizada de métricas financieras: dado un fragmento de un informe anual con una tabla y una pregunta (por ejemplo, el ROI de una inversión entre dos ejercicios), el modelo devuelve un programa que, al ejecutarse, produce el valor numérico. Es adecuado porque el formato de salida es determinista y verificable por ejecución, no prosa sujeta a interpretación.
- Auditoría y validación de respuestas numéricas: al generar programas ejecutables en lugar de texto libre, un pipeline puede ejecutar la respuesta y comparar con el valor esperado, lo que facilita el control de calidad en entornos regulados.
- Automatización de informes de análisis fundamental: integrado en un sistema que segmenta documentos 10-K, construye el prompt con el texto anterior y posterior a la tabla y la tabla serializada, y llama al modelo con temperatura 0 y `max_tokens=128` para obtener el programa.
- Procesamiento por lotes de preguntas sobre filings: con 6.052 tokens/s de throughput en entrenamiento y respuestas de 15 tokens, el coste de inferencia por pregunta es bajo; adecuado para volcar miles de preguntas FinQA-style sobre un corpus de informes.
- Evaluación comparativa de modelos financieros: sirve como referencia de especialización sobre FinQA (75,0% de accuracy en test) para medir cuánto mejora un ajuste fino dirigido frente al modelo base (68,4% tras razonamiento).
- Investigación en optimización de memoria para fine-tuning: el modelo y su model card documentan el uso de BOGO para full fine-tune en una sola A100; útil como caso reproducible para estudiar técnicas de entrenamiento con memoria reducida.
- Demostración de destilación de formato: muestra cómo un ajuste fino de una época puede convertir un modelo que razona extensamente en uno que responde de forma directa y estructurada en una tarea concreta, patrón reutilizable en otros dominios con formato de salida fijo.

## Benchmarks y rendimiento

| Benchmark | Modelo base | Este modelo |
|---|---|---|
| FinQA test (1.147 preguntas, accuracy por ejecución) | 68,4% tras razonamiento | 75,0% respondiendo directamente |
| FinQA test, tokens por respuesta | ~3.080 | 15 |
| FinQA test, respuestas que no son un programa ejecutable | 58 (34 sin programa) | 0 |
| FinQA test, base limitado a 128 tokens | 0,1% (cortado mientras razona) | no aplica |
| PubMedQA test (500 preguntas, no entrenado) | 68,2% (por verosimilitud) | 69,6% (por verosimilitud) |

Notas metodológicas de la model card: decodificación greedy, servido con vLLM 0.28.0; una sola ejecución de entrenamiento y una sola semilla; una ejecución anterior de la misma receta en una tarjeta similar, no guardada, obtuvo 74,7%. No se midió una respuesta tras razonamiento para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 48 GB solo para pesos, más overhead de KV cache y activaciones; una A100 80 GB o H100 80 GB es el mínimo cómodo para contexto de 16.384 tokens.
- VRAM en entrenamiento documentada: pico de 78.583 MiB en una A100 80 GB (96% de la tarjeta) con BOGO; AdamW con estado en 8 bits no cabe en esa tarjeta.
- GPU recomendadas: NVIDIA A100 80 GB, H100 80 GB; para cuantizaciones no documentadas se requeriría evaluar GPUs de 24-48 GB, pero no hay datos publicados.
- ¿Cabe en GPU de consumo? No en BF16; no se han publicado cuantizaciones GGUF/AWQ/GPTQ que permitan evaluar su ajuste en RTX 4090 (24 GB) o similares.
- Opciones de despliegue: vLLM 0.28.0 es el servidor validado (`vllm serve <repo> --max-model-len 16384`). Compatible con transformers. No se documenta soporte en llama.cpp, Ollama o TGI.
- Latencia y throughput: no se publican cifras de inferencia; sí de entrenamiento (6.052 tokens/s, 19 minutos por época de FinQA). Las respuestas FinQA son de 15 tokens, lo que reduce la latencia de generación de forma sustancial frente al base.
- Advertencia de despliegue: servir sin parser de razonamiento; un parser clasificaría el programa como razonamiento. La plantilla de chat del base abre con etiqueta de razonamiento y el modelo no la cierra en respuestas FinQA.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FinQA (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BOGO-LFM2.5-24B-A2B-FinQA | 24,0B totales / ~2B activos | 16.384 | 75,0% | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM2.5-24B-A2B (base) | 24,0B totales / ~2B activos | no disponible | 68,4% tras razonamiento | LFM Open License v1.0 | Hugging Face |
| Alternativas FinQA de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye comparaciones con otros modelos ajustados para FinQA ni con modelos de tamaño similar en tareas de razonamiento sobre tablas; los datos de la tabla se limitan al par base/ajustado documentado por el autor.

## Limitaciones y advertencias

- Entrenado en una sola tarea: sus respuestas a preguntas estilo FinQA son programas, no prosa, y los porcentajes se dejan como fracción (0,2 para 20%), sin multiplicar por 100.
- No evaluado más allá de FinQA y PubMedQA; el rendimiento en otros dominios financieros o en preguntas fuera del formato FinQA no está medido.
- Solo inglés; no hay soporte multilingüe documentado.
- Riesgo de alucinación: aunque el formato de programa es verificable por ejecución, los valores extraídos de la tabla pueden ser incorrectos si la serialización del prompt no coincide con la del entrenamiento; la model card exige mantener el último párrafo del prompt palabra por palabra.
- Restricciones de licencia: es una obra derivada de LiquidAI/LFM2.5-24B-A2B bajo la LFM Open License v1.0; la sección 4 de esa licencia impone condiciones a la redistribución del modelo o de obras derivadas. Revisar `LICENSE` antes de uso comercial.
- Advertencia explícita del autor: nada de lo que produce el modelo constituye asesoramiento financiero; aplican los límites y notas de seguridad del modelo base.
- El ajuste fino altera todos los pesos; no es un adaptador que pueda combinarse con el base sin sustituir el checkpoint completo.
- Una sola semilla y una sola ejecución de entrenamiento; la variabilidad entre ejecuciones no está cuantificada (la ejecución previa no guardada obtuvo 74,7% frente al 75,0% final).
- El último paso parcial dejó 11 preguntas del split de entrenamiento sin leer.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algorithm-intelligence-llc/BOGO-LFM2.5-24B-A2B-FinQA
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Dataset FinQA (repositorio): https://github.com/czyssrs/FinQA
- Licencia LFM Open License v1.0: incluida en el repositorio como `LICENSE` (copia sin cambios de la del modelo base)
- Paper de FinQA (Chen et al., EMNLP 2021): no se proporciona enlace directo en la información disponible
- Blog o documentación de BOGO (Algorithm Intelligence): no disponible en la información proporcionada
