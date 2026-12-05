# beanscrack/Qwen4-35B-A3B-NVFP4-CodeMTP

## Resumen

Qwen4-35B-A3B-NVFP4-CodeMTP es una variante comunitaria del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario beanscrack. Se trata de una cuantizacion NVFP4 (formato de 4 bits de NVIDIA, via ModelOpt) del modelo base, acompanada de una cabeza de borrador MTP (multi-token prediction) reentrenada especificamente para codigo. El modelo principal es byte a byte identico a la release NVFP4 base; solo cambian 28 de las 31 tensores `mtp.*`, lo que permite acelerar la decodificacion especulativa sin alterar las salidas.

La relevancia de esta ficha es practica: no modifica las capacidades del modelo, sino su velocidad de inferencia. Segun el autor, la nueva cabeza eleva la longitud media de aceptacion de 2,42 a 2,82 en cargas de codigo, lo que se traduce en mejoras de throughput de entre el 15% y el 17% con la misma configuracion de vLLM. Combinado con un parche opcional de vocabulario de borrador, el stack completo alcanza un +39% a una peticion y un +28% a cuatro peticiones concurrentes frente a vLLM estandar con la cabeza original.

El modelo es un MoE con 56.823.261.843 parametros totales segun los safetensors (denominacion comercial "35B-A3B", con aproximadamente 3.000 millones de parametros activos por token), pipeline image-text-to-text, licencia Apache 2.0 y un repositorio de 47,3 GB. Esta pensado para desplegarse en GPUs Blackwell (SM100/SM120) con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion dispersa y cabeza MTP para decodificacion especulativa |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | aproximadamente 3.000 millones por token (denominacion A3B) |
| Longitud de contexto | 32.768 tokens en la configuracion de ejemplo de vLLM (maximo nativo no disponible) |
| Tipos de cuantizacion | NVFP4 (4 bits, ModelOpt) para el modelo principal; cabeza MTP en BF16 completa o FP8 con vocabulario reducido |
| Idiomas soportados | no disponible (la model card remite a la del modelo upstream) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, `model-0000X-of-00004.safetensors`); cabeza suelta en `mtp_head/mtp-coding-head.safetensors` (1,7 GB) |

## Arquitectura y entrenamiento

El modelo principal es un transformer MoE cuantizado a NVFP4 mediante ModelOpt de NVIDIA. Incluye atencion dispersa (sparse attention) con un indexador propio y una cabeza MTP que actua como modelo borrador en decodificacion especulativa: propone varios tokens que el modelo principal verifica con su cabeza completa. La cuantizacion NVFP4 exige hardware Blackwell (SM100 o SM120) para su inferencia.

La cabeza MTP se entreno por autodestilacion: aprende a predecir lo que genera este mismo modelo NVFP4, sin necesidad de etiquetas humanas. Los datos son 3.788 prompts de codigo de hasta 400 tokens, extraidos de nvidia/OpenCodeReasoning (2.503, filas de code_contests), nvidia/Nemotron-SFT-OpenCode-v1 y deepmind/code_contests. El entrenamiento se limita a secuencias de hasta 2.000 tokens, aunque las pruebas del autor muestran que la ganancia se mantiene en contextos de 15.000 tokens. La innovacion tecnica clave es que la verificacion del modelo principal garantiza que las salidas no cambian: una mejor cabeza solo altera la velocidad, nunca el resultado.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Generacion de codigo y razonamiento sobre codigo, ambito en el que se entreno la cabeza MTP.
- Procesamiento image-text-to-text (pipeline declarado en la model card).
- Decodificacion especulativa MTP con hasta 3 tokens borrador por paso (valor optimo medido).
- Compatibilidad con el parche opcional de vocabulario de borrador (`draft_vocab_ids`), que restringe la cabeza a 49.152 tokens frecuentes en codigo.
- Tool calling y capacidades de agente: no disponible en la informacion proporcionada (dependen del modelo upstream).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: la model card menciona configuraciones con "thinking off"; el detalle de modos no esta disponible.

