# MRiabov/longcadqa-p1-v29-d1-2b-lora-r16

## Resumen

LongCAD-QA d1-2B LoRA (p1 v29 balanced, r=16) es un adaptador PEFT de tipo LoRA de 76 MB desarrollado por MRiabov que se monta sobre el modelo de decisión LiquidAI/d1-2B (1,92B parámetros). Su proposito es responder preguntas cerradas sobre programas CadQuery de diseno 3D: identidad, posicion, area, volumen, longitud, angulo, rango, conteo y pertenencia. A diferencia de los LLM generativos, el modelo devuelve una distribucion de probabilidad calibrada sobre un conjunto de opciones declarado por el llamante, sin generar tokens de respuesta.

El adaptador se entrena sobre una release local balanceada del generador LongCAD-QA (2.353 train / 733 validacion / 703 test) y eleva la exact-match accuracy en el split de test de 18,07% (base sin ajustar) a 45,38%, una mejora de +27,31 puntos con significancia estadistica (McNemar p=3,97e-32). Es relevante porque demuestra que un modelo de decision de 2B puede superar a LLM de tamano similar en tareas CAD de valor cerrado, manteniendo un coste bajo (~20 decisiones/s y ~13 J/decision en una RTX A6000).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre LiquidAI/d1-2B (modelo de decision, interfaz System One con peticiones tipadas) |
| Parametros totales | 1,92B en el modelo base; 15.384.576 parametros entrenables en el adaptador (0,80% del total) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (max length de entrenamiento) |
| Tipos de cuantizacion | no disponible (evaluado en BF16) |
| Idiomas soportados | no disponible (tarea CAD, sin especificacion linguistica) |
| Licencia | other (modelo base bajo LFM Open License v1.0) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, repo de 0,1 GB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LiquidAI/d1-2B (revision 8d1a2371d74692795ed438fef5c425f2978c80f0), un modelo de decision que responde en un unico forward pass devolviendo una distribucion sobre opciones declaradas (`choice`, `noul` booleano, `score` ordenado). La torre de vision fue excluida del entrenamiento; el modelo es solo texto en esta configuracion.

La receta de entrenamiento usa LoRA con r=16, alpha=32 y dropout 0,05 sobre los modulos `q_proj, k_proj, v_proj, out_proj, in_proj, w1, w2, w3`. Se optimizo durante 2 epocas (148 pasos), batch efectivo 32, LR 2e-4 con cosine y 5% warmup, en BF16, semilla 42. La seleccion de checkpoint se hizo por mejor exact-match de validacion con desempate por menor loss; el paso seleccionado fue el 148. La precision de validacion progreso 34,24% → 43,66% → 43,25% → 43,79% en los pasos 37/74/111/148.

## Capacidades

- Prediccion estructurada de valores cerrados sobre programas CadQuery (nueve significados: identidad, posicion, area, volumen, longitud, angulo, rango, conteo y pertenencia).
- Respuesta determinista en un forward pass sin muestreo ni parseo de texto libre.
- Salida como distribucion de probabilidad calibrada sobre las opciones proporcionadas por el llamante.
- Interfaz tipada System One: `state` (programa CadQuery + pistas) y `questions` con conjunto de opciones.
- Solo texto: la torre de vision no se entreno ni se usa.
- No soporta generacion de texto libre, tool calling, agentes ni razonamiento multi-paso generativo.

## Casos de uso

- Verificacion automatica de propiedades geometricas en pipelines CAD: dado un programa CadQuery y una pregunta de posicion, identidad o pertenencia, el modelo devuelve la opcion mas probable, util como filtro previo a renderizado o validacion humana.
- Control de calidad en generacion CAD: comprobar si un solido generado cumple restricciones de volumen, area o conteo antes de aceptarlo en produccion, con coste energetico bajo (~13 J/decision).
- Clasificacion de caras, aristas o regiones en modelos 3D: la tarea de identidad y posicion (58,4% y 61,1% de exact-match) permite etiquetar elementos geometricos en flujos de analisis.
- Ranking de opciones de diseno: la tarea de rango (score de 10 vias) sirve para ordenar candidatos generados por un LLM, aunque su precision actual es debil (16,0%).
- Evaluacion comparativa de modelos CAD: como baseline determinista de 2B para medir la calidad de otros modelos en tareas LongCAD-QA, con reproducibilidad por semilla y hardware fijo.
- Preguntas de conteo y pertenencia en entornos de fabricacion digital: conteo de elementos (42,9%) y pertenencia booleana (44,8%) para validaciones rapidas en linea de produccion.

## Benchmarks y rendimiento

Exact-match en el split de test renderizado (n=703, nueve significados, cero errores):

| Brazo | Resultado | Accuracy |
|---|---:|---:|
| d1-2B + este LoRA (r=16) | 319 / 703 | 45,38% |
| LiquidAI/d1-2B sin ajustar | 127 / 703 | 18,07% |
| vllm-sr/d3.1-nano | 96 / 703 | 13,66% |
| Mapika/decider-2b | 130 / 703 | 18,49% |
| MiniCPM5-2B (LLM) | 136 / 703 | 19,35% |
| LFM3-VL-2B (LLM) | 132 / 703 | 19,16% |
| Qwen3.5-2B (LLM) | 109 / 703 | 15,50% |

