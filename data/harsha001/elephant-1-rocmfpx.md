# Harsha001/elephant-1-ROCmFPX

## Resumen

elephant-1-ROCmFPX es la versión cuantizada en formato GGUF del modelo elephant-1 de Base Labs, un modelo de decisión de 9B parámetros post-entrenado a partir de Qwen3.5-9B. Su función no es la generación de texto conversacional al uso, sino recibir un estado (texto o JSON) junto con un conjunto de preguntas y devolver una probabilidad para cada opción de cada pregunta a partir de un único prefill compartido. Esta ficha documenta la variante publicada por el usuario Harsha001, que adapta los pesos a los formatos ROCmFPX (ROCmFP4) para GPUs AMD, con especial atención al hardware Strix Halo (gfx1151).

El modelo base resuelve un problema concreto en entornos de agentes y robótica: la evaluación estructurada de estados y resultados (éxito de una tarea, modo de fallo, grado de progreso) sin recurrir a generación libre. En lugar de producir texto que luego hay que parsear, emite distribuciones de probabilidad calibradas sobre etiquetas predefinidas, lo que facilita su integración en bucles de decisión automatizados. La variante ROCmFPX añade cuantizaciones de 4, 6 y 8 bits con matrices de importancia (imatrix) y tipos propios del fork ROCmFPX de llama.cpp.

Es relevante ahora porque permite ejecutar un modelo de decisión de 9B en GPUs AMD de consumo y en APUs Strix Halo, con un archivo recomendado de 5,1 GB que mantiene una perplejidad de 7,7795 frente a los 7,5591 del BF16 original. No obstante, el autor advierte de que los archivos no se han probado todavía en hardware AMD real y de que el repositorio eliminará los pesos en las próximas semanas, dejando solo la documentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5-9B, con atención bidireccional por bloques en las capas de atención completa (post-entrenamiento como modelo de decisión) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits), Q6_0_ROCMFPX (6 bits, publicado como Q6_K_ROCMFPX), Q4_0_ROCMFP4_STRIX (4 bits, recomendado), Q4_0_ROCMFP4_FAST (4 bits, orientado a velocidad); no publicado: Q3_0_ROCMFPX |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (con tipos ROCmFPX propietarios del fork de llama.cpp) |

## Arquitectura y entrenamiento

El modelo base elephant-1 es un transformer de aproximadamente 9B parámetros post-entrenado desde Qwen3.5-9B por Base Labs. La innovación principal es su reformulación como modelo de decisión: incorpora atención bidireccional por bloques en las capas de atención completa y una cabeza con 256 etiquetas de respuesta, de modo que un único prefill del estado compartido permite responder simultáneamente a múltiples preguntas con distribuciones de probabilidad sobre opciones discretas. Los ajustes de decisión (`qwen35.decision.*`) se empaquetan dentro de los propios archivos GGUF, por lo que la herramienta `llama-decide` no necesita archivos adicionales.

