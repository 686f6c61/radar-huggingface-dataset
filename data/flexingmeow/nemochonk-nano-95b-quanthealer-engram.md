# Flexingmeow/NemoChonk-Nano-95B-QuantHealer-Engram

## Resumen

NemoChonk-Nano-95B-QuantHealer-Engram es un paquete de artefactos ligeros de post-cuantización publicado por Flexingmeow sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview (una variante MoE de Mistral con aproximadamente 95B de parámetros totales y unos 7B activos) y sobre la cuantización de 32 GB shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-32GB. No es un modelo nuevo completo, sino un conjunto de pesos correctores ("healers") y de tablas Engram destilados del teacher en FP16 (63,3 GB) para recuperar la pérdida de calidad introducida por la cuantización a 32 GB.

El artefacto principal es un Mixture-of-Healers (MoH) de 4,54 MiB en FP16 con 4 expertos SwiGLU de rango 64 más un experto congelado nulo, aplicado antes de la cabeza de salida. Se acompaña de un healer legado SwiGLU de 2,27 MiB y de un Engram nativo `tekken` en INT8 de 46,7 MiB. Según la model card, la versión v8 elimina las regresiones de la v4 y consigue 16/16 métricas sin regresión en cuatro dominios de validación (wiki_lead, triviaqa, popqa_ood y code_doc).

