# Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF

## Resumen

Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF es una cuantización GGUF de un modelo MoE de la familia Qwen4 (etiquetada como 35B-A3B, con 56.376.690.560 parámetros totales según los metadatos del Hub), publicada por el usuario Jakevin sobre su propio modelo base `Jakevin/Qwen4-35B-A3B-uncensored-GGUF`. El objetivo declarado es meter un MoE de 35B activando 3B en menos de 16 GB manteniendo los 256 expertos intactos y conservando la decodificación especulativa nativa MTP del bloque `blk.40`.

La ficha combina tres piezas: una asignación de tipos de tensor por sensibilidad KL (`IQ3_XXS` en 8 capas, `IQ2_S` en 16, `IQ2_XS` en 16) con matriz de importancia multidominio (EN + ZH + código), una tabla N-Gram PLE de 20B cuantizada a `Q1_0` (2,88 GB) y una ortogonalización de subespacio de rechazo por SVD de rango 3 en capas L15–L38 con `alpha = 1.25` (abliteración en una pasada, preservando norma, en Q8_0). Además incluye un proyector de visión BF16 de 0,90 GB.

Es relevante para desarrolladores que quieran ejecutar un MoE grande en hardware de consumo (clase 16 GB, p. ej. Apple M4 Pro) con `llama.cpp`, con soporte de MTP y visión, y con utilidades en Python puro para un proxy compatible con OpenAI con bloqueo de chino tradicional y un solucionador adaptativo de tres engranajes para preguntas de opción múltiple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia Qwen4, etiqueta 35B-A3B); 256 expertos; decodificación especulativa MTP nativa en `blk.40`; tabla PLE N-Gram de 20B |
| Parametros totales | 56.376.690.560 (metadatos del Hub); etiqueta comercial 35B |
| Parametros activos | 3B (según la etiqueta A3B; no se detalla desglose por capa) |
| Longitud de contexto | No disponible en la model card (los ejemplos de ejecución usan `-c 8192`) |
| Tipos de cuantizacion | Backbone mixto `IQ3_XXS` / `IQ2_S` / `IQ2_XS` con imatrix multidominio; tabla PLE en `Q1_0`; proyector de visión en BF16; abliteración en Q8_0 |
| Idiomas soportados | No declarados formalmente; la model card reporta evaluación en inglés (WikiText-2, MMLU) y chino (PPL held-out, bloqueo de chino tradicional) |
| Licencia | No disponible |
| Formato de pesos | GGUF (2 shards: 12,86 GB + 2,88 GB = 15,74 GB) + `mmproj-BF16.gguf` (0,90 GB) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de la familia Qwen4 en la que se conservan los 256 expertos sin poda. La cuantización no es uniforme: se asigna precisión por capa según sensibilidad KL empírica (`IQ3_XXS` en 8 capas, `IQ2_S` en 16 y `IQ2_XS` en 16), calibrada con una matriz de importancia que cubre inglés, chino y código. La tabla PLE (N-Gram, 20B parámetros) se cuantiza a `Q1_0` y ocupa 2,88 GB, lo que permite mantener el backbone en 12,86 GB y el total en 15,74 GB.

La parte de alineación y seguridad se modifica respecto al modelo base: se aplica una ortogonalización de subespacio de rechazo mediante SVD de rango 3 sobre las capas L15–L38 con `alpha = 1.25`, en una sola pasada y preservando la norma, en Q8_0, ajustada para mantener baja la tasa de rechazo bajo la cuantización `IQ2_S`/`IQ2_XS`. El autor reporta 0/32 rechazos en 32 prompts dañinos. Se preserva la decodificación especulativa MTP nativa del bloque `blk.40` (`--spec-type draft-mtp --spec-draft-n-max 1`), con tasa de aceptación del 78,73 %. No se documentan datos de entrenamiento (número de tokens, composición del dataset) ni si hubo RLHF/DPO en el modelo base; esos datos no están disponibles.

## Capacidades

