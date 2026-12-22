# Harsha001/elephant-1-ROCmFPX

## Resumen

elephant-1-ROCmFPX es una cuantización en formato GGUF del modelo base `baselabs/elephant-1`, un modelo de decisión de 9B parámetros desarrollado por Base Labs (post-entrenado a partir de Qwen3.5-9B). A diferencia de un modelo conversacional al uso, su función es recibir un estado (texto o JSON) y un conjunto de preguntas, y devolver una probabilidad calibrada para cada opción de cada pregunta a partir de un único prefill compartido. La cuantización la publica el usuario Harsha001 y está orientada específicamente a GPUs AMD mediante el formato ROCmFPX, con recetas optimizadas para Strix Halo (`gfx1151`) y uso en `llama-decide` en lugar de un servidor de chat convencional.

El modelo pesa 8.953.803.264 parámetros en su checkpoint completo y el repositorio ocupa 26,5 GB, con cuatro variantes cuantizadas que van de 4,8 GB a 9,2 GB. La relevancia práctica radica en que permite ejecutar un modelo de decisión de 9B en hardware AMD de consumo o en APUs Strix Halo con pérdida de calidad medida y documentada (KLD y coincidencia de top-1 frente a BF16). El autor advirtió en diciembre de 2026 que los archivos se eliminarán en una o dos semanas, por lo que la disponibilidad futura de los pesos no está garantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (post-entrenado desde Qwen3.5-9B) con atención bidireccional por bloques en las capas de atención completa |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (la evaluación se realizó con fragmentos de 512 tokens) |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits), Q6_K_ROCMFPX (6 bits, pesos ROCmFPX Q6_0_ROCMFPX), Q4_0_ROCMFP4_STRIX (4 bits), Q4_0_ROCMFP4_FAST (4 bits) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (formato propietario ROCmFPX, requiere fork de llama.cpp) |
| Modelo base | baselabs/elephant-1 |
| Libreria | gguf |
| Pipeline | text-classification |
| Tamano del repositorio | 26,5 GB |
| Descargas / likes | 4.937 descargas, 1 like |

## Arquitectura y entrenamiento

El modelo base `baselabs/elephant-1` es un modelo de decisión de 9B parámetros post-entrenado a partir de Qwen3.5-9B. Su rasgo arquitectónico distintivo es el uso de atención bidireccional por bloques en las capas de atención completa, lo que permite evaluar un estado junto con todas las preguntas y opciones en un único prefill compartido, devolviendo probabilidades para cada opción. Los archivos GGUF incorporan los ajustes de decisión del checkpoint original (`qwen35.decision.*`: máscara bidireccional por bloques y las 256 etiquetas de respuesta), de modo que `llama-decide` no necesita archivos adicionales para funcionar.

El proceso de cuantización se documenta paso a paso: conversión HF a GGUF en BF16 con `convert_hf_to_gguf.py` del fork, generación de una importance matrix desde el modelo BF16 sobre un texto de calibración general (`calibration_datav3`) en fragmentos de 512 tokens, y cuantización con `llama-quantize --imatrix`, una ejecución por tipo. La referencia BF16 se ejecutó en GPU NVIDIA con kernels BF16 estándar, mientras que cada cuantización se evaluó con el backend CPU del fork, que ejecuta directamente los tipos ROCmFPX. Los archivos solo cargan en una build ROCmFPX de llama.cpp y, según el autor, no habían sido probados todavía en hardware AMD en el momento de publicar la model card.

## Capacidades

- Clasificación y decisión estructurada: devuelve probabilidades calibradas para preguntas de tipo `noul` (sí/no), `choice` (una opción entre varias con descripción) y `score` (niveles ordenados).
- Evaluación conjunta de múltiples preguntas sobre un mismo estado con un único prefill compartido.
- Acepta estados en texto plano o JSON, lo que permite integrarlo en pipelines que serializan observaciones, métricas y registros.
- Modo de de-sesgo (`--debias N`) que promedia sobre N desplazamientos cíclicos de las etiquetas de respuesta.
- Modo causal alternativo (`--causal`) para usar atención causal estándar en lugar de la máscara bidireccional entrenada.
- Verificación de paridad numérica frente al runtime PyTorch de Base Labs: probabilidades dentro de 0,004.
- No es un modelo conversacional: no está pensado para generación de texto libre, chat multi-turno ni tool calling.

