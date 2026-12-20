# mlboydaisuke/Qwen3.8-27B-MLX-w4h8

## Resumen

Qwen3.8-27B-MLX-w4h8 es una cuantizacion en formato MLX del modelo Qwen/Qwen3.8-27B, publicada por el usuario mlboydaisuke. Su proposito principal es servir como pieza de referencia en el benchmark edge-llm-bench, que compara runtimes de inferencia sobre el mismo modelo solo cuando cada runtime almacena cada grupo de pesos con el mismo numero de bits. El modelo base pertenece a la familia Qwen3.5/Qwen3.8, con arquitectura transformer y un encabezado de prediccion multi-token (MTP) en el original; la cuantizacion conserva solo el cuerpo de texto.

La relevancia de esta publicacion radica en su esquema de cuantizacion mixta: las capas lineales del cuerpo se almacenan a 4 bits, mientras que el embedding de tokens y el output head se mantienen a 8 bits, con grupo de 32 y tensores pequenos (normas, 353 en total) en bfloat16. El repositorio ocupa 18,1 GB, no cabe en Macs de 16 GB y esta pensado para Apple Silicon con mlx-lm 0.32.2. No incluye el codificador de vision ni la capa MTP del modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5/Qwen3.8), sin vision encoder ni capa MTP en esta cuantizacion |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX affine: 4 bits en capas lineales del cuerpo (group_size 32), 8 bits en token embedding y output head (group_size 32), bfloat16 en tensores pequenos (353) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx, mlx-lm 0.32.2) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-27B es un transformer de la familia Qwen3.5/Qwen3.8 con un encabezado de prediccion multi-token (MTP) y un codificador de vision en su version original. Esta cuantizacion, generada con mlx-lm 0.32.2 mediante cuantizacion afin, excluye ambos componentes: el vision encoder y los pesos `mtp.`, que mlx-lm 0.32.2 omite al cargar el modelo. El resultado es un modelo de texto unicamente.

