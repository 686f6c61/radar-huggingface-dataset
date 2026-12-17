# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b-vs8-12-16-probe

## Resumen

SR2-NP-L8-2B-vs8-12-16-probe es un modelo de lenguaje de investigación desarrollado por el usuario dimitarpg13 dentro del proyecto SemSimula. Se trata de un modelo "conservador" no transformer y sin mecanismo de atención, formulado como un sistema lagrangiano con potencial escalar y geometría riemanniana (métrica de Jacobi), entrenado sobre OpenWebText con un presupuesto de aproximadamente 2,13 mil millones de tokens. El modelo tiene 8 capas y una dimensión oculta de 384, y su tamaño en disco es de 0,9 GB.

La relevancia de esta variante concreta es metodológica: es una rama ("branch probe") del modelo troncal SR2-NP-L8-2B que se bifurca en el paso 75.000 y entrena 9.500 pasos adicionales con un número variable de pasos por pasada, muestreado de {8, 12, 16} con longitud de paso 8/N sobre un tiempo total fijo T = 8. El objetivo del experimento es comprobar si entrenar con varios recuentos de pasos corrige la deriva del troncal respecto a su flujo por capas ("per-layer flow") y a qué coste en perplejidad en el recuento de pasos entrenado (N = 8).

El resultado reportado por el autor es que la refinación se repara: en el checkpoint 84.500, usar 12, 16 y 24 pasos cuesta −0,027, −0,014 y +0,085 nats frente a 8 pasos, mientras que el troncal en el mismo paso paga 0,284, 0,717 y 2,288 nats. El precio en N = 8 es de +0,0247 nats de media (aproximadamente un 2,5 % en perplejidad) respecto al troncal sobre los mismos lotes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin atención; modelo de lenguaje conservador con potencial escalar y formulación lagrangiana (integrador BAOAB, métrica de Jacobi) |
| Parametros totales | No disponible (dimensión oculta d = 384, 8 capas; tamaño del repo 0,9 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos de PyTorch (librería pytorch; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula de "conservative language models": en lugar de un transformer con atención, el modelo se formula como un sistema físico con potencial gaussiano anisotrópico y dinámica lagrangiana, integrada con el esquema BAOAB sobre una métrica de Jacobi (geometría riemanniana). No hay fuerza de pares ("no-pair-force") y el modelo es completamente conservador. El troncal SR2-NP-L8-2B tiene 8 capas y se entrenó sobre 2,13 mil millones de tokens de OpenWebText con 8 pasos fijos por pasada.

Esta variante se bifurca del checkpoint del paso 75.000 del troncal y entrena 9.500 pasos más hasta el paso 84.500, al final de la fase estable con tasa de aprendizaje máxima. En cada paso del optimizador se muestrea N de {8, 12, 16}; la pasada recorre N pasos de longitud 8/N sobre el mismo tiempo T = 8, y el paso j usa la capa entrenada min(⌊8j/N⌋, 7), de modo que cada capa se mantiene durante N/8 pasos. Todo lo demás (lotes incluidos) es idéntico al troncal, lo que permite emparejar cada evaluación con la del troncal en el mismo paso. El estudio es parte de un "ladder study" pre-registrado con gradientes en vivo ("live gradients") y presupuesto de tokens emparejado.

## Capacidades

- Generación de texto en inglés (pipeline text-generation).
- Modelo de investigación orientado a estudiar la dinámica de profundidad variable y la refinación de pasos; no está pensado como asistente general.
- Sin mecanismo de atención: no hay ventana de contexto clásica documentada.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multimodales (visión, audio) ni modo "thinking".
- Soporte multilingüe: solo inglés según la model card.

## Casos de uso

- Investigación sobre modelos conservadores no transformer: el modelo sirve como punto de comparación controlado frente al troncal SR2-NP-L8-2B para medir el efecto del entrenamiento con recuento variable de pasos sobre la refinación.
- Estudios de "per-layer flow" y profundidad variable: permite evaluar cómo cambia la perplejidad al ejecutar 12, 16, 24 o 32 pasos sobre el mismo tiempo T = 8, con datos de penalización en nats por checkpoint.
- Reproducción de experimentos pre-registrados: los lotes y checkpoints están emparejados con el troncal, lo que facilita replicar las comparaciones paso a paso (celdas Cell 6 y Cell 6b-7 del cuaderno de diagnóstico).
- Análisis de ablación de mecanismos: al ser una rama con una única intervención (N variable), es adecuado para aislar el efecto de esa variable sin confundidores de datos o lotes.
- Docencia y divulgación de métodos físicos en IA: ilustra cómo se integra un potencial gaussiano anisotrópico con un integrador BAOAB en un modelo de lenguaje.
- Evaluación de perplejidad en OpenWebText: útil como referencia de perplejidad (en torno a 47-50 en la ventana evaluada) para modelos de 2B tokens de entrenamiento en esta familia.
- No se recomienda su uso en aplicaciones de producción de generación de texto general, dada su naturaleza de probe de investigación y la ausencia de datos sobre contexto, cuantización o robustez.

## Benchmarks y rendimiento

Los datos disponibles son de perplejidad de validación en N = 8 sobre los mismos lotes que el troncal (Cell 6, cada 500 pasos). Se reproduce la ventana puntuada (pasos 80.000 a 84.500):

| Paso | Tokens | Probe PPL | Troncal PPL | Diferencia (nats) |
| ---: | ---: | ---: | ---: | ---: |
| 80.000 | 1,31B | 50,13 | 49,07 | +0,0213 |
| 80.500 | 1,32B | 49,06 | 47,60 | +0,0301 |
| 81.000 | 1,33B | 48,30 | 47,31 | +0,0208 |
| 81.500 | 1,34B | 50,25 | 49,03 | +0,0245 |
| 82.000 | 1,34B | 49,45 | 48,10 | +0,0276 |
| 82.500 | 1,35B | 48,50 | 47,52 | +0,0204 |
| 83.000 | 1,36B | 49,48 | 48,26 | +0,0250 |
| 83.500 | 1,37B | 47,99 | 46,59 | +0,0297 |
| 84.000 | 1,38B | 50,19 | 49,11 | +0,0219 |
| 84.500 | 1,38B | 48,52 | 47,27 | +0,0261 |

Resumen de la ventana puntuada: media +0,0247 nats, desviación estándar 0,0036, error estándar 0,0011 sobre 10 evaluaciones. Las 9 primeras evaluaciones (75.500 a 79.500) son de adaptación y no se puntúan: media +0,0286. La evaluación más baja es 47,34 en el paso 79.000 (troncal: 45,96).

Penalización de refinación (ln(PPL a N pasos / PPL a 8 pasos), en nats, con T = 8 fijo; los recuentos entrenados son 8, 12 y 16; 24 y 32 nunca se entrenaron):

| Paso | PPL a 8 pasos | 12 pasos | 16 pasos | 24 pasos | 32 pasos |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 76.000 | 48,33 | −0,011 | +0,019 | +0,378 | +1,516 |
| 78.000 | 48,47 | −0,023 | −0,003 | +0,231 | +1,114 |
| 80.000 | 48,25 | −0,013 | +0,010 | +0,217 | +0,938 |
| 82.000 | 48,64 | −0,028 | −0,013 | +0,141 | +0,669 |
| 84.000 | 47,89 | −0,022 | −0,002 | +0,124 | +0,476 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El tamaño del repositorio es de 0,9 GB, lo que sugiere que la inferencia en precisión nativa puede caber en GPUs de consumo con 8-16 GB, pero no hay datos confirmados.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; por tamaño del repo (0,9 GB) es plausible en GPUs de consumo, pero el autor no lo documenta.
- Opciones de despliegue: librería PyTorch; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI. Al ser un modelo no transformer con integrador físico, es improbable que funcione en motores estándar de inferencia sin código específico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| SR2-NP-L8-2B-vs8-12-16-probe (este) | Conservador, no transformer, sin atención | No disponible (d=384, 8 capas) | No disponible | CC-BY-4.0 | Probe de profundidad variable; +0,0247 nats en N=8 frente al troncal |
| SR2-NP-L8-2B (troncal) | Conservador, no transformer, sin atención | No disponible (d=384, 8 capas) | No disponible | CC-BY-4.0 | Entrenado a 8 pasos fijos; 2,13B tokens; referencia directa |
| SR2-NP-L8 | Conservador, no transformer, sin atención | No disponible | No disponible | CC-BY-4.0 | Checkpoint de 0,53B tokens; penalización de refinación 0,28/0,65/1,47 nats a 12/16/24 pasos |

No se dispone de comparativas con modelos transformer estándar de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación ("research", "branch-probe"): no está diseñado ni validado para uso en producción.
- Solo soporta inglés; no hay datos de rendimiento multilingüe.
- No hay información sobre longitud de contexto ni sobre comportamiento con secuencias largas.
- Riesgo de alucinación no evaluado; no se han publicado benchmarks de calidad de generación.
- La perplejidad en N = 8 es un 2,5 % peor que la del troncal (media +0,0247 nats), coste asumido por el experimento.
- El criterio por capa FL1 (VB5) no se cumple: falla en el orden de la capa 2 y en la mediana de la brecha.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero el modelo no está pensado para ello.
- Al no ser transformer y requerir un integrador BAOAB y métrica de Jacobi, la integración en herramientas estándar (vLLM, TGI, llama.cpp) no está soportada.
- No se documentan datos de sesgos, seguridad ni filtrado de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b-vs8-12-16-probe
- Troncal SR2-NP-L8-2B: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b
- SR2-NP-L8 (0,53B tokens): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- Colección "variable-depth": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-variable-depth-6b19a6d3d629280183be7439
- Colección "2B-token": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-2b-training-tokens-6ad56f3d2a560dd121e59b60
- Plan del experimento (§4.4): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Conservative_Parity_at_2B_Plan.md
- Test de flujo por capas: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test.md
- Celdas de diagnóstico del ladder: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md
- Experimentos de refinación y pasos variables: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
