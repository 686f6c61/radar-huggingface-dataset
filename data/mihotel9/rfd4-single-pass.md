# mihotel9/rfd4-single-pass

## Resumen

RFD4-Single-Pass es una coleccion de checkpoints destilados del modelo RFD4/Proteina para diseno de novo de binders proteina-proteina (tarea `ppi_bb_only`). Lo publica el usuario mihotel9 sobre la rama `rfd4-online` del repositorio `fungloeng/rfd3-dcfold-consistency`, y su objetivo es reducir drasticamente el coste computacional del muestreo del modelo oficial sin sacrificar la tasa de exito en el benchmark PPI20. Frente a los 300 trunks y 5 reciclos del profesor oficial, estos estudiantes operan en una sola pasada (60 trunks) o en un regimen hibrido de 50 pasos de borrador mas 10 anclas dispersas.

La arquitectura subyacente es la nativa de RFD4/Proteina, un modelo denso de 178M parametros basado en flow matching (sin MoE ni overhead de LoopRes). El autor aplica destilacion on-policy sobre 56 complejos `ppi_bb_only` estrictamente deduplicados del benchmark PPI20, combinando un termino de velocidad de flow matching y una divergencia Jensen-Shannon sobre la distribucion discreta de secuencia, mas un termino Pair-REPA ponderado por interfaz (peso 4x en la cadena cruzada).

El resultado relevante es que el checkpoint puro de una sola pasada logra un 12,50% de tasa de exito frente al 11,25% del modelo oficial Medium, con una aceleracion de 4,22x en generacion. La variante SAV-BPA Front10 alcanza 14,75% en la evaluacion oficial de 4.000 disenos, con un coste Gen+AF3 por exito de 88,55 s frente a los 113,10 s del profesor High, una reduccion del 22%. Es un artefacto de investigacion muy especifico, no un modelo de uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RFD4/Proteina densa nativa (flow matching), sin MoE ni LoopRes |
| Parametros totales | 178M (arquitectura nativa RFD4/Proteina) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos `.pt` en precision de entrenamiento) |
| Idiomas soportados | no aplica (modelo de diseno de proteinas) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch, `student_ema.pt` con claves `nn`) |
| Tamano del repo | 2,1 GB |
| Tarea | Diseno de novo de binders proteina-proteina (`ppi_bb_only`) |
| Checkpoints incluidos | `bpa_fmd_60x1_4k`, `bpa_fmd_60x1_1500` |
| Datos de destilacion | 56 complejos `ppi_bb_only` deduplicados de PPI20 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura densa de RFD4/Proteina (178M parametros) para generacion de estructura de binder mediante flow matching. No se introduce atencion lineal, decodificacion especulativa ni capas recurrentes adicionales: la innovacion esta enteramente en el procedimiento de destilacion y en el esquema de inferencia.

El entrenamiento es on-policy sobre 56 complejos `ppi_bb_only` deduplicados de PPI20. El estudiante de 60 trunks se destila del profesor oficial High (5 reciclos, 300 trunks) minimizando dos objetivos: la velocidad de flow matching `v` y la divergencia Jensen-Shannon de la distribucion discreta de secuencia. Se anade un termino Pair-REPA ponderado por interfaz (4x en la cadena cruzada) que alinea las representaciones de pares del estudiante de una pasada con las del profesor de 5 reciclos. El checkpoint `bpa_fmd_60x1_4k` se entrena durante 4.000 actualizaciones; `bpa_fmd_60x1_1500` durante 1.500 y se usa como borrador en la variante SAV-BPA.

La variante SAV-BPA Front10 combina 50 pasos de borrador con el estudiante destilado y 10 pasos de ancla dispersos con el profesor High: anclas en `{2,5,8,11,14,17}` con 6 reciclos y `{20,24,28,34}` con 5 reciclos. Esto produce 106 trunks efectivos y una aceleracion de 2,62x-2,63x.

## Capacidades

- Generacion de novo de estructuras backbone de binders proteina-proteina (`ppi_bb_only`).
- Muestreo en una sola pasada con 60 trunks (`n_recycle_schedule=[[60, 1]]`), 4,22x mas rapido que el profesor oficial.
- Muestreo hibrido borrador-ancla (SAV-BPA Front10) con 106 trunks y 2,62x de aceleracion.
- Co-diseno implicito de secuencia via el objetivo JSD sobre la distribucion discreta (el modelo produce estructura y secuencia en el flujo de muestreo).
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingues, de vision ni de audio.
- No dispone de modo thinking ni etiquetas think.

## Casos de uso

