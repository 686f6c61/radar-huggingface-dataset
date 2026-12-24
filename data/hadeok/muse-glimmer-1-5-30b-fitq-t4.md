# hadeok/Muse-Glimmer-1.5-30B-FITQ-t4

## Resumen

Muse-Glimmer-1.5-30B-FITQ-t4 es un checkpoint cuantizado en formato FITQ 1.0 (PTQ) del modelo meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario hadeok con el objetivo de servir un modelo de 30.000 millones de parametros en GPUs de 16 GB de VRAM. Solo incluye los pesos del `language_model` (el codificador de vision queda excluido), por lo que se trata de un checkpoint estrictamente de texto. La cuantizacion combina matrices en formato trellis `t4` para el decodificador, `plain8` para el `lm_head` y embeddings exactos en BF16, con un promedio de 4,205 bits por peso (bpw) en los pesos activos.

El checkpoint se distribuye como un unico archivo `model.fitq` de 16,627 GB en disco, sin sharding (`TP=1`), y esta pensado para emparejarse con el runtime Hdlab Lightning y un drafter especulativo DFlash2-FITQ-t2 de 0,798 GiB para alcanzar hasta 403,8 tok/s con `C=1` y 1.215,4 tok/s con `C=8` en una RTX 5080 de 16 GB bajo Windows 11 nativo. La licencia Apache 2.0 y la ausencia de resultados de benchmark publicos en la informacion disponible limitan por ahora su evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Muse-Glimmer 1.5; detalles internos no disponibles) |
| Parametros totales | 30B (nombre del modelo; no se detalla el desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se mencionan ventanas KV de hasta 82,3K tokens en las mediciones) |
| Tipos de cuantizacion | FITQ 1.0 PTQ: `t4` trellis (decodificador, 4,002 bpw), `plain8` (`lm_head`, 8,002 bpw), BF16 exacto (`embed_tokens`) |
| Idiomas soportados | no disponible en la metadata (la evaluacion cubre `ja`, `de`, `es`, `pt`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.fitq` (FITQ 1.0, `TP=1`, no sharded) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 30.000 millones de parametros (Muse-Glimmer-1.5) con un `language_model` de 52 capas segun la receta de calibracion. Este checkpoint aplica cuantizacion post-entrenamiento (PTQ) en formato FITQ 1.0 sobre los pesos del modelo base: rotaciones `rot_in=512/4096` y `rot_out=128` en el tronco (1 en el `lm_head`), redondeo onesided, y escalado FP16 por capa. La calibracion emplea 384 muestras de 2.048 tokens de siete dominios, con cero re-ejecuciones por truncamiento en las 52 capas. Los embeddings se mantienen en BF16 exacto (2,505 GiB) y se alojan en RAM del host en GPUs de 12/16 GB, mientras que los pesos de decodificacion activos suman 13,934 GB (12,980 GiB) con un promedio de 4,205 bpw.

No se dispone de informacion sobre los datos de entrenamiento originales del modelo base, el regimen de alineamiento (RLHF, DPO u otros) ni innovaciones especificas mas alla de la propia cuantizacion FITQ y el uso de decodificacion especulativa mediante el drafter DFlash2-FITQ-t2, que reporta `mean_acc = 9.500` con `C=1` sobre `t4`.

## Capacidades

- Generacion de texto conversacional en modo texto (pipeline `text-generation`).
- Capacidades de razonamiento y resolucion de problemas, evaluadas en dominios `agentic`, `stem`, `structured`, `code`, `chat` y `multilingual` durante la cuantizacion.
- Generacion de codigo y contenido estructurado, con dominios especificos en la evaluacion de fidelidad.
- Soporte multilingue limitado a los idiomas presentes en la evaluacion (`ja`, `de`, `es`, `pt`); la metadata no declara un listado de idiomas.
- Decodificacion especulativa mediante drafter compañero (DFlash2-FITQ-t2) para acelerar la generacion.
- KV cache en int8 (`RhtInt8Kv`) habilitado por defecto en Hdlab Lightning para reducir el uso de memoria en contexto largo.
- Sin capacidades de vision en este checkpoint (el codificador de vision se omite expresamente).

## Casos de uso

- Despliegue de un modelo de 30B en GPUs de 16 GB: el checkpoint esta dimensionado para 16 GB de VRAM con weights activos de 12,980 GiB, lo que permite usarlo en estaciones de trabajo o GPUs de consumo sin necesidad de servidores dedicados.
- Inferencia local en Windows 11 nativo: el formato FITQ y el runtime Hdlab Lightning estan probados bajo Windows 11 nativo con `sm_120`, lo que facilita la ejecucion en una workstation cuyos unicos recursos sean una GPU consumer y 32 GB de RAM.
- Chatea multilingue en produccion ligera: la evaluacion cubre `es`, `pt`, `ja` y `de` con degradacion minima de la perplejidad (+0,21% en el dominio `multilingual`), adecuado para asistentes conversacionales o traduccion asistida en dichos idiomas.
- Generacion de codigo y tareas agenticas: los dominios `agentic` (top-1 98,1%) y `code` (top-1 97,6%) mantienen una alta fidelidad frente al BF16, por lo que es viable como backend de asistentes de programacion.
- Procesado de contenido estructurado (JSON, tablas, filtros): el dominio `structured` reporta top-1 98,9% y degradacion nula de perplejidad, apto para tareas de extraccion y parseo.
- Evaluacion de tecnicas de cuantizacion: el checkpoint publica metricas detalladas de KL, coincidencia top-1/top-5 y tasas de flip de alta confianza, lo que sirve como referencia para investigar metodos de cuantizacion extremos.
- Generacion especulativa con throughput alto: combinado con DFlash2-FITQ-t2 se alcanzan 1.215,4 tok/s con `C=8`, util en escenarios de servicio con multiples peticiones concurrentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). La unica evaluacion disponible compara la cuantizacion frente al modelo base BF16 en un conjunto held-out interno:

| Metrica | `t4` |
|---|---|
| Forward KL mean (p95 / p99 / max) | 0,0312 (0,0648 / 0,5407 / 10,6582) |
| Forward KL macro (median / worst row) | 0,0248 (0,0056 / 0,2003) |
| Reverse KL mean (macro) | 0,0311 (0,0244) |
| Teacher BF16 floor (bs=1 vs bs=16) | 0,001214 (quant/floor = 25,70x; top-1 99,30%; dPPL -0,03%) |
| Top-1 match (equal-domain macro) | 95,91% (96,54%) |
| Top-5 match | 99,67% |
| High-confidence flips (p >= 0,90) | 0,088% (11 / 12.478) |
| Perplexity (orig -> quant) | 3,252 -> 3,253 (+0,05%) |

Desglose por dominio:

| Dominio | Docs | Tokens | KL mean | Top-1 | HC flips | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|
| `agentic` | 4 | 1.674 | 0,0066 | 98,1% | 0,000% (0) | +0,14% |
| `stem` | 4 | 4.804 | 0,0037 | 97,4% | 0,000% (0) | +0,16% |
| `structured` | 4 | 3.499 | 0,0052 | 98,9% | 0,073% (2) | -0,00% |
| `code` | 4 | 2.546 | 0,0142 | 97,6% | 0,058% (1) | -0,18% |
| `chat` | 4 | 5.072 | 0,0679 | 93,5% | 0,130% (3) | -0,12% |
| `multilingual` | 4 | 6.298 | 0,0504 | 93,9% | 0,233% (5) | +0,21% |

Paridad frente a BF16 con KV cache `RhtInt8Kv`: `final_logits cos = 0,99960271` y `Greedy8 8/8`. Con KV en BF16 de control: `cos = 0,99961090`, `B=1 = 53,92 tok/s`, `P=512 = 96,38 ms` y `KV = 20.160 tok`.

## Requisitos de hardware

- VRAM estimada: 12,980 GiB de pesos activos en GPU (decodificador y `lm_head`), mas embeddings BF16 exactos de 2,505 GiB que se pueden mantener en RAM del host; con el drafter DFlash2-FITQ-t2 se añaden 0,798 GiB.
- Memoria de host: al menos 16 GB de RAM, 32 GB recomendados cuando se usa `HDLAB_GLIMMER_HOST_EMBED=1`.
- GPU soportadas: `sm_80`, `sm_86` y `sm_120` (`sm_89` sin probar); probado en RTX 5080 de 16 GB bajo Windows 11 nativo.
- Compatibilidad con GPU de consumo: si, esta disenado para GPUs de 16 GB de tipo consumer como la RTX 5080.
- Opciones de despliegue: runtime Hdlab Lightning (requiere cero llamadas a cuBLAS/cuBLASLt y `post_seal_alloc_calls = 0`), con arena `F` de 78-240 MiB; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput medidos: hasta 403,8 tok/s (`C=1`, 82,3K KV) y 1.215,4 tok/s (`C=8`, 0 B de paging WDDM) con drafter DFlash2-FITQ-t2 en RTX 5080 de 16 GB.

## Comparativa con modelos similares

| Variante | Metodo | Decodificador (bpw) | `lm_head` (bpw) | Total activo (bpw) | Embeddings |
|---|---|---:|---:|---:|---:|
| Official `INT4` | QAT (fixed) | 12,978 GB (4,126) | 0,693 GB (4,124) | 13,671 GB (4,126) | 0,693 GB (4-bit) |
| FITQ `t4` (este repo) | PTQ | 12,589 GB (4,002) | 1,345 GB (8,002) | 13,934 GB (4,205) | 2,690 GB (BF16, RAM host) |
| FITQ `t3` (`embBF16-head4`) | PTQ | 9,443 GB (3,002) | 0,673 GB (4,002) | 10,116 GB (3,053) | 2,690 GB (BF16, RAM host) |

No se dispone de informacion sobre otros modelos comparables externos de la misma categoria y tamano.

## Limitaciones y advertencias

- El checkpoint excluye el codificador de vision: no admite entrada de imagenes pese a que el modelo base pueda tener esa capacidad.
- La evaluacion contra BF16 proviene de un conjunto held-out interno de 24 documentos; cada dominio tiene menos de 8.192 tokens puntuados, por lo que los resultados por dominio son solo orientativos.
- Los mayores flips de alta confianza se concentran en `creative_prose` (KL 0,2003, 3 flips) y `multilingual_chat` (KL 0,1139, 5 flips), por lo que la generacion creativa y el chat multilingue son areas mas sensibles a la cuantizacion.
- No hay documentos en koreano en el conjunto de evaluacion; los resultados no garantizan el comportamiento en idiomas no cubiertos.
- Requiere el runtime especifico Hdlab Lightning y un drafter compañero para alcanzar las cifras de rendimiento publicadas; otros motores como vLLM, llama.cpp u Ollama no estan documentados como compatibles.
- Requiere al menos 16 GB de RAM del host para mantener los embeddings BF16 en memoria; con menos, el checkpoint puede no cargar correctamente.
- La cuantizacion PTQ reduce la fidelidad top-1 a 95,91% (macro), lo que implica un 4% de desviaciones frente al modelo base en la eleccion del siguiente token.
- Licencia Apache 2.0, sin restricciones comerciales conocidas, pero el autor del checkpoint (hadeok) no es el propietario del modelo base; conviene verificar los terminos del modelo original meta-models/Muse-Glimmer-1.5-30B antes de un despliegue comercial.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia comunitaria de estabilidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hadeok/Muse-Glimmer-1.5-30B-FITQ-t4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Runtime Hdlab Lightning: https://github.com/pora1245/hdlab-Lightning
- Guia de benchmarks del runtime: https://github.com/pora1245/hdlab-Lightning/blob/main/docs/BENCHMARKS.md
- Drafter compañero: https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2
