# Harsha001/elephant-1-ROCmFPX

## Resumen
`Harsha001/elephant-1-ROCmFPX` es una cuantización en GGUF del modelo `baselabs/elephant-1`, un modelo de decisión de 9B parámetros desarrollado por Base Labs (post-entrenado desde Qwen3.5-9B). A diferencia de un LLM conversacional, el modelo recibe un estado (texto o JSON) y un conjunto de preguntas, y devuelve una distribución de probabilidad sobre cada opción de cada pregunta a partir de un único prefill compartido.

La relevancia de esta publicación reside en su formato: cuantizaciones ROCmFPX (ROCmFP4 y ROCmFPX) diseñadas específicamente para GPUs AMD, con especial atención al chip Strix Halo (`gfx1151`). El autor publica métricas de degradación frente al modelo BF16 (perplejidad, divergencia KL y coincidencia de top-1) para cada archivo, lo que permite elegir el compromiso entre tamaño y fidelidad.

Es importante señalar que estos archivos no se ejecutan en un servidor de chat convencional: requieren `llama-decide`, una herramienta del fork HV3002/ROCmFPX de llama.cpp, y el autor advierte de que no se han probado todavía en hardware AMD real. Además, el 13 de diciembre de 2026 el autor anunció que los archivos del repositorio se eliminarán en una o dos semanas, aunque el README permanecerá como documentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5-9B, con atención bidireccional por bloques en las capas de atención completa y 256 etiquetas de respuesta |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits), Q6_0_ROCMFPX (6 bits, etiquetado como Q6_K en el nombre), Q4_0_ROCMFP4_STRIX (4 bits, recomendado), Q4_0_ROCMFP4_FAST (4 bits, velocidad); Q3_0_ROCMFPX no publicado |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (ROCmFPX, requiere fork de llama.cpp) |

## Arquitectura y entrenamiento
El modelo base es `baselabs/elephant-1`, un modelo de decisión de 9B parámetros post-entrenado a partir de Qwen3.5-9B. Su rasgo arquitectónico distintivo es la atención bidireccional por bloques en las capas de atención completa, junto con una cabeza de 256 etiquetas de respuesta que permite puntuar de forma conjunta todas las opciones de todas las preguntas en un solo prefill. Los archivos GGUF conservan la configuración de decisión del checkpoint original (`qwen35.decision.*`), de modo que `llama-decide` no necesita archivos adicionales.

El proceso de cuantización documentado por el autor consta de cuatro pasos: conversión a BF16 con `convert_hf_to_gguf.py` desde el fork (que además escribe los ajustes de decisión), cálculo de una importance matrix con el modelo BF16 sobre texto de calibración general (`calibration_datav3`, fragmentos de 512 tokens), cuantización con `llama-quantize --imatrix` para cada tipo sobre ROCmFPX `fb08d7c` fusionado con llama.cpp upstream, y evaluación de calidad comparando cada cuantización frente a la referencia BF16. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades
- Clasificación y decisión estructurada: devuelve probabilidades calibradas para preguntas de tipo `noul` (sí/no), `choice` (una entre opciones nombradas con descripción) y `score` (niveles ordenados).
- Evaluación conjunta de múltiples preguntas sobre un mismo estado en un único prefill compartido.
- Acepta estados en texto libre o JSON estructurado, lo que facilita integrarlo en bucles de agentes y sistemas de robótica.
- Modo de debiasing opcional (`--debias N`) que promedia sobre N desplazamientos cíclicos de las etiquetas de respuesta.
- Modo causal opcional (`--causal`) para usar atención causal estándar en lugar de la máscara bidireccional por bloques entrenada.
- Verificación de paridad: `llama-decide` se comprobó contra el runtime PyTorch de Base Labs con diferencias de probabilidad inferiores a 0,004.
- No se documentan capacidades de generación libre de texto, tool calling, visión, audio ni modo de razonamiento extendido.

## Casos de uso
- Evaluación de éxito en robótica: el ejemplo de la model card muestra un estado con la tarea, las observaciones y la fuerza del gripper, y el modelo devuelve `success` 0,020, `failure_mode` `grasp_slip` 0,996 y `progress` con "grasped the object" al 0,719. Es adecuado porque puntúa varias preguntas relacionadas de forma coherente en un solo prefill.
- Clasificación de modos de fallo en pipelines industriales: definiendo criterios `choice` con descripciones, el modelo asigna probabilidades a cada causa raíz, lo que permite umbralizar y activar alertas.
- Puntuación de progreso en tareas multi-paso: con preguntas de tipo `score` y niveles ordenados, se obtiene una distribución sobre el grado de avance, útil para recompensas densas en RL o para monitorización.
- Filtrado y enrutado en agentes: usar preguntas `noul` para decidir si una observación requiere intervención humana o si una herramienta debe invocarse, aprovechando la calibración de probabilidades.
- Anotación y control de calidad de datos: clasificar pares estado-pregunta con etiquetas predefinidas y usar la probabilidad como medida de confianza para descartar casos ambiguos.
- Despliegue en hardware AMD de gama consumer: la variante `Q4_0_ROCMFP4_STRIX` (5,1 GB) está ajustada para Strix Halo (`gfx1151`) y permite ejecutar el modelo en equipos con memoria unificada, con la salvedad de que el autor no lo ha probado aún en GPU AMD real.
- Evaluación de políticas en simulación: integrar el modelo como crítico o evaluador dentro de un bucle de simulación, dado que el formato de petición JSON es sencillo de generar programáticamente.