El proceso de cuantizacion se aplico sobre la revision 37561816e66b5b9153b1b64c10968c18c1e6f4a0 de Qwen/Qwen3.8-27B con un predicado que asigna 8 bits y group_size 32 a `embed_tokens` y `lm_head`, y 4 bits con group_size 32 al resto de modulos cuantizables. Las anchuras de cuantizacion coinciden con las de `Qwen3.8-27B_mixed_int4.litertlm` de litert-community/Qwen3.8-27B y con el GGUF `Qwen3.8-27B-Q4_0-head-emb-Q8_0.gguf` de mlboydaisuke/edge-llm-bench-files, lo que permite comparar runtimes en igualdad de condiciones. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y continuacion de texto, con pipeline text-generation y soporte de plantilla de chat.
- Modo thinking desactivable mediante `chat-template-config` con `enable_thinking: false` (etiquetas think en la plantilla del modelo base).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.8-27B, aunque no se documentan resultados especificos en esta ficha.
- Sin capacidades de vision: el codificador de vision del modelo original no esta incluido en esta cuantizacion.
- Sin prediccion multi-token: la capa MTP del modelo original no esta incluida.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Benchmark de runtimes en Apple Silicon: el caso de uso principal declarado es edge-llm-bench, que compara MLX frente a LiteRT-LM y llama.cpp sobre el mismo modelo con anchuras de bits identicas por grupo de pesos. Permite medir latencia y throughput de forma justa entre runtimes.
- Inferencia local en Mac con Apple Silicon: con mlx-lm 0.32.2 y un Mac M4 Max (probado por el autor), se puede ejecutar generacion de texto conversacional en local sin GPU dedicada, siempre que el equipo tenga mas de 16 GB de memoria unificada.
- Prototipado de asistentes conversacionales offline: la plantilla de chat y el modo thinking desactivable permiten desplegar un chatbot de texto en un portatil Apple sin conexion a servicios en la nube.
- Evaluacion de cuantizacion mixta: investigadores pueden comparar el impacto de mantener embedding y output head a 8 bits frente a cuantizarlos a 4 bits, usando este repo como referencia reproducible con el script de conversion documentado.
- Generacion de texto por lotes en pipelines de investigacion: el formato MLX safetensors y la integracion con mlx-lm facilitan scripts de generacion masiva en entornos macOS para tareas de evaluacion o anotacion.
- Comparacion cruzada de formatos (MLX vs GGUF vs LiteRT-LM): al compartir anchuras de bits con las versiones de litert-community y edge-llm-bench-files, sirve para validar que las diferencias de rendimiento provienen del runtime y no de la cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que el modelo fue probado con mlx-lm 0.32.2 en un Apple M4 Max, pero no se proporcionan cifras de latencia, throughput ni puntuaciones de evaluacion.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 18,1 GB, por lo que no cabe en un Mac con 16 GB de memoria unificada. Se necesita un equipo Apple Silicon con al menos 24-32 GB de memoria unificada para cargar los pesos con margen para el contexto y el runtime.
- GPU recomendadas: Apple Silicon (probado en Apple M4 Max). No hay datos de ejecucion en GPUs NVIDIA o AMD, ya que el formato MLX es especifico de Apple.
- Cabe en GPU consumer: no aplica en el sentido habitual; requiere Apple Silicon con memoria unificada suficiente (>16 GB).
- Opciones de despliegue: mlx-lm 0.32.2 (comando `mlx_lm.generate` documentado). No es compatible con vLLM, llama.cpp, Ollama ni TGI, que no cargan pesos MLX.
- Latencia y throughput estimados: no disponibles (el autor no publica cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen3.8-27B-MLX-w4h8 (este) | No disponible | No disponible | 4 bits cuerpo / 8 bits embedding y head | Apache 2.0 | MLX (mlx-lm) |
| litert-community/Qwen3.8-27B (`mixed_int4.litertlm`) | No disponible | No disponible | 4 bits con 0,1% del cuerpo en float32 | No disponible | LiteRT-LM |
| mlboydaisuke/edge-llm-bench-files (`Q4_0-head-emb-Q8_0.gguf`) | No disponible | No disponible | 4 bits cuerpo / 8 bits embedding y head | No disponible | llama.cpp (GGUF) |
| Qwen/Qwen3.8-27B (base) | 27B (segun nombre) | No disponible | Original (sin cuantizar) | Apache 2.0 | Multiples |

Los tres formatos cuantizados comparten anchuras de bits por grupo de pesos, lo que los hace directamente comparables en edge-llm-bench. No se dispone de datos de rendimiento para establecer diferencias numericas entre ellos.

## Limitaciones y advertencias

- Solo texto: el codificador de vision del modelo base no esta incluido, por lo que no admite entradas de imagen.
- Sin capa MTP: la prediccion multi-token del modelo original no esta disponible, lo que puede afectar a tecnicas de decodificacion especulativa que dependan de ella.
- Memoria: 18,1 GB de pesos impiden su ejecucion en Macs de 16 GB; el autor lo advierte explicitamente.
- Compatibilidad de runtime: exclusivo de MLX/mlx-lm 0.32.2; no se puede cargar en vLLM, llama.cpp, Ollama o TGI.
- Recuento de parametros no verificado: la informacion de Hugging Face advierte que no se debe inferir el tamano de pesos ni la VRAM a partir del recuento de parametros.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingue concreta.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se heredan las caracteristicas del modelo base Qwen3.8-27B, sin datos especificos.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B y de los componentes derivados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/Qwen3.8-27B-MLX-w4h8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Benchmark edge-llm-bench: https://github.com/john-rocky/edge-llm-bench
- Version LiteRT-LM: https://huggingface.co/litert-community/Qwen3.8-27B
- Ficheros GGUF de comparacion: https://huggingface.co/mlboydaisuke/edge-llm-bench-files