Su relevancia radica en que permite corregir el drift de cuantización en un MoE de 95B sin reentrenar el modelo completo: el coste adicional es de pocos MiB y no introduce sobrecoste en tiempo de ejecución. El repositorio ocupa 0,1 GB y, en el momento de la consulta, registra 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (herencia de Mistral/NemoChonk) con modulo corrector Mixture-of-Healers MoH-4 r64 + experto nulo congelado |
| Parametros totales | No disponible en la informacion proporcionada (el nombre del modelo indica 95B; el artefacto healer pesa 4,54 MiB en FP16) |
| Parametros activos | No disponible en la informacion proporcionada (el nombre indica A7B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base cuantizada a 32 GB (LAMQ-32); healer en FP16; Engram nativo `tekken` en INT8 |
| Idiomas soportados | Ingles (en) |
| Licencia | mistral-5-ecosystem-open-weight-license (campo `license: other`) |
| Formato de pesos | `.ncheal` (NCHEAL01 v3 para FP16; NCHEAL01 v2 para el healer legado) y `.nceng` (NCENG001 v3 para el Engram) junto a los pesos base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Mistral (NemoChonk-Nano-95B-A7B-Preview). Sobre la versión cuantizada a 32 GB (nano-lamq32) se aplica un corrector pre-cabeza denominado Mixture-of-Healers: cuatro expertos SwiGLU de rango 64 y un slot congelado con salida delta identicamente nula. El enrutado emplea tres entradas por token: RMSNorm de h_final, log(||h_final||/130) y log^2(||h_final||/130), lo que separa estados de alta norma (QA, ~140) de estados de baja norma (wiki y código, ~126-127).

El entrenamiento del healer parte del teacher completo en FP16 (63,3 GB) mediante destilación de conocimiento con KL consciente de colas de 65 bins, un ancla CE condicionada a la incertidumbre (ce_weight = 0,007 x (1 - prob_top1 del teacher)), sin afinidad global y con pesos de dominio (3,0 / 1,0 / 1,5) y EMA de 0,99. En ablaciones citadas en la model card, 0 de 5 configuraciones de un solo experto superaron el criterio estricto sin pérdida, frente a 3 de 3 con MoH (y 7 de 8 en el barrido de la v8). El Engram nativo `tekken` es un artefacto separado en INT8 de 46,7 MiB. No se detallan tokens de entrenamiento ni composición del dataset más allá de las particiones de validación empleadas.

## Capacidades

- Generación de texto en inglés.
- Razonamiento y recuperación de conocimiento factual (mejoras medidas en TriviaQA y PopQA, incluido OOD).
- Generación de código y documentación técnica (split code_doc).
- Reducción del error de cuantización en un MoE de 95B mediante un corrector de 4,54 MiB sin sobrecoste en ejecución.
- Integración con Engram nativo `tekken` en INT8.
- Uso con tool calling, agentes o multimodalidad: no disponible en la informacion proporcionada (el modelo base no documenta estas capacidades en la ficha).
- Capacidades especiales tipo modo de razonamiento o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Servir un MoE de 95B en una GPU de 32-48 GB con la calidad de la versión FP16: el healer en FP16 añade solo 4,54 MiB y permite aplicar el modelo cuantizado sin reentrenar.
- Monitorización del drift de cuantización en producción: los ficheros JSON de `benchmarks/` incluyen z-scores por token, z-scores con clúster de secuencia y bootstrap de 2.000 remuestreos reutilizables como referencia.
- Implementaciones sobre GPUs AMD RDNA4: la card indica verificación del binario `.ncheal` con HIP frente a una referencia FP64 en CPU con error máximo de 3,815e-06.
- Tareas de QA factual con vocabulario fuera de dominio: el split popqa_ood muestra mejoras significativas en ΔNLL y ΔAccuracy respecto a la versión cuantizada sin healer.
- Generación de documentación y código: el healer está configurado con pesos de dominio específicos para reducir el drift en prosa y código.
- Despliegue con presupuesto de VRAM limitado: la combinación modelo cuantizado a 32 GB + artefactos de pocos MiB evita servir el teacher de 63,3 GB.

## Benchmarks y rendimiento

Resultados sobre el binario `.ncheal` FP16 exportado, con `bos=1`, z por token emparejado y bootstrap por secuencia de 2.000 remuestreos. Artefacto producción: `nemochonk_nano_lamq32_moh4_r64_v8_a075.ncheal`.

| Split (N) | Metrica | v4 r128 | v8 MoH-4 r64 a075 | z / seqZ |
|---|---:|---:|---:|---:|
| val_wiki_lead (24.407) | ΔNLL | +0,00025 | -0,00044 | -3,51 / -3,64 |
| val_wiki_lead | ΔtKL | +0,00010 | -0,00007 | -3,38 / -2,93 |
| val_wiki_lead | ΔAcc / ΔT1 | +0,04 pp / +0,00 pp | +0,02 pp / +0,05 pp | mZ +0,61 / +0,95 |
| val_triviaqa (3.476) | ΔNLL | -0,01600 | -0,01261 | -22,60 / -20,74 |
| val_triviaqa | ΔtKL | -0,00366 | -0,00145 | -13,99 / -10,96 |
| val_triviaqa | ΔAcc / ΔT1 | +0,72 pp / +0,00 pp | +0,47 pp / +0,12 pp | mZ +2,92 / +0,67 |
| val_popqa_ood (4.070) | ΔNLL | +0,00828 | -0,00566 | -9,38 / -4,53 |
| val_popqa_ood | ΔtKL | -0,00490 | -0,00204 | -25,54 / -13,33 |
| val_popqa_ood | ΔAcc / ΔT1 | +1,70 pp / +0,79 pp | +1,11 pp / +0,37 pp | mZ +6,07 / +1,59 |
| val_code_doc (24.328) | ΔNLL | -0,00237 | -0,00225 | -13,14 / -12,60 |
| val_code_doc | ΔtKL | -0,00010 | -0,00008 | -5,71 / -4,93 |
| val_code_doc | ΔAcc / ΔT1 | +0,01 pp / -0,05 pp | +0,03 pp / +0,03 pp | mZ +0,96 / +0,57 |

Variante de ganancia máxima: `nemochonk_nano_lamq32_moh4_r64_v8_a100.ncheal` (4,54 MiB, 16/16 sin regresión).

| Split | ΔNLL (z / seqZ) | ΔtKL (z / seqZ) | ΔAcc (mZ) | ΔT1 (mZ) |
|---|---:|---:|---:|---:|
| val_wiki_lead | -0,00051 (-3,03 / -3,14) | -0,00003 (-1,17 / -1,05) | +0,03 pp (+0,76) | +0,02 pp (+0,38) |
| val_triviaqa | -0,01657 (-22,38 / -20,74) | -0,00170 (-12,55 / -9,82) | +0,69 pp (+3,70) | +0,12 pp (+0,55) |
| val_popqa_ood | -0,00723 (-9,02 / -4,36) | -0,00243 (-23,05 / -12,29) | +1,77 pp (+7,86) | +0,49 pp (+1,78) |
| val_code_doc | -0,00292 (-12,88 / -12,37) | -0,00002 (-1,06 / -1,01) | +0,01 pp (+0,24) | +0,01 pp (+0,17) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Modelo base cuantizado a 32 GB (nano-lamq32): requiere VRAM del orden de 32-40 GB según overhead; la model card no detalla cifras exactas de consumo.
- Healer MoH-4 r64 FP16: 4,54 MiB adicionales, sobrecoste despreciable en VRAM y sin coste en tiempo de ejecución según el autor.
- Engram `tekken` INT8: 46,7 MiB adicionales; healer legado SwiGLU: 2,27 MiB.
- GPU recomendadas: no disponible en la model card; por tamaño de 32 GB encajaría en A100 40GB, A6000, H100 80GB o L40S; no cabe en GPUs de consumo con 24 GB en configuración única.
- Verificación sobre AMD RDNA4 mediante HIP con error máximo de 3,815e-06 frente a referencia FP64 en CPU.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible en la informacion proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flexingmeow/NemoChonk-Nano-95B-QuantHealer-Engram | MoE 95B / 7B activos (segun nombre) + healer 4,54 MiB | No disponible | Mejoras citadas en la model card sobre 4 splits | mistral-5-ecosystem-open-weight-license | Hugging Face (0 descargas) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | MoE 95B / 7B activos (segun nombre) | No disponible | Teacher de referencia en FP16 (63,3 GB) | no disponible | Hugging Face |
| shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-32GB | Version cuantizada a 32 GB | No disponible | Base del healer, sin correcciones v8 | no disponible | Hugging Face |

No disponible informacion adicional de modelos comparables.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de rendimiento multilingüe.
- Se trata de un artefacto healer dependiente del modelo base cuantizado: no funciona de forma autónoma.
- Las métricas de mejoría son relativas a la versión cuantizada anterior y no implican igualdad con el teacher en todas las tareas.
- Los resultados citados provienen del autor y no de una evaluación independiente; el repositorio tiene 0 descargas y 0 likes.
- Riesgo de alucinación inherente a un modelo base de 95B de tipo MoE; no se documentan mitigaciones.
- Licencia "mistral-5-ecosystem-open-weight-license": es necesario consultar sus términos exactos antes de uso comercial.
- No se documentan límites de contexto ni longitud máxima de secuencia en la información disponible.
- Los splits de validación son relativamente pequeños (TriviaQA 3.476; PopQA 4.070) y la generalización fuera de estos dominios no está verificada.

## Enlaces

- Modelo: https://huggingface.co/Flexingmeow/NemoChonk-Nano-95B-QuantHealer-Engram
- Base FP16: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Base cuantizada: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-32GB
- Benchmarks y herramientas referenciados en la model card (rutas dentro del repositorio): `benchmarks/audit_prev_r128.json`, `benchmarks/v6_sweep_summary.json`, `benchmarks/v8_sweep_summary.json`, `tools/eval_v4_dual.py`
- Articulos, papers o demos adicionales: no disponible
