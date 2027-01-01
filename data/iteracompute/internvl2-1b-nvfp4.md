# IteraCompute/InternVL2-1B-NVFP4

## Resumen
InternVL2-1B-NVFP4 es una version cuantizada en NVFP4 del modelo de vision y lenguaje InternVL2-1B de OpenGVLab, publicada por IteraCompute. El modelo original es un VLM de 1.000 millones de parametros orientado a tareas de image-text-to-text, y esta variante aplica una cuantizacion weight-only en formato `compressed-tensors` NVFP4 (W4A16) disenada para reducir la huella de memoria en hardware de borde.

La cuantizacion comprime los pesos de 1,75 GiB a 1,27 GiB (-27,4%), manteniendo en BF16/FP32 las capas sensibles: el encoder de vision InternViT (`vision_model.*`), el conector vision-lenguaje (`mlp1.*`), los embeddings, el `lm_head` y las normalizaciones. Segun la model card, 1,08 GiB de modulos permanecen en precision nativa y 168 matrices lineales se cuantizan a FP4 con un SQNR medio de 20,500 dB.

Su relevancia radica en que permite ejecutar un VLM multimodal en una unica GPU de borde de 2-4 GB o incluso en un portatil, con una licencia MIT heredada del modelo base. La informacion publicada no incluye evaluacion de precision a nivel de tarea, solo verificacion de reconstruccion de pesos e integridad estructural.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | InternVLChatModel (transformer multimodal con encoder de vision InternViT y conector MLP) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado en la ficha) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (W4A16) mediante `compressed-tensors`; pesos sensibles en BF16/FP32 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (1 shard); cuantizacion `compressed-tensors` compatible con vLLM |

## Arquitectura y entrenamiento
El modelo base `OpenGVLab/InternVL2-1B` sigue la arquitectura InternVLChatModel, que combina un encoder de vision InternViT con un conector MLP (`mlp1.*`) que proyecta las representaciones visuales al espacio del modelo de lenguaje. La variante NVFP4 de IteraCompute no reentrena el modelo: aplica una cuantizacion post-entrenamiento, weight-only, sobre las matrices lineales del modelo de lenguaje, preservando en precision nativa BF16/FP32 el encoder de vision, el conector, los embeddings, el `lm_head` y las normas.

La cuantizacion afecta a 168 matrices lineales, empaquetadas en FP4 (0,19 GiB), con un SQNR medio de reconstruccion de pesos de 20,500 dB (minimo 20,40 dB, RMSE equivalente de 9,44%). El proceso se verifico mediante comprobacion de formas de tensores de escala, ausencia de valores NaN/Inf y sumas SHA256. No se proporciona informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo RLHF o DPO. Tampoco se detalla si el modelo original fue afinado con instrucciones mas alla de la arquitectura indicada.

## Capacidades
- Generacion de texto condicionada a imagen (image-text-to-text) y conversacion multimodal.
- Extraccion de caracteristicas (`feature-extraction`) por su superficie de encoder.
- Descripcion de imagenes y respuesta a preguntas visuales (VQA) en ingles y chino.
- Conversacion multi-turno con contexto visual.
- Ejecucion compatible con vLLM mediante el formato `compressed-tensors`.
- No se documentan capacidades de tool calling, funcionamiento como agente, razonamiento multi-paso, audio ni modo de pensamiento en la informacion disponible.