## Casos de uso

- Servicio de autocompletado de codigo en IDE: el modelo puede generar sugerencias multi-linea con baja latencia gracias a la decodificacion especulativa MTP, que reduce el tiempo por token en un 15-17% con la misma configuracion de vLLM.
- Generacion de tests unitarios: el benchmark del autor usa prompts de codigo Python real de 5K-18K tokens pidiendo modulos pytest; el modelo mantiene una longitud de aceptacion de 3,59 en esos contextos, lo que lo hace adecuado para pipelines de generacion de pruebas sobre repositorios.
- Asistente de refactorizacion en CI/CD: con 32K de contexto configurado y tool calling heredado del modelo base, puede integrarse en pipelines que analizan diffs y proponen cambios verificables.
- Atencion a desarrolladores en documentacion tecnica: el modelo procesa image-text-to-text, por lo que puede responder sobre capturas de pantalla de errores o diagramas junto con texto.
- Despliegue en infraestructura Blackwell de alta densidad: con NVFP4 y 47,3 GB de pesos, permite servir el modelo en una sola GPU RTX PRO 6000 Blackwell de 96 GB con margen para cache KV.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el repositorio incluye la cabeza suelta y el script `splice_mtp_head.py` para reproducir los experimentos sobre la release base.
- Generacion de codigo en produccion con vLLM: el comando de servicio es identico al de la release base, sin parches ni flags adicionales, lo que simplifica la sustitucion en despliegues existentes.

## Benchmarks y rendimiento

Datos medidos por el autor en RTX PRO 6000 Blackwell (SM120, 96 GB) con vLLM (commit `ce124f7`), `num_speculative_tokens: 3`, thinking off y decodificacion greedy.

Benchmark de codigo (12 prompts, 512 tokens de salida, `vllm bench serve`, media de 2 ejecuciones):

| Metrica | Cabeza MTP original | Cabeza de codigo (esta) | Ganancia |
|---|---|---|---|
| 1 peticion (tok/s) | 254,7 | 297,3 | +16,7% |
| 4 peticiones concurrentes (tok/s total) | 624,7 | 719,1 | +15,1% |
| Longitud media de aceptacion | 2,42 | 2,82 | +0,40 |

GSM8K (primeras 200 preguntas, 32 peticiones concurrentes, thinking off):

| Metrica | Cabeza original | Cabeza de codigo |
|---|---|---|
| Longitud media de aceptacion | 2,90 | 3,44 |
| Aceptacion por posicion | 0,93 / 0,65 / 0,31 | 0,93 / 0,82 / 0,69 |
| Precision | 98,5% | 99,5% |

Contexto largo en codigo (6 prompts de 5K-18K tokens, media 15,3K, 1.500 tokens de salida, 1 peticion):

| Metrica | Cabeza original | Cabeza de codigo |
|---|---|---|
| Longitud media de aceptacion | 2,92 | 3,59 |
| Aceptacion por posicion | 0,96 / 0,67 / 0,29 | 0,95 / 0,87 / 0,77 |
| tok/s de salida (con prefill) | 291 | 354 (+22%) |

Con el parche opcional de vocabulario de borrador (49.152 tokens de codigo, cabeza FP8, `--moe-backend marlin`):

| Metrica | Cabeza original | Cabeza de codigo |
|---|---|---|
| 1 peticion (tok/s) | 304,5 | 354,0 (+16,3%) |
| 4 peticiones concurrentes (tok/s) | 738,8 | 798,7 (+8,1%) |
| Longitud media de aceptacion | 2,39 | 2,80 |

Barrido de `num_speculative_tokens` con el parche (1 peticion / 4 peticiones, tok/s): 2 → 327,0 / 767,7; 3 → 354,0 / 798,7; 4 → 349,8 / 697,9; 5 → 361,9 / 729,2. El valor 3 es el mejor equilibrio global. Frente a vLLM estandar con la cabeza original, el stack completo supone +39% a 1 peticion y +28% a 4 peticiones.

