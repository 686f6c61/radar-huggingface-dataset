# Harsha001/elephant-1-ROCmFPX

## Resumen

elephant-1-ROCmFPX es una cuantización en formato GGUF/ROCmFPX del modelo elephant-1 de Base Labs, un modelo de decisión de 9B parámetros derivado mediante post-entrenamiento de Qwen3.5-9B. A diferencia de un modelo conversacional convencional, está diseñado para recibir un estado (texto o JSON) y un conjunto de preguntas tipificadas (sí/no, elección múltiple o puntuación ordinal) y devolver, en un único prefill compartido, una distribución de probabilidad sobre todas las opciones de todas las preguntas. Esta ficha la publica Harsha001 como cuantización no oficial, orientada a GPU AMD (ROCm, Strix Halo / gfx1151).

El interés de esta versión concreta reside en el formato de cuantización propietario ROCmFPX/ROCmFP4, que requiere un fork específico de llama.cpp y una herramienta de inferencia dedicada (`llama-decide`), no un servidor de chat estándar. Los ficheros publicados van de 4,8 GB (Q4_0 ROCmFP4 FAST) a 9,2 GB (Q8_0 ROCmFPX), con el Q4_0 ROCmFP4 STRIX (5,1 GB) como opción recomendada por el autor.

Es relevante ahora porque propone un patrón distinto de uso de LLM —clasificación calibrada y evaluación de progreso en pipelines robóticos o de agentes— y porque sus cuantizaciones están ajustadas para hardware AMD de memoria unificada, un nicho con menos soporte que el ecosistema NVIDIA. Conviene advertir que, según la propia model card, los ficheros no han sido probados todavía en hardware AMD real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-9B, con atención bidireccional por bloques en las capas de atención completa y 256 etiquetas de respuesta |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95B) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (la evaluación de cuantización usa fragmentos de 512 tokens) |
| Tipos de cuantizacion | Q8_0_ROCMFPX (9,2 GB), Q6_0_ROCMFPX (etiquetado como Q6_K, 7,4 GB), Q4_0_ROCMFP4_STRIX (5,1 GB), Q4_0_ROCMFP4_FAST (4,8 GB); Q3_0_ROCMFPX (4,9 GB) no publicado |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (tipos ROCmFPX / ROCmFP4 propietarios, requieren fork de llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es baselabs/elephant-1, un modelo de decisión de 9B parámetros post-entrenado a partir de Qwen3.5-9B. La model card indica que los ficheros GGUF conservan los ajustes de decisión del checkpoint original (`qwen35.decision.*`), que incluyen atención bidireccional por bloques en las capas de atención completa y 256 etiquetas de respuesta. Este enmascaramiento bidireccional sustituye la atención causal habitual y permite que la representación del estado y de las preguntas se construya de forma conjunta antes de emitir probabilidades sobre las opciones.

El proceso de cuantización documentado tiene cuatro pasos: conversión a BF16 con `convert_hf_to_gguf.py` del fork (que además escribe los ajustes de decisión), cálculo de una importance matrix sobre el modelo BF16 en GPU con el corpus de calibración `calibration_datav3` en fragmentos de 512 tokens, cuantización con `llama-quantize --imatrix` (una ejecución por tipo, sobre ROCmFPX `fb08d7c` fusionado con llama.cpp upstream) y evaluación de calidad frente a la referencia BF16 (perplejidad 7,5591 en WikiText-2, 40 fragmentos de 512 tokens). No se detallan en la información disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de texto con salida probabilística calibrada: devuelve P(yes) para preguntas sí/no (`noul`), distribución sobre opciones nombradas (`choice`) y distribución sobre niveles ordenados (`score`).
- Evaluación conjunta de múltiples preguntas sobre un mismo estado en un único prefill compartido.
- Procesamiento de estados estructurados en JSON, con campos como observaciones, tareas y medidas numéricas.
- Modelo de decisión orientado a agentes y robótica: evaluación de éxito de tarea, identificación de modo de fallo y estimación de progreso.
- Atención bidireccional por bloques entrenada, con opción de forzar atención causal (`--causal`) y de promediar desplazamientos cíclicos de etiquetas (`--debias N`) para reducir sesgo de posición.
- Capacidad conversacional limitada: la etiqueta `conversational` aparece en los metadatos del Hub, pero la model card indica explícitamente que un servidor de chat normal no es la forma adecuada de usar este modelo.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación automática de tareas robóticas: se envía como estado la descripción de la tarea, la secuencia de observaciones y medidas como la fuerza del gripper, y el modelo devuelve la probabilidad de éxito, el modo de fallo más probable y el nivel de progreso alcanzado. Es adecuado porque la salida es una distribución calibrada, no texto libre.
- Enrutamiento y selección de herramientas en agentes: con preguntas de tipo `choice` sobre un conjunto de herramientas descritas, el modelo puntúa cada opción en un solo prefill, lo que reduce la latencia frente a generar texto y parsearlo.
- Control de calidad en pipelines de datos: clasificación por lotes de registros con criterios ordinales (`score`) para asignar niveles de calidad o prioridad de revisión.
- Monitorización de sistemas y alertas: preguntas `noul` sobre estados JSON (métricas, logs resumidos) para obtener probabilidades de incidente y combinarlas con umbrales operativos.
- Evaluación de trayectorias de agentes LLM en investigación: medir éxito y modo de fallo de una ejecución a partir del estado final, como métrica reproducible en experimentos.
- Despliegue en equipos AMD de memoria unificada: los ficheros ROCmFP4 STRIX están ajustados para Strix Halo (gfx1151), lo que permite ejecutar el modelo de 9B en 5,1 GB de pesos en hardware integrado AMD.
- Clasificación con calibración en entornos con requisitos de licencia permisiva: al ser MIT y estar cuantizado, se puede integrar en productos propietarios sin restricciones de licencia del modelo base más allá de las del propio MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta métricas de fidelidad de cuantización frente al modelo BF16 (perplejidad 7,5591 en WikiText-2 test, 40 fragmentos de 512 tokens, con atención causal estándar sobre texto plano):

| Fichero | Tamano | PPL | KLD | Same top |
|---|---:|---:|---:|---:|
| elephant-1-Q8_0_ROCMFPX.gguf | 9,2 GB | 7,5678 | 0,0054 | 96,47% |
| elephant-1-Q6_K_ROCMFPX.gguf | 7,4 GB | 7,5805 | 0,0067 | 95,96% |
| elephant-1-Q4_0_ROCMFP4_STRIX.gguf | 5,1 GB | 7,7795 | 0,0478 | 88,63% |
| elephant-1-Q4_0_ROCMFP4_FAST.gguf | 4,8 GB | 7,8060 | 0,0496 | 88,54% |
| Q3_0_ROCMFPX (no publicado) | 4,9 GB | 7,9236 | 0,0750 | 86,74% |

El autor advierte que estas cifras miden cuánto altera cada fichero los pesos, no la precisión en tareas de decisión, que no se ha medido. Como referencia cualitativa, en el ejemplo de la model card (backend CPU, Q4_0 ROCmFP4 STRIX) el modelo devuelve `success` 0,020, `failure_mode` `grasp_slip` 0,996 y `progress` con "grasped the object" 0,719 y "lifted the object" 0,223.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,8 GB (Q4_0 FAST), 5,1 GB (Q4_0 STRIX), 7,4 GB (Q6_0) y 9,2 GB (Q8_0) solo para pesos; hay que añadir el espacio de contexto y el estado de decisión.
- GPU recomendadas: AMD con ROCm; el autor apunta a Strix Halo (gfx1151) para el fichero STRIX y a gfx1100 (RX 7900) como objetivo de compilación alternativo. El backend Vulkan es una opción de compilación (`-DGGML_VULKAN=ON`).
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más para los ficheros de 4 bits; los de 6 y 8 bits requieren 8-12 GB.
- Opciones de despliegue: únicamente el fork ROCmFPX de llama.cpp con la herramienta `llama-decide` (`build/bin/llama-decide -m <fichero> -ngl 999 -f request.json`). No es compatible con vLLM, TGI, Ollama ni llama.cpp upstream, ni con un servidor de chat convencional.
- Latencia y throughput: no disponibles. La model card solo indica que la verificación frente al runtime PyTorch de Base Labs dio probabilidades dentro de 0,004, y que la medición de calidad se hizo con el backend CPU del fork.
- Estado de validación: los ficheros no han sido probados en hardware AMD.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de modelos comparables de decisión en la información proporcionada. La comparación posible se limita a variantes del mismo modelo:

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| elephant-1-ROCmFPX Q4_0 STRIX (esta ficha) | 8,95B | No disponible | MIT | GGUF ROCmFP4, requiere fork ROCmFPX |
| elephant-1-ROCmFPX Q8_0 | 8,95B | No disponible | MIT | GGUF ROCmFPX, 9,2 GB |
| baselabs/elephant-1 (BF16 original) | 8,95B | No disponible | No disponible en esta ficha | Pesos Hugging Face, runtime PyTorch de Base Labs |
| Qwen3.5-9B (modelo de partida) | 9B | No disponible | No disponible en esta ficha | Pesos Hugging Face |

## Limitaciones y advertencias

- Los ficheros no han sido probados en hardware AMD; solo se ha validado la coincidencia de probabilidades con el runtime PyTorch de Base Labs en CPU.
- Requieren un fork concreto de llama.cpp (ROCmFPX `fb08d7c`) y la herramienta `llama-decide`; no funcionan con llama.cpp upstream ni con servidores de chat estándar.
- El fichero etiquetado `Q6_K_ROCMFPX` no es un Q6_K estándar de llama.cpp, sino el tipo ROCmFPX `Q6_0_ROCMFPX`; confundirlo provoca fallos de carga.
- No se ha medido la precisión en tareas de decisión de ninguna cuantización; las métricas publicadas (PPL, KLD, same top) evalúan solo la fidelidad de pesos con atención causal sobre texto plano, no el comportamiento con atención bidireccional por bloques.
- La cuantización de 4 bits reduce el "same top" al 88,5-88,6% frente al BF16, lo que puede alterar decisiones en casos límite; para aplicaciones sensibles se recomienda Q8_0 o Q6_0.
- Aviso del autor (13 de diciembre de 2026): los ficheros del repositorio se eliminarán en una o dos semanas; el repositorio y el README permanecerán como documentación.
- No es una versión oficial de Base Labs ni de Baseten; el crédito del modelo corresponde a Base Labs.
- Sesgos conocidos y comportamiento multilingüe: no disponibles.
- Riesgo de alucinación: no aplica en el mismo sentido que en un modelo generativo, pero las probabilidades pueden estar mal calibradas fuera de la distribución de estados vista en el post-entrenamiento; el autor ofrece `--debias` para mitigar el sesgo posicional de las etiquetas.
- Licencia MIT en esta cuantización; deben verificarse aparte las condiciones del modelo base baselabs/elephant-1 y de Qwen3.5-9B antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/elephant-1-ROCmFPX
- Modelo base: https://huggingface.co/baselabs/elephant-1
- Fork ROCmFPX (HarshaVardhan3002): https://github.com/HarshaVardhan3002/ROCmFPX
- Proyecto ROCmFPX (charlie12345): https://github.com/charlie12345/ROCmFPX
- Modelo relacionado del mismo autor (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
