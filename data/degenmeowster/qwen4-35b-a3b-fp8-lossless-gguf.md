# degenmeowster/Qwen4-35B-A3B-FP8-lossless-GGUF

## Resumen

Qwen4-35B-A3B-FP8-lossless-GGUF es un reempaquetado en formato GGUF del checkpoint oficial FP8 de Qwen (Qwen/Qwen4-35B-A3B-FP8), publicado por el usuario degenmeowster. No se trata de un modelo nuevo ni de un afinado: los pesos FP8 de los expertos se copian byte a byte, sin dequantizar ni requantizar, y se conservan las escalas de bloque de 128×128 en FP32 como tensores `.scale` independientes. El objetivo es ofrecer una distribución GGUF que mantenga la fidelidad numérica del checkpoint original y que pueda ejecutarse en GPUs AMD RDNA mediante el runtime Ember.

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 35B de parametros nominales y aproximadamente 3B activos por token, según indica el propio nombre. El repo declara 55.573.350.273 parametros reales en safetensors y un tamano de 58,5 GB, de los cuales 20,5 GB corresponden a una tabla n-gram por capas que se transmite desde RAM/NVMe en lugar de residir en VRAM. La relevancia actual del paquete radica en que permite ejecutar un modelo MoE de gran tamano en GPUs de consumo de 24 GB mediante colocacion hibrida, con un formato de pesos que preserva la precision del checkpoint oficial.

La licencia es Apache-2.0, heredada del modelo base de Qwen. El autor advierte explicitamente de que no es un lanzamiento oficial de Qwen y de que el runtime necesario (Ember) es imprescindible, ya que otros motores que esperan escalas FP8 por tensor o por fila no pueden representar este layout de escalas de bloque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion, GDN, QSA, shared expert, hyper-connections y tabla n-gram por capas |
| Parametros totales | 55.573.350.273 (55,57B) |
| Parametros activos | ~3B por token (segun nomenclatura A3B) |
| Longitud de contexto | 262.144 tokens (256K, configurado en el ejemplo de ejecucion) |
| Tipos de cuantizacion | FP8 E4M3 en expertos con escalas de bloque 128×128 en FP32; BF16/F32 en el resto; KV cache NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (1.172 tensores: 121 F8_E4M3, 595 BF16, 456 F32) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 40 capas de expertos enrutados (capas 0-39) almacenados en FP8 E4M3 con escalas de bloque de 128×128 en FP32. Ademas de los expertos enrutados, el modelo incorpora componentes densos en BF16/F32: atencion, GDN (probablemente una variante de atencion lineal o de estado), QSA, un experto compartido, hyper-connections, normalizaciones, embedding de tokens y cabeza de salida. Una innovacion destacable es la tabla n-gram por capas de 20,48 mil millones de valores en FP8, que ocupa 20,5 GB del archivo y se transmite bajo demanda desde RAM/NVMe, lo que reduce el requisito de VRAM.

El reempaquetado se realizo con un conversor propio (`convert_fp8_lossless.py`) que copia cada byte FP8 de los expertos como tipo ggml F8_E4M3 (tipo 43), traslada las escalas `weight_scale_inv` como tensores hermanos, copia la tabla n-gram cruda con su escala escalar y reutiliza la definicion de modelo Qwen4Exp para metadatos KV, tokenizer, plantilla de chat, constantes de hash PLE, reordenamiento de cabezas V de GDN, division de `index_qk_proj` y plegado de RMSNorm estilo Gemma (+1). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ya que la model card del repack no los detalla.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repo.
- Razonamiento y matemáticas: no hay datos especificos en la informacion disponible.
- Generacion de codigo: no hay datos especificos en la informacion disponible.
- Tool calling / function calling: no hay datos especificos en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no hay datos especificos en la informacion disponible.
- Capacidades multilingues: no disponible (el repo no declara idiomas).
- Capacidades especiales: contexto largo de hasta 256K tokens, KV cache en NVFP4, decodificacion especulativa con un drafter DFlash 2 (segun los benchmarks del autor).

## Casos de uso

