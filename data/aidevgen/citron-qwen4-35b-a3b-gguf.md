# aidevgen/Citron-Qwen4-35B-A3B-GGUF

## Resumen

Citron-Qwen4-35B-A3B-GGUF es una cuantizacion GGUF de tipo MoE derivada de Qwen/Qwen4-35B-A3B, publicada por aidevgen el 15 de diciembre de 2026. Se trata de una variante intermedia de investigacion, identificada internamente como `R1B_e3`, que parte de la receta de tensores densos de Pomelo y anade una reduccion de los expertos enrutados a Q3_K en las 40 capas MoE activas.

El modelo ocupa unos 28 GB en dos ficheros GGUF (16,49 GB + 11,52 GB) y emplea la arquitectura `qwen4exp` con pesos totales de 56.376.690.560 parametros. Su relevancia es fundamentalmente metodologica: documenta de forma publica que bajar los expertos enrutados a Q3_K, tanto sobre la receta de Mango como sobre la de Pomelo, empuja la divergencia KL fuera del presupuesto de calidad aprobado por el propio autor.

El autor declara explicitamente que esta variante fallo su quality gate y no se recomienda para produccion. Se mantiene publica por transparencia de investigacion, no como fichero distribuible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (MoE, con bloque MTP de prediccion del siguiente token) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | no disponible (el nombre del modelo indica 35B totales y 3B activos, dato no confirmado en la informacion proporcionada) |
| Longitud de contexto | no disponible (el comando de ejemplo usa `-c 8192`) |
| Tipos de cuantizacion | Mezcla por tensor: Q3_K (expertos enrutados `ffn_gate_exps`, `ffn_up_exps`, `ffn_down_exps`), Q4_K (`ssm_beta_alpha`, tensores hyper-connection `hc_attn_up`, `hc_ffn_up`, `hc_attn_down_inject`, `hc_ffn_down_inject`, `output.weight`), Q5_K (`token_embd.weight`, bloque 40 MTP), Q6_K (`attn_q`, `attn_k`, `attn_v`, `attn_output`), Q8_0 (expertos compartidos `ffn_*_shexp`) |
| Idiomas soportados | en |
| Licencia | aidevgen-community-license-1.0 (`license: other`) |
| Formato de pesos | GGUF (dos partes, 28,0 GB en total) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 40 capas MoE activas y un bloque 40 adicional de MTP (multi-token prediction) que esta variante deja en Q5_K y que no se utiliza en las pruebas. La cuantizacion emplea una receta mixta por tensor: los tensores densos criticos se mantienen en Q6_K (proyecciones de atencion) y Q8_0 (expertos compartidos), mientras que los expertos enrutados se degradan a Q3_K, que es precisamente el cambio que provoca la perdida de calidad.

No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada. Respecto a innovaciones tecnicas de la cuantizacion, el autor menciona el uso de `imatrix` (etiqueta del repo) y una pila de optimizaciones de velocidad `AIDEV_*` en el motor aidevgen, ademas de decodificacion especulativa con borrador MTP (`--spec-type draft-mtp`, con `draft_vocab_65536.txt`).

## Capacidades