- Cribado a gran escala de binders: con 3,67 s/diseno en una H200 (batch=1, sin compilar) y 60 trunks, se pueden generar miles de candidatos por hora en una sola GPU, lo que permite barrer decenas de epítopos antes de filtrar con AF3.
- Priorizacion en pipelines de diseno con presupuesto limitado: el checkpoint `bpa_fmd_60x1_4k` ofrece una tasa de exito del 12,50% a coste de generacion de 29,37 s por exito, el mas bajo del frontier medido, util cuando el cuello de botella es el tiempo de generacion y no la validacion.
- Generacion con validacion AF3 en produccion: SAV-BPA Front10 reduce el coste Gen+AF3 por exito a 69,54-67,85 s frente a 113,10 s del profesor High, adecuado para pipelines que orquestan generacion y prediccion de estructura en serie.
- Diseno de binders contra dianas dificiles: la variante SAV-BPA Front10 alcanza 19 de 20 dianas con al menos un exito en la evaluacion oficial de 4.000 disenos, lo que la hace preferible cuando la cobertura de dianas importa mas que la mediana de calidad.
- Investigacion en destilacion de modelos generativos de proteinas: los checkpoints y logs (`complete.json`, `train_log.json`) permiten reproducir y extender el esquema Pair-REPA y el borrador-ancla a otras tareas de RFD4.
- Prototipado en una sola GPU consumer o de gama alta: con 178M parametros y pesos en `.pt`, el modelo se puede cargar en una RTX 4090 o A100; el cuello de botella es el numero de trunks, no la VRAM.
- Benchmarking comparativo de metodos de aceleracion: el repo incluye `results/ppi20_frontier_1202.json` con la linea base de 5 brazos (High, Medium, Low, native_60x1, native_30x1) sobre la misma GPU, util para evaluar nuevas tecnicas contra un frontier controlado.

## Benchmarks y rendimiento

Evaluacion controlada en la misma GPU: PPI20 `20x8 = 160` disenos, `ppi_bb_only`, H200 `batch=1`, sin compilar, semilla AF3 bloqueada `2026113007`.

| Metodo | Trunks | Pass rate | Gen s/diseno | Gen s/exito | Gen+AF3 s/exito | Med pTM | Med min-iPAE | Med RMSD (A) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Official High | 300 | 20,62% | 15,51 | 75,18 | 113,10 | 85,0 | 8,33 | 7,18 |
| Official Medium | 180 | 11,25% | 9,64 | 85,65 | 155,19 | 84,0 | 12,49 | 20,35 |
| Official Low | 120 | 11,25% | 6,68 | 59,38 | 128,35 | 83,0 | 11,73 | 20,87 |
| Native `native_60x1` | 60 | 3,12% | 3,74 | 119,76 | 368,05 | 79,5 | 13,69 | 23,90 |
| `bpa_fmd_60x1_4k` (1 pasada) | 60 | 12,50% | 3,67 (4,22x) | 29,37 | 87,70 | 85,0 | 9,54 | 6,78 |
| `sav_bpa_front10` (1.5k draft + 10 anclas) | 106 | 18,75% | 5,91 (2,63x) | 31,50 | 69,54 | 85,0 | 4,57 | 3,98 |
| `sav_bpa4k_front10` (4k draft + 10 anclas) | 106 | 19,38% | 5,89 (2,63x) | 30,38 | 67,85 | 87,0 | 6,98 | 5,14 |

Evaluacion oficial RFD4 PPI20 `20x200 = 4.000` disenos, `ppi_bb_only`:

| Metodo | Trunks | PPI20 passes | PPI20 rate | PPI17 rate | Dianas cubiertas | Gen s/diseno | Gen s/exito | Gen+AF3 s/exito |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Official `rfd4_proteina_high` | 300 | 670/4000 | 16,75% | 19,15% | no disponible | 15,51 | 75,18 | 113,10 |
| Official `rfd4_proteina_medium` | 180 | 557/4000 | 13,93% | 16,15% | no disponible | 9,64 | 85,65 | 155,19 |
| Official `rfd4_proteina_low` | 120 | 490/4000 | 12,25% | 14,18% | no disponible | 6,68 | 59,38 | 128,35 |
| `sav_bpa_front10` | 106 | 590/4000 | 14,75% | 17,21% | 19/20 | 5,92 (2,62x) | 40,11 (-47%) | 88,55 (-22%) |

