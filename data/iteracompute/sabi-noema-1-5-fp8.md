# IteraCompute/sabi-noema-1.5-FP8

## Resumen

`sabi-noema-1.5-FP8` es una cuantizacion en FP8 E4M3 de grano fino (bloques de 128x128, esquema de activacion dinamico) del modelo multimodal `sabicap/sabi-noema-1.5`, publicada por IteraCompute. El modelo base es un VLM de arquitectura hibrida de aproximadamente 27 000 millones de parametros, orientado a casos de uso agenticos y conversacionales, con soporte de entrada imagen-texto y salida de texto.

La contribucion principal de esta version es la reduccion de huella de memoria: pasa de 50,956 GiB en BF16 a 28,305 GiB en FP8 (una reduccion del 44,45 %), con un SQNR medio medido de 31,55 dB (RMSE equivalente del 2,645 %). Ademas, mantiene en BF16 nativo los subsistemas mas sensibles: el encoder de vision completo (333 tensores), las compuertas recurrentes Gated-DeltaNet (48), el `loopres_adapter`, los embeddings, la cabeza de salida y todas las layer norms.

Es relevante porque permite servir un VLM de ~27B con capacidades agenticas en una unica GPU de 32 GB (RTX 5090) o de 48 GB (L40S, RTX 6000 Ada), con soporte nativo en vLLM y SGLang. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida transformer con capas Gated-DeltaNet recurrentes (estilo Qwen 3.5) mas encoder de vision; pipeline image-text-to-text |
| Parametros totales | ~27B (segun la model card del cuantizador; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32 768 tokens (valor usado en los comandos de despliegue de vLLM y SGLang) |
| Tipos de cuantizacion | FP8 E4M3 con bloques de pesos [128, 128] y activacion dinamica; subsistemas criticos en BF16 nativo |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 shards, ~30,4 GB en el repositorio) |

Datos adicionales de la cuantizacion: 400 matrices lineales cuantizadas, 22,662 GiB en FP8 y 5,643 GiB en BF16 nativo protegido; SQNR medio de 31,5500 dB y minimo de 31,5431 dB.

## Arquitectura y entrenamiento