- Generacion de texto conversacional en ingles (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Soporte de plantillas de chat mediante `--jinja` en llama-server.
- Decodificacion especulativa con borrador MTP integrado en el bloque 40.
- Capacidad de ejecucion en CPU con el motor aidevgen o llama.cpp/ik_llama.cpp.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento con etiquetas think en la informacion disponible.
- Capacidades multilingues: solo ingles segun el campo `language`.

## Casos de uso

- Investigacion sobre cuantizacion de MoE: reproducir el protocolo de quality gate (divergencia KL sobre 10 fragmentos con `n_ctx=512`) para comparar recetas de cuantizacion de expertos enrutados.
- Referencia negativa en estudios de degradacion: usar Citron como ejemplo documentado de que Q3_K en expertos enrutados supera el presupuesto de perdida aceptable (KLD 0,137 frente al limite de 0,10).
- Validacion de motores de inferencia: probar la compatibilidad de llama.cpp (b12969 o superior) e ik_llama.cpp con la arquitectura `qwen4exp` y la mezcla de cuantizaciones por tensor.
- Pruebas de decodificacion especulativa MTP: evaluar el rendimiento del borrador MTP con `draft_vocab_65536.txt` en entornos de CPU.
- Experimentos academicos de sensibilidad por tensor: analizar la distribucion de KLD (mediana 0,048, percentil 95 en 0,520, maximo 5,14) para identificar que tensores concentran la divergencia.
- Benchmarking de despliegue en CPU: medir latencia y consumo de memoria de un MoE de 28 GB en GGUF con `-ngl 0` y offload de embeddings a CPU.

## Benchmarks y rendimiento

Unica metrica publicada: quality gate de divergencia KL frente al fichero original `Qwen4-35B-A3B-UD-Q4_K_M`, con 10 fragmentos y `n_ctx=512`.

| Metrica | Citron (`R1B_e3`) | Lime (`_e3` sobre receta Mango) | Umbral estricto | Presupuesto laxo |
|---|---|---|---|---|
| KLD medio | 0,136695 ± 0,005832 | 0,1516 | ≤ 0,024 | ≤ 0,10 |
| Same top-token | 85,922% ± 0,689% | 84,98% | ≥ 93% | no disponible |
| PPL(Q)/PPL(base) | 1,020078 ± 0,014029 | no disponible | no disponible | no disponible |
| KLD mediana | 0,048 | no disponible | no disponible | no disponible |
| KLD percentil 95 | 0,520 | no disponible | no disponible | no disponible |
| KLD maximo | 5,14 | no disponible | no disponible | no disponible |

No se realizaron pruebas de precision (accuracy) ni mediciones de velocidad para este fichero. El autor indica que falla el umbral estricto por un factor de aproximadamente 5,7 y tambien el presupuesto laxo de 0,10.

## Requisitos de hardware

- VRAM/RAM estimada: el modelo pesa 28,0 GB en disco (16,49 GB + 11,52 GB); en CPU requiere al menos esa cantidad de memoria mas el estado de contexto y la cache KV.
- GPU recomendadas: no disponible. El comando de referencia usa `-dev none -ngl 0`, es decir, ejecucion integra en CPU.
- Cabe en GPU de consumo: no disponible; no se documenta ninguna configuracion con offload a GPU para esta variante.
- Opciones de despliegue: llama.cpp b12969 o superior, ik_llama.cpp, motor aidevgen (Windows y Linux), con `llama-server` y soporte `--jinja`.
- Latencia y throughput: no disponible. No se realizaron mediciones de velocidad; el autor indica que las variantes `_e3` no pasaron a la fase de pruebas de velocidad por fallar el quality gate.
- Ajustes recomendados en el ejemplo del autor: `-c 8192 -np 1 -t 8`, offload de `per_layer_token_embd.weight` a CPU, `--lazy-mode off -nr`, y variables `AIDEV_RANGEKERN`, `AIDEV_HC_FAST`, `AIDEV_FUSED_GATE`, `AIDEV_GDN_STATE_DIRECT`, `AIDEV_SKIP_EMPTY`, `AIDEV_SMALLFOLDS`, `AIDEV_QSAHOIST`, `AIDEV_MASK_SKIP`, `AIDEV_AUTO_TOPOLOGY`, `AIDEV_SPEC_GATE`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD medio | Same top-token | Licencia | Estado |
|---|---|---|---|---|---|---|
| Citron (esta ficha) | 56.376.690.560 totales | no disponible | 0,136695 | 85,922% | aidevgen-community-license-1.0 | Fallo quality gate, no recomendado |
| Lime-Qwen4-35B-A3B-GGUF | no disponible | no disponible | 0,1516 | 84,98% | no disponible | Fallo quality gate |
| Pomelo-Qwen4-35B-A3B-GGUF | no disponible | no disponible | no disponible | no disponible | no disponible | Receta densa de referencia |
| Mango-Qwen4-35B-A3B-GGUF | no disponible | no disponible | no disponible | no disponible | no disponible | Variante recomendada para CPU |
| Cherry-Qwen4-35B-A3B-GPU-GGUF | no disponible | no disponible | no disponible | no disponible | no disponible | Variante recomendada para GPU |

## Limitaciones y advertencias

- El autor declara que esta variante fallo su quality gate y no se recomienda para uso en produccion.
- KLD medio de 0,136695, un 36,7% por encima del presupuesto laxo de 0,10 y aproximadamente 5,7 veces el umbral estricto de 0,024.
- Distribucion de KLD con cola pesada: mediana 0,048 pero percentil 95 en 0,520 y maximo de 5,14, lo que implica divergencias severas en una minoria de tokens.
- Solo soporta ingles segun los metadatos del modelo.
- No se han realizado pruebas de precision (accuracy) ni de velocidad; el unico dato de calidad es la divergencia KL.
- El bloque 40 (MTP) no se utiliza en las pruebas de calidad, por lo que su comportamiento efectivo no esta validado.
- Licencia `aidevgen-community-license-1.0` con `license: other`: las condiciones de uso comercial no estan detalladas en la informacion proporcionada y deben consultarse en el fichero LICENSE del repositorio.
- El lanzador oficial de aidevgen no selecciona esta variante; requiere ejecucion manual con el comando avanzado.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aidevgen/Citron-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pomelo (receta densa de partida): https://huggingface.co/aidevgen/Pomelo-Qwen4-35B-A3B-GGUF
- Lime (variante `_e3` sobre receta Mango): https://huggingface.co/aidevgen/Lime-Qwen4-35B-A3B-GGUF
- Mango (recomendada para CPU): https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Cherry (recomendada para GPU): https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Durian (variante sin censura): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Motor aidevgen: https://github.com/aiddevgen-dev/aidevgen-engine
- Releases del motor aidevgen: https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Sitio del autor: https://aidevgen.org