## Casos de uso

- Evaluación de éxito en robótica: dado un estado con la tarea, las observaciones y la fuerza del gripper, el modelo devuelve P(éxito), la causa de fallo más probable y el nivel de progreso alcanzado. El ejemplo de la model card muestra `success` 0,020, `failure_mode` `grasp_slip` 0,996 y `progress` "grasped the object" con 0,719, lo que permite cerrar el bucle de control con señal calibrada.
- Enrutado y clasificación de tickets: con un estado que incluya el texto del ticket y metadatos, se formulan preguntas de tipo `choice` para asignar categoría y prioridad en una sola pasada, reduciendo el coste frente a múltiples llamadas a un LLM generativo.
- Control de calidad en pipelines de datos: preguntas de tipo `score` sobre un registro o una muestra permiten puntuar calidad en niveles ordenados y filtrar lotes antes de entrenamiento o publicación.
- Evaluación automática de agentes: dado el historial de acciones y observaciones de un agente, el modelo puntúa si completó la tarea, qué fallo ocurrió y en qué fase se quedó, útil para benchmarks internos y anotación asistida.
- Moderación y política de contenido: preguntas `noul` sobre un estado textual permiten obtener probabilidades de incumplimiento calibradas, aprovechables como umbral configurable en lugar de una respuesta binaria rígida.
- Triage en sistemas de decisión en producción: al devolver distribuciones de probabilidad en lugar de etiquetas duras, el modelo se integra en lógicas de abstención o escalado cuando la confianza es baja, algo que un clasificador de softmax convencional no expone con la misma granularidad.
- Investigación en calibración: el formato de preguntas y opciones, junto con `--debias` y `--causal`, lo hace adecuado para estudiar sesgos de etiqueta y efectos de la máscara bidireccional en tareas de decisión.

## Benchmarks y rendimiento

Calidad de cuantización medida frente al modelo BF16 (perplejidad 7,5591) en WikiText-2 test, 40 fragmentos de 512 tokens. KLD es la divergencia KL media de la distribución del siguiente token respecto a BF16 (menor es mejor) y "Same top" es la frecuencia con la que la cuantización elige el mismo siguiente token que BF16.

| Archivo | Tamano | PPL | KLD | Same top | Notas |
|---|---:|---:|---:|---:|---|
| `elephant-1-Q8_0_ROCMFPX.gguf` | 9,2 GB | 7,5678 | 0,0054 | 96,47% | 8 bits, el más cercano a BF16 |
| `elephant-1-Q6_K_ROCMFPX.gguf` | 7,4 GB | 7,5805 | 0,0067 | 95,96% | 6 bits, casi tan cercano como el de 8 bits |
| `elephant-1-Q4_0_ROCMFP4_STRIX.gguf` | 5,1 GB | 7,7795 | 0,0478 | 88,63% | Recomendado; receta 4 bits para Strix Halo (`gfx1151`) |
| `elephant-1-Q4_0_ROCMFP4_FAST.gguf` | 4,8 GB | 7,8060 | 0,0496 | 88,54% | El más pequeño; 4 bits orientado a velocidad (una escala por bloque) |

