# AEON-7/Ornith-1.0-35B-AEON-Ultimate-Uncensored-NVFP4

## Resumen

Ornith-1.0-35B-AEON-Ultimate-Uncensored-NVFP4 es una cuantizacion NVFP4 (4 bits) del modelo Ornith-1.0-35B en su variante AEON-Ultimate-Uncensored-BF16, un MoE de 35.000 millones de parametros con unos 3.000 millones activos derivado de Qwen3.6-35B-A3B y refinado mediante RL post-training por DeepReinforce. La cuantizacion la firma AEON-7 y aplica un esquema quirurgico solo-MLP y solo-pesos (W4A16): los 256 expertos MoE pasan a NVFP4, mientras que la atencion completa, GatedDeltaNet/SSM, torre de vision, router, embeddings y normas permanecen en BF16.

El modelo esta orientado a tareas agenticas de codigo, uso de herramientas y razonamiento multimodal (texto e imagen), con una ventana de contexto configurable de hasta 262.144 tokens en vLLM. Su relevancia actual radica en que demuestra que una cuantizacion NVFP4 de solo pesos conserva la capacidad de codigo del padre BF16 (0.833 pass@1 en la sonda de 18 tareas) y que la abliteracion sobrevive a la cuantizacion, con 0 rechazos medidos. Requiere GPU Blackwell (B200/sm_100 o GB10/sm_120) para ejecutarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: atencion completa + GatedDeltaNet/SSM (linear attention), con torre de vision |
| Parametros totales | 35B (etiqueta del modelo; recuento de parametros no verificado) |
| Parametros activos | ~3B (segun tags "3b-active" y base Qwen3.6-35B-A3B) |
| Longitud de contexto | Hasta 262.144 tokens (configurado en vLLM con `--max-model-len 262144`) |
| Tipos de cuantizacion | NVFP4 (W4A16, solo pesos) via compressed-tensors (`nvfp4-pack-quantized`); componentes sensibles en BF16 |
| Idiomas soportados | Ingles (`en` en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors), 23,8 GB de repo |

## Arquitectura y entrenamiento

El modelo es un transformer hibrido de mezcla de expertos: combina capas de atencion completa con capas GatedDeltaNet (atencion lineal/SSM) y cuenta con 256 expertos MoE mas un experto compartido. Incluye torre de vision para entrada imagen-texto. La cuantizacion NVFP4 se aplico exclusivamente a los expertos MoE y al MLP del experto compartido (aproximadamente el 90 % de los pesos), manteniendo en BF16 la atencion q/k/v/o, el camino recurrente `linear_attn.*`, la torre visual, el router, embeddings, `lm_head` y normas. Las activaciones permanecen en BF16 (W4A16), lo que evita la penalizacion de razonamiento asociada a activaciones FP4 (W4A4) y permite de-cuantizar a BF16 en registro en Blackwell.

El modelo base es un RL post-training ligero sobre Qwen3.6-35B-A3B, seguido de una abliteracion que elimina rechazos. La cuantizacion se realizo en una B200 con `llm-compressor` y se valido en una DGX Spark (GB10). No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni detalles del proceso de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (etiquetas think en cada turno).
- Generacion y edicion de codigo, con enfasis en tareas agenticas (SWE-bench, Terminal-bench segun tags).
- Soporte de tool calling / function calling (`--enable-auto-tool-choice`, parser `qwen3_coder`).
- Razonamiento multi-paso y uso en agentes.
- Capacidades multimodales de vision: entrada imagen-texto (limite por prompt de 4 imagenes y 2 videos en la configuracion de ejemplo).
- Multilingue limitado al ingles segun la model card.
- Sin rechazos (abliterated/uncensored): responde a prompts que otros modelos rechazarian.
- Compatible con decodificacion especulativa DFlash usando un drafter Qwen3.6-35B-A3B.

## Casos de uso

- Agentes de codigo autonomos: el modelo puede ejecutar bucles multi-paso con tool calling y contexto de hasta 262.144 tokens, adecuado para tareas tipo SWE-bench donde se necesita leer repositorios completos y editar ficheros.
- Asistentes de terminal y automatizacion de operaciones: con soporte de tool calling y parser `qwen3_coder`, se integra en pipelines que invocan comandos y procesan su salida.
- Atencion al cliente sin filtros de contenido: la abliteracion permite gestionar conversaciones donde otros modelos rechazan temas sensibles, con coherencia medida de 0/10 degeneraciones.
- Analisis multimodal de documentos: la torre de vision en BF16 permite procesar hasta 4 imagenes y 2 videos por prompt para extraccion de informacion o descripcion.
- Despliegue en DGX Spark / GB10: con 23,7 GB de pesos NVFP4 y memoria unificada, es viable en hardware de borde Blackwell con throughput medido de 39 tok/s a concurrencia 1 y 539 tok/s a concurrencia 32.
- Generacion de codigo en produccion con latencia reducida: combinando NVFP4 con DFlash (n=6) se alcanzan 73,8 tok/s en single-stream, un 1,89x sobre decodificacion plana.
- Investigacion sobre cuantizacion: sirve como referencia de que W4A16 NVFP4 preserva capacidad de razonamiento y codigo frente a W4A4.

