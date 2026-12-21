# hadeok/Muse-Glimmer-1.5-30B-FITQ-t3

## Resumen

Muse-Glimmer-1.5-30B-FITQ-t3 es un checkpoint cuantizado mediante post-training quantization (PTQ) con el formato propietario FITQ 1.0 del modelo base meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario hadeok. Se trata de una variante solo texto (se excluye el codificador de vision del modelo original) disenada especificamente para caber en GPUs de 12 GB de VRAM mediante una combinacion de cuantizacion trellis `t3` en las matrices del decodificador (3,002 bpw) y `t4` en la cabeza `lm_head` (4,002 bpw), dejando los embeddings en BF16 exacto en RAM del host.

El checkpoint reduce los pesos activos en GPU a 10,116 GB (9,424 GiB), lo que permite su despliegue en tarjetas consumer de 12 GB siempre que se use el runtime HLab Lightning (que anade solo 200-350 MiB de overhead) en lugar de stacks convencionales como PyTorch o vLLM, cuyo overhead tipico de 1-4 GiB impediria el ajuste. Incluye soporte para decodificacion especulativa mediante un drafter DFlash-2 separado de 1,393 GiB.

Su relevancia reside en demostrar que un modelo de 30B parametros puede servirse en hardware de gama media mediante cuantizacion agresiva con perdida de calidad controlada y medida: la perplexity aumenta un 3,90% frente a BF16 y el Top-1 match se mantiene en el 92,26% en el conjunto de evaluacion incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Muse-Glimmer-1.5-30B; detalles internos no disponibles) |
| Parametros totales | 30B (segun nombre del modelo base; desglose no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 39.104 tokens KV en modo target-only con HLab Lightning y RhtInt8Kv en 12 GB VRAM |
| Tipos de cuantizacion | FITQ 1.0: trellis `t3` (3,002 bpw) en 416 matrices del decodificador, `t4` (4,002 bpw) en `lm_head`, embeddings BF16 exactos en RAM del host |
| Idiomas soportados | No disponibles en la model card; el conjunto de evaluacion incluye `ja`, `de`, `es` y `pt` (sin coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | FITQ 1.0 (`model.fitq`, TP=1, sin sharding); drafter separado `drafter.fitq` (DFlash-2) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion PTQ del modelo meta-models/Muse-Glimmer-1.5-30B, del que solo se conservan los pesos del `language_model` (se omite el codificador de vision). La receta FITQ 1.0 aplicada incluye: rotaciones `rot_in=512/4096`, `rot_out=128` en el tronco y `1` en `lm_head`, redondeo `onesided`, `upstream={form: measured-eta/layer, lam: 0.5, rho: 0.25}`, calibracion con 384 x 2.048 tokens sobre 7 dominios sin re-ejecuciones por truncamiento en 52 capas, embeddings exactos (`--embedding exact`) y omision de vision (`--vision omit`). El resultado son 836 tensores con 3.423.552 escalas FP16 finitas, con almacenamiento mixto: 210 tensores exactos, 417 empaquetados (416 `t3` y 1 `t4`) y 209 de signos.

No se dispone de informacion sobre los datos de entrenamiento originales del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre innovaciones arquitectonicas del mismo. La innovacion destacable de este checkpoint es el propio formato FITQ 1.0 y su integracion con el runtime HLab Lightning, que habilita decodificacion especulativa sin perdida mediante el drafter DFlash-2 (`glimmer15-dflash2-t4`, 1,393 GiB) con profundidad de borrador 15 y `C=1..3`.

## Capacidades

- Generacion de texto conversacional y continuacion de contexto (pipeline `text-generation`, tag `conversational`).
- Razonamiento y conocimiento STEM: el dominio `stem` del conjunto de evaluacion muestra 0 flips de alta confianza y un incremento de perplexity de solo +0,78%.
- Generacion de codigo: dominio `code` con Top-1 del 95,2% y +2,65% de perplexity frente a BF16.
- Salidas estructuradas: dominio `structured` con Top-1 del 97,3% y 1 flip de alta confianza.
- Flujos agenticos: dominio `agentic` con 0 flips de alta confianza y +0,49% de perplexity; no se detalla si el modelo base soporta tool calling o function calling de forma nativa.
- Capacidades multilingues: el conjunto de evaluacion cubre `ja`, `de`, `es` y `pt`, pero el rendimiento en `multilingual` es el mas degradado (+8,19% de perplexity, 33 de los 52 flips totales).
- Decodificacion especulativa con el drafter DFlash-2 para acelerar la generacion en modo greedy.
- Solo texto: no incluye vision, audio ni otras modalidades.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de 12 GB: el checkpoint esta calibrado para caber en tarjetas como la RTX 3060 12 GB con HLab Lightning y RhtInt8Kv, permitiendo servir un modelo de 30B en hardware consumer donde un checkpoint BF16 o INT4 convencional no cabria.
- Asistentes de codigo en local: el dominio `code` mantiene un Top-1 del 95,2% con solo +2,65% de perplexity, lo que lo hace adecuado para autocompletado y generacion de funciones en entornos sin acceso a la nube.
- Procesamiento de documentos largos: con hasta 39.104 tokens de KV en 12 GB VRAM, puede abordar analisis de contratos, informes o expedientes que superan la ventana tipica de modelos mas pequenos.
- Pipelines agenticos de bajo coste: el dominio `agentic` no presenta flips de alta confianza, por lo que es viable para tareas de planificacion y ejecucion de pasos multiples siempre que no se requiera calidad multilingue.
- Extraccion de datos estructurados: con un Top-1 del 97,3% en `structured`, es adecuado para convertir texto libre en JSON, tablas o formularios en procesos de ingesta.
- Evaluacion e investigacion de cuantizacion: el repositorio incluye el conjunto de evaluacion y las metricas KL, lo que lo convierte en una referencia reproducible para estudiar el compromiso entre bits por peso y calidad.
- Prototipado de decodificacion especulativa: el drafter DFlash-2 incluido permite experimentar con aceleracion sin perdida en modo greedy.

## Benchmarks y rendimiento

Evaluacion con `fitq eval` frente al modelo base BF16 sobre el conjunto incluido (`default_eval.jsonl.gz`, 24 documentos x 2.048 tokens, 23.893 tokens puntuados de 36.245 validos, 6 dominios, `activation_route: a8`, KV de referencia BF16):

| Metrica | `t3` (este checkpoint) | `t4` (referencia) |
|---|---:|---:|
| Forward KL media (p95 / p99 / max) | 0,0817 (0,2628 / 1,6212 / 12,2054) | 0,0312 (0,0648 / 0,5407 / 10,6582) |
| Forward KL macro (mediana / peor fila) | 0,0652 (0,0230 / 0,4337) | 0,0248 (0,0056 / 0,2003) |
| Reverse KL media (macro) | 0,0881 (0,0695) | 0,0311 (0,0244) |
| Top-1 match (macro por dominio) | 92,26% (93,45%) | 95,91% (96,54%) |
| Top-5 match | 99,15% | 99,67% |
| Flips de alta confianza (p >= 0,90) | 0,417% (52 / 12.478) | 0,088% (11 / 12.478) |
| Perplexity (original -> cuantizado) | 3,252 -> 3,379 (+3,90%) | 3,252 -> 3,253 (+0,05%) |

Desglose por dominio del checkpoint `t3`:

| Dominio | Docs | Tokens | KL media | Top-1 | Flips HC | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|
| `agentic` | 4 | 1.674 | 0,0186 | 96,6% | 0,000% (0) | +0,49% |
| `stem` | 4 | 4.804 | 0,0178 | 95,0% | 0,000% (0) | +0,78% |
| `structured` | 4 | 3.499 | 0,0176 | 97,3% | 0,037% (1) | +1,89% |
| `code` | 4 | 2.546 | 0,0463 | 95,2% | 0,173% (3) | +2,65% |
| `chat` | 4 | 5.072 | 0,1572 | 88,9% | 0,649% (15) | +4,88% |
| `multilingual` | 4 | 6.298 | 0,1363 | 87,7% | 1,539% (33) | +8,19% |

Paridad frente a BF16 con RhtInt8Kv: `final_logits cos = 0,99800855`, `Greedy8 4/8`. Cada dominio tiene menos de 8.192 tokens puntuados, por lo que los resultados son direccionales.

## Requisitos de hardware

- VRAM para inferencia: 10,116 GB (9,424 GiB) de pesos activos en GPU, o 10,82 GiB si se anade el drafter DFlash-2 de 1,393 GiB. Los embeddings BF16 (2,690 GB) residen en RAM del host con `HDLAB_GLIMMER_HOST_EMBED=1`.
- Overhead del runtime: 200-350 MiB con HLab Lightning (incluido contexto CUDA), frente a los 1-4 GiB tipicos de PyTorch o vLLM, que impedirian el ajuste en 12 GB.
- GPUs soportadas: `sm_80`, `sm_86`, `sm_120`; `sm_89` sin probar. Se ha medido en RTX 3060 12 GB (Linux, `sm_86`).
- RAM del host: minimo 16 GB, recomendado 32 GB cuando se activa `HDLAB_GLIMMER_HOST_EMBED=1`.
- Opciones de despliegue: HLab Lightning es el runtime de referencia; no se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles con el formato FITQ 1.0.
- Latencia y throughput: el fragmento disponible de la tabla de mediciones muestra 29,23 tok/s en RTX 3060 12 GB con `B=1` sin drafter; el resto de cifras (`B=16`, batch pico, prefill `P=512`, DFlash-2 greedy `C=1`) no esta disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Variante | Metodo | Decoder | `lm_head` | Total activo | Embed |
|---|---|---:|---:|---:|---:|
| INT4 oficial | QAT (fijo) | 12,978 GB (4,126 bpw) | 0,693 GB (4,124 bpw) | 13,671 GB (4,126 bpw) | 0,693 GB (4 bits) |
| FITQ `t4` (`embBF16-head8`) | PTQ | 12,589 GB (4,002 bpw) | 1,345 GB (8,002 bpw) | 13,934 GB (4,205 bpw) | 2,690 GB (BF16, RAM host) |
| FITQ `t3` (este repo) | PTQ | 9,443 GB (3,002 bpw) | 0,673 GB (4,002 bpw) | 10,116 GB (3,053 bpw) | 2,690 GB (BF16, RAM host) |

Frente a la variante `t4`, el checkpoint `t3` reduce el espacio activo en 3,818 GB a cambio de una perdida de calidad notable en chat y multilingue (Top-1 del 88,9% y 87,7% frente a 95,91% global en `t4`). Frente al checkpoint INT4 QAT oficial, `t3` ocupa 3,555 GB menos en GPU pero no se han publicado metricas de calidad del INT4 oficial en la informacion disponible para comparar directamente. No se dispone de comparativas con modelos de otros desarrolladores de tamano equivalente.

## Limitaciones y advertencias

- Degradacion concentrada en chat y multilingue: +4,88% y +8,19% de perplexity respectivamente, con 48 de los 52 flips de alta confianza en esos dos dominios.
- El conjunto de evaluacion no incluye documentos en coreano y cada dominio tiene menos de 8.192 tokens puntuados, por lo que las cifras son direccionales.
- No se especifican sesgos conocidos ni tasas de alucinacion del modelo base; la cuantizacion agresiva a 3,002 bpw puede amplificar errores en generacion abierta.
- El formato FITQ 1.0 solo es compatible con HLab Lightning; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- Requiere al menos 16 GB de RAM del host (32 GB recomendado) por los embeddings BF16 en memoria, y GPUs de arquitectura `sm_80`, `sm_86` o `sm_120` (`sm_89` sin probar).
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el runtime deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el checkpoint se creo el 20 de diciembre de 2026; no hay validacion comunitaria de su comportamiento en produccion.
- Al ser solo texto, no puede procesar imagenes aunque el modelo base disponga de codificador de vision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hadeok/Muse-Glimmer-1.5-30B-FITQ-t3
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Runtime HLab Lightning: https://github.com/pora1245/hdlab-lightning
