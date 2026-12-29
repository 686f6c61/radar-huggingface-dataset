# Aadir88/qwen3-4b-web-research-grpo

## Resumen

`qwen3-4b-web-research-grpo` es un ajuste fino del modelo Qwen3-4B-Instruct-2507 (4.022.468.096 parámetros) publicado por el usuario Aadir88, entrenado específicamente para tareas de investigación web con uso de herramientas: buscar en un snapshot congelado de la web mediante `web_search`, abrir páginas con `read_page`, citar una página realmente abierta y responder `not stated` cuando la evidencia no está presente. El modelo nace de la competición White Circle Halo Competition (pista `ft-hf`) y se ha construido con el framework Halo.

El proceso de entrenamiento combina tres etapas: GRPO con entorno (150 pasos), fine-tuning con rechazo de muestras (RFT) sobre 895 trayectorias ancladas, y una tercera etapa con cuatro ramas (SFT con datos multi-hop, ReST mix, LUFFY con GRPO de política mixta y GRPO4 con penalización de abstención), cuyos checkpoints se fusionan con TIES. El resultado es un modelo orientado a razonamiento multi-hop con citas verificables y abstención calibrada.

Es relevante porque demuestra que un modelo de 4B parámetros puede alcanzar, en la tarea de investigación web con herramientas, una precisión muy superior a su base (93,3% en held-out frente a 29,7% del modelo base) sin degradar capacidades generales como IFEval, MMLU-Pro, GSM8K o BFCL.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (destilado de Qwen3-4B-Instruct-2507), ajustado con LoRA rank-64 y fusión TIES de checkpoints |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la información proporcionada (los pesos se publican en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 16,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B-Instruct-2507` en la revisión `cdbee75f17c01a7cc42f958dc650907174af0554` y se entrena con Halo (https://github.com/whitecircle/halo). La receta tiene cuatro fases. Primero, GRPO ambiental durante 150 pasos sobre el split stage-1 de investigación web, con semilla 7 y dos H100, produciendo `checkpoint-150`. Segundo, RFT que selecciona 895 trayectorias ancladas (incluidas 188 abstenciones correctas) a partir de ocho rollouts por pregunta dura; se aplica LoRA rank-64 durante dos épocas con LR máximo `2e-5` y se fusiona el adaptador.

La tercera fase produce cuatro checkpoints ingrediente: (a) s6a, SFT con la misma receta sobre filas stage-2 más 400 trayectorias deterministas multi-hop, de recuperación y de cadena ausente; (b) ReST mix2, segunda ronda de muestreo con 749 trayectorias filtradas por rechazo y 431 construidas; (c) LUFFY, GRPO ambiental con política mixta que admite una traza off-policy de profesor por grupo de rollout fallido (pool de 76 trazas verificadas), checkpoint 8; (d) GRPO4, GRPO ambiental sobre s6a con penalización de abstención de `0,25` en filas respondibles, checkpoint 8. Finalmente, TIES fusiona los vectores de tarea relativos a checkpoint 150 con pesos 0,45 s6a / 0,25 GRPO4 / 0,15 ReST mix2 / 0,15 LUFFY, densidad 0,5 por tensor, elección de signo por suma ponderada y media disjunta ponderada a escala 1,0, guardando en BF16 tras cómputo FP32.

## Capacidades

- Generación de texto conversacional en el estilo del modelo base.
- Razonamiento multi-hop con recuperación de información en un snapshot web congelado.
- Uso de herramientas: `web_search` para búsqueda y `read_page` para lectura de páginas.
- Citas verificables: el modelo cita páginas que ha abierto (0 citas fabricadas registradas en la evaluación).
- Abstención calibrada: responde `not stated` cuando la evidencia no está en el snapshot (65/65/65 de 66 abstenciones correctas en held-out).
- Recuperación ante fallos: datos de entrenamiento con cadenas ausentes y recuperación.
- Soporte de tool calling y razonamiento en varios turnos (la evaluación usa 6 turnos; media de 3,00-3,27 llamadas a herramienta).
- Capacidades generales preservadas: IFEval, MMLU-Pro, GSM8K y BFCL (sobre todo tool calling) dentro de los intervalos de confianza del modelo base.
- Modo de razonamiento: el modelo base Qwen3-Instruct usa etiquetas think; la model card no detalla si se conservan en el ajuste, así que no disponible para este ajuste.

## Casos de uso

- Agentes de investigación web con citas: el modelo orquesta `web_search` y `read_page` en varios turnos y devuelve respuestas con referencias verificables, adecuado para informes donde la trazabilidad importa.
- Verificación de respuestas con abstención: en preguntas cuyas respuestas no aparecen en la fuente consultada, el modelo responde `not stated` en lugar de alucinar, útil en sistemas con controles de cumplimiento.
- Preguntas multi-hop sobre documentación técnica o normativa: las 400 trayectorias multi-hop del entrenamiento le permiten encadenar varias consultas antes de responder.
- Asistentes de búsqueda en intranet con snapshot congelado: el patrón de búsqueda sobre un índice fijo se traslada directamente a un corpus interno versionado.
- Pipeline de tool calling con BFCL alto (97,0%): puede integrarse como planificador de herramientas junto a APIs propias, con buen comportamiento en función calling.
- Evaluación y auditoría de agentes de búsqueda: útil como referencia en experimentos de GRPO y RFT en tareas de investigación web, con receta reproducible documentada.
- Sustituto ligero de modelos grandes en entornos con VRAM limitada para tareas de extracción con cita de fuente.

## Benchmarks y rendimiento

Evaluación de la tarea de investigación web (decodificación greedy, 6 turnos, semillas 1-3, split generado semilla 7):

| Split | Base | Stage 2 ref. | Paired s6a60 | TIES merge | Merge lane (semilla 1) |
|---|---:|---:|---:|---:|---:|
| Held-out (300) | 29,7% | 179/180/178 (59,7%) | 233/231/230 (77,1%) | 280/280/280 (93,3%) | 281 (93,7%) |
| Fresh (300) | 43,6% | 219/219/219 (73,0%) | 266/271/270 (89,7%) | 276/275/275 (91,8%) | 280 (93,3%) |
| Generated semilla 7 (70) | 34,3% | 44/43/43 (61,9%) | 62/63/62 (89,0%) | 64/63/64 (91,0%) | 64 (91,4%) |

Conteos de `not stated` correctos por semilla: held-out 65/65/65 de 66; fresh 63/61/63 de 66; generado semilla 7 16/16/16 de 17. Media de llamadas a herramienta: 3,05 (held-out), 3,00 (fresh), 3,27 (generado). Cero citas fabricadas registradas. Semillas generadas 11 y 13 (180 ítems): 168/180 (93,3%). Varianza entre jobs de vLLM: alrededor de 1,5 puntos en fresh.

Capacidades generales (base frente a TIES merge):

| Benchmark | Base (%) | IC 95% Wilson base | TIES merge (%) |
|---|---:|---:|---:|
| IFEval strict | 86,0 | 81,6-89,5 | 85,0 |
| IFEval loose | 88,3 | 84,2-91,5 | 87,7 |
| MMLU-Pro | 66,6 | 62,4-70,6 | 66,0 |
| GSM8K | 93,8 | 91,3-95,6 | 93,2 |
| BFCL | 96,5 | 93,0-98,3 | 97,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos se publican en BF16, alrededor de 8 GB para cargar el modelo completo; con cuantización de 8 bits o 4 bits (no documentada en la ficha, disponible vía herramientas externas) cabría en torno a 5-7 GB o 3-4 GB.
- GPU de datacenter: el entrenamiento se realizó con dos H100; para inferencia una A100 o H100 con 16 GB o más es cómoda.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 y en GPUs con 8-12 GB si se cuantiza.
- Despliegue: vLLM 0.32.0 (comando de evaluación documentado), TGI (`text-generation-inference` está en los tags), y llama.cpp u Ollama mediante conversión a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en investigación web | Licencia |
|---|---|---|---|---|
| Aadir88/qwen3-4b-web-research-grpo | 4,02B | no disponible | 93,3% held-out (citas verificables, abstención) | Apache-2.0 |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible | 29,7% held-out; 43,6% fresh | Apache-2.0 |
| Modelos generales de 4B (p. ej. familias equivalentes) | ~4B | no disponible | no disponible para esta tarea | no disponible |

La comparativa directa más relevante es con el modelo base: el ajuste multiplica la precisión en la tarea específica (29,7% → 93,3% en held-out) manteniendo IFEval, MMLU-Pro, GSM8K y BFCL dentro de los IC del base. No hay datos publicados frente a otros modelos de investigación web.

## Limitaciones y advertencias

- El snapshot web es congelado: el modelo no conoce páginas posteriores al corte del snapshot.
- Sesgos de selección en la evaluación: las recetas TIES se cribaron sobre una semilla y luego se validaron en tres, lo que introduce sesgo de selección en las cifras.
- Varianza entre jobs: la decodificación greedy no es exacta bit a bit en vLLM; alrededor de 1,5 puntos de variación en fresh.
- Trade-off tras la fusión: frente a s6a60, las respuestas incorrectas en ítems respondibles suben (3,3 → 8,3 en fresh), los cortes por límite de turnos suben (2,3 → 6,3) y las abstenciones correctas caen (3,3 por semilla).
- Formato: 14/300 respuestas fresh de la semilla auditada incluyen una frase antes de `Answer:`; el evaluador lo acepta, pero conviene contemplarlo en parsers rígidos.
- Auditoría de datos: el verificador detectó una URL gold en un fragmento de búsqueda de entrenamiento; los rollouts de GRPO4 estuvieron limpios.
- Idiomas: no disponibles en la ficha; el modelo base es multilingüe, pero el ajuste se entrenó solo con inglés.
- Licencia Apache-2.0: permisiva para uso comercial; verificar la licencia del dataset `Aadir88/halo-web-research-hard`.
- No hay datos de cuantización oficial, longitud de contexto ni rendimiento multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aadir88/qwen3-4b-web-research-grpo
- Dataset: https://huggingface.co/datasets/Aadir88/halo-web-research-hard
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Framework Halo: https://github.com/whitecircle/halo
- Guía de reproducción de la competición: https://github.com/AAdityaisme/halo/blob/feat/final-submission/competition/stage4-merge.md
