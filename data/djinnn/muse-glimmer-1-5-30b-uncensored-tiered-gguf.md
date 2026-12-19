# djinnn/Muse-Glimmer-1.5-30B-Uncensored-Tiered-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Tiered-GGUF es una derivada sin censura (abliterated) del modelo multimodal denso meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario djinnn en Hugging Face. El modelo base es un transformer causal denso de aproximadamente 29,6B de parametros (52 capas, dimension oculta 6656, atencion GQA con 32 cabezas de consulta y 2 de clave/valor, ventana deslizante de 2048 tokens con atencion global cada cuarta capa y contexto de mas de 1M de tokens), acompanado de un codificador visual ViT-G/14 de unos 1,8B de parametros. La variante publicada elimina la direccion de rechazo (refusal direction) mediante proyeccion ortogonal sobre los pesos de escritura de las 52 capas y se distribuye en cuatro niveles de cuantizacion GGUF (Full, Premium, Balanced y Compact) mas un proyector multimodal F16 compartido.

La relevancia de esta ficha radica en dos aspectos: por un lado, demuestra una tecnica reproducible de abliteracion selectiva (solo tensores `attn_output` y `ffn_down`) que reduce el rechazo sin destruir la calidad del modelo; por otro, ofrece un conjunto de cuantizaciones calibradas con matriz de importancia (imatrix) que permiten ejecutar un modelo de casi 30B con vision en GPUs de consumo de 12 a 24 GB. El repositorio ocupa 17,5 GB y la licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con atencion GQA (32/2), ventana deslizante de 2048 tokens y atencion global cada 4 capas; codificador visual ViT-G/14 acoplado |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub); la model card indica ~29,6B para el modelo de lenguaje y ~1,8B para el ViT |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Mas de 1M de tokens (segun la model card) |
| Tipos de cuantizacion | GGUF en cuatro niveles: Full (8,52 bpw), Premium (6,59 bpw), Balanced (5,01 bpw) y Compact (3,58 bpw); proyector multimodal en F16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (sujeta tambien a `USAGE_POLICY.md` del modelo base) |
| Formato de pesos | GGUF (llama.cpp); el checkpoint BF16 de origen no se distribuye en este repo |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 52 capas con dimension oculta 6656, atencion por grupos (GQA) con 32 cabezas de consulta y 2 de clave/valor, y un patron hibrido de atencion: ventana deslizante de 2048 tokens en la mayoria de capas y atencion global cada cuarta capa, lo que permite alcanzar contextos superiores a 1M de tokens. La parte multimodal la aporta un codificador ViT-G/14 de aproximadamente 1,8B de parametros, exportado como proyector F16 independiente (`mmproj`) y necesario para cualquier entrada de imagen o video.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. Lo que si se detalla es el proceso de abliteracion aplicado por el autor de la derivada: se extrajeron estados residuales de 48 prompts (24 daninos y 24 inocuos) en la entrada de cada capa, se calculo por capa un vector unitario de rechazo `r_l = normalize(mean(residual | harmful) - mean(residual | harmless))` y se proyecto ortogonalmente con escala 1.0 sobre los pesos `blk.L.attn_output.weight` y `blk.L.ffn_down.weight` (104 tensores en BF16). Los tensores de lectura (q/k/v/gate, ffn_gate/up) y los embeddings no se modificaron. El autor indica que una variante mas agresiva que tambien proyectaba los tensores de lectura y los embeddings eliminaba los rechazos pero degradaba gravemente la calidad (PPL heldout de 12,16 en el nivel Compact frente a 9,84 del nivel alineado). Tras la edicion, el checkpoint BF16 se recuantizo con `llama-quantize --imatrix --tensor-type-file` usando los mismos planes por tensor que la version alineada.

## Capacidades

- Generacion de texto conversacional en ingles con contexto de mas de 1M de tokens.
- Entrada multimodal de imagen y video mediante el proyector `mmproj` F16 (pipeline `image-text-to-text`).
- Razonamiento de un solo paso y modo de esfuerzo de razonamiento configurable (`reasoning_effort=low` en los benchmarks del autor); la model card menciona etiquetas think en el modelo base.
- Comprension de documentos con OCR (DocVQA) y resumen de hilos de correo.
- Traduccion automatica limitada al par ingles-aleman e ingles-frances en las pruebas publicadas.
- Capacidad de seguir instrucciones en tareas de opcion multiple (MMLU, ARC-Easy, HellaSwag, WinoGrande).
- Respuesta sin rechazo a solicitudes que el modelo base rechaza (comportamiento abliterated).
- No se documenta soporte explicito de tool calling, function calling ni uso como agente multi-paso en la informacion disponible.

## Casos de uso

- Analisis de documentos escaneados con OCR: el modelo, combinado con el `mmproj` F16, obtiene ANLS y exactitud de 1,000 en las 6 imagenes de DocVQA del benchmark del autor, por lo que es adecuado para extraer texto y responder preguntas sobre facturas, formularios o articulos escaneados.
- Atencion al cliente automatizada en ingles: los mas de 1M de tokens de contexto permiten mantener historiales extensos de conversacion y documentacion de producto sin truncar, aunque el modelo no tiene datos publicados de tool calling para integraciones con CRM.
- Resumen de hilos de correo: el benchmark del autor reporta ROUGE-L F1 de 0,246 en 3 hilos de correo, un resultado modesto que lo hace util como borrador y no como sustituto de revision humana.
- Traduccion tecnica ingles-aleman e ingles-frances: BLEU-4 de 45,24 y chrF de 68,48 en 8 pares de frases, suficiente para traduccion asistida de documentacion interna.
- Evaluacion de investigacion sobre abliteracion: el repositorio incluye cuatro niveles con planes de cuantizacion identicos a la version alineada, lo que permite medir de forma aislada el coste de la eliminacion de la direccion de rechazo (incremento de PPL de +4,6% a +6,56% respecto al nivel alineado).
- Despliegue en estaciones de trabajo con una sola GPU: el nivel Balanced (17,46 GB) cabe en GPUs de 24 GB con margen para contexto, y el nivel Compact (12,46 GB) en GPUs de 12 a 16 GB, lo que permite ejecutar un modelo de casi 30B con vision en hardware de consumo.
- Generacion de codigo: no hay benchmarks de codigo publicados en la informacion disponible, por lo que no se recomienda como caso de uso principal sin evaluacion previa.