## Benchmarks y rendimiento

| Metrica | BF16 parent | NVFP4 (este modelo) |
|---|---|---|
| Agentic/coding pass@1 (sonda de 18 tareas) | 0.833 (15/18) | 0.833 (15/18) |
| Rechazos (prompts daninos diversos) | 0 | 0 |
| Coherencia (generacion larga) | limpia | 0/10 degeneraciones |
| Carga con pesos omitidos | — | 0 |

Rendimiento en DGX Spark / GB10 (NVFP4, sin decodificacion especulativa):

| Concurrencia | c=1 | c=8 | c=16 | c=32 |
|---|---|---|---|---|
| tok/s agregados | 39 | 221 | 376 | 539 |

TTFT a c=1 aproximadamente 65 ms. Con DFlash y `num_speculative_tokens=6`: 73,8 tok/s a c=1 (1,89x). Aceptacion pos-0 aproximadamente 70 %, longitud media de aceptacion aproximadamente 3,5.

## Requisitos de hardware

- VRAM estimada: 23,7 GB de pesos NVFP4; con KV cache BF16 y vision, el consumo real depende de la longitud de contexto y la concurrencia.
- GPU recomendadas: Blackwell obligatorio para NVFP4 (B200/sm_100 o GB10/sm_120). Validado en DGX Spark (GB10).
- No cabe en GPU consumer no Blackwell; no se han probado otras arquitecturas.
- Opciones de despliegue: vLLM con `--quantization compressed-tensors`, backend `flash_attn`, `--mamba-cache-dtype float32`, `--enable-chunked-prefill`, `--enable-prefix-caching`. No se mencionan llama.cpp, Ollama ni TGI.
- En memoria unificada (DGX Spark) mantener `--gpu-memory-utilization` entre 0,6 y 0,7; por encima de 0,8 se produce page-thrashing.
- Latencia y throughput: ver tabla de benchmarks (39 tok/s a c=1, 539 tok/s a c=32; 73,8 tok/s con DFlash a c=1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ornith-1.0-35B-AEON-Ultimate-Uncensored-NVFP4 | 35B MoE (~3B activos) | 262.144 | MIT | Hugging Face |
| Ornith-1.0-35B-AEON-Ultimate-Uncensored-BF16 | 35B MoE (~3B activos) | no disponible | MIT | Hugging Face |
| deepreinforce-ai/Ornith-1.0-35B | 35B MoE (~3B activos) | no disponible | MIT | Hugging Face |
| Qwen3.6-35B-A3B | 35B MoE (~3B activos) | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks comparativos frente a modelos externos en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion no cuantificado; es un modelo de razonamiento con etiquetas think que puede generar contenido incorrecto.
- La abliteracion elimina rechazos, lo que implica que el modelo respondera a prompts daninos; requiere politicas de uso y filtrado externo en produccion.
- NVFP4 exige hardware Blackwell; no es portable a GPUs anteriores sin re-cuantizar.
- La longitud de contexto de 262.144 tokens no garantiza calidad equivalente en todo el rango; no hay evaluaciones publicadas de degradacion por longitud.
- En DGX Spark, `--gpu-memory-utilization` superior a 0,8 provoca page-thrashing en memoria unificada.
- El recuento de parametros de 35B no esta verificado por Hugging Face.
- No se dispone de datos de sesgos conocidos ni de evaluaciones de seguridad independientes.

## Enlaces

- Hugging Face: https://huggingface.co/AEON-7/Ornith-1.0-35B-AEON-Ultimate-Uncensored-NVFP4
- Modelo base BF16: https://huggingface.co/AEON-7/Ornith-1.0-35B-AEON-Ultimate-Uncensored-BF16
- Modelo original: https://huggingface.co/deepreinforce-ai/Ornith-1.0-35B
- Licencia: https://huggingface.co/deepreinforce-ai/Ornith-1.0-35B/blob/main/LICENSE
- QuickStart DGX Spark: https://github.com/AEON-7/Ornith-1.0-35B-AEON-Ultimate-Uncensored/blob/main/QUICKSTART_DGX_SPARK.md
- llm-compressor: https://github.com/vllm-project/llm-compressor
