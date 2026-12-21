# kusuriya-labs/Muse-Glimmer-1.5-30B-DFlash2-EXL3-INT8-4bpw

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-EXL3-INT8-4bpw es una cuantizacion EXL3-INT8 de 4 bits del modelo borrador (draft model) DFlash-2 de 2.770 millones de parametros, derivado de `meta-models/Muse-Glimmer-1.5-30B-assistant` y publicado por kusuriya-labs. No es un modelo de lenguaje autonomo: es un asistente de decodificacion especulativa que genera bloques de tokens candidatos (`block_size=16`) para el modelo objetivo `kusuriya-labs/Muse-Glimmer-1.5-30B-EXL3-INT8-4bpw`, reutilizando en tiempo de ejecucion los embeddings y el `lm_head` del modelo objetivo.

La relevancia de esta publicacion es practica: permite acelerar la inferencia del modelo objetivo de 30B en hardware AMD RDNA4 (Radeon AI PRO R9700, `gfx1201`) mediante el runtime `kusuriya-labs/shelf`, con un peso de solo 1,4794 GiB y una tasa efectiva de 4,5838 bpw. El autor reporta un speedup de 2,65x en decodificacion con prompt corto (85,93 tok/s frente a 32,40 tok/s en modo autorregresivo) y de 1,95x en contexto de 128K.