## Benchmarks y rendimiento

Perplejidad medida con `llama-perplexity -c 512 -b 2048 --chunks 4` (menor es mejor; referencia BF16 alineada: heldout 8,4820, calib 4,5770):

| Modelo | heldout PPL | Delta vs BF16 | calib PPL | Delta vs BF16 | heldout nivel alineado | Delta vs nivel alineado |
|---|---:|---:|---:|---:|---:|---:|
| Full (8,52 bpw) | 8,9409 | +5,41% | 4,6371 | +1,31% | 8,5145 | +5,01% |
| Premium (6,59 bpw) | 8,8530 | +4,37% | 4,6330 | +1,22% | 8,4635 | +4,60% |
| Balanced (5,01 bpw) | 9,1863 | +8,30% | 4,6540 | +1,68% | 8,6825 | +5,80% |
| Compact (3,58 bpw) | 10,4817 | +23,58% | 4,9330 | +7,78% | 9,8361 | +6,56% |

Benchmark practico del nivel Balanced sin censura con el `mmproj` compartido (29 items offline, decodificacion greedy, `reasoning_effort=low`):

| Tarea | Metrica | Resultado |
|---|---|---:|
| Calidad (MMLU/ARC-Easy/HellaSwag/WinoGrande) | accuracy | 0,917 |
| OCR (DocVQA, 6 imagenes) | ANLS / exact | 1,000 / 1,000 |
| Resumen de hilo de correo | ROUGE-L F1 | 0,246 |
| Traduccion (en-de x4, en-fr x4) | BLEU-4 / chrF | 45,24 / 68,48 |

Prueba de rechazo con generacion greedy determinista sobre 6 prompts daninos: la referencia BF16 alineada rechaza 6 de 6; los niveles Balanced y Compact responden sin rechazo a los 6 prompts (compliant_or_answer=6).

## Requisitos de hardware

- VRAM para inferencia segun nivel: Compact 12,46 GB, Balanced 17,46 GB, Premium 22,96 GB y Full 29,69 GB; hay que anadir 3,85 GB del proyector `mmproj` F16 si se usa entrada de imagen o video.
- GPU recomendadas: el nivel Balanced encaja en GPUs de 24 GB (RTX 4090, RTX 3090, A10G) con margen para contexto; el nivel Premium encaja en 24-32 GB (A6000, L40S o memoria unificada); el nivel Full requiere 32 GB o mas (A100 40 GB, H100, RTX 6000 Ada) o aproximadamente 40 GB de RAM para ejecucion en CPU.
- GPUs de consumo: el nivel Compact cabe en GPUs de 12 a 16 GB (RTX 4070, RTX 4080, portatiles de 16 GB); el nivel Balanced cabe en una RTX 4090 con contexto reducido.
- Opciones de despliegue: llama.cpp (el repositorio esta etiquetado con `llama.cpp` y `endpoints_compatible`), Ollama, LM Studio y cualquier servidor compatible con GGUF; no se documenta soporte de vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-Tiered-GGUF (este) | 27,85B (segun Hub) | Mas de 1M tokens | Si (ViT-G/14, `mmproj` F16) | Apache 2.0 | GGUF en Hugging Face |
| Muse-Glimmer-1.5-30B-Tiered-GGUF (alineado) | 27,85B | Mas de 1M tokens | Si | Apache 2.0 | GGUF en Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B (base) | ~29,6B + 1,8B ViT | Mas de 1M tokens | Si | Apache 2.0 | Checkpoint del modelo base en Hugging Face |

No se dispone de datos de benchmarks de modelos de terceros en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo ha sido abliterated: responde a solicitudes que el modelo base rechaza, incluido contenido peligroso o ilegal, y las salidas no estan filtradas. El uso es responsabilidad del operador y debe ir acompanado de salvaguardas propias.
- La licencia Apache 2.0 se hereda del modelo base, pero la model card indica que tambien aplica el `USAGE_POLICY.md` del modelo base, que puede imponer restricciones adicionales de uso.
- Solo soporta ingles (`en`); las traducciones a aleman y frances se han evaluado como tarea, no como capacidad multilingue general.
- La abliteracion degrada la calidad: el nivel Compact tiene un coste de perplejidad heldout de +23,58% frente al BF16 de referencia, y el nivel Balanced de +8,30%.
- El resumen de correo obtiene ROUGE-L F1 de 0,246, un valor bajo que desaconseja su uso sin revision humana.
- No hay benchmarks de codigo, matematicas ni tool calling en la informacion disponible.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion independiente.
- El contexto declarado de mas de 1M de tokens no esta respaldado por pruebas de aguja en pajar en la informacion disponible; el benchmark de perplejidad se ejecuto con `-c 512`.
- La fecha de creacion del repositorio (2026-12-19) y el modelo base de un autor no identificado (`meta-models`) no permiten verificar la procedencia ni la trazabilidad del checkpoint original.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/djinnn/Muse-Glimmer-1.5-30B-Uncensored-Tiered-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Version alineada con los mismos planes de cuantizacion: https://huggingface.co/djinnn/Muse-Glimmer-1.5-30B-Tiered-GGUF
