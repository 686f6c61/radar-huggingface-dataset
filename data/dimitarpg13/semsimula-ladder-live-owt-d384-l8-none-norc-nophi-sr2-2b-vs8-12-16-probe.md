# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b-vs8-12-16-probe

## Resumen

El modelo `semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b-vs8-12-16-probe` es una rama de investigación del tronco SR2-NP-L8-2B, un modelo de lenguaje "conservativo" de ocho capas entrenado sobre 2.130 millones de tokens de OpenWebText. Lo desarrolla dimitarpg13 dentro del proyecto SemSimula, una línea de trabajo que sustituye la atención transformer por dinámicas hamiltonianas/lagrangianas con un potencial escalar, integradores exactos y geometría riemanniana. El modelo no es un transformer ni usa atención: es un modelo de lenguaje de energía libre (energy-based) con integración tipo BAOAB y potencial gaussiano anisotrópico.

La rama concreta que nos ocupa, "vs8-12-16", parte del checkpoint del tronco en el paso 75.000 y entrena 9.500 pasos adicionales hasta el paso 84.500, muestreando en cada paso del optimizador un número de pasos de integración N de entre {8, 12, 16}. El objetivo del experimento es comprobar si entrenar a varios recuentos de pasos "repara" la capacidad de refinamiento temporal de un tronco que ya había derivado: es decir, si dividir el tiempo de integración en más subpasos deja de degradar la perplejidad.