## Benchmarks y rendimiento
Métricas de cuantización frente al modelo BF16 (perplejidad 7,5591) sobre WikiText-2 test, 40 fragmentos de 512 tokens. KLD es la divergencia KL media de la distribución del siguiente token respecto a BF16 (menor es mejor); "Same top" indica la frecuencia con la que la cuantización elige el mismo siguiente token que BF16. El autor advierte de que estas cifras miden la alteración de pesos, no la precisión en decisiones, que no se midió.

| Archivo | Tamano | PPL | KLD | Same top | Notas |
|---|---:|---:|---:|---:|---|
| `elephant-1-Q8_0_ROCMFPX.gguf` | 9,2 GB | 7,5678 | 0,0054 | 96,47% | 8 bits, el más cercano a BF16 |
| `elephant-1-Q6_K_ROCMFPX.gguf` | 7,4 GB | 7,5805 | 0,0067 | 95,96% | 6 bits, casi tan fiel como 8 bits |
| `elephant-1-Q4_0_ROCMFP4_STRIX.gguf` | 5,1 GB | 7,7795 | 0,0478 | 88,63% | Recomendado, ajustado para `gfx1151` |
| `elephant-1-Q4_0_ROCMFP4_FAST.gguf` | 4,8 GB | 7,8060 | 0,0496 | 88,54% | El más pequeño, una escala por bloque |
| `Q3_0_ROCMFPX` (no publicado) | 4,9 GB | 7,9236 | 0,0750 | 86,74% | Descartado: mayor que FAST y menos fiel |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 9,2 GB con Q8_0, 7,4 GB con Q6_0, 5,1 GB con Q4_0_STRIX y 4,8 GB con Q4_0_FAST, más el overhead de contexto y del backend.
- GPU objetivo: AMD con ROCm, con compilación específica para `gfx1151` (Strix Halo) o `gfx1100` (RX 7900). El autor indica que los archivos solo cargan en una build ROCmFPX de llama.cpp y que no se han probado en hardware AMD.
- Compilación alternativa con Vulkan (`-DGGML_VULKAN=ON`) o HIP (`-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`).
- Cabe en GPUs consumer con al menos 6-8 GB de VRAM en las variantes de 4 bits; las de 6 y 8 bits requieren aproximadamente 8-10 GB.
- Despliegue: `llama-decide` del fork HV3002/ROCmFPX. No es compatible con servidores de chat estándar (vLLM, TGI, Ollama) según la documentación del autor.
- Latencia y throughput: no disponibles. El ejemplo de la model card se ejecutó con backend CPU y no se reportan tiempos.

## Comparativa con modelos similares
No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. A continuación se comparan únicamente características verificables frente a otras cuantizaciones del mismo modelo base y frente al checkpoint original:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `baselabs/elephant-1` (BF16) | 8,95B | No disponible | PyTorch / safetensors | MIT | Hugging Face |
| `elephant-1-Q8_0_ROCMFPX` | 8,95B | No disponible | GGUF ROCmFPX | MIT | Este repo (borrado anunciado) |
| `elephant-1-Q4_0_ROCMFP4_STRIX` | 8,95B | No disponible | GGUF ROCmFPX | MIT | Este repo (borrado anunciado) |
| `elephant-1-Q4_0_ROCMFP4_FAST` | 8,95B | No disponible | GGUF ROCmFPX | MIT | Este repo (borrado anunciado) |

No se conocen alternativas de la misma categoría (modelos de decisión de 9B) con datos comparables en la información disponible.

## Limitaciones y advertencias
- Los archivos no se han probado en hardware AMD; el autor lo declara explícitamente.
- Requieren una build específica de llama.cpp (fork ROCmFPX) y la herramienta `llama-decide`; no funcionan en servidores de chat convencionales.
- El repositorio no es una release oficial de Base Labs ni de Baseten; todo el crédito del modelo corresponde a Base Labs.
- El autor anunció el 13 de diciembre de 2026 que los archivos se eliminarán en una o dos semanas; el README permanecerá como documentación.
- Las métricas publicadas miden fidelidad de pesos (PPL, KLD, same top) sobre texto plano con atención causal estándar, no precisión en tareas de decisión, que no se evaluó.
- El archivo etiquetado como `Q6_K` contiene en realidad pesos `Q6_0_ROCMFPX`, no un `Q6_K` estándar de llama.cpp.
- No se documentan sesgos conocidos, cobertura de idiomas ni riesgo de alucinación específicos.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base `baselabs/elephant-1` antes de producción.
- El contexto máximo no está documentado, lo que limita el dimensionamiento de despliegues con estados largos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Harsha001/elephant-1-ROCmFPX
- Modelo base: https://huggingface.co/baselabs/elephant-1
- Fork ROCmFPX con `llama-decide`: https://github.com/HV3002/ROCmFPX
- Proyecto ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Modelo relacionado del mismo autor: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
