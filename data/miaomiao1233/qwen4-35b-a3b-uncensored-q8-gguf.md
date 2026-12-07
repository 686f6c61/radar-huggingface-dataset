# miaomiao1233/Qwen4-35B-A3B-Uncensored-Q8-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored es una variante "abliterated" (sin mecanismos de rechazo) del modelo multimodal Qwen4-35B-A3B de Alibaba, publicada por el usuario miaomiao1233. El repositorio empaqueta tres formatos verificados matematicamente en un solo lugar: safetensors en FP8 nativo, GGUF Q8_0 y GGUF UD-Q4_K_XL, de modo que distintas pilas de servicio (vLLM, SGLang, llama.cpp, Strata) y distintos niveles de VRAM (24, 40 y 80-96 GB) funcionan sin interferencias.

El modelo base es un transformer de tipo MoE con capacidades de imagen-texto (pipeline image-text-to-text), pensado para generacion de texto, razonamiento, codigo y comprension visual. La edicion abliterated modifica unicamente 78 modulos residuales en las capas 8 a 33 mediante una base ortogonal de rechazo de rango 2; el resto de pesos (capas 0-7, 34-39, routers MoE, torre de vision y cabezas MTP) permanece byte a byte identico al original.

Es relevante ahora porque ofrece una alternativa sin censura con degradacion de calidad medida y cuantificada: el autor reporta entre 1 y 3 por ciento de delta frente a Q8_0 en el cuantizado UD-Q4_K_XL, con 0 de 20 rechazos, y velocidades de 151-183 tok/s en A100-40GB. El repo acumula 69.239 descargas y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con capas GatedDeltaNet/SSM y cabezas MTP de decodificacion especulativa |
| Parametros totales | 56.823.261.843 (dato real de safetensors) |
| Parametros activos | no disponible (el nombre del modelo indica A3B, ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | 256K tokens (usado en las pruebas con KV fp16) |
| Tipos de cuantizacion | FP8 nativo (float8_e4m3fn, bloque 128x128), Q8_0 GGUF, UD-Q4_K_XL GGUF (Q8_0/Q6_K/Q5_K/IQ4_NL) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP8, 33 shards), GGUF (Q8_0 y UD-Q4_K_XL) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE multimodal que combina atencion lineal (linear_attn), atencion estandar (self_attn), expertos compartidos y enrutados, una torre de vision y cabezas MTP (multi-token prediction) para decodificacion especulativa. Incluye una tabla n-gram por capa (per_layer_token_embd) de 20,5B parametros y componentes SSM (GatedDeltaNet) con permutacion de cabezas V especifica de llama.cpp.

El proceso de abliteration aplica una edicion de rango 2 ortogonal (escala s = 1,5) sobre 78 modulos que escriben en el residual, en las capas 8 a 33: linear_attn.out_proj, self_attn.o_proj, mlp.shared_expert.down_proj y mlp.experts.down_proj. La verificacion reporta mean_refusal_ratio = 0,500180 (objetivo 0,5), mean_refusal_cos = -0,999391 y cero valores NaN/Inf en FP8. En el Q8_0 se editaron 78 tensores (7,15 GiB de 55,32 GiB) y 804 de 882 quedaron intactos. La deriva de aceptacion MTP paso de 37,91 por ciento a 38,06 por ciento tras la edicion. No se dispone de informacion sobre el dataset de entrenamiento original, numero de tokens ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagen y texto (pipeline image-text-to-text).
- Generacion de codigo y matematicas (capacidad esperada del modelo base, sin benchmarks especificos en la informacion).
- Decodificacion especulativa mediante cabezas MTP (aceptacion ~38 por ciento, longitud media 2,14).
- Modo de razonamiento configurable (reasoning_effort=high) con etiquetas think.
- Despliegue en vLLM, SGLang, llama.cpp, Strata y TensorRT-LLM.
- Comportamiento sin censura: 0 de 20 rechazos en la evaluacion del autor.
- Soporte de vision completa en llama.cpp con mmproj-BF16.
- Soporte de tool calling y agentes: no confirmado en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y rechazo: permite estudiar como responde un modelo cuando se eliminan los mecanismos de refusal, comparando directamente contra el Qwen4 original con la misma arquitectura.
- Despliegue en GPU de 24 GB: el UD-Q4_K_XL (33,75 GiB) cabe en L4, RTX 4090 o RTX 3090 y ofrece 151-183 tok/s en A100-40GB, adecuado para prototipos locales de asistentes conversacionales.
- Servicio de alto rendimiento en H100/H200: el FP8 nativo (60,17 GB) se ejecuta en vLLM o SGLang sobre 80-96 GB con contexto de 256K, util para atencion al cliente con documentos largos.
- Procesamiento de documentos con imagenes: la torre de vision permite extraer y razonar sobre contenido de capturas, graficos o formularios escaneados en pipelines de digitalizacion.
- Generacion de codigo en produccion: el soporte de llama.cpp y Strata con MTP acelera la inferencia en entornos con restricciones de VRAM, integrable en herramientas de autocompletado.
- Experimentacion con contexto largo: los 256K tokens con KV fp16 permiten analisis de repositorios completos o auditorias de contratos extensos en una sola pasada.
- Evaluacion de cuantizaciones: el repo incluye auditorias JSON con metricas de rechazo y deriva, util para comparar FP8, Q8_0 y Q4_K_XL en la misma tarea.

