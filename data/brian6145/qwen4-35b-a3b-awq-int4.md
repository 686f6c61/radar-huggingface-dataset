# Brian6145/Qwen4-35B-A3B-AWQ-INT4

## Resumen

Qwen4-35B-A3B-AWQ-INT4 es una cuantizacion W4A16 del modelo Qwen4-35B-A3B del equipo Qwen, publicada por el usuario Brian6145 en Hugging Face. El checkpoint original es un modelo multimodal image-text-to-text con arquitectura MoE dispersa de atencion hibrida, disenado para generacion de texto, razonamiento, codigo y comprension de imagenes con una ventana de contexto de hasta 1.048.576 tokens. Esta version cuantizada reduce el backbone transformer a pesos int4 con grupo de 32, manteniendo en BF16 los modulos criticos para la calidad y convirtiendo la tabla de embedding n-gram (PLE) a FP8 e4m3.

El modelo original declara 35B parametros totales con aproximadamente 3B activos por token, a los que se suman unos 20B de embedding n-gram y 2B de la capa MTP. El checkpoint cuantizado real contiene 28.653.850.619 parametros segun safetensors, y el repositorio ocupa 92,3 GB, aunque la revision actual (rev.2) reduce la descarga a unos 43 GiB gracias al PLE en FP8. La licencia es Apache 2.0.

Su relevancia actual radica en que permite servir un modelo MoE multimodal de contexto ultralargo en hardware de memoria unificada relativamente modesto (el autor lo valida en una NVIDIA GB10 con 121 GB), manteniendo una calidad practicamente identica a la version BF16 en las pruebas publicadas. Es una opcion atractiva para despliegues en vLLM con decodificacion especulativa MTP y cache KV en FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa con atencion hibrida (30 capas Gated DeltaNet + 10 capas Qwen Sparse Attention), 40 capas, encoder de vision de 27 bloques, 1 capa MTP nativa (`Qwen4MoeForConditionalGeneration`) |
| Parametros totales | 35B declarados por el autor; 28.653.850.619 reales en safetensors del checkpoint cuantizado |
| Parametros activos | ~3B por token (mas ~20B de embedding n-gram y ~2B de MTP) |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | W4A16 int4 (group_size=32, asimetrica) en backbone; FP8 e4m3 en PLE; BF16 en modulos criticos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, formato compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE dispersa de atencion hibrida: 40 capas en total, de las cuales 30 son Gated DeltaNet (atencion lineal) y 10 son Qwen Sparse Attention. El MoE cuenta con 256 expertos enrutados con top-8 mas un experto compartido. Incorpora una tabla de embedding n-gram PLE de 128 shards (lookup de 10M x 2048), un encoder de vision de 27 bloques y una capa MTP (multi-token prediction) nativa para decodificacion especulativa. La ventana de contexto alcanza 1.048.576 tokens.

Sobre el entrenamiento del modelo base no se proporciona informacion en la documentacion disponible (numero de tokens, composicion del dataset, uso de RLHF/DPO). La model card de esta cuantizacion solo describe el proceso de cuantizacion: W4A16 con group_size=32 asimetrica, calibrada sobre 256 muestras mixtas de chino, ingles, codigo y matematicas a 2048 tokens. Se cuantizan a int4 la atencion completa (q/k/v/o), los expertos enrutados y la cabeza MTP; se mantienen en BF16 Gated DeltaNet, Qwen Sparse Attention, hiper-conexiones, expertos compartidos, routers, normas, embeddings, `lm_head` y el encoder de vision. La tabla PLE se convierte a FP8 e4m3 con escala por tensor (rev.2), siguiendo la receta del release FP8 oficial con `scale = global_amax / 448 = 0.005126953125`.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento controlable mediante `reasoning_effort: high` o `enable_thinking: false`.
- Comprension de imagenes (pipeline image-text-to-text) gracias al encoder de vision de 27 bloques.
- Generacion de codigo y matematicas, con resultados validados en HumanEval y GSM8K.
- Capacidades multilingues: la calibracion incluye chino e ingles, y se reportan resultados en CMMLU; el conjunto completo de idiomas no esta documentado.
- Razonamiento sobre contexto ultralargo (hasta 1M tokens), validado con pruebas de needle a ~27k y ~109k tokens.
- Decodificacion especulativa mediante la capa MTP nativa (aceptacion ~78%, longitud media aceptada 1,78).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar contratos, informes o expedientes de cientos de miles de tokens en una sola pasada gracias a su ventana de 1M tokens, resumiendo o extrayendo informacion sin trocear el texto.
- Atencion al cliente con historial largo: conversaciones multi-turno con contexto de decenas de miles de tokens, manteniendo coherencia y usando el modo sin pensamiento para respuestas concisas.
- Procesamiento de imagenes y texto combinados: pipelines de extraccion de datos de capturas, formularios o documentos escaneados junto a instrucciones textuales, aprovechando el encoder de vision.
- Generacion de codigo en produccion: servir el modelo en vLLM con el parser de razonamiento Qwen y cache KV en FP8 para tareas de autocompletado, refactorizacion o generacion de tests.
- Razonamiento matematico asistido: resolucion de problemas paso a paso con el modo de pensamiento activado, adecuado para herramientas educativas o de verificacion.
- Despliegue en hardware de memoria unificada: servir el modelo en dispositivos como DGX Spark con 121 GB, ajustando `gpu-memory-utilization` a 0,80 para acomodar los ~19 GiB de PLE fijados en memoria.
- Evaluacion de contexto largo en investigacion: pruebas de recuperacion de informacion (needle-in-a-haystack) a escalas de 100k tokens o mas con latencia controlada mediante decodificacion especulativa.