El proceso de cuantización de esta variante parte de una conversión a BF16 con el fork ROCmFPX de llama.cpp, seguida de la generación de una matriz de importancia sobre el modelo BF16 en GPU usando el corpus de calibración `calibration_datav3` en fragmentos de 512 tokens, y finalmente una pasada de `llama-quantize --imatrix` por cada tipo. La referencia BF16 se ejecutó en una GPU NVIDIA con kernels BF16 estándar, mientras que cada cuantización se evaluó con el backend CPU del fork; dado que los kernels de GPU AMD calculan la misma matemática en distinto orden, los resultados en hardware AMD pueden diferir ligeramente. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación y decisión estructurada: devuelve probabilidades calibradas para preguntas de tipo `noul` (sí/no), `choice` (una entre opciones nombradas) y `score` (niveles ordenados).
- Evaluación de estados de agente: interpreta un `state` en texto o JSON (tarea, observaciones, métricas) y responde a varias preguntas desde un único prefill.
- Estimación de éxito y diagnóstico de fallos: por ejemplo, probabilidad de éxito de una tarea y distribución sobre modos de fallo como `grasp_slip`, `collision` o `wrong_object`.
- Medición de progreso: asignación de probabilidad a niveles ordenados de avance en una tarea.
- Atención bidireccional por bloques entrenada, con opción `--causal` para usar atención causal estándar.
- Debias opcional mediante `--debias N`, que promedia sobre N desplazamientos cíclicos de las etiquetas de respuesta.
- Compatibilidad con el formato de petición del runtime de Base Labs (`state` + `questions`).
- No está diseñado como servidor de chat: la model card indica explícitamente que un servidor conversacional normal no es la forma correcta de usar este modelo.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de políticas de robótica: dado un estado con la tarea, las observaciones y la fuerza del gripper, el modelo estima la probabilidad de éxito y el modo de fallo dominante, lo que permite filtrar episodios fallidos y priorizar revisiones.
- Monitorización de agentes autónomos en producción: integrado en un bucle de ejecución, evalúa tras cada paso si el objetivo se está cumpliendo y emite una distribución sobre niveles de progreso para decidir si continuar, reintentar o abortar.
- Anotación automática de trayectorias: clasifica grandes volúmenes de registros de interacción con etiquetas de éxito, fallo y progreso, generando datos estructurados para entrenamiento posterior o análisis.
- Enrutamiento y control de calidad en pipelines: usa la probabilidad de la opción "no fallo" como señal de confianza para derivar casos dudosos a revisión humana.
- Evaluación de respuestas en sistemas de preguntas y respuestas: con preguntas de tipo `choice` y criterios definidos, puntúa la adecuación de una respuesta frente a alternativas sin generar texto libre.
- Despliegue en estaciones de trabajo AMD: con el archivo `Q4_0_ROCMFP4_STRIX` de 5,1 GB y una compilación ROCmFPX de llama.cpp con backend Vulkan o HIP, se puede ejecutar en APUs Strix Halo (gfx1151) o GPUs RX 7900 (gfx1100) para inferencia local de decisiones.
- Investigación en calibración de modelos: los pares perplejidad/KLD publicados permiten estudiar el efecto de la cuantización sobre la fidelidad de las distribuciones de decisión.

## Benchmarks y rendimiento

Calidad de cuantización medida frente al modelo BF16 (perplejidad 7,5591) en WikiText-2 test, 40 fragmentos de 512 tokens. KLD es la divergencia KL media de la distribución del siguiente token respecto a BF16 (menor es mejor); "same top" es la frecuencia con la que la cuantización elige el mismo siguiente token que BF16. El autor advierte de que estas métricas reflejan el cambio en los pesos, no la precisión de decisión, que no se midió.

| Archivo | Tamano | PPL | KLD | Same top | Notas |
|---|---:|---:|---:|---:|---|
| `elephant-1-Q8_0_ROCMFPX.gguf` | 9,2 GB | 7,5678 | 0,0054 | 96,47% | 8 bits, el más cercano a BF16 |
| `elephant-1-Q6_K_ROCMFPX.gguf` | 7,4 GB | 7,5805 | 0,0067 | 95,96% | 6 bits, casi tan cercano como el de 8 bits |
| `elephant-1-Q4_0_ROCMFP4_STRIX.gguf` | 5,1 GB | 7,7795 | 0,0478 | 88,63% | Recomendado; receta 4 bits ajustada a Strix Halo (gfx1151) |
| `elephant-1-Q4_0_ROCMFP4_FAST.gguf` | 4,8 GB | 7,8060 | 0,0496 | 88,54% | El más pequeño; 4 bits orientado a velocidad (una escala por bloque) |
| `Q3_0_ROCMFPX` (no publicado) | 4,9 GB | 7,9236 | 0,0750 | 86,74% | Más grande que el FAST y más alejado de BF16 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card indica que la herramienta `llama-decide` se validó contra el runtime PyTorch de Base Labs en este modelo, con probabilidades que difieren en menos de 0,004.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5-6 GB con el archivo recomendado de 5,1 GB (`Q4_0_ROCMFP4_STRIX`), contando overhead de contexto y buffers; alrededor de 8 GB con el de 6 bits (7,4 GB) y unos 10 GB con el de 8 bits (9,2 GB).
- GPUs objetivo: AMD Strix Halo (gfx1151) y RX 7900 (gfx1100), según las instrucciones de compilación del fork; el backend Vulkan (`-DGGML_VULKAN=ON`) amplía la compatibilidad a otras GPUs.
- Cabe en GPUs de consumo: sí, el archivo de 4 bits recomendado entra en GPUs con 8 GB o más de VRAM y en APUs Strix Halo con memoria unificada.
- Opciones de despliegue: exclusivamente una compilación ROCmFPX de llama.cpp con la herramienta `llama-decide` (backend Vulkan o HIP); no es compatible con llama.cpp estándar, Ollama, vLLM ni TGI, y no debe servirse con un servidor de chat convencional.
- Latencia y throughput: no disponibles en la información proporcionada. El autor advierte de que los archivos no se han probado en hardware AMD real, por lo que no hay mediciones de rendimiento en GPU AMD.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas para elephant-1 que permitan una comparación rigurosa con alternativas. La comparación más directa es con su propio modelo base y con las otras cuantizaciones del mismo repositorio.

