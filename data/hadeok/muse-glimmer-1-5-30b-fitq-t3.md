# hadeok/Muse-Glimmer-1.5-30B-FITQ-t3

## Resumen

Muse-Glimmer-1.5-30B-FITQ-t3 es un checkpoint cuantizado mediante PTQ (post-training quantization) con el formato FITQ 1.0, derivado del modelo meta-models/Muse-Glimmer-1.5-30B de meta-models. Lo publica el usuario hadeok en Hugging Face y su objetivo es reducir el peso del modelo lo suficiente para servir un modelo de 30.000 millones de parametros en GPUs de 12 GB de VRAM. Solo incluye los pesos del decodificador de texto (`language_model`); el codificador de vision del modelo base queda excluido, por lo que es un modelo estrictamente text-only.

La cuantizacion utiliza trenzado (trellis) de tipo `t3` para las 416 matrices del decodificador, con 3,002 bits por peso (bpw), y `t4` para el `lm_head`, con 4,002 bpw. El resultado son unos 9,424 GiB de pesos activos en GPU (10,116 GB), un 3,053 bpw de media, con los embeddings `embed_tokens` en BF16 exacto (2,505 GiB) mantenidos en RAM del host. El repo ocupa 12,809 GB en disco.

Su relevancia actual es que demuestra una via practica para llevar modelos de 30B a tarjetas consumer de 12 GB sin perder demasiada fidelidad en dominios tecnicos, siempre que se combine con el runtime HDlab Lightning, disenado especificamente para este formato. El compromiso principal esta en textos multilingues y de chat, donde la degradacion es mas acusada que en agentic o stem.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (pesos `language_model` del base; vision encoder excluido) |
| Parametros totales | 30.000 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (se citan 39.104 tokens KV sin drafter y 107.776 tokens KV con drafter DFlash-2 en 12 GB, cifras de capacidad KV, no de ventana nativa) |
| Tipos de cuantizacion | FITQ 1.0 trellis `t3` (decodificador, 3,002 bpw), `t4` (lm_head, 4,002 bpw), embeddings BF16 exactos |
| Idiomas soportados | no disponibles (el set de evaluacion cubre `ja`, `de`, `es`, `pt`; sin documentos en coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.fitq` (FITQ 1.0, `TP=1`, sin sharding); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 30.000 millones de parametros. Esta ficha no documenta detalles adicionales del base (numero de capas, dimension de atencion, datos de preentrenamiento, RLHF/DPO), por lo que esos puntos quedan como no disponibles. Lo que si documenta es que la cuantizacion se hizo sobre 52 capas y 836 tensores, con 3.423.552 escalas FP16 finitas, y que la receta FITQ 1.0 emplea rotaciones `rot_in=512/4096` y `rot_out=128` para el tronco (`1` para `lm_head`), redondeo onesided y `upstream` con `form=measured-eta/layer`, `lam=0.5`, `rho=0.25`.

El proceso de calibracion uso 384 documentos de 2.048 tokens sobre 7 dominios, con cero reejecuciones por truncamiento en las 52 capas, embeddings en modo exacto y vision omitida. El checkpoint fue generado con el runtime HDlab Lightning y usa decodificacion especulativa opcional con un drafter DFlash2-FITQ (`t2` recomendado para 12/16 GB; `t4` para 24 GB o mas), que permite decodificacion sin perdida con `C=1..4` segun la model card. El checkpoint incluye una verificacion `fitq verify PASS` y los hashes SHA-256 de fichero y de pesos.

## Capacidades

- Generacion de texto y conversacion multirrol; el pipeline declarado es `text-generation` y la etiqueta `conversational`.
- Razonamiento y tareas STEM, con KL bajo y 0 flips de alta confianza en el dominio `stem` de la evaluacion.
- Codigo y tareas estructuradas, con 95,2% y 97,3% de Top-1 respectivamente en los dominios `code` y `structured`.
- Escenarios agenticos (etiqueta `agentic` en la evaluacion, con 96,6% Top-1 y 0 flips de alta confianza).
- Multilingue limitado: la evaluacion cubre `ja`, `de`, `es` y `pt`; no hay documentos en coreano.
- Modo de pensamiento o capacidades de vision: no disponibles (vision explicitamente excluida).
- Tool calling y function calling: no documentados en la informacion disponible.

## Casos de uso

- Asistente conversacional de codigo en un portatil con RTX 3060/4070 de 12 GB: el checkpoint activo suma 9,424 GiB, de modo que cabe en GPU junto con el runtime HDlab Lightning y deja hueco para contexto largo via KV cuantizado.
- Revision de codigo y generacion de tests en pipelines de CI: el dominio `code` mantiene 95,2% de Top-1 y +2,65% de longitud de perplejidad frente al BF16, suficiente para tareas de sugerencia donde un error puntual es tolerable.
- Extraccion estructurada de informacion (JSON, tablas, campos): el dominio `structured` registra 97,3% de Top-1 y 0,037% de flips de alta confianza, lo que lo hace util para ETL y parseo de documentos.
- Analisis tecnico y resolucion de problemas STEM en entornos sin servidor: 0 flips de alta confianza en `stem` y 0,0178 de KL medio indican baja deriva frente al modelo original.
- Despliegue en equipos con 16 GB de RAM de host: los embeddings BF16 exactos (2,505 GiB) se mantienen en RAM con `HDLAB_GLIMMER_HOST_EMBED=1`, reduciendo la presion sobre VRAM.
- Agentes de un solo paso o tareas de planificacion corta: el dominio `agentic` mantiene 96,6% de Top-1 con cero flips, aunque no se documenta soporte formal de tool calling.
- Evaluacion comparativa de formatos cuantizados en investigacion: el repo incluye metricas de KL, coincidencia Top-1/Top-5 y perplejidad frente al BF16, utiles como referencia reproducible.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). En su lugar reporta una evaluacion de fidelidad frente al modelo base BF16 con `fitq eval` sobre un conjunto retenido de 24 documentos por 2.048 tokens, 23.893 tokens puntuados sobre 36.245 validos, con enmascarado de turnos del asistente:

| Metrica | `t3` (este repo) | `t4` (referencia) |
|---|---:|---:|
| KL forward medio (p95 / p99 / max) | 0,0817 (0,2628 / 1,6212 / 12,2054) | 0,0312 (0,0648 / 0,5407 / 10,6582) |
| KL forward macro (mediana / peor fila) | 0,0652 (0,0230 / 0,4337) | 0,0248 (0,0056 / 0,2003) |
| KL inverso medio (macro) | 0,0881 (0,0695) | 0,0311 (0,0244) |
| Verdad Top-1 (macro por dominio) | 92,26% (93,45%) | 95,91% (96,54%) |
| Verdad Top-5 | 99,15% | 99,67% |
| Flips de alta confianza (p >= 0,90) | 0,417% (52 / 12.478) | 0,088% (11 / 12.478) |
| Perplejidad (original -> cuantizado) | 3,252 -> 3,379 (+3,90%) | 3,252 -> 3,253 (+0,05%) |

Desglose por dominio para `t3`:

| Dominio | Docs | Tokens | KL medio | Top-1 | Flips HC | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|
| `agentic` | 4 | 1.674 | 0,0186 | 96,6% | 0,000% (0) | +0,49% |
| `stem` | 4 | 4.804 | 0,0178 | 95,0% | 0,000% (0) | +0,78% |
| `structured` | 4 | 3.499 | 0,0176 | 97,3% | 0,037% (1) | +1,89% |
| `code` | 4 | 2.546 | 0,0463 | 95,2% | 0,173% (3) | +2,65% |
| `chat` | 4 | 5.072 | 0,1572 | 88,9% | 0,649% (15) | +4,88% |
| `multilingual` | 4 | 6.298 | 0,1363 | 87,7% | 1,539% (33) | +8,19% |

Adicionalmente, el repo compara el tamano de variantes de cuantizacion:

| Variante | Metodo | Decodificador | lm_head | Total activo | Embed |
|---|---|---:|---:|---:|---:|
| Oficial INT4 | QAT | 12,978 GB (4,126 bpw) | 0,693 GB (4,124 bpw) | 13,671 GB (4,126 bpw) | 0,693 GB (4 bits) |
| FITQ `t4` | PTQ | 12,589 GB (4,002 bpw) | 1,345 GB (8,002 bpw) | 13,934 GB (4,205 bpw) | 2,690 GB (BF16, RAM) |
| FITQ `t3` | PTQ | 9,443 GB (3,002 bpw) | 0,673 GB (4,002 bpw) | 10,116 GB (3,053 bpw) | 2,690 GB (BF16, RAM) |

## Requisitos de hardware

- VRAM para pesos activos: 9,424 GiB (10,116 GB) sin contador de borrador; 10,22 GiB si se anade el drafter DFlash2-FITQ-t2 (0,798 GiB).
- GPU soportadas: Linux y Windows 11 nativo; `sm_80`, `sm_86`, `sm_120` (A100, RTX 30xx, RTX 50xx). `sm_89` (RTX 40xx) no verificado.
- Cabe en GPUs consumer de 12 GB (RTX 3060 12 GB, RTX 4070 12 GB) y en 16/24 GB con mas holgura; los embeddings BF16 (2,505 GiB) se talarean en RAM del host.
- RAM de host: minimo 16 GB, recomendado 32 GB cuando se usa `HDLAB_GLIMMER_HOST_EMBED=1`.
- Opciones de despliegue: runtime propietario HDlab Lightning (unico soportado segun la model card, ya que el formato es `model.fitq`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica que este checkpoint admite 39.104 tokens KV sin drafter y 107.776 tokens KV con DFlash-2 `t2-ldlq` en 12 GB.
- Uso de cuBLAS/cuBLASLt: 0 llamadas segun las mediciones del autor; el runtime usa un espacio `F` de 78-240 MiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad relativa (Top-1) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Muse-Glimmer-1.5-30B-FITQ-t3 | 30B (base) | no disponible | 92,26% Top-1 vs BF16 | Apache-2.0 | Hugging Face, runtime HDlab Lightning |
| Muse-Glimmer-1.5-30B-FITQ-t4 | 30B (base) | no disponible | 95,91% Top-1 vs BF16 | Apache-2.0 | Hugging Face, runtime HDlab Lightning |
| Muse-Glimmer-1.5-30B (BF16) | 30B (base) | no disponible | referencia | no disponible | Hugging Face (meta-models) |
| Muse-Glimmer-1.5-30B INT4 oficial | 30B (base) | no disponible | no disponible | no disponible | Hugging Face (meta-models) |

No se han publicado comparativas con modelos externos en la informacion disponible.

## Limitaciones y advertencias

- Degradacion acusada en multilingue y chat: +8,19% de perplejidad y 33 de los 52 flips de alta confianza se concentran en `multilingual`; en `chat` la caida de Top-1 es de 11 puntos (88,9%). El propio autor recomienda `t4` para calidad general o multilingue en GPUs de 16 GB o mas.
- El modelo es solo texto: el codificador de vision del base queda excluido, por lo que no hay capacidades de imagen.
- Riesgo de alucinacion no cuantificado; la evaluacion solo compara con el comportamiento del BF16 y no mide hechos erróneos.
- Set de evaluacion pequeno: cada dominio tiene 4 documentos y menos de 8.192 tokens puntuados, por lo que las cifras son direccionales.
- No hay documentos de evaluacion en coreano; el soporte de idiomas del modelo no esta declarado.
- Restricciones de despliegue: el formato `model.fitq` solo lo carga HDlab Lightning; no hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI.
- Cobertura de hardware parcial: `sm_89` no esta verificado; el checkpoint ha sido publicado en una cuenta con 0 descargas y 0 likes, sin validacion externa.
- Licencia Apache-2.0 permite uso comercial del checkpoint, pero conviene verificar la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B`, que no se detalla en la informacion disponible.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/hadeok/Muse-Glimmer-1.5-30B-FITQ-t3
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter recomendado (12/16 GB): https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2
- Drafter alternativo (24 GB+): https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t4
- Runtime HDlab Lightning: https://github.com/pora1245/hdlab-Lightning
- Documentacion de benchmarks del runtime: https://github.com/pora1245/hdlab-Lightning/blob/main/docs/BENCHMARKS.md