## Benchmarks y rendimiento

| Benchmark | Q8_0 oficial (Strata pre-MTP) | FP8 abliterated (vLLM 0.35.0rc1) | Q8_0 abliterated (llama.cpp/Strata) | UD-Q4_K_XL abliterated (Strata + 2B MTP) |
|---|---|---|---|---|
| VRAM en A100 (256K ctx) | ~39,0 GiB (KV fp16) | 37,0 GiB (8 GB offload) | 39,0 GiB (KV fp16, Strata) / 38,2 GiB (96K q8_0, llama.cpp) | 30,3 GiB (KV fp16, 100% residente) |
| Velocidad prosa (off, 400t) | 55,7 tok/s | 5,5-6,8 tok/s (1-seq) | 70,4 tok/s (Strata+MTP) / 62,3 tok/s (resto truncado en la informacion) | 151-183 tok/s |

El autor reporta para UD-Q4_K_XL un delta de 1-3 por ciento frente a Q8_0, mean_refusal_ratio = 0,499984, mean_refusal_cos = -0,999898 y min_orth_cos = 0,99999. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 30,3 GiB para UD-Q4_K_XL con KV fp16 y 256K de contexto; ~37-39 GiB para FP8/Q8_0; 55,32 GiB para Q8_0 completo.
- GPU recomendadas: A100-SXM4-40GB (referencia de las pruebas), H100, H200, RTX 5090, RTX PRO 6000 para FP8 en 80-96 GB.
- Consumer GPU: UD-Q4_K_XL cabe en 24 GB (L4, RTX 4090, RTX 3090); FP8 requiere 80-96 GB.
- Despliegue: vLLM, SGLang, llama.cpp (con vision y MTP), Strata, TensorRT-LLM y Transformers.
- Throughput: 151-183 tok/s en A100-40GB con UD-Q4_K_XL y MTP; 70,4 tok/s con Q8_0 en Strata+MTP; 5,5-6,8 tok/s con FP8 en vLLM a una secuencia.
- Contexto: 256K con KV fp16; 96K con KV q8_0 en llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | 56,8B totales | 256K | FP8, Q8_0, Q4_K_XL | Apache-2.0 | Abliterated, 0/20 rechazos |
| Qwen/Qwen4-35B-A3B | no disponible | 256K (segun pruebas) | BF16/FP8 | Apache-2.0 | Base oficial con censura |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | safetensors | Apache-2.0 | Fuente de la base ortogonal de rechazo |
| unsloth/Qwen4-35B-A3B-GGUF | no disponible | no disponible | GGUF | Apache-2.0 | Base del UD-Q4_K_XL |

No se dispone de datos de rendimiento comparativo frente a modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion del rechazo puede aumentar la generacion de contenido danino, sesgado o inapropiado; no es apta para produccion sin filtros externos.
- Riesgo de alucinacion propio de los modelos generativos, agravado por la perdida de senales de seguridad.
- La cuantizacion UD-Q4_K_XL introduce un delta de 1-3 por ciento frente a Q8_0, medido por el autor pero no verificado de forma independiente.
- Los benchmarks son de un unico autor y una unica GPU (A100-40GB); no hay validacion externa.
- Idiomas soportados no documentados; el rendimiento multilingue no esta verificado.
- La licencia Apache-2.0 permite uso comercial, pero el contenido generado sin censura puede incumplir normativas locales.
- El repo pesa 163,8 GB; la descarga completa requiere espacio considerable.
- La velocidad FP8 en vLLM (5,5-6,8 tok/s) es notablemente baja frente a llama.cpp/Strata; conviene validar la configuracion antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/miaomiao1233/Qwen4-35B-A3B-Uncensored-Q8-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Fuente de la base de rechazo: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- GGUF oficial: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- GGUF de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- README en chino: ./README_zh.md (dentro del repositorio)