## Casos de uso
- Asistente de escritorio con vision: ejecutar un VLM local en un portatil o mini-PC con GPU de 2-4 GB para describir imagenes, capturas de pantalla o documentos escaneados sin depender de la nube.
- Clasificacion y descripcion de imagenes en el borde: usar el encoder InternViT para extraer representaciones visuales y generar etiquetas o resumenes en dispositivos con recursos limitados.
- Accesibilidad: generar descripciones en tiempo real de imagenes para usuarios con discapacidad visual en aplicaciones de escritorio o moviles con GPU integrada.
- Procesamiento de documentos escaneados: responder preguntas sobre formularios o recibos y extraer texto conversacionalmente en ingles o chino.
- Prototipado rapido de aplicaciones multimodales: integrar el modelo en demos o pruebas de concepto con vLLM gracias a la reduccion de VRAM.
- Moderacion o analisis visual automatizado: revisar imagenes en pipelines offline con requisitos de privacidad, manteniendo los datos en local.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que no se declara ningun resultado de precision a nivel de tarea y que la verificacion se limita al SQNR de reconstruccion de pesos, la integridad estructural y la ausencia de NaN/Inf. Se recomienda ejecutar evaluacion downstream en el hardware objetivo antes de desplegar en produccion. En cuanto a metricas de cuantizacion, se reporta un SQNR medio de 20,500 dB (minimo 20,40 dB) sobre 168 matrices lineales cuantizadas.

## Requisitos de hardware
- VRAM estimada: aproximadamente 1,27 GiB de pesos en NVFP4 mas el resto de modulos en BF16 (1,08 GiB), por lo que el modelo cabe con margen en una GPU de 2-4 GB, segun la model card.
- GPU recomendadas: GPU de borde de 2-4 GB o portatil equipado con GPU integrada o dedicada. No se enumeran modelos concretos como A100, H100 o RTX 4090 en la informacion disponible.
- Compatibilidad con consumer GPU: si, disenado para una unica GPU de 2-4 GB.
- Opciones de despliegue: vLLM (formato `compressed-tensors`), `transformers` con codigo personalizado (`custom_code`). No se documentan otros motores como llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/InternVL2-1B-NVFP4 | No disponible (base 1B) | No disponible | NVFP4 (compressed-tensors) | MIT | Hugging Face (0 descargas, 0 likes) |
| OpenGVLab/InternVL2-1B | 1B (segun nombre) | No disponible | BF16 nativo | MIT | Hugging Face (modelo base, 764K+ descargas) |
| IteraCompute/InternVL2-1B-MXFP4 | No disponible (base 1B) | No disponible | MXFP4 | MIT | Hugging Face (variante mencionada en la model card) |

No se dispone de datos de rendimiento comparativo entre variantes ni de otros modelos multimodales de 1B en la informacion proporcionada.

## Limitaciones y advertencias
- No hay evaluacion de precision task-level: la cuantizacion solo se valido por SQNR de reconstruccion y comprobaciones estructurales; debe validarse en tareas reales antes de produccion.
- Riesgo de alucinacion: como todo VLM de 1B, puede generar descripciones o respuestas incorrectas; no se han publicado evaluaciones de fiabilidad.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Contexto maximo no disponible, lo que dificulta planificar conversaciones o documentos extensos.
- Riesgo de dependencia de hardware con soporte FP4: la ejecucion eficiente requiere GPUs compatibles con NVFP4; en otro hardware la cuantizacion puede no ofrecer ventaja o no ser ejecutable con vLLM.
- Licencia MIT heredada del modelo base, sin restricciones conocidas para uso comercial; no obstante, el modelo solo se ha verificado la integridad de pesos (SHA256), sin garantias adicionales.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2027-01-01; no hay historial de uso comunitario ni soporte documentado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/IteraCompute/InternVL2-1B-NVFP4
- Modelo base: https://huggingface.co/OpenGVLab/InternVL2-1B
- Variante MXFP4: https://huggingface.co/IteraCompute/InternVL2-1B-MXFP4
- Hub de IteraCompute: https://huggingface.co/IteraCompute
- Plataforma API de IteraCompute: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- Documentacion de la API: https://iteracompute.com/docs.html
- Enrutado automatico: https://iteracompute.com/auto/
- Precios: https://iteracompute.com/pricing/
- IteraBot Desktop: https://iteracompute.com/harness/
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
- Repositorio de releases de IteraBot: https://github.com/IteraCompute/IteraBot-Releases
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Revision fijada del modelo base: 0d75ccd166b1d0b79446ae6c5d1a4a667f1e6187
