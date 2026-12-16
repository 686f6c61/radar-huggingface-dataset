# dank02/GLM-5.3-Flash-EXL3-2.66bpw-DankAI

## Resumen

GLM-5.3-Flash-EXL3-2.66bpw-DankAI es una cuantizacion EXL3 a 2,66 bits por peso del modelo base zai-org/GLM-5.3-Flash, un transformer hibrido de tipo Mixture-of-Experts con 321.300 millones de parametros totales (288 expertos, 8 activos por token). La publica el usuario dank02 (Dank AI), un laboratorio de inferencia local centrado en hardware NVIDIA DGX Spark, y su objetivo es empaquetar el modelo completo —pesos, KV cache y sistema operativo— dentro de los 121 GB de memoria unificada de un unico DGX Spark (GB10).

El checkpoint ocupa unos 104 GB repartidos en 16 shards en formato safetensors con codificacion trellis de ExLlamaV3, y se sirve con ExLlamaV3 (>= 1.7.0) o con el servidor nativo TensorFold. La relevancia actual es practica: demuestra que un MoE de 321B puede ejecutarse en un equipo de escritorio con memoria unificada, con 21,6 tok/s de decodificacion y contexto verificado de 262.144 tokens, y con la torre de vision reconstruida sin cuantizar para que la lectura de imagenes funcione de verdad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (288 expertos, 8 activos) |
| Parametros totales | 321,3 B (55.790.370.910 en metadatos del Hub; el modelo base declara 321,3 B) |
| Parametros activos | 8 de 288 expertos (cifra exacta de parametros activos no disponible) |
| Longitud de contexto | 262.144 tokens probados; 786.432 carga sin benchmark |
| Tipos de cuantizacion | EXL3 2,66 bpw (trellis); torre de vision sin cuantizar; cabeza MTP a 4 bits |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (16 shards, ~104 GB; repo de 222,9 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido con capa MoE de 288 expertos y 8 activos por token, disenado para razonamiento y generacion de texto. El checkpoint aqui publicado no es un entrenamiento nuevo: es una cuantizacion del modelo FP8 original de zai-org a 2,66 bits por peso mediante EXL3, el formato trellis de ExLlamaV3. La cuantizacion afecta a pesos de atencion, MLP, expertos y a la proyeccion de la cabeza MTP (a 4 bits), mientras que la torre de vision se almacena sin cuantizar (347 de 347 tensores cargados en TensorFold, frente a 247 en la version anterior).

La innovacion tecnica destacable es el empaquetado para GB10: el checkpoint pesa 104 GB y deja margen para KV cache y SO en 121 GB de memoria unificada. Incluye la capa MTP (multi-token prediction) del modelo original; activarla como drafter requiere un overlay de 64 MiB con `eh_proj.weight` en bf16, lo que sube el modelo de 103,22 a 107,39 GiB y reduce la concurrencia de 4 streams a 1. No se han publicado datos sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento matematico: 0,975 ± 0,011 en GSM8K (n=200, 5-shot, muestreo por defecto) y 0,980 ± 0,010 a temperatura 0.
- Generacion de codigo: HumanEval pass@1 de 0,945 ± 0,018 (164 problemas, sandbox Docker).
- Vision: lectura de texto en imagenes (OCR) y descripcion de formas y colores, verificada con nonces aleatorios y sondas OCR.
- Decodificacion especulativa mediante la cabeza MTP del checkpoint (31,4 tok/s frente a 21,6 tok/s, +45%).
- Contexto largo: 262.144 tokens verificados en inferencia, con decodificacion plana hasta esa profundidad.
- No se menciona soporte de tool calling, function calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Inferencia local en un unico DGX Spark: el checkpoint esta dimensionado para caber con KV cache y SO en 121 GB de memoria unificada, lo que permite servir un MoE de 321B en un equipo de escritorio sin GPU de datacenter.
- Analisis de documentos extensos: con 262.144 tokens de contexto verificado y TTFT de 176 s a 261k en TensorFold, es adecuado para resumir o consultar contratos, informes o bases de codigo completas en una sola pasada.
- Procesamiento de imagenes y OCR: la torre de vision sin cuantizar permite extraer texto de capturas, formularios o documentos escaneados y describir contenido visual, util en pipelines de digitalizacion.
- Generacion de codigo asistida: con HumanEval pass@1 de 0,945, puede integrarse en entornos de desarrollo locales para autocompletado y generacion de funciones sin enviar codigo a la nube.
- Razonamiento matematico y tutorizacion: el 0,98 en GSM8K lo hace viable para resolver problemas aritmeticos paso a paso en aplicaciones educativas o de validacion de calculos.
- Servicio conversacional multilingue ingles-chino: para atencion al cliente o soporte tecnico bilingue en despliegues on-premise donde no se permite salida a servicios externos.
- Evaluacion y benchmarking de motores de inferencia: el par de motores ExLlamaV3 y TensorFold sobre el mismo checkpoint permite comparar prefill, TTFT y decode en condiciones controladas para decidir arquitectura de despliegue.

## Benchmarks y rendimiento

| Prueba | Resultado | Protocolo |
|---|---|---|
| GSM8K | 0,975 ± 0,011 | Inspect AI, n=200, 5-shot, muestreo por defecto |
| GSM8K | 0,980 ± 0,010 | Temperatura 0 |
| GSM8K con drafter MTP | 0,980 ± 0,010 | Sin cambios respecto a sin drafter |
| HumanEval pass@1 | 0,945 ± 0,018 | 164 problemas, Inspect AI, sandbox Docker |

| Metrica de motor (single stream, 261k tokens) | ExLlamaV3 stock | TensorFold |
|---|---|---|
| Decode | 15,3 tok/s | 21,5 tok/s |
| Prefill | 723 tok/s | 1.212 tok/s |
| TTFT | 361,0 s | 176,0 s |
| Tiempo de carga | ~60 s | 58 s |
| Memoria residente | ~114 GB | 102 GB |

Con la cabeza MTP activada, la decodificacion sube a 31,4 tok/s (+45%) a costa de 4,17 GiB adicionales y de limitar la concurrencia a un solo stream. La version anterior del pack puntuaba 0,920 ± 0,019 en GSM8K; la reconstruccion actual mejora 5,5 puntos, aunque el autor lo califica de indicativo y no concluyente con n=200.

## Requisitos de hardware

- VRAM/memoria: ~104 GB de pesos, ~114 GB residentes con ExLlamaV3 y ~102 GB con TensorFold; ~107,39 GiB con el overlay MTP activado.
- GPU recomendada: NVIDIA DGX Spark (GB10, 121 GB de memoria unificada, `sm_121`), unico hardware donde se han medido los datos publicados.
- No cabe en GPU de consumo: 104 GB de pesos exceden cualquier RTX 4090 (24 GB) o RTX 5090 (32 GB) individual; requeriria multiples GPU o memoria unificada de gran capacidad.
- Opciones de despliegue: ExLlamaV3 >= 1.7.0 (carga el pack tal cual) y TensorFold (servidor nativo Zig/CUDA con la receta de Mia-AiLab para GB10, 93 parches de motor). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decode de 21,6 tok/s (mediana de cuatro ejecuciones de 256 tokens, DRAFTER=none) y 31,4 tok/s con MTP; TTFT de 0,24-0,27 s en prompts de ~40 tokens; prefill de 1.171-1.262 tok/s en TensorFold.
- Concurrencia: hasta 4 streams con 32.768 tokens de contexto; 1 stream si se activa el overlay MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-EXL3-2.66bpw-DankAI | 321,3 B (MoE, 8 activos) | 262.144 | GSM8K 0,975; HumanEval 0,945 | MIT | Hugging Face, 558 descargas |
| zai-org/GLM-5.3-Flash (base FP8) | 321,3 B (MoE) | No disponible | No disponible en esta informacion | No disponible | Hugging Face |
| Pack anterior de Dank AI (v1) | 321,3 B cuantizado | 262.144 | GSM8K 0,920 ± 0,019 | MIT | Reemplazado por la v2 |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada; la comparativa se limita al modelo base y a la version previa del propio pack.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay evaluacion de otros idiomas.
- El contexto de 786.432 tokens carga pero no esta benchmarkeado; el rendimiento a esa profundidad es desconocido.
- El aviso de Transformers "`quantization_config.bits` must be an int" es cosmetico: Transformers no puede cargar checkpoints EXL3, y redondear el campo haria que el config mintiera sobre el formato.
- El formato EXL3 exige ExLlamaV3 o TensorFold; no es portable a vLLM, llama.cpp u otros motores sin reconversion.
- La activacion de la cabeza MTP requiere un overlay manual (64 MiB, `eh_proj.weight` en bf16, un shard extra y cuatro entradas de indice eliminadas) y reduce la concurrencia a un stream.
- El autor califica la mejora de GSM8K de +5,5 puntos como indicativa y no concluyente con n=200 (2,5 sigma).
- El checkpoint no se ha entrenado ni afinado aqui: hereda los sesgos y el riesgo de alucinacion del modelo base, no evaluados en esta ficha.
- La licencia MIT del pack no necesariamente cubre el modelo base; conviene verificar la licencia de zai-org/GLM-5.3-Flash antes de uso comercial.
- Las metricas de rendimiento se han medido en un unico DGX Spark; no hay datos de escalado a otras configuraciones de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/dank02/GLM-5.3-Flash-EXL3-2.66bpw-DankAI
- Discusion de A/B de motores y caveats: https://huggingface.co/dank02/GLM-5.3-Flash-EXL3-2.66bpw-DankAI/discussions/1
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Repositorio de Dank AI: https://github.com/dank0296/spark-quant-lab
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TensorFold: https://github.com/ashhart/TensorFold
- Receta GB10 de Mia-AiLab: https://github.com/MiaAI-Lab/GLM-5.3-Flash-1210-DGX-Spark
- Perfil de Mia-AiLab en Hugging Face: https://huggingface.co/Mia-AiLab
- Perfil del autor: https://x.com/dank0296