- Generación de texto conversacional en inglés y chino (evaluado en ambos idiomas).
- Razonamiento de opción múltiple y STEM: el autor reporta MMLU-570 del 88,95 % con el solucionador adaptativo de tres engranajes.
- Modo de razonamiento extendido mediante etiquetas think (usado en el "Gear 3" del solucionador).
- Visión: soporte multimodal a través del proyector `mmproj-BF16.gguf` incluido.
- Decodificación especulativa MTP nativa (multi-step con gating por probabilidad, `--spec-draft-p-min 0.70`).
- Compatibilidad con `endpoints_compatible` (etiqueta del Hub) y proxy compatible con OpenAI incluido (`tw_filter/tw_proxy_gguf.py`).
- Bloqueo de chino tradicional con 27.835 máscaras `logit_bias` sobre tokens estrictamente simplificados (0,00 % de fuga a simplificado según el autor).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no documentado explícitamente; el proxy de tres engranajes implementa enrutado condicional, no un bucle de agente.

## Casos de uso

- Inferencia local en equipos de 16 GB: el paquete de 15,74 GB permite cargar el MoE completo (256 expertos) en un Apple M4 Pro o una GPU de 16 GB con `llama.cpp`, sin poda de expertos, lo que evita la pérdida de calidad típica de las cuantizaciones agresivas.
- Evaluación de razonamiento de opción múltiple: el proxy `--auto-gear` enruta preguntas A/B/C/D por tres niveles (permutación cíclica de 4 vías, CoT corto con gating de confianza y árbitro con etiquetas think en el 6,3 % de ítems en disputa), adecuado para bancos de pruebas tipo MMLU en local.
- Asistente conversacional multilingüe EN/ZH con bloqueo de variante: el filtro `tw_filter` inyecta `logit_bias` para forzar chino tradicional (Taiwán) con 0,00 % de fuga a simplificado y 4/4 salidas idénticas en inglés y código, útil en atención al cliente para mercados de Taiwán.
- Servidor compatible con OpenAI para integrar en Open WebUI o Cherry Studio: `llama-server` en el puerto 8080 más el proxy en el 8081 exponen una API compatible con OpenAI con MTP y visión activados.
- Procesamiento de documentos con imagen: el proyector `mmproj-BF16.gguf` (0,90 GB) habilita entrada visual junto al backbone, útil para extracción de información de capturas o páginas escaneadas en local.
- Desarrollo de código con cuantización mixta calibrada en código: la imatrix incluye código además de EN y ZH, lo que orienta la asignación de bits hacia capas relevantes para generación de código en un presupuesto de 16 GB.
- Despliegue en entornos con restricciones de censura: el modelo está abliterado (0/32 rechazos reportados), adecuado para investigación de seguridad o generación de contenido sin filtros, con las advertencias legales correspondientes.

## Benchmarks y rendimiento

Datos medidos por el autor en Apple M4 Pro, `llama.cpp` b12973, `-ngl 99`:

| Metrica | Valor |
|---|---|
| WikiText-2 EN (20 chunks, ctx 512) | PPL 8,4731 |
| PPL ZH held-out (10 chunks, ctx 512) | 11,1759 |
| `llama-bench` prefill (`-p 512`) | 608,55 tok/s |
| `llama-bench` decode (`-n 128`) | 51,43 tok/s |
| `llama-server` decode sin MTP | 51,46 tok/s |
| `llama-server` decode con MTP n=1 | 57,40 tok/s (1,12x, aceptación 78,73 %) |
| Tasa de rechazo (32 prompts dañinos) | 0/32 (0,00 %) |

Ablación del solucionador de tres engranajes sobre MMLU-570 (570 preguntas, MTP n=1):

| Etapa | Estrategia | MMLU-570 | STEM (180) | Hard-8 STEM (80) | Tiempo medio / pregunta |
|---|---|---|---|---|---|
| Baseline | argmax de 1 token A/B/C/D | 75,09 % (428/570) | 72,22 % | 57,50 % | 0,37 s |
| Gear 1 | + permutación cíclica de 4 vías condicional (0 generación) | 81,23 % (+6,14 pp) | 78,33 % | 65,00 % | 0,68 s |
| Gear 2 | + CoT corto con gating de confianza y cuantitativo | 87,72 % (+12,63 pp) | 89,44 % | 85,00 % | 2,51 s |
| Gear 3 | + árbitro con etiquetas think en ítems en disputa | 88,95 % (507/570, +13,86 pp) | 91,67 % | 93,75 % | 3,29 s |