## Requisitos de hardware

- GPU Blackwell obligatoria para NVFP4: SM100 o SM120 (por ejemplo, RTX PRO 6000 Blackwell de 96 GB, B200, GB200).
- VRAM estimada: los pesos ocupan 47,3 GB; con cache KV para 32.768 tokens y `--gpu-memory-utilization 0.90` cabe en una GPU de 96 GB. No se dispone de estimaciones para otras longitudes de contexto.
- No es compatible con GPUs consumer Ampere o Ada (RTX 3090, RTX 4090) por el formato NVFP4.
- Despliegue recomendado: vLLM con `--speculative-config '{"method":"mtp","num_speculative_tokens":3}'` y `--trust-remote-code`.
- Parche opcional `patches/vllm/0001-mtp-draft-vocab-ids.patch` contra vLLM `ce124f7` para el vocabulario de borrador reducido; no es upstream.
- El parche `0002-sm120-skinny-gemm-plans.patch` se midio como neutro (dentro del ruido) y se incluye solo como referencia.
- Throughput medido: 297,3 tok/s a 1 peticion y 719,1 tok/s totales a 4 peticiones concurrentes en codigo; 354 tok/s en contexto largo de 15K.
- Latencia: no disponible de forma desagregada (solo tok/s agregados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-CodeMTP (este) | 56,8B totales, ~3B activos | 32K configurado | NVFP4 + cabeza MTP de codigo | Apache 2.0 | +15-17% tok/s frente a la release NVFP4 base |
| beanscrack/Qwen4-35B-A3B-NVFP4 (base) | 56,8B totales, ~3B activos | 32K configurado | NVFP4 | Apache 2.0 | Misma calidad, cabeza MTP original; sirve de referencia de velocidad |
| Qwen/Qwen4-35B-A3B (upstream) | 56,8B totales, ~3B activos | no disponible | BF16 (presumiblemente) | Apache 2.0 | Modelo original sin cuantizar; requiere mas VRAM |

No se dispone de datos de benchmarks del modelo upstream ni de otras alternativas cuantizadas en la informacion proporcionada, por lo que la comparacion de rendimiento se limita a las cifras de velocidad del propio autor.

## Limitaciones y advertencias

- Release comunitaria: no esta hecha ni respaldada por Qwen ni por NVIDIA. Para capacidades, uso previsto, limitaciones y licencia debe consultarse la model card upstream.
- La cabeza MTP se entreno solo con prompts de codigo de hasta 400 tokens y secuencias de hasta 2.000 tokens; en trafico no relacionado con codigo la ganancia puede reducirse.
- El parche de vocabulario de borrador fijo de 49.152 tokens penaliza la aceptacion en trafico no codigo, especialmente en alfabetos no latinos.
- La precision no cambia por diseno (la verificacion la hace el modelo principal); la diferencia de 2 preguntas en GSM8K es no determinismo de batching a temperatura 0.
- NVFP4 requiere hardware Blackwell; no hay soporte para GPUs anteriores.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; deben evaluarse sobre el modelo upstream.
- Idiomas soportados: no disponible.
- El parche `draft_vocab_ids` es local y no forma parte de vLLM upstream; la funcionalidad equivalente esta en revision en el PR #67897.
- Uso comercial permitido por Apache 2.0, sujeto a las condiciones de la licencia del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beanscrack/Qwen4-35B-A3B-NVFP4-CodeMTP
- Release NVFP4 base: https://huggingface.co/beanscrack/Qwen4-35B-A3B-NVFP4
- Modelo upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de vLLM usado como build: https://github.com/vllm-project/vllm/pull/71659
- PR upstream de vocabulario de borrador: https://github.com/vllm-project/vllm/pull/67897
- Dataset nvidia/OpenCodeReasoning: https://huggingface.co/datasets/nvidia/OpenCodeReasoning
- Dataset deepmind/code_contests: https://huggingface.co/datasets/deepmind/code_contests