El resultado principal es que el refinamiento se repara: en el checkpoint final, 12 y 16 pasos cuestan −0,027 y −0,014 nats frente a 8 (el tronco pagaba 0,284 y 0,717), a cambio de un coste de +0,0247 nats en el recuento entrenado de 8 pasos. Es un modelo estrictamente de investigación, con licencia CC-BY-4.0, orientado a estudiar dinámicas de profundidad variable en modelos no transformer, no a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin atención; modelo de lenguaje conservativo con potencial escalar, dinámica lagrangiana y integrador exacto (BAOAB), geometría riemanniana con métrica de Jacobi |
| Parametros totales | no disponible (repo de 0,9 GB; el nombre indica "2b" en referencia a los 2.000 millones de tokens de entrenamiento, no a parámetros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (pytorch, state dict; sin safetensors ni GGUF documentados) |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje conservativo de ocho capas (d384, dimensión de modelo 384) que reemplaza el bloque transformer por un sistema dinámico: cada capa aplica un paso de integración sobre un potencial escalar gaussiano anisotrópico, con un integrador exacto de tipo BAOAB (variante de dinámica molecular de Langevin) y formulación en espacio de Fock. No hay atención ni mecanismo de pares ("no-pair-force", "attention-free"). El modelo se entrena como un modelo basado en energía con gradientes vivos y una formulación riemanniana (geodésicas, métrica de Jacobi) para el transporte de la información entre capas.

El entrenamiento usa OpenWebText (Skylion007/openwebtext) con un presupuesto de tokens de 2.130 millones. El tronco SR2-NP-L8-2B se entrenó a un número fijo de 8 pasos por pase; esta rama arranca de su checkpoint en el paso 75.000 y entrena 9.500 pasos más hasta el 84.500 (final de la fase estable a la tasa de aprendizaje pico). En cada paso del optimizador se sortea N ∈ {8, 12, 16}; el pase recorre N pasos de longitud 8/N sobre el mismo tiempo T=8, y el paso j usa la capa entrenada min(⌊8j/N⌋, 7), de modo que cada capa se mantiene N/8 pasos. Los lotes son idénticos a los del tronco, lo que permite emparejar evaluaciones paso a paso. Es un estudio de ablación de mecanismo pre-registrado ("ladder study", generación 3) con presupuesto de tokens emparejado.

## Capacidades

- Generación de texto en inglés (pipeline text-generation), con perplejidad de validación en torno a 47-50 en el checkpoint final.
- Razonamiento y código: no se documentan capacidades específicas ni evaluaciones de HumanEval, GSM8K o MMLU.
- Tool calling / function calling: no soportado ni documentado.
- Agentes y razonamiento multi-paso: no documentado.
- Multilingüismo: solo inglés.
- Capacidades especiales: profundidad variable de integración en inferencia (N pasos de 8, 12, 16, 24, 32 sobre tiempo fijo T=8), que permite intercambiar calidad por coste computacional; el modelo está diseñado para estudiar el refinamiento temporal de la representación, no para tareas de usuario final.
- No dispone de visión, audio ni modo de pensamiento.

## Casos de uso

- Investigación en arquitecturas no transformer: sirve como punto de comparación controlado frente al tronco SR2-NP-L8-2B para medir el efecto de entrenar con recuentos de pasos variables sobre la calidad de la representación por capa.
- Estudio de refinamiento temporal en inferencia: permite analizar cómo varía la perplejidad al pasar de 8 a 12, 16, 24 o 32 pasos de integración con el mismo tiempo T, útil para diseñar esquemas de computación adaptativa en modelos de energía.
- Ablación de mecanismos pre-registrada: el checkpoint y las tablas de evaluación cada 500 pasos permiten reproducir y auditar las hipótesis VB1-VB5 y FL1 del plan de investigación.
- Reproducción de experimentos de dinámica molecular aplicada al aprendizaje: validación de integradores BAOAB y potenciales gaussianos anisotrópicos en un dominio de lenguaje a escala de 2.000 millones de tokens.
- Docencia y divulgación: ejemplo práctico de modelo basado en energía con formulación lagrangiana y geometría riemanniana, útil en cursos avanzados de aprendizaje automático.
- Base para experimentos de destilación o inicialización: al ser una rama del tronco con lotes emparejados, puede usarse como inicialización para estudiar transferencia entre regímenes de profundidad.

## Benchmarks y rendimiento

Los datos publicados son de perplejidad de validación (Cell 6) sobre OpenWebText, emparejados con el tronco en los mismos lotes. No hay resultados de MMLU, HumanEval ni GSM8K.

| Paso | Tokens | Probe (PPL a 8 pasos) | Trunk SR2-NP-L8-2B | Diferencia (nats) |
| ---: | ---: | ---: | ---: | ---: |
| 75.500 | 1,24B | 49,76 | 48,24 | +0,0310 |
| 79.000 | 1,29B | 47,34 | 45,96 | +0,0296 |
| 80.000 | 1,31B | 50,13 | 49,07 | +0,0213 |
| 82.000 | 1,34B | 49,45 | 48,10 | +0,0276 |
| 84.500 | 1,38B | 48,52 | 47,27 | +0,0261 |

Ventana puntuada (pasos 80.000-84.500): media +0,0247 nats, desviación típica 0,0036, error estándar 0,0011 sobre 10 evaluaciones. Las 9 primeras evaluaciones (adaptación) promedian +0,0286.

Penalización de refinamiento (ln de la razón de perplejidades frente a 8 pasos, en nats, con T=8):

| Paso | PPL a 8 | 12 pasos | 16 pasos | 24 pasos | 32 pasos |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 76.000 | 48,33 | −0,011 | +0,019 | +0,378 | +1,516 |
| 80.000 | 48,25 | −0,013 | +0,010 | +0,217 | +0,938 |
| 84.000 | 47,89 | −0,022 | −0,002 | +0,124 | +0,476 |

En el checkpoint final, 12, 16 y 24 pasos cuestan −0,027, −0,014 y +0,085 nats frente a 8, mientras el tronco al mismo paso paga 0,284, 0,717 y 2,288. El conjunto en su flujo por capa se acerca 3,0 veces (0,461 nats frente a 1,406), casi todo en la capa 0. El criterio por capa FL1 (VB5) sigue sin cumplirse, en el orden de la capa 2 y la mediana del hueco.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. El repo ocupa 0,9 GB, lo que sugiere un modelo de tamaño moderado (dimensión 384, 8 capas); en FP32 cabría probablemente en 8-16 GB de VRAM, pero el dato no está confirmado en la model card.
- GPU recomendadas: no documentadas. Por tamaño del repo, una GPU consumer (RTX 3090, RTX 4090) sería suficiente para inferencia en FP32; A100/H100 no serían necesarias.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del repo y la dimensión del modelo, aunque no está verificado.
- Opciones de despliegue: al ser un modelo PyTorch no transformer con integrador propio, no es compatible con vLLM, TGI, llama.cpp ni Ollama de forma estándar; requiere el código del proyecto SemSimula para ejecutar la dinámica de integración.
- Latencia y throughput: no disponibles. La latencia depende del número de pasos de integración N elegido en inferencia (8, 12, 16, 24, 32), que multiplica el coste computacional respecto a 8.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-ladder-live-...-vs8-12-16-probe | Conservativa, sin atención, 8 capas d384 | no disponible | no disponible | CC-BY-4.0 | Hugging Face (144 descargas) |
| SR2-NP-L8-2B (tronco) | Conservativa, sin atención, 8 capas d384 | no disponible | no disponible | CC-BY-4.0 | Hugging Face |
| SR2-NP-L8 (0,53B tokens) | Conservativa, sin atención, 8 capas d384 | no disponible | no disponible | CC-BY-4.0 | Hugging Face |

No se dispone de comparación con modelos transformer de tamaño similar (por ejemplo, GPT-2 small o Pythia-160M) en la información proporcionada, ni de resultados de benchmarks estándar que permitan una comparación directa.

## Limitaciones y advertencias

- Modelo estrictamente de investigación: no está pensado para uso en producción ni para tareas de usuario final; su pipeline text-generation es nominal.
- Solo inglés; no hay soporte multilingüe documentado.
- No hay datos de sesgos, alucinación ni robustez; al entrenarse sobre OpenWebText, hereda los sesgos del corpus web.
- Coste en el recuento entrenado: +0,0247 nats (aproximadamente 2,5 % en perplejidad) frente al tronco a 8 pasos; el precio apenas se reduce a lo largo del entrenamiento.
- El criterio por capa FL1 (VB5) no se cumple: el refinamiento se repara globalmente pero no en todas las capas (falla en la capa 2).
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero el modelo no ofrece garantías de calidad para tales fines.
- No es compatible con ecosistemas estándar de inferencia (vLLM, llama.cpp, Ollama); requiere el código del proyecto SemSimula.
- El nombre "2b" se refiere a los 2.000 millones de tokens de entrenamiento, no al número de parámetros; no debe interpretarse como un modelo de 2.000 millones de parámetros.
- No se documentan longitudes de contexto ni tipos de cuantización, lo que dificulta su integración en pipelines existentes.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b-vs8-12-16-probe
- Tronco SR2-NP-L8-2B: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b
- SR2-NP-L8: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- Colección variable-depth: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-variable-depth-6b19a6d3d629280183be7439
- Colección 2B-token: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-2b-training-tokens-6ad56f3d2a560dd121e59b60
- Plan de paridad conservativa a 2B (§4.4): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Conservative_Parity_at_2B_Plan.md
- Test de flujo por capa: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test.md
- Experiments de refinamiento y entrenamiento con pasos variables: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md
- Celdas de diagnóstico del ladder notebook: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