El modelo base combina capas de atencion con capas recurrentes Gated-DeltaNet (la misma familia de mecanismos que emplea Qwen 3.5, segun los tags `qwen3_5` y `qwen3.5`), un encoder de vision de 333 tensores y un modulo denominado `loopres_adapter`. La cuantizacion FP8 se aplica solo a las proyecciones lineales, dejando en BF16 nativo los componentes con mayor sensibilidad numerica: embeddings, `lm_head`, todo `model.visual.*`, las 48 compuertas Gated-DeltaNet, el `loopres_adapter` y las layer norms.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO u otro ajuste por preferencias. Tampoco se detallan innovaciones de decodificacion especulativa ni esquemas de atencion lineal mas alla de lo implicito en las capas DeltaNet. La model card no incluye datos de entrenamiento del modelo base; unicamente documenta el proceso de cuantizacion y los comandos de despliegue.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de 32 768 tokens.
- Comprension de imagenes (pipeline image-text-to-text): descripcion, respuesta a preguntas visuales y razonamiento sobre contenido visual.
- Orientado a uso agentico: los tags `agent` y la presencia de `loopres_adapter` indican soporte para flujos de razonamiento iterativo y multi-paso.
- Capacidades de codigo y razonamiento: no documentadas explicitamente en la model card; no disponible.
- Tool calling / function calling: no documentado en la informacion disponible.
- Multilingue limitado a ingles y chino.
- Modo de pensamiento (etiquetas think): no documentado en la informacion disponible.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`) y con servidores vLLM y SGLang.

## Casos de uso

- Analisis de documentos con imagenes: extraccion de informacion de capturas, facturas o graficos combinando el encoder de vision con la ventana de 32 768 tokens para procesar documentos largos en una sola pasada.
- Agentes autonomos de escritorio o navegador: el modelo puede actuar como cerebro de un agente que interpreta capturas de pantalla y decide la siguiente accion, gracias a su perfil agentico y a la entrada multimodal.
- Atencion al cliente multimodal en ingles o chino: gestion de conversaciones multi-turno donde el usuario adjunta imagenes (productos, errores, tickets) y el modelo responde con contexto largo.
- Asistente de soporte tecnico con capturas de error: el modelo analiza logs o pantallazos y propone diagnosticos, aprovechando la ventana de 32K para incluir historial de conversacion y documentacion.
- Automatizacion de QA visual: revision de interfaces o imagenes de producto contra criterios definidos, desplegado en vLLM con `--max-model-len 32768`.
- Procesamiento de formularios y documentos escaneados en pipelines por lotes: el footprint de 28,3 GiB permite ejecutar el modelo en una L40S o RTX 5090 junto con el resto del pipeline.
- Generacion de descripciones y metadatos para catalogos de imagenes en entornos con GPUs de 32-48 GB, sin necesidad de infraestructura multi-GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento documentada es la fidelidad de la cuantizacion: SQNR medio de 31,5500 dB (minimo 31,5431 dB), equivalente a un RMSE del 2,645 %, medido sobre la reconstruccion de pesos.

| Metrica | Valor |
|---|---|
| SQNR medio (reconstruccion de pesos) | 31,5500 dB |
| SQNR minimo | 31,5431 dB |
| RMSE equivalente | 2,645 % |
| Reduccion de tamano vs. BF16 | -44,45 % |

## Requisitos de hardware

- VRAM estimada para inferencia: 28,305 GiB de pesos en FP8; con overhead de KV cache y activaciones, la model card recomienda una GPU de 32 GB (RTX 5090) o de 48 GB (L40S, RTX 6000 Ada).
- GPUs recomendadas: RTX 5090 (32 GB), L40S (48 GB), RTX 6000 Ada (48 GB). Para el modelo base en BF16 (50,96 GiB) harian falta GPUs de 80 GB como A100 o H100.
- Cabe en GPU consumer: si, en RTX 5090 de 32 GB. Para GPUs de 12-24 GB el autor remite a sus versiones NVFP4 y MXFP4.
- Opciones de despliegue: vLLM (`vllm serve ... --max-model-len 32768 --gpu-memory-utilization 0.90 --trust-remote-code`) y SGLang (`python -m sglang.launch_server ... --context-length 32768`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sabi-noema-1.5-FP8 | ~27B | 32 768 | FP8 E4M3 [128x128] | Apache 2.0 | Hugging Face (IteraCompute) |
| sabi-noema-1.5 (base) | ~27B | no disponible | BF16 | Apache 2.0 | Hugging Face (sabicap) |
| sabi-noema-1.5-NVFP4 | ~27B | no disponible | NVFP4 | Apache 2.0 | Hugging Face (IteraCompute) |
| sabi-noema-1.5-MXFP4 | ~27B | no disponible | OCP MXFP4 | Apache 2.0 | Hugging Face (IteraCompute) |

Las tres variantes cuantizadas comparten arquitectura y licencia; difieren en el formato de cuantizacion y en el rango de GPUs objetivo (FP8 para 32-48 GB; NVFP4 y MXFP4 para 12-24 GB). No se dispone de datos comparativos de rendimiento en tareas entre estas variantes ni frente a otros VLMs de tamano similar.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Al ser una cuantizacion, introduce una perdida de fidelidad de pesos del 2,645 % (RMSE); el impacto en tareas concretas no esta medido con benchmarks publicados.
- Riesgo de alucinacion inherente a los VLM: no hay evaluaciones publicadas de fidelidad factual ni de tasas de alucinacion.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad.
- El recuento de parametros (~27B) procede de la model card del cuantizador y no esta verificado.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar codigo remoto del repositorio.
- El soporte de tool calling y de modo de pensamiento no esta documentado; conviene validarlo antes de usarlo en produccion agentica.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus pesos derivados deben conservar los avisos de licencia correspondientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/sabi-noema-1.5-FP8
- Modelo base: https://huggingface.co/sabicap/sabi-noema-1.5
- Version NVFP4: https://huggingface.co/IteraCompute/sabi-noema-1.5-NVFP4
- Version MXFP4: https://huggingface.co/IteraCompute/sabi-noema-1.5-MXFP4
- Coleccion de cuantizaciones FP4 y FP8 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Catalogo de modelos de IteraCompute: https://iteracompute.com/models/
- Documentacion de la API: https://iteracompute.com/docs.html
- IteraBot (asistente de escritorio): https://iteracompute.com/harness/
- Releases de IteraBot en GitHub: https://github.com/IteraCompute/IteraBot-Releases
