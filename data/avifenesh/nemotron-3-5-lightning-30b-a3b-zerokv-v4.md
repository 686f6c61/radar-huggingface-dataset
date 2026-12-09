# Avifenesh/Nemotron-3.5-Lightning-30B-A3B-ZeroKV-v4

## Resumen

Nemotron-3.5-Lightning-30B-A3B Zero-KV v4 es un drafter especulativo de 85,16 millones de parámetros diseñado para acelerar la inferencia del modelo objetivo `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, un transformer MoE de 30B parámetros totales y 3B activos de la familia Nemotron-H. Lo desarrolla el usuario Avifenesh en el marco de la competición White Circle Halo Post-Training Competition (pista `ft-nemotron`), y su función no es generar texto de forma autónoma, sino proponer tokens candidatos que el modelo grande verifica, reduciendo el coste por token generado.

La innovación central es que el drafter no mantiene caché KV propia ni tabla de vocabulario Markov: lee directamente las cachés NoPE-GQA paginadas del trunk objetivo en las cuatro capas de atención completa superiores (19, 26, 33, 42) mediante atención cruzada de copia cero, y proyecta los slots del borrador a través del `lm_head` congelado del modelo grande para quedarse con las 64 filas candidatas más probables (344 KB frente a 704 MB de vocabulario completo). Esto reduce el tráfico HBM en un factor de 2.048 y permite un drafter de cuatro capas paralelas con retroalimentación secuencial de tokens.

El resultado reportado por el autor es una aceleración geométrica de 1,296x sobre vLLM sin decodificación especulativa en una matriz de 116 celdas, y de 2,016x en verificación eager standalone, con un tamaño de artefacto de solo 0,4 GB. Es relevante porque demuestra que se puede obtener decodificación especulativa competitiva con un drafter dos órdenes de magnitud menor que los drafters publicados por NVIDIA (570M y 1,3B parámetros).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter especulativo de 4 capas paralelas con atención cruzada a caché KV del objetivo (`_TargetKvCrossAttention`) y celda de retroalimentación de tokens (`_TokenFeedbackCell`) |
| Parametros totales | 85.157.376 (162,42 MiB en BF16, 61 tensores) |
| Parametros activos | no aplica (el drafter no es MoE; el modelo objetivo sí es MoE 30B-A3B) |
| Longitud de contexto | no disponible de forma explícita; heredada del objetivo Nemotron-3.5-Lightning-30B-A3B (no especificada en la información) |
| Tipos de cuantizacion | BF16 (pesos publicados en safetensors); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (other) |
| Formato de pesos | safetensors (`model.safetensors`, `arm2_dual_state_ssm_gqa_tf.safetensors`) |

## Arquitectura y entrenamiento

El drafter es un bloque paralelo de cuatro capas que no dispone de caché KV ni de estado SSM propios (`mtp_use_target_kv: true`, `mtp_use_ssm_state: false`, `mtp_use_token_feedback: true`). En lugar de ello, realiza atención cruzada de copia cero sobre las cachés NoPE-GQA paginadas del trunk objetivo en las capas [19, 26, 33, 42] mediante `flash_attn_varlen_func` o SDPA. Los K slots del borrador se proyectan una sola vez a través del `lm_head` congelado del modelo objetivo, se recogen las 64 filas candidatas más probables (344 KB frente a 704 MB del vocabulario completo) y los slots 1..K-1 se refinan secuencialmente desde `enorm(embed_tokens(y_{j-1}))` mediante la celda de retroalimentación de tokens.

El repositorio incluye además una ablación controlada de profundidad emparejada (`arm2_dual_state_ssm_gqa_tf.safetensors`, 106,15M parámetros, 81 tensores) que activa `mtp_use_ssm_state: true` y `mtp_ssm_pairing: preceding`, leyendo estados recurrentes Mamba-2 en [18, 25, 32, 41] junto con las cachés GQA en [19, 26, 33, 42]. El entrenamiento se realizó sobre el dataset `Avifenesh/nemotron-zerokv-onpolicy-multidomain`, de política on-policy y multidominio, según indica la model card; no se detallan el número de tokens, la composición exacta del corpus ni si hubo RLHF o DPO. La configuración recomendada de despliegue en vLLM usa un schedule dinámico `1-16:3,17-128:2` o estático `K=2`.

## Capacidades

- Decodificación especulativa: propone tokens candidatos que el modelo objetivo verifica de forma sin pérdida (lossless), con un tamaño medio de tokens aceptados `tau = 3,912` en la verificación eager reportada.
- Lectura de caché KV del objetivo: consume directamente las cachés NoPE-GQA paginadas del trunk sin duplicar memoria KV ni SSM (0,00 bytes extra).
- Proyección de vocabulario restringida: usa el `lm_head` congelado del objetivo y recoge las 64 filas candidatas, sin tabla de vocabulario Markov propia.
- Refinamiento secuencial intra-bloque: la celda de retroalimentación de tokens refina los slots 1..K-1 a partir del embedding del token anterior.
- Integración con vLLM: soportada a través de `scripts/inference/serve_vllm_zero_kv` en el entorno `halo:vllm-0.32.0`.
- Verificación standalone: script `nemotron_dual_state_verify.py` para comprobación de pérdida cero.
- No es un modelo generativo autónomo: no se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo propias; todas ellas dependen del modelo objetivo Nemotron-3.5-Lightning-30B-A3B.

## Casos de uso

- Servicio de inferencia de alto rendimiento del Nemotron-3.5-Lightning-30B-A3B: desplegar el drafter junto al objetivo en vLLM para elevar el throughput agregado en cargas de chat y generación de texto, aprovechando la aceleración de 1,296x reportada en la matriz de 116 celdas.
- Atención al cliente automatizada: el drafter acelera conversaciones multi-turno (evaluadas con Turnos 1..4) manteniendo la calidad del objetivo, lo que reduce el coste por token en despliegues con contexto largo.
- Generación de código en producción: la matriz de evaluación incluye el dominio `code`, de modo que el drafter está validado en cargas de autocompletado y generación de código, donde la latencia por token es crítica.
- Flujos agénticos: el dominio `agentic` forma parte de la matriz de 116 celdas, por lo que el drafter es adecuado para pipelines multi-paso con tool calling heredado del modelo objetivo.
- Salidas estructuradas (JSON, SQL, formularios): el dominio `structured` está cubierto en la evaluación, lo que respalda su uso en extracción y validación de datos con formato rígido.
- Despliegue en hardware Blackwell de gama profesional: validado en 1x RTX PRO 6000 Blackwell 96 GB, encaja en estaciones de trabajo con una sola GPU de 96 GB para servir el objetivo de 30B-A3B con decodificación especulativa.
- Investigación en decodificación especulativa: el par de checkpoints (principal y ablación dual-state) permite comparar estrategias de lectura de estado (solo GQA frente a GQA+Mamba-2) con una diferencia de 21M parámetros entre ambos.

## Benchmarks y rendimiento

Matriz de 116 celdas en `halo:vllm-0.32.0`, 1x RTX PRO 6000 Blackwell 96 GB, con `C in {1, 2, 4, 8, 16, 32, 48, 64, 96, 128}`, `P in {64, 512, 2048, 8192}`, Turnos 1..4 y 4 dominios (prose, code, agentic, structured):

| Brazo de servicio | Params | Geomean 116 celdas (tok/s) | Aceleración vs Plain | Bloques KV (% retenido) | Geomean `C >= 48` |
|---|---:|---:|---:|---:|---:|
| Zero-KV v4 (`model.safetensors`, dinámico `1-16:3,17-128:2`) | 85,2M | 688,83 | 1,296x | 1.919 (96,9%) | 1,203x |
| Zero-KV v4 Dual-State (`arm2_dual_state_ssm_gqa_tf.safetensors`) | 106,2M | 682,54 | 1,284x | 1.915 (96,7%) | 1,193x |
| Zero-KV v4 (`model.safetensors`, estático `K=2`) | 85,2M | 679,80 | 1,279x (116/116 victorias) | 1.938 (97,9%) | 1,269x (pico 3.712 tok/s) |
| DSpark-BF16 de NVIDIA (ajustado) | 570M | 666,89 | 1,255x | 1.632 (82,4%) | 0,693x |
| 1.30B Release MTP de NVIDIA (`K=1`) | 1.300M | 634,90 | 1,195x | 1.484 (75,0%) | 1,185x |
| DFlash-BF16 de NVIDIA (ajustado) | 570M | 556,25 | 1,047x | 845 (42,7%) | 0,734x |
| vLLM sin decodificación especulativa | — | 531,44 | 1,000x | 1.980 (100,0%) | 1,000x |

Verificación eager standalone en `halo:blackwell-1.3.0`, 3 repeticiones, 16 prompts disjuntos x 128 tokens a `temperature=0.0`: `model.safetensors` alcanza 81,818 ± 0,529 tok/s (2,016x frente a 40,585 ± 0,158 tok/s de AR plano), con `tau = 3,912` tokens aceptados de media.

## Requisitos de hardware

- VRAM del drafter: 162,42 MiB en BF16 para `model.safetensors`; 202,47 MiB para la ablación dual-state. No añade bytes de caché KV ni SSM.
- VRAM del objetivo: el Nemotron-3.5-Lightning-30B-A3B-BF16 requiere el grueso de la memoria; la configuración de referencia usa una RTX PRO 6000 Blackwell de 96 GB.
- GPU validadas: RTX PRO 6000 Blackwell 96 GB (entorno `halo:blackwell-1.3.0`). No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: el drafter en sí cabe en cualquier GPU consumer, pero el modelo objetivo de 30B-A3B en BF16 no cabe en GPUs de 24 GB sin cuantización; no se documenta una ruta cuantizada para el objetivo.
- Despliegue: vLLM 0.32.0 (entorno `halo:vllm-0.32.0`) mediante `scripts/inference/serve_vllm_zero_kv`; verificación standalone con `scripts/inference/nemotron_dual_state_verify.py`. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Throughput: pico de 3.712 tok/s en el brazo estático `K=2` con `C >= 48`; geomean de 688,83 tok/s en la matriz completa con schedule dinámico.

## Comparativa con modelos similares

| Modelo | Params | Tipo | Geomean 116 celdas (tok/s) | Aceleración vs Plain | Licencia |
|---|---:|---|---:|---:|---|
| Zero-KV v4 (este) | 85,2M | Drafter GQA + token-feedback | 688,83 | 1,296x | nvidia-open-model-license |
| Zero-KV v4 Dual-State | 106,2M | Drafter GQA + Mamba-2 + token-feedback | 682,54 | 1,284x | nvidia-open-model-license |
| NVIDIA DSpark-BF16 (ajustado) | 570M | Drafter publicado por NVIDIA | 666,89 | 1,255x | no disponible en la información |
| NVIDIA 1.30B Release MTP (`K=1`) | 1.300M | Drafter MTP publicado por NVIDIA | 634,90 | 1,195x | no disponible en la información |
| NVIDIA DFlash-BF16 (ajustado) | 570M | Drafter publicado por NVIDIA | 556,25 | 1,047x | no disponible en la información |

El drafter logra la mayor aceleración con el menor número de parámetros de la comparativa (6,7x menos que DSpark y 15,3x menos que el MTP de 1,3B), y mantiene el mayor porcentaje de bloques KV retenidos (96,9% frente a 82,4% de DSpark y 75,0% del MTP). En el régimen de alta concurrencia (`C >= 48`) supera a DSpark (0,693x) y DFlash (0,734x), que pierden rendimiento frente a Plain en ese tramo.

## Limitaciones y advertencias

- Dependencia estricta del objetivo: solo funciona con `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` en la revisión `a9904d24bcc1d289a1950fa9d2b978c47cf903b9`; no es reutilizable con otros modelos.
- No es un modelo generativo: no debe desplegarse de forma autónoma ni evaluarse con benchmarks de conocimiento (MMLU, HumanEval, GSM8K); su rendimiento se mide en tokens aceptados y throughput.
- Aceleración modesta: la ganancia geomean es de 1,296x (1,279x en modo estático), no un múltiplo grande; el beneficio en `C >= 48` cae a 1,203x con el schedule dinámico.
- Licencia NVIDIA Open Model License: conviene revisar los términos para uso comercial, redistribución y atribución antes de producción.
- Idiomas no documentados: la model card no especifica cobertura lingüística; cualquier limitación idiomática proviene del modelo objetivo.
- Sin datos de sesgo ni alucinación: al ser un drafter verificado por el objetivo, la calidad final la determina el verificador, pero no se publican análisis de sesgo.
- Madurez temprana: 0 descargas y 0 likes en el momento de la consulta, creado el 2026-12-09; no hay validación independiente de los resultados reportados por el autor.
- Entorno de evaluación acotado: todas las cifras proceden de una única RTX PRO 6000 Blackwell 96 GB y de los entornos `halo:vllm-0.32.0` / `halo:blackwell-1.3.0`; no se documenta comportamiento en otras GPU ni en otros servidores de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Avifenesh/Nemotron-3.5-Lightning-30B-A3B-ZeroKV-v4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/Avifenesh/nemotron-zerokv-onpolicy-multidomain
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Paper de decodificación especulativa (referencia general): no disponible en la información proporcionada
- Blog o demo del autor: no disponible en la información proporcionada