| Modelo | Parametros | Contexto | Calidad (PPL / KLD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elephant-1 BF16 (base) | 9B | no disponible | 7,5591 / referencia | MIT | Hugging Face (baselabs/elephant-1) |
| elephant-1-ROCmFPX Q4_0_ROCMFP4_STRIX | 9B | no disponible | 7,7795 / 0,0478 | MIT | Hugging Face (este repo) |
| elephant-1-ROCmFPX Q6_K_ROCMFPX | 9B | no disponible | 7,5805 / 0,0067 | MIT | Hugging Face (este repo) |
| elephant-1-ROCmFPX Q8_0_ROCMFPX | 9B | no disponible | 7,5678 / 0,0054 | MIT | Hugging Face (este repo) |

Modelos comparables de otros autores para tareas de clasificación o decisión estructurada: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Los archivos no se han probado en hardware AMD real; el autor lo indica explícitamente. El rendimiento y la corrección numérica en GPU AMD son, por tanto, inciertos.
- Solo cargan en una compilación ROCmFPX de llama.cpp y se ejecutan con `llama-decide`; no funcionan con llama.cpp estándar ni con servidores de chat convencionales.
- El repositorio eliminará los archivos del modelo en una o dos semanas desde el aviso del 13 de diciembre de 2026; solo permanecerán el repositorio y el README como documentación.
- No es una versión oficial de Base Labs ni de Baseten; el crédito del modelo corresponde a Base Labs y esta cuantización es un trabajo de terceros.
- Las métricas publicadas (PPL, KLD, same top) miden fidelidad de pesos en texto plano con atención causal de izquierda a derecha, no la precisión de decisión del modelo, que no se midió.
- El archivo de 8 bits no está tan cerca del BF16 como un Q8_0 estándar, porque las escalas de bloque de ROCmFPX tienen un paso mínimo fijo que afecta a los bloques de pesos pequeños.
- El archivo de 6 bits se llama Q6_K_ROCMFPX por convención de listado en Hugging Face, pero sus pesos son del tipo ROCmFPX Q6_0_ROCMFPX, no un Q6_K estándar de llama.cpp.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; al ser un modelo de decisión con salidas restringidas a etiquetas, el riesgo se traslada a una calibración incorrecta de las probabilidades más que a texto inventado.
- Idiomas soportados y longitud de contexto: no disponibles; conviene verificar ambos en la model card del modelo base antes de usarlo en producción.
- Licencia MIT: permite uso comercial, pero al derivar de Qwen3.5-9B conviene revisar las condiciones del modelo base y de sus datos de entrenamiento.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/Harsha001/elephant-1-ROCmFPX
- Modelo base en Hugging Face: https://huggingface.co/baselabs/elephant-1
- Fork ROCmFPX de llama.cpp (HarshaVardhan3002): https://github.com/HarshaVardhan3002/ROCmFPX
- Repositorio ROCmFPX original (charlie12345): https://github.com/charlie12345/ROCmFPX
