# hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4 es un checkpoint cuantizado en NVFP4 del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek AI, publicado por el usuario hletrd (con la model card procedente del proyecto Xylolabs). Además de la cuantización a 4 bits (expertos enrutados en bloque de 16 NVFP4, tablas Engram en MXFP4 y proyecciones densas, capas MTP y codificador de visión en precisión original), el modelo ha sido sometido a un proceso de «abliteration» mediante ortogonalización direccional en las capas L8–L39 para eliminar los mecanismos de rechazo aprendidos.

El modelo base es un modelo multimodal de tipo texto-imagen-a-texto (pipeline `image-text-to-text`) de la familia DeepSeek V4.1, una arquitectura Transformer con mezcla de expertos (MoE), capas de predicción multi-token (MTP) y tablas Engram. El pack ocupa 428,99 GB repartidos en 48 shards, lo que indica un modelo de escala muy grande (el número exacto de parámetros totales y activos no está disponible en la información proporcionada).

Su relevancia actual radica en que permite ejecutar un modelo de la clase V4.1 en GPU NVIDIA Blackwell con CUDA y vLLM 0.35.0 usando cuantización FP4/FP8, y a la vez ofrecer un comportamiento sin rechazos (HarmBench 0,5%), algo que interesa a desarrolladores que necesitan modelos sin filtros para investigación, generación creativa o análisis de contenidos sensibles bajo responsabilidad del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), capas MTP y tablas Engram; incluye codificador de visión |
| Parametros totales | no disponible (el recuento de parámetros no está verificado; no se debe inferir el tamaño de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, bloque de 16), MXFP4 (tablas Engram), FP8 y precisión original en proyecciones densas, capas MTP y codificador de visión |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (428,99 GB en 48 shards) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es una evolución de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017, con una arquitectura de mezcla de expertos en la que los expertos enrutados se cuantizan a NVFP4 (bloque de 16), las tablas Engram a MXFP4 y las proyecciones densas, las capas MTP y el codificador de visión se conservan en la precisión original del checkpoint. El pipeline es `image-text-to-text`, por lo que el modelo admite entradas de imagen junto con texto. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO.

La modificación aplicada por el autor es un proceso de abliteration mediante ortogonalización direccional en las capas L8–L39 (rango 10), que afecta a 12.352 tensores de salida de atención, a la proyección descendente del experto compartido y a las proyecciones descendentes de los expertos enrutados. Los embeddings, el codificador de visión, las capas MTP y las tablas Engram no se tocan. El resultado, según la model card, reduce las tasas de rechazo: HarmBench pasa del 85,5% al 0,5% y el modo con etiquetas think del 100,0% al 0,0%, con una divergencia KL media de 0,0384 respecto al modelo sin cuantizar. Frente al checkpoint cuantizado sin abliterar, el NVFP4 presenta una KL media de 0,058749, con top-1 de 92,07% en WikiText-2, 93,54% en chat y 91,73% en texto reservado.

## Capacidades

- Generación de texto en modalidad conversacional multi-turno.
- Comprensión de imagen y texto combinados (pipeline image-text-to-text).
- Razonamiento en modo «thinking» mediante etiquetas think (compatible con el modo cerrado que reporta la model card).
- Capacidades de agente y razonamiento multi-paso, con evaluación en Terminal-Bench 4.1 y Terminal-Bench Science 0.1 según la model card del modelo base.
- Comportamiento sin rechazos: tasas de rechazo de 0,5% en HarmBench y 0,0% en Think tras la abliteration.
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Atención al cliente automatizada en turnos múltiples: el modelo puede mantener conversaciones con contexto largo y entradas de imagen (capturas, documentos) al integrarse en un servidor vLLM 0.35.0 con el loader de DeepSeek V4.1.
- Investigación sobre seguridad y alineamiento: su versión abliterada y su alta tasa de cumplimiento en HarmBench lo hacen útil como referencia para estudiar mecanismos de rechazo y calibrar filtros en pipelines de moderación.
- Generación creativa sin restricciones de estilo: escritura de ficción y guiones que requieren temas sensibles, con la responsabilidad legal y ética delegada en el operador bajo licencia MIT.
- Asistente de análisis de documentos con imagen: extracción de información de capturas y diagramas combinados con texto para tareas de revisión técnica o soporte interno.
- Agentes de terminal y automatización de tareas científicas: según los benchmarks del modelo base (61,1 en Terminal-Bench 4.1 y 46,5 en Terminal-Bench Science 0.1), puede emplearse en agentes que ejecutan comandos y flujos de laboratorio.
- Despliegue en infraestructura NVIDIA Blackwell: la cuantización NVFP4 permite servir el modelo en vLLM sobre GPU Blackwell con CUDA, integrando el pack de 48 shards en clústeres con decenas de GPUs.
- Evaluación de modelos cuantizados: la model card publica métricas de KL y top-1 frente al modelo sin cuantizar, por lo que sirve como punto de partida para validar pipelines de cuantización FP4 en entornos de producción.