No publicado: `Q3_0_ROCMFPX` (4,9 GB, PPL 7,9236, KLD 0,0750, same top 86,74%), descartado por ser mayor que `Q4_0_ROCMFP4_FAST` y más lejano a BF16. El autor indica explícitamente que estas métricas miden cuánto altera cada archivo los pesos y no la precisión en tareas de decisión, que no se midió. No se han publicado resultados de benchmarks de decisión (exactitud, F1, calibración ECE) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo más un margen para el contexto y buffers. Entre 5 y 6 GB para las variantes 4 bits, 7,5-8 GB para la de 6 bits y 9,5-10 GB para la de 8 bits.
- GPUs recomendadas: el formato está orientado a AMD. La receta `STRIX` está ajustada para `gfx1151` (AMD Strix Halo) y la model card menciona `gfx1100` (RX 7900) como objetivo de compilación con `-DAMDGPU_TARGETS`. También se documenta compilación con backend Vulkan.
- Cabe en GPU de consumo: sí, las variantes 4 bits caben en GPUs con 8 GB o más de VRAM; la de 8 bits requiere entorno de 12 GB o más.
- Opciones de despliegue: exclusivamente `llama-decide` del fork HV3002/ROCmFPX de llama.cpp. Compilación con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151` y ejecución con `build/bin/llama-decide -m <archivo>.gguf -ngl 999 -f request.json`. No es compatible con servidores de chat estándar ni con builds stock de llama.cpp, vLLM, TGI u Ollama, porque los tipos ROCmFPX no existen en upstream.
- Latencia y throughput: no disponible. La model card solo menciona, como referencia ajena a este modelo, unos 21 tokens por segundo para DeepSeek-V4.1-Flash-1214 en un Strix Halo de 128 GB.

## Comparativa con modelos similares

No se han publicado comparativas con modelos equiparables en la información disponible. Como referencia estructural, el propio modelo base `baselabs/elephant-1` en BF16 sería la alternativa directa (misma arquitectura y licencia, mayor precisión, sin necesidad de fork), pero no hay datos de rendimiento comparativo publicados. Tampoco hay datos frente a clasificadores estándar o modelos de decisión de otros autores.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elephant-1-ROCmFPX (4 bits) | 8,95B | No disponible | GGUF ROCmFPX | MIT | Repo activo, borrado anunciado |
| baselabs/elephant-1 (BF16) | 8,95B | No disponible | PyTorch/safetensors | MIT | Repo del autor original |
| Modelos comparables de decisión | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo conversacional: usarlo en un servidor de chat estándar no es la forma prevista y probablemente produzca resultados sin sentido.
- Los archivos solo cargan en una build ROCmFPX de llama.cpp; requieren el fork HV3002/ROCmFPX y `llama-decide`.
- El autor indica que los archivos no habían sido probados en hardware AMD en el momento de publicar la model card; la evaluación de calidad se hizo con el backend CPU del fork.
- La precisión en tareas de decisión no se midió; las métricas publicadas (PPL, KLD, same top) solo reflejan la fidelidad de los pesos frente a BF16.
- El autor anunció el 13 de diciembre de 2026 que los archivos se eliminarán en una o dos semanas para dejar espacio a modelos más nuevos; el repositorio y el README permanecerán como documentación.
- No es una release oficial de Base Labs ni de Baseten; el crédito del modelo corresponde a Base Labs.
- La licencia MIT del repositorio de cuantización no sustituye a las condiciones del modelo base; conviene verificar la licencia de `baselabs/elephant-1` antes de uso comercial.
- No hay información sobre sesgos, idiomas soportados ni longitud de contexto máxima; la evaluación se hizo con fragmentos de 512 tokens.
- El nombre `Q6_K_ROCMFPX` es una convención para que Hugging Face lo liste como cuantización de 6 bits; los pesos son del tipo ROCmFPX `Q6_0_ROCMFPX`, no un `Q6_K` estándar de llama.cpp.
- Riesgo de alucinación y calibración en dominios alejados de los datos de entrenamiento: no disponible en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/elephant-1-ROCmFPX
- Modelo base: https://huggingface.co/baselabs/elephant-1
- Fork ROCmFPX con `llama-decide`: https://github.com/HV3002/ROCmFPX
- Proyecto ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Modelo relacionado del mismo autor (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