- Inferencia de contexto largo en GPU de consumo: con 256K tokens de ventana y KV cache NVFP4, el modelo puede procesar documentos extensos o conversaciones multi-turno largas en una RX 7900 XTX de 24 GB mediante colocacion hibrida GPU+CPU+NVMe.
- Despliegue en hardware AMD RDNA: el paquete esta pensado para el runtime Ember, que carga expertos FP8 con escalas de bloque 128×128 de forma nativa, lo que lo hace adecuado para entornos con GPUs AMD ROCm/HIP.
- Servicio conversacional con concurrencia moderada: el autor reporta 85,5 tok/s agregados con concurrencia 2 en una RX 7900 XTX, suficiente para un endpoint de chat con pocos usuarios simultaneos.
- Evaluacion de fidelidad numerica: al conservar los bytes FP8 y las escalas originales, sirve para comparar el comportamiento del checkpoint FP8 frente al BF16 en tareas de investigacion sobre cuantizacion.
- Prefill de prompts muy largos: con 1.872 tok/s de prefill a 256K en el hardware medido, es util para tareas de resumen o analisis de documentos extensos.
- Prototipado de agentes con decodificacion especulativa: el uso del drafter DFlash 2 permite acelerar la generacion en flujos multi-paso, aunque no se detallan capacidades de tool calling en la informacion disponible.

## Benchmarks y rendimiento

Calidad medida por el autor contra el checkpoint BF16 (logits teacher-forced, 8.192 posiciones de un flujo fijo de wiki-text, top-64 + cola KL, greedy, ambos lados en vLLM como W8A8):

| Metrica | Valor |
|---|---:|
| KLD media | 0,0623 nats/token |
| KLD mediana | 0,0214 |
| KLD p99 | 0,6465 |
| Acuerdo top-1 | 91,26% |
| Acuerdo top-5 | 99,76% |
| Top-1 de alta confianza (p1 > 0,8) | 99,85% |

Como referencia, el autor indica que a 4,5 bpw NVFP4 midio KLD 0,1031 y top-1 88,35% en el mismo banco, por lo que FP8 queda aproximadamente 1,65 veces mas cerca de BF16.

Rendimiento en RX 7900 XTX 24 GB (RDNA 3, Linux nativo, Ember 0.1.0-beta.1, KV NVFP4, contexto 256K, colocacion hibrida GPU+CPU+NVMe):

| Configuracion | Single-stream | Agregado | Prefill @256K |
|---|---:|---:|---:|
| FP8 lossless + drafter DFlash 2 | 72,8 tok/s | 85,5 tok/s (c=2) | 1.872 tok/s |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 54,5 GiB; no cabe residente en 24 GB. En tarjetas de 24 GB se requiere colocacion hibrida con expertos transmitidos desde RAM/NVMe. Residente completo en 64 GB o mas.
- GPU recomendadas: RX 7900 XTX 24 GB (medida por el autor); para residencia completa, GPUs con 64 GB o mas. No hay datos de rendimiento en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en RX 7900 XTX 24 GB con colocacion hibrida; no se detallan otras consumer GPUs.
- Opciones de despliegue: el autor indica que se requiere el runtime Ember (`ember-server`), ya que otros motores que esperan escalas FP8 por tensor o por fila no pueden representar el layout de escalas de bloque 128×128. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este archivo.
- Latencia y throughput: 72,8 tok/s single-stream y 85,5 tok/s agregados con concurrencia 2 en la RX 7900 XTX; prefill de 1.872 tok/s a 256K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-lossless-GGUF (este) | 55,57B totales, ~3B activos | 256K | GGUF FP8 lossless | Apache-2.0 | Requiere Ember; escalas de bloque 128×128 |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 55,57B totales, ~3B activos | no disponible | safetensors FP8 | Apache-2.0 | Checkpoint oficial de Qwen; ejecutable en vLLM como W8A8 |
| Qwen4-35B-A3B BF16 (referencia) | 55,57B totales, ~3B activos | no disponible | safetensors BF16 | Apache-2.0 | Referencia de calidad usada por el autor para medir KLD |

No se dispone de datos de benchmarks academicos ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible; el autor no documenta evaluaciones de factualidad.
- Limitaciones de contexto o idioma: el contexto maximo documentado es 256K, pero el repo no declara idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor aclara que no es un lanzamiento oficial de Qwen.
- Dependencia de runtime: el archivo solo es cargable por Ember; motores que esperan escalas FP8 por tensor o por fila no pueden representar el layout de escalas de bloque 128×128.
- Fidelidad no medida en este archivo: los valores de KLD se midieron sobre el checkpoint fuente en W8A8; este GGUF es identico en pesos y Ember lo ejecuta como W8A16, pero esa medicion concreta no se ha realizado, por lo que 0,0623 debe tratarse como cota superior.
- Requisito de memoria: 54,5 GiB de pesos no caben en 24 GB; en esas tarjetas el rendimiento depende del ancho de banda de RAM/NVMe.
- Advertencia de integridad: el autor publica el SHA-256 del archivo para verificacion.

## Enlaces

- Repo Hugging Face: https://huggingface.co/degenmeowster/Qwen4-35B-A3B-FP8-lossless-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Otros enlaces (papers, blogs, repos, demos): no disponible en la informacion proporcionada.
