# Harsha001/elephant-1-ROCmFPX

## Resumen

elephant-1-ROCmFPX es una cuantización del modelo de decisión elephant-1 de Base Labs, un modelo de 9B parámetros post-entrenado a partir de Qwen3.5-9B. A diferencia de un LLM conversacional convencional, elephant-1 recibe un estado (texto o JSON) y un conjunto de preguntas estructuradas, y devuelve una probabilidad calibrada para cada opción de cada pregunta a partir de un único prefill compartido. El resultado es un modelo de clasificación y calibración orientado a decisiones, no a generación libre de texto.

Esta versión concreta, publicada por el usuario Harsha001, aplica los formatos de cuantización ROCmFPX desarrollados para GPUs AMD (en particular Strix Halo, `gfx1151`) sobre el checkpoint original. Incluye cuatro archivos GGUF de 4, 6 y 8 bits, con métricas de perplejidad y divergencia KL medidas frente al modelo BF16 de referencia. Los archivos solo cargan en una build ROCmFPX de llama.cpp y requieren la herramienta `llama-decide` en lugar de un servidor de chat convencional.

La relevancia de esta ficha es doble: por un lado documenta un caso poco habitual de modelo de decisión con atención bidireccional por bloques y 256 etiquetas de respuesta; por otro, expone el estado incipiente del ecosistema ROCmFPX, cuyos archivos aún no han sido probados en hardware AMD real según el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-9B, con atención bidireccional por bloques en las capas de atención completa y 256 etiquetas de respuesta (decision model) |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits), Q6_0_ROCMFPX (6 bits, empaquetado como Q6_K), Q4_0_ROCMFP4_STRIX (4 bits), Q4_0_ROCMFP4_FAST (4 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (ROCmFPX), requiere build ROCmFPX de llama.cpp |
| Modelo base | baselabs/elephant-1 |
| Tamano del repo | 26,5 GB |
| Pipeline | text-classification |
| Herramienta de inferencia | llama-decide (fork ROCmFPX de llama.cpp) |

## Arquitectura y entrenamiento

El modelo base elephant-1 es un transformer de 9B parámetros post-entrenado desde Qwen3.5-9B por Base Labs. Su rasgo diferencial es que abandona la generación autoregresiva clásica en favor de un esquema de decisión: dado un estado y una batería de preguntas con criterios definidos, el modelo produce una distribución de probabilidad sobre las opciones de cada pregunta en un solo prefill compartido. Para ello emplea atención bidireccional por bloques en las capas de atención completa y un vocabulario de 256 etiquetas de respuesta, configuración que se conserva en los archivos GGUF bajo el prefijo `qwen35.decision.*`.

El proceso de cuantización documentado por el autor consta de cuatro pasos: conversión a GGUF BF16 con el script del fork (que escribe también los ajustes de decisión), cálculo de una importance matrix sobre el modelo BF16 en GPU usando el corpus de calibración `calibration_datav3` en fragmentos de 512 tokens, cuantización con `llama-quantize --imatrix` una ejecución por tipo, y evaluación de calidad. La referencia BF16 se ejecutó en GPU NVIDIA con kernels BF16 estándar, mientras que cada cuantización se puntuó con el backend CPU del fork, que ejecuta los tipos ROCmFPX de forma nativa. No se especifican el número de tokens de entrenamiento ni la composición del dataset del modelo base, ni si hubo RLHF o DPO.

## Capacidades

- Clasificación y calibración de decisiones: devuelve probabilidades para cada opción de cada pregunta formulada sobre un estado dado.
- Preguntas de tipo `noul` (sí/no), con probabilidad de respuesta afirmativa.
- Preguntas de tipo `choice` (una entre varias opciones nombradas con descripción), con distribución de probabilidades sobre las opciones.
- Preguntas de tipo `score` (niveles ordenados de menor a mayor), con nivel más probable y distribución completa.
- Procesamiento de estados en texto libre o JSON estructurado.
- Soporte de múltiples preguntas simultáneas sobre un mismo estado con un único prefill compartido.
- Modo `--debias N`: promedia sobre N desplazamientos cíclicos de las etiquetas de respuesta para reducir sesgo posicional.
- Modo `--causal`: permite usar atención causal estándar en lugar de la máscara bidireccional por bloques entrenada.
- Evaluación de trayectorias de robótica y agentes: el ejemplo de la model card demuestra su uso para juzgar éxito, modo de fallo y progreso de una tarea de manipulación.
- No es un modelo conversacional: no está pensado para generación de texto libre, código ni diálogo multi-turno.

## Casos de uso

- Evaluación automática de trayectorias de robótica: dado un registro de observaciones y el estado final de una tarea de manipulación, el modelo devuelve la probabilidad de éxito, el modo de fallo más probable y el nivel de progreso alcanzado, como se muestra en el ejemplo de la model card con la taza roja.
- Etiquetado y calibración de datos de preferencias: usar preguntas de tipo `choice` para asignar categorías con probabilidad asociada a grandes volúmenes de estados, aprovechando el prefill compartido para reducir coste frente a evaluaciones independientes.
- Monitorización de agentes autónomos en producción: formular preguntas de tipo `noul` sobre si una acción cumplió la política, si hubo colisión o si se manipuló el objeto correcto, y usar las probabilidades como señal de alerta.
- Clasificación de texto con calibración explícita: cualquier tarea de clasificación donde se necesite una distribución de probabilidad sobre clases definidas por el usuario en lugar de una etiqueta dura, por ejemplo triaje de incidencias o categorización de tickets.
- Control de calidad en pipelines de datos: puntuar con `score` el grado de cumplimiento de criterios ordenados (por ejemplo, calidad de una respuesta en niveles) y filtrar por umbral de probabilidad.
- Investigación en modelos de decisión: servir como referencia cuantizada para estudiar el efecto de la cuantización sobre la calibración de probabilidades en modelos con atención bidireccional, comparando los archivos de 4, 6 y 8 bits.
- Despliegue en hardware AMD de gama integrada: el archivo Q4_0_ROCMFP4_STRIX (5,1 GB) está ajustado para Strix Halo (`gfx1151`), lo que permite ejecutar el modelo en un APU con memoria unificada sin GPU discreta.

## Benchmarks y rendimiento

Métricas de calidad de cuantización medidas frente al modelo BF16 (perplejidad 7,5591) sobre WikiText-2 test, 40 fragmentos de 512 tokens. KLD es la divergencia KL media de la distribución del siguiente token respecto a BF16 (menor es mejor); "same top" es la frecuencia con la que la cuantización elige el mismo siguiente token que BF16.

| Archivo | Tamano | PPL | KLD | Same top |
|---|---:|---:|---:|---:|
| `elephant-1-Q8_0_ROCMFPX.gguf` | 9,2 GB | 7,5678 | 0,0054 | 96,47% |
| `elephant-1-Q6_K_ROCMFPX.gguf` | 7,4 GB | 7,5805 | 0,0067 | 95,96% |
| `elephant-1-Q4_0_ROCMFP4_STRIX.gguf` | 5,1 GB | 7,7795 | 0,0478 | 88,63% |
| `elephant-1-Q4_0_ROCMFP4_FAST.gguf` | 4,8 GB | 7,8060 | 0,0496 | 88,54% |
| `Q3_0_ROCMFPX` (no publicado) | 4,9 GB | 7,9236 | 0,0750 | 86,74% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica explícitamente que la precisión de decisión no fue medida y que estas cifras reflejan únicamente el cambio en los pesos, no el rendimiento en la tarea de decisión.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,2 GB para Q8_0, 7,4 GB para Q6_0, 5,1 GB para Q4_0_STRIX y 4,8 GB para Q4_0_FAST, más overhead del contexto y del backend.
- GPU recomendadas: el autor apunta a AMD Strix Halo (`gfx1151`) como objetivo principal del archivo STRIX; la build admite también `gfx1100` (RX 7900) mediante `-DAMDGPU_TARGETS`. Se puede compilar con backend Vulkan (`-DGGML_VULKAN=ON`) o HIP.
- Cabe en GPU de consumo: los archivos de 4 bits (4,8-5,1 GB) caben en GPUs con 8 GB o más; el de 8 bits requiere al menos 12 GB.
- Opciones de despliegue: exclusivamente `llama-decide` compilado desde el fork ROCmFPX de llama.cpp. No es compatible con vLLM, TGI, Ollama ni servidores de chat estándar de llama.cpp.
- Estado de validación: el autor advierte que los archivos no han sido probados en hardware AMD real. La verificación se hizo con el backend CPU del fork, comparando contra el runtime PyTorch de Base Labs con diferencias de probabilidad inferiores a 0,004.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| elephant-1-ROCmFPX (esta ficha) | 8,95B | no disponible | GGUF ROCmFPX | MIT | Decisión y clasificación calibrada, cuantizado para AMD |
| baselabs/elephant-1 (BF16 original) | 8,95B | no disponible | safetensors | MIT | Decisión y clasificación calibrada, runtime PyTorch propio |
| Qwen3.5-9B | 9B (aproximado) | no disponible | safetensors, GGUF | no disponible en la información | LLM generativo base del que deriva elephant-1 |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento en tareas.

## Limitaciones y advertencias

- No es un modelo conversacional: usarlo con un servidor de chat convencional no es la forma prevista de emplearlo y producirá resultados sin sentido.
- Solo carga en una build ROCmFPX de llama.cpp; no funciona con llama.cpp estándar, Ollama, vLLM ni TGI.
- Los archivos no han sido probados en hardware AMD real según el autor; el comportamiento en GPU puede diferir del medido en CPU.
- No se ha medido la precisión de decisión de ninguna cuantización; las métricas publicadas son de perplejidad y divergencia KL sobre texto plano con atención causal, no sobre la tarea real.
- El archivo de 8 bits no es tan fiel al BF16 como un Q8_0 estándar: las escalas de bloque ROCmFPX tienen un paso mínimo fijo, por lo que los bloques de pesos pequeños conservan menos de 8 bits efectivos (referencia a ROCmFPX#118).
- El archivo Q6_K_ROCMFPX no es un Q6_K estándar de llama.cpp, sino un Q6_0_ROCMFPX renombrado para que Hugging Face lo liste como 6 bits; requiere el mismo fork.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo de probabilidades, el riesgo se manifiesta como calibración incorrecta más que como texto inventado.
- Idiomas soportados no especificados; el modelo base deriva de Qwen3.5-9B, pero no se confirma cobertura multilingüe.
- No es una release oficial de Base Labs ni de Baseten; el crédito del modelo corresponde a Base Labs.
- Licencia MIT, sin restricciones conocidas para uso comercial, si bien conviene verificar la licencia del modelo base y de los componentes derivados de Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harsha001/elephant-1-ROCmFPX
- Modelo base: https://huggingface.co/baselabs/elephant-1
- Repositorio ROCmFPX del autor: https://github.com/HarshaVardhan3002/ROCmFPX
- Repositorio ROCmFPX original: https://github.com/charlie12345/ROCmFPX
- Issue sobre precisión del 8 bits: https://github.com/charlie12345/ROCmFPX/issues/118