Mejora pareada sobre d1-2B sin ajustar: +27,31 puntos (IC bootstrap 95% +23,04..+31,72, McNemar p=3,97e-32). Validacion: 321/733 = 43,79% en el paso seleccionado y 325/733 = 44,34% tras fusionar el adaptador.

Exact-match por significado (ajustado / base sin ajustar):

| Significado | n | Ajustado | Base |
|---|---:|---:|---:|
| position | 185 | 61,1% | 14,6% |
| identity | 137 | 58,4% | 11,7% |
| membership | 67 | 44,8% | 43,3% |
| count | 35 | 42,9% | 28,6% |
| volume | 36 | 38,9% | 16,7% |
| length | 101 | 37,6% | 17,8% |
| angle | 7 | 28,6% | 14,3% |
| area | 60 | 25,0% | 6,7% |
| rank | 75 | 16,0% | 21,3% |

Eficiencia en RTX A6000 (muestra de 64 tareas, ventanas de 180 s, 3 repeticiones, BF16, integracion de potencia NVML con resta de idle; 6 ejecuciones validas con acuerdo de contadores <0,1%):

| Regimen | Throughput | Potencia media | Energia (restada idle) |
|---|---:|---:|---:|
| Batched (batch 64) | 16,40 ± 0,03 dec/s | 287,0 W | 16,15 ± 0,02 J/decision |
| Single-stream (batch 1) | 20,07 ± 0,82 dec/s | 287,9 W | 13,26 ± 0,38 J/decision |

En esta carga CAD de longitud variable y batching sin agrupar, single-stream fue mas rapido y eficiente que batch 64 por desperdicio de padding; el adaptador tuvo practicamente el mismo coste que d1-2B sin ajustar.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el modelo base es de 1,92B parametros y el adaptador ocupa 76 MB, por lo que en BF16 cabe en GPUs consumer de gama alta.
- GPU recomendadas: RTX A6000 (declarada para las mediciones); por tamano, cabe previsiblemente en RTX 4090, RTX 3090 y GPUs con >=12-16 GB en BF16, aunque no se aportan mediciones fuera de la A6000.
- Cabe en GPU consumer: si, segun el tamano del modelo base (no hay medicion especifica en la informacion).
- Opciones de despliegue: carga con transformers + peft (`AutoModel` + `PeftModel`); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion.
- Latencia y throughput: ~20 decisiones/s y ~13 J/decision en RTX A6000 single-stream; ~16,4 decisiones/s y ~16,15 J/decision en batch 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy test (n=703) | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| d1-2B + este LoRA (r=16) | 1,92B + 15,4M adaptador | 4.096 | 45,38% | other (base LFM Open License v1.0) | Hugging Face (PEFT) |
| LiquidAI/d1-2B sin ajustar | 1,92B | no disponible | 18,07% | LFM Open License v1.0 | Hugging Face |
| Mapika/decider-2b | no disponible | no disponible | 18,49% | no disponible | Hugging Face |
| MiniCPM5-2B (LLM) | ~2B | no disponible | 19,35% | no disponible | Hugging Face |
| Qwen3.5-2B (LLM) | ~2B | no disponible | 15,50% | no disponible | Hugging Face |
| LFM3-VL-2B (LLM) | ~2B | no disponible | 19,16% | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de chat general ni de generacion o reconstruccion CAD; devuelve distribuciones tipadas sobre el esquema de pregunta proporcionado.
- Es solo un adaptador: debe cargarse sobre el checkpoint base LiquidAI/d1-2B; no es un modelo autonomo fusionado.
- La evaluacion es de una sola semilla sobre una release local balanceada, no sobre el split publico congelado DT-2 de cuatro significados; los resultados deben re-medirse en otros splits o datasets.
- Algunos significados tienen muestras pequenas (angle n=7) y rank sigue siendo debil (16,0%, incluso inferior al base 21,3%).
- `task_reasoning_step_count` no es una escala limpia de dificultad y los priors de etiquetas estan sesgados.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la precision por debajo del 50% implica decisiones erroneas frecuentes en tareas de area y rango.
- Restricciones de licencia: licencia "other" en el adaptador y LFM Open License v1.0 en el modelo base; revisar terminos antes de uso comercial.
- La torre de vision no se entreno ni se usa; el modelo es solo texto.
- No hay datos de sesgos linguisticos ni de idiomas soportados.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/MRiabov/longcadqa-p1-v29-d1-2b-lora-r16
- Dataset LongCAD-QA: https://huggingface.co/datasets/MRiabov/LongCAD-QA
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Adaptador hermano r=64 (ablacion de capacidad): https://huggingface.co/MRiabov/longcadqa-p1-v29-d1-2b-lora-r64