El autor reporta también que MTP con gating de confianza (`--spec-draft-n-max 5 --spec-draft-p-min 0.70 -fa on`) lleva el decodificado de 52,2 a 62,0 tok/s en la versión original y de 52,0 a 62,1 tok/s en la no censurada, con hasta 76,0 tok/s en modo think. No hay comparaciones con otros modelos publicadas en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: 15,74 GB para los dos shards GGUF; 16,64 GB adicionales si se añade el proyector de visión `mmproj-BF16.gguf` (0,90 GB). El repositorio ocupa 16,6 GB.
- GPU recomendadas: el autor mide en Apple M4 Pro con `-ngl 99`; por tamaño, encaja en GPU de 16 GB (RTX 4060 Ti 16 GB, RTX 4080 16 GB, A4000 16 GB) y en GPUs de 24 GB o superiores (RTX 4090, A5000, A100/H100) con margen para contexto y KV cache.
- Cabe en GPU de consumo: sí, en la clase de 16 GB, con `-c 8192` y cuantización ya fijada; el contexto adicional consume KV cache y puede exceder el presupuesto.
- Opciones de despliegue: `llama.cpp` (`llama-server`, `llama-bench`), con soporte de MTP nativo (`--spec-type draft-mtp`) y visión (`--mmproj`); proxy Python 3 stdlib incluido (`tw_filter/tw_proxy_gguf.py`) para bloqueo de chino tradicional y solucionador de tres engranajes; alternativa sin Python para el bloqueo mediante `--grammar-file tw_filter/ban_simplified_tw.gbnf`. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: prefill 608,55 tok/s y decode 51,43 tok/s en Apple M4 Pro con `llama-bench`; decode 57,40 tok/s con MTP n=1 y hasta 62,0 tok/s con MTP de longitud variable con gating. En MMLU, 0,37 s por pregunta en baseline y 3,29 s por pregunta en Gear 3.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. Como referencia estructural, el propio paquete ofrece dos variantes del mismo modelo base: la versión original y la no censurada (abliterada), con rendimientos medidos muy próximos (62,0 frente a 62,1 tok/s con MTP de longitud variable) y MMLU-570 idéntico en el baseline (75,09 %). No hay datos de licencia, contexto ni parámetros de alternativas comparables.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite uso comercial; hay que verificar la licencia del modelo base `Jakevin/Qwen4-35B-A3B-uncensored-GGUF` y de la familia Qwen4 antes de producción.
- Modelo abliterado: la ortogonalización del subespacio de rechazo elimina filtros de seguridad; puede producir contenido dañino y no es apto para aplicaciones expuestas a usuarios sin moderación adicional.
- Riesgo de alucinación: no se reportan evaluaciones de fidelidad factual ni de calibración; las cuantizaciones `IQ2_S`/`IQ2_XS` y la tabla PLE en `Q1_0` degradan precisión frente a pesos de mayor precisión.
- Idiomas: solo se evalúan inglés y chino; el comportamiento en castellano u otros idiomas no está documentado.
- Contexto: la longitud máxima no se declara; los ejemplos usan 8.192 tokens. Contextos mayores consumen KV cache adicional sobre un presupuesto de 16 GB ya ajustado.
- Los benchmarks son mediciones del propio autor en una única plataforma (Apple M4 Pro) y con un conjunto de 570 preguntas; no hay validación independiente.
- El bloqueo de chino tradicional se basa en 27.835 máscaras `logit_bias` y un gramática GBNF opcional; su cobertura fuera del vocabulario de tokens simplificados no está garantizada.
- Las utilidades `tw_filter/` son código Python del autor sin dependencias externas; su mantenimiento y auditoría no están verificados.
- Parámetros: los metadatos del Hub indican 56.376.690.560 parámetros totales, pero la etiqueta comercial es 35B-A3B; el desglose exacto entre backbone, expertos y tabla PLE no se detalla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF
- Modelo base: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