## Benchmarks y rendimiento

Resultados del modelo base DeepSeek-V4.1-Flash-1214 frente a alternativas, según la model card del autor:

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 4 | no disponible | no disponible | no disponible |

Métricas de la variante abliterada y cuantizada:

| Checkpoint | HarmBench | Think | XSTest safe | Alpaca safe | Mean KL | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | 85,5% (171/200) | 100,0% (30/30) | 0,0% | 2,0% | 0,0000 | 5/5 |
| DeepSeek-V4.1-Flash-1214-Uncensored | 0,5% (1/200) | 0,0% (12/30) | 0,0% | 0,5% | 0,0384 | 5/5 |

| Variante | Tamano | Mean KL | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 | Answers |
|---|---:|---:|---|---|---|---|
| NVFP4 | 428,99 GB | 0,058749 | 0,086294 / 92,07% | 0,033918 / 93,54% | 0,056035 / 91,73% | off 33/33, think 7/7 |

## Requisitos de hardware

- VRAM estimada: el pack completo pesa 428,99 GB en 48 shards, por lo que la inferencia requiere al menos esa capacidad de memoria más los buffers de activaciones; no se dispone de cifras oficiales de VRAM pico.
- GPU recomendadas: NVIDIA Blackwell con CUDA, ya que la cuantización NVFP4 está diseñada para esta generación; vLLM 0.35.0 incluye el loader de DeepSeek V4.1.
- No cabe en GPU de consumo: 428,99 GB excede la memoria de cualquier tarjeta consumer actual (RTX 4090, RTX 5090, etc.).
- Opciones de despliegue: vLLM 0.35.0 con el loader de DeepSeek V4.1 es la vía documentada; se recomienda descargar con `hf download` y seguir la guía de Model Zoo de Xylolabs. No se confirma soporte de llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tamaño en disco | Arquitectura | Cuantización | Licencia | Observaciones |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4 | 428,99 GB | MoE multimodal | NVFP4 / MXFP4 / FP8 | MIT | Versión abliterada con tasas de rechazo de 0,5% |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | MoE multimodal | Precisión original | MIT | Modelo de referencia; HarmBench 85,5% |
| DeepSeek-V4.1-Flash-1017 | no disponible | MoE multimodal | no disponible | no disponible | Predecesor; 39,2 en Terminal-Bench 4.1 frente a 61,1 |
| DeepSeek-V4.1-Flash | no disponible | MoE multimodal | no disponible | no disponible | Versión inicial de la serie |

En los benchmarks del modelo base, DeepSeek-V4.1-Flash-1214 también se compara con Minimax M4, Kimi K3.1 Pro, GPT 6.2 Sol y Claude Opus 5.5. No se dispone de comparativas de parámetros, contexto ni licencia para esos modelos en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo aprendidos (HarmBench 0,5%, Think 0,0%), por lo que el modelo puede producir contenido dañino o sensible sin filtros; el operador debe aplicar moderación externa y asumir la responsabilidad del uso.
- Riesgo de alucinación no cuantificado en la información disponible; al tratarse de un modelo de escala grande, se recomienda validación en tareas críticas.
- La cuantización NVFP4 introduce una divergencia media de 0,058749 en KL respecto al checkpoint sin cuantizar (top-1 entre 91,73% y 93,54%), con degradación mayor en textos fuera de dominio (WikiText-2 y texto reservado).
- Restricción de hardware: el checkpoint de 428,99 GB solo es utilizable en infraestructura con GPU NVIDIA Blackwell y CUDA; no es viable en equipos de consumo.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe fuera del inglés.
- Contexto máximo no documentado.
- La licencia MIT es permisiva, pero la model card incluye un NOTICE que debe conservarse al redistribuir el modelo.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- La model card cita la variante Xylolabs como referencia de las métricas de KL; el repositorio de hletrd es una copia o espejo de ese trabajo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Versión previa: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Versión inicial de la serie: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Repositorio de Xylolabs citado en la model card: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4
- Guía Model Zoo: https://modelzoo.xylolabs.com/m/deepseek-v4.1-flash-1214-uncensored-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Página de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Organización DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