La arquitectura del borrador consta de 5 capas con atencion, MLP, proyecciones de convolucion dinamica y una proyeccion de fusion de taps (`fc`), con captura de activaciones en las capas `[1, 13, 25, 37, 49]` del modelo objetivo. Los pesos solo son compatibles con `shelf` en AMD RDNA4, no con Transformers, vLLM, SGLang ni ExLlamaV3 estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador DFlash-2 con convolucion dinamica y fusion de taps (5 capas) |
| Parametros totales | 794.170.880 (modelo borrador cuantizado); el modelo base DFlash-2 tiene 2,77B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 128K en las mediciones reportadas (depende del modelo objetivo) |
| Tipos de cuantizacion | EXL3-INT8: 5 bpw en atencion, 4 bpw en MLP, convoluciones y `fc`; 4,13 bits nominales, 4,5838 bpw efectivos en 46 tensores EXL3; normas en BF16/FP16 |
| Idiomas soportados | Ingles (en), japones (ja) |
| Licencia | Apache 2.0 (con Meta Muse Glimmer Usage Policy adicional) |
| Formato de pesos | safetensors (1 shard, 1.479.364.708 bytes) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa DFlash-2 de 5 capas. Cada capa combina atencion con proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` (20 modulos en total, cuantizados a 5 bpw), MLP con `gate_proj`, `up_proj` y `down_proj` (15 modulos a 4 bpw) y proyecciones de convolucion dinamica `attention_conv.kernel_projection` y `mlp_conv.kernel_projection` (10 modulos a 4 bpw). Una proyeccion `fc` de fusion de taps (1 modulo a 4 bpw) agrega las activaciones capturadas en las capas `[1, 13, 25, 37, 49]` del modelo objetivo. Las 23 normas y la `candidate_selector.hidden_projection` permanecen sin cuantizar en BF16/FP16.

La cuantizacion EXL3-INT8 usa codebook `mul1` (`0x00DCD12D`), `out_scales=always` y calibracion con 250 secuencias de 2.048 tokens. El autor reporta un RMSE de reconstruccion medio de 0,002170 (46/46 tensores EXL3 superan la validacion) y, frente a BF16 con cache KV `rotg4:k5v4`, una variacion de perplejidad de -0,552 %, KL medio de 0,0068 y acuerdo Top-1 del 96,48 %. No se dispone de informacion sobre el dataset de entrenamiento del borrador original, el numero de tokens ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no estan incluidos en la informacion disponible.

## Capacidades

- Generacion de bloques de tokens candidatos (`block_size=16`) para decodificacion especulativa del modelo objetivo Muse-Glimmer-1.5-30B.
- Aceleracion de inferencia en modo decode: speedup medido de 2,65x con prompt corto y 1,95x con contexto de 128K.
- Reutilizacion en tiempo de ejecucion de los embeddings y el `lm_head` del modelo objetivo, sin duplicar esos pesos.
- Captura de activaciones intermedias en las capas `[1, 13, 25, 37, 49]` del modelo objetivo mediante fusion de taps.
- Soporte de cache KV cuantizada `rotg4:k5v4` en el runtime `shelf`.
- No es un modelo autonomo: no genera texto por si solo, no soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Idiomas: hereda la cobertura del modelo objetivo (en, ja) para el texto que se decodifica.

## Casos de uso

- Servicio de inferencia de Muse-Glimmer-1.5-30B en produccion: emparejar este borrador con el modelo objetivo en `shelf-server` para reducir la latencia de decodificacion de 32,40 a 85,93 tok/s con prompt corto, manteniendo el mismo modelo de salida.
- Despliegue en una unica GPU AMD Radeon AI PRO R9700 de 32 GiB: el borrador ocupa 1,4794 GiB, lo que deja espacio para el modelo objetivo de 30B cuantizado y la cache KV en la misma tarjeta.
- Aplicaciones de chat con contexto largo: con 128K de contexto el borrador mantiene 63,19 tok/s y 3,542 tokens aceptados de media, adecuado para asistentes conversacionales con historial extenso.
- Generacion de codigo interactiva en IDE: la decodificacion especulativa reduce el tiempo por token en completaciones largas, escenario donde el overhead del borrador se amortiza.
- Procesamiento por lotes con prefill alto: el modelo objetivo alcanza 2.891 tok/s en prefill `pp2048`, combinable con el borrador para cargas mixtas de documentos largos.
- Evaluacion comparativa de cuantizaciones EXL3-INT8: el borrador sirve para medir el impacto de la cuantizacion en la tasa de aceptacion (mean accepted) frente a BF16 en un pipeline de investigacion.
- Integracion en pipelines de CI/CD de pruebas de rendimiento: `shelf` permite ejecutar benchmarks reproducibles de tokens por segundo y tasa de aceptacion sobre hardware ROCm.

## Benchmarks y rendimiento

Mediciones del autor en 1x AMD Radeon AI PRO R9700 (32 GiB) con `shelf` (`accd1db6`+) y `--kv-cache-dtype auto` (`rotg4:k5v4`), usando el modelo objetivo `Muse-Glimmer-1.5-30B-EXL3-INT8-4bpw`:

| Modo / carga | Throughput | Tokens aceptados medios | Speedup vs autorregresivo |
|---|---:|---:|---:|
| Autorregresivo base (`c=1`) | 32,40 tok/s | — | 1,00x |
| Decodificacion DFlash2 (prompt corto) | 85,93 tok/s | 3,984 | 2,65x |
| Decodificacion DFlash2 (contexto 128K) | 63,19 tok/s | 3,542 | 1,95x |
| Prefill del modelo objetivo (`pp2048`) | 2.891 tok/s | — | — |

Metricas de calidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| RMSE de reconstruccion | 0,002170 (46/46 tensores EXL3 PASS) |
| Variacion de perplejidad vs BF16 | -0,552 % |
| KL medio vs BF16 | 0,0068 |
| Acuerdo Top-1 vs BF16 | 96,48 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es evaluable de forma autonoma.

## Requisitos de hardware

- VRAM del borrador: 1,4794 GiB en disco y practicamente la misma huella en memoria al cargar (1 shard safetensors).
- VRAM total del sistema: el borrador se suma al modelo objetivo de 30B cuantizado; el autor lo valida en una Radeon AI PRO R9700 de 32 GiB con ambos modelos y cache KV en la misma GPU.
- GPU compatibles: exclusivamente AMD RDNA4 (`gfx1201`, Radeon AI PRO R9700) segun el autor; no hay soporte documentado para NVIDIA (A100, H100, RTX 4090) en esta publicacion.
- No cabe ni es utilizable en GPU consumer NVIDIA: el runtime `shelf` no soporta CUDA en la informacion disponible.
- Despliegue: solo mediante `kusuriya-labs/shelf` (`main`, commit `accd1db6` o posterior) con `shelf-server` y los flags `--model-dir`, `--dflash2-model-dir` y `--kv-cache-dtype auto`. No es compatible con Transformers, vLLM, SGLang, llama.cpp, Ollama, TGI ni ExLlamaV3.
- Latencia y throughput: 85,93 tok/s en prompt corto y 63,19 tok/s a 128K de contexto, con 2,65x y 1,95x de speedup respectivamente frente al modo autorregresivo (32,40 tok/s).
- Verificacion de integridad de los ficheros descargados mediante `sha256sum --check SHA256SUMS.txt`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-DFlash2-EXL3-INT8-4bpw (este) | 794M cuantizados (2,77B base) | 128K medidos | 85,93 tok/s, 2,65x speedup en R9700 | Apache 2.0 + Usage Policy | Solo `shelf` en AMD RDNA4 |
| Muse-Glimmer-1.5-30B-assistant (BF16, upstream) | 2,77B | No disponible | No disponible | Apache 2.0 + Usage Policy | No disponible en la informacion |
| Muse-Glimmer-1.5-30B-EXL3-INT8-4bpw (modelo objetivo) | 30B (cuantizado 4 bpw) | 128K medidos | 32,40 tok/s autorregresivo, 2.891 tok/s prefill | Apache 2.0 + Usage Policy | Solo `shelf` en AMD RDNA4 |

No se dispone de datos de otros borradores de decodificacion especulativa comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: no puede generar texto sin el modelo objetivo `Muse-Glimmer-1.5-30B-EXL3-INT8-4bpw`, del que depende para embeddings y `lm_head`.
- Incompatible con el ecosistema estandar: no funciona en Transformers, vLLM, SGLang, llama.cpp, Ollama, TGI ni ExLlamaV3.
- Restriccion de hardware severa: solo validado en AMD RDNA4 (`gfx1201`, Radeon AI PRO R9700) con `shelf` en commit `accd1db6` o posterior; no hay soporte CUDA documentado.
- Licencia: Apache 2.0, pero sujeta ademas a la Meta Muse Glimmer Usage Policy, que puede imponer restricciones adicionales al uso comercial respecto a la licencia base.
- Riesgo de alucinacion: el borrador propone tokens que el modelo objetivo verifica; una tasa de aceptacion baja degrada el speedup pero no la calidad final, siempre que el verificador del objetivo este correcto.
- Sesgos: no hay informacion sobre sesgos del borrador ni del modelo base en la documentacion disponible; los sesgos heredados del modelo objetivo no se han evaluado aqui.
- Idiomas: solo en y ja; el rendimiento en otros idiomas no esta documentado.
- Cuantizacion: la perdida medida es pequena (PPL -0,552 %, KL 0,0068, Top-1 96,48 %), pero se midio en un unico conjunto de calibracion (250 x 2.048 tokens) y en una sola GPU; la generalizacion a otras cargas no esta verificada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/kusuriya-labs/Muse-Glimmer-1.5-30B-DFlash2-EXL3-INT8-4bpw
- Modelo objetivo: https://huggingface.co/kusuriya-labs/Muse-Glimmer-1.5-30B-EXL3-INT8-4bpw
- Modelo base (draft DFlash-2): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Runtime y cuantizador `shelf`: https://github.com/kusuriya-labs/shelf
- Model card original: `SOURCE_MODEL_CARD.md` (en el repositorio)
- Licencia: `LICENSE` (en el repositorio)
- Politica de uso: `USAGE_POLICY.md` (en el repositorio)