## Benchmarks y rendimiento

Resultados publicados por el autor (n=50 por tarea, temperatura 0, semilla 42, contexto 131k, KV FP8, MTP spec=1), comparando la revision FP8-PLE con la revision BF16 y con una referencia NVFP4 de RadixArk:

| Tarea | FP8-PLE (este repo) | BF16-PLE (rev.1) | NVFP4 (RadixArk, ref) |
|---|---:|---:|---:|
| GSM8K (n=50) | 0,98 | 0,98 | 0,98 |
| CMMLU (n=50) | 0,86 | 0,82 | 0,84 |
| HumanEval (n=20) | 20/20 | 20/20 | 20/20 |
| Needle contexto largo (~27k / ~109k tok) | 2/2 | 2/2 | 2/2 |

Subconjunto de sanity check previo (rev.1, un solo stream en GB10): GSM8K 20/20, CMMLU 36/45, HumanEval 3/3, needle 32k-260k 4/4.

Rendimiento de inferencia reportado: aceptacion MTP ~78% (longitud media aceptada 1,78), ~55 tok/s a 8k de contexto y ~49 tok/s entre 128k y 250k de contexto.

## Requisitos de hardware

- VRAM/memoria estimada: ~45 GB de pesos en la revision actual; el autor indica ~43 GiB de descarga y ~19 GiB de PLE fijados en memoria del host.
- GPU validadas por el autor: NVIDIA GB10 (DGX Spark, 121 GB de memoria unificada) para produccion y evaluacion; A100 40G para la comparacion de calidad de tres brazos.
- Memoria unificada: en dispositivos de 128 GB conviene mantener `--gpu-memory-utilization 0.80` para compartir el presupuesto entre GPU, PLE fijado y overhead del motor.
- GPU de consumo: no se documenta soporte en GPUs de consumo; el tamano (~45 GB) y la necesidad de memoria fijada para el PLE lo hacen inviable en tarjetas de 24 GB sin offloading agresivo.
- Despliegue: vLLM con `--quantization compressed-tensors`, `--trust-remote-code`, plantilla de chat compatible, `--reasoning-parser qwen3`, `--kv-cache-dtype fp8_e4m3`, `--spec-method mtp --spec-tokens 1`. El loader debe respetar `text_config.ple_embedding_dtype = "float8_e4m3fn"`; verificado en la build vLLM Qwen4-Exp `v0.1.dev1+g6cddaa4dd`.
- Throughput: ~55 tok/s a 8k de contexto y ~49 tok/s a 128k-250k en GB10 con MTP spec=1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AWQ-INT4 (este) | 35B totales / ~3B activos | 1.048.576 | W4A16 + FP8 PLE | Apache 2.0 | ~45 GB, requiere loader con soporte PLE FP8 |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | 1.048.576 | BF16 | Apache 2.0 | Referencia de calidad; mayor huella de memoria |
| Qwen4-35B-A3B-FP8 | 35B totales / ~3B activos | 1.048.576 | FP8 | Apache 2.0 | Payload PLE identico segun el autor |
| NVFP4 (RadixArk) | 35B totales / ~3B activos | 1.048.576 | NVFP4 | no disponible | Referencia de calidad en las tablas del autor |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion int4 solo afecta al backbone; el checkpoint sigue ocupando ~45 GB por los modulos en BF16 y el PLE en FP8, por lo que no es un modelo ligero pese a la etiqueta INT4.
- Requiere un loader que soporte `text_config.ple_embedding_dtype`; cargadores que ignoren esta clave leeran mal los shards FP8. Como alternativa existe la rama `bf16-ple` (rev.1), que carga en cualquier runtime pero ocupa ~62 GiB.
- Los benchmarks publicados tienen tamanos de muestra pequenos (n=20 a n=50), por lo que las diferencias de calidad deben interpretarse con cautela.
- No se documentan sesgos conocidos, tasas de alucinacion ni el conjunto completo de idiomas soportados.
- El comportamiento de tool calling y de agentes no esta documentado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen4-35B-A3B en su model card original.
- El autor advierte que la comparacion de calidad se realizo en A100 40G y GB10; el rendimiento en otras plataformas puede variar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Brian6145/Qwen4-35B-A3B-AWQ-INT4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Documento de calidad: https://huggingface.co/Brian6145/Qwen4-35B-A3B-AWQ-INT4/blob/main/QUALITY.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