Medianas globales sobre los 4.000 disenos de `sav_bpa_front10`: `median_ptm = 86,0`, `median_min_ipae = 7,74`, `median_binder_rmsd = 7,20 A`, `af3_completed = 4000`, `prefilter_rejected = 0`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la model card. Con 178M parametros y pesos en `.pt`, la huella de pesos es de aproximadamente 0,7 GB en fp32; el consumo real depende del tamano de batch y del numero de trunks en memoria.
- GPU de referencia del benchmark: H200 con `batch=1` y sin compilar. Los tiempos de generacion reportados (3,67-15,51 s/diseno) corresponden a esa configuracion.
- GPU recomendadas: H200 o A100 para reproducir los numeros publicados; una RTX 4090 deberia poder cargar el modelo por VRAM, aunque el autor no reporta latencias en consumer.
- Cabe en GPU consumer: si, por el tamano del modelo (178M parametros), aunque el rendimiento medido no esta publicado para esas tarjetas.
- Opciones de despliegue: el codigo de referencia es `rfproteina.proteina.Proteina` (carga via `from_pretrained` con `local_files_only=True` y `load_state_dict` sobre `model.nn`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este dominio.
- Latencia y throughput: 3,67 s/diseno para `bpa_fmd_60x1_4k` y 5,89-5,92 s/diseno para SAV-BPA Front10 en H200 `batch=1`.
- Almacenamiento: el repo ocupa 2,1 GB, incluyendo checkpoints, logs y resultados.

## Comparativa con modelos similares

| Modelo | Parametros | Trunks | Pass rate PPI20 (160) | Pass rate PPI20 (4.000) | Gen s/diseno | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| RFD4-Single-Pass `bpa_fmd_60x1_4k` | 178M | 60 | 12,50% | no evaluado a 4.000 | 3,67 | MIT | Hugging Face |
| RFD4-Single-Pass `sav_bpa_front10` | 178M | 106 | 18,75% | 14,75% | 5,91 | MIT | Hugging Face |
| RFD4/Proteina Official High | 178M | 300 | 20,62% | 16,75% | 15,51 | no disponible en esta ficha | repo oficial `fungloeng/rfd3-dcfold-consistency` |
| RFD4/Proteina Official Medium | 178M | 180 | 11,25% | 13,93% | 9,64 | no disponible en esta ficha | repo oficial |
| RFD4/Proteina Official Low | 178M | 120 | 11,25% | 12,25% | 6,68 | no disponible en esta ficha | repo oficial |

## Limitaciones y advertencias

- Modelo de dominio muy especifico: solo cubre la tarea `ppi_bb_only` de diseno de binders; no es un modelo de lenguaje ni un modelo general de proteinas.
- Destilado sobre solo 56 complejos deduplicados de PPI20; el riesgo de sobreajuste al benchmark es real y la generalizacion a dianas fuera de esa distribucion no esta medida en la model card.
- Los resultados de pass rate dependen de la semilla AF3 bloqueada `2026113007` y de la version de AF3 usada; no son directamente comparables con evaluaciones de otros autores.
- El checkpoint puro de una pasada (`bpa_fmd_60x1_4k`) cae al 3,12% de pass rate en la variante nativa sin destilar, lo que ilustra la sensibilidad al procedimiento de entrenamiento; pequenos cambios en el esquema de anclas pueden degradar el rendimiento.
- La variante SAV-BPA Front10 requiere el profesor High en inferencia para los 10 pasos de ancla, por lo que no elimina la dependencia del modelo oficial.
- No hay datos publicados de sesgo, alucinacion ni comportamiento fuera de distribucion en el espacio de secuencias, mas alla de las metricas estructurales reportadas.
- Licencia MIT declarada por el autor, pero el modelo deriva de RFD4/Proteina, cuyos terminos de uso originales no se detallan en esta ficha; conviene verificar la licencia del modelo base antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de los resultados por parte de la comunidad.
- Los pesos se distribuyen en `.pt` (PyTorch), no en safetensors ni GGUF; no hay versiones cuantizadas publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/mihotel9/rfd4-single-pass
- Repositorio de codigo (rama `rfd4-online`): https://github.com/fungloeng/rfd3-dcfold-consistency/tree/rfd4-online
- Resultados PPI20 4.000 disenos: `results/merged_4000_sav_bpa_front10.json` (dentro del repo de Hugging Face)
- Frontier controlado 5 brazos: `results/ppi20_frontier_1202.json` (dentro del repo de Hugging Face)
- Checkpoint estudiante 4.000 updates: `bpa_fmd_60x1_4k/student_ema.pt`
- Checkpoint estudiante 1.500 updates: `bpa_fmd_60x1_1500/student_ema.pt`
