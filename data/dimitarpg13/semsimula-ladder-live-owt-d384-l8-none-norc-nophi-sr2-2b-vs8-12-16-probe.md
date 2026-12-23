# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b-vs8-12-16-probe

## Resumen

SemSimula Ladder Live OWT D384 L8 SR2-2B VS8-12-16 Probe es un modelo de lenguaje de investigación de 2.000 millones de parámetros desarrollado por el usuario dimitarpg13 dentro del proyecto SemSimula. No es un transformer: se trata de un "conservative language model" basado en mecánica lagrangiana y potenciales escalares, con integradores exactos (BAOAB, CFC) y geometría riemanniana (geodésicas con métrica de Jacobi). El modelo se entrena sobre OpenWebText (2,13B tokens) y está diseñado para estudiar la profundidad variable de la pila de capas.

Esta variante concreta ("probe") es una rama del tronco SR2-NP-L8-2B que se bifurca en el paso 75.000 y entrena 9.500 pasos adicionales con un número de pasos por propagación N muestreado de {8, 12, 16}. El objetivo es comprobar si el entrenamiento con varios conteos de pasos corrige la deriva de refinamiento de la pila completa observada en el tronco. Los resultados muestran que el refinamiento se repara (12, 16 y 24 pasos pasan de costar +0,284, +0,717 y +2,288 nats a −0,027, −0,014 y +0,085 nats), a cambio de un coste de +0,0247 nats en perplejidad con N=8.

Es relevante ahora porque documenta un experimento pre-registrado de ablación de mecanismos en modelos no-transformer basados en energía, con resultados cuantitativos publicados y comparaciones emparejadas por paso contra el tronco.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No-transformer; modelo de lenguaje conservativo basado en potencial escalar y mecánica lagrangiana, con integrador exacto (BAOAB, CFC) y geometría riemanniana (geodésicas, métrica de Jacobi) |
| Parámetros totales | 2B (según el identificador y la descripción del tronco SR2-NP-L8-2B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (librería pytorch; tamaño del repo 0,9 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula de modelos de lenguaje conservativos. En lugar de bloques de atención transformer, utiliza un potencial escalar anisotrópico gaussiano y un formalismo lagrangiano con integradores exactos (BAOAB, CFC) sobre una geometría riemanniana definida por la métrica de Jacobi. La pila tiene 8 capas (L8) y una dimensión de modelo de 384 (D384), con espacio de Fock y sin bloque de atención. El entrenamiento emplea un presupuesto de tokens emparejado y una arquitectura de profundidad variable.

El entrenamiento se realizó sobre el dataset Skylion007/openwebtext, con un total de 2,13B tokens para el tronco. Esta rama parte del checkpoint completo del tronco en el paso 75.000 y entrena 9.500 pasos adicionales hasta el paso 84.500, al final de la fase estable con el pico de tasa de aprendizaje. En cada paso del optimizador, el número de pasos N se muestrea de {8, 12, 16} y la propagación recorre N pasos de longitud 8/N sobre el mismo tiempo T=8; el paso j usa la capa entrenada min(⌊8j/N⌋, 7), de modo que cada capa se mantiene durante N/8 pasos. Los lotes son idénticos a los del tronco, lo que permite emparejar cada evaluación con la del tronco en el mismo paso. La métrica de evaluación es la perplejidad.

## Capacidades

- Generación de texto en inglés (pipeline text-generation).
- Modelo de investigación orientado a la ablación de mecanismos de profundidad y a la validación de hipótesis pre-registradas sobre refinamiento de pila.
- Profundidad variable: soporta propagaciones con N=8, 12 y 16 pasos (entrenados); N=24 y 32 no se entrenaron.
- Integrador exacto BAOAB y CFC con potencial gaussiano anisotrópico.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido según la información disponible.
- Capacidad multilingüe: no disponible (solo inglés declarado).

## Casos de uso

- Investigación en arquitecturas no-transformer: el modelo sirve como banco de pruebas reproducible para estudiar si el entrenamiento con conteos de pasos variables corrige la deriva de refinamiento de la pila completa, comparando directamente contra el tronco SR2-NP-L8-2B en los mismos lotes y pasos.
- Validación de hipótesis pre-registradas: los resultados VB1 a VB4 y el criterio FL1 (VB5) permiten contrastar predicciones fijadas de antemano sobre el coste en perplejidad de N=12, 16 y 24 frente a N=8.
- Estudio de modelos basados en energía y potenciales escalares: útil para analizar cómo se comporta un LM conservativo con integradores exactos frente a transformers de tamaño comparable en perplejidad sobre OpenWebText.
- Análisis de profundidad efectiva: el modelo permite medir el coste en nats de usar más pasos de los entrenados (24 y 32) y localizar en qué capa se concentra la mejora (casi toda en la capa 0).
- Reproducción de experimentos de ablación: al ser una rama con lotes y pasos emparejados al tronco, facilita la replicación de comparaciones controladas en entornos de investigación.
- Evaluación de la relación entre presupuesto de tokens y deriva de refinamiento: el modelo documenta cómo evoluciona el coste de N=8 a lo largo de 9.500 pasos (media +0,0247 nats en la ventana puntuada, con desviación estándar 0,0036).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card reporta perplejidad de validación en OpenWebText con N=8 frente al tronco:

| Paso | Tokens | Probe (PPL) | Tronco (PPL) | Diferencia (nats) |
| ---: | ---: | ---: | ---: | ---: |
| 75.500 | 1,24B | 49,76 | 48,24 | +0,0310 |
| 76.000 | 1,25B | 49,37 | 48,04 | +0,0272 |
| 78.000 | 1,28B | 50,43 | 48,76 | +0,0336 |
| 80.000 | 1,31B | 50,13 | 49,07 | +0,0213 |
| 82.000 | 1,34B | 49,45 | 48,10 | +0,0276 |
| 84.000 | 1,38B | 50,19 | 49,11 | +0,0219 |
| 84.500 | 1,38B | 48,52 | 47,27 | +0,0261 |

Ventana puntuada (pasos 80.000 a 84.500): media +0,0247 nats, desviación estándar 0,0036, error estándar 0,0011 sobre 10 evaluaciones. Las primeras 9 evaluaciones (75.500 a 79.500) son de adaptación y no se puntúan (media +0,0286). Perplejidad mínima: 47,34 en el paso 79.000 (tronco: 45,96).

Refinamiento de pila completa (penalización ln(PPL a N pasos / PPL a 8 pasos), T=8 fijo):

| Paso | PPL a 8 pasos | 12 pasos | 16 pasos | 24 pasos | 32 pasos |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 76.000 | 48,33 | −0,011 | +0,019 | +0,378 | +1,516 |
| 78.000 | 48,47 | −0,023 | −0,003 | +0,231 | +1,114 |
| 80.000 | 48,25 | −0,013 | +0,010 | +0,217 | +0,938 |
| 82.000 | 48,64 | −0,028 | −0,013 | +0,141 | +0,669 |
| 84.000 | 47,89 | −0,022 | −0,002 | +0,085 | no disponible |

En el checkpoint del paso 84.500, 12, 16 y 24 pasos cuestan −0,027, −0,014 y +0,085 nats frente a 8 pasos, frente a 0,284, 0,717 y 2,288 del tronco en el mismo paso. La pila completa se acerca 3,0 veces a su flujo por capa (0,461 nats frente a 1,406), casi todo en la capa 0.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 2B parámetros y pesos en PyTorch, la estimación orientativa sería de aproximadamente 4 GB en fp16 y 8 GB en fp32, pero no está confirmada por el autor.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible (probablemente sí en tarjetas de 8-16 GB, sin confirmación).
- Opciones de despliegue: la librería declarada es PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI. Al ser una arquitectura no-transformer, el soporte en esos motores no está garantizado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de comparativas con modelos de la misma categoría en la información proporcionada. La referencia directa es el tronco del que deriva:

| Modelo | Parámetros | Contexto | Perplejidad (N=8, paso 84.500) | Licencia |
|---|---|---|---|---|
| Este probe (VS8-12-16) | 2B | no disponible | 48,52 | cc-by-4.0 |
| SR2-NP-L8-2B (tronco) | 2B | no disponible | 47,27 | cc-by-4.0 |
| SR2-NP-L8 (0,53B tokens) | no disponible | no disponible | no disponible | cc-by-4.0 |

## Limitaciones y advertencias

- Modelo exclusivamente de investigación: no está pensado para uso en producción ni para aplicaciones comerciales sin validación adicional.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Coste en el conteo de pasos entrenado: +0,0247 nats de perplejidad (aproximadamente 2,5 %) frente al tronco con N=8.
- El criterio per-layer FL1 (VB5) sigue sin cumplirse, en el orden de la capa 2 y la mediana de la brecha.
- N=24 y N=32 no se entrenaron; su degradación es notable (+0,085 y valores superiores).
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables a cualquier LM entrenado sobre OpenWebText.
- Longitud de contexto no especificada, lo que limita su uso en tareas de contexto largo.
- Licencia cc-by-4.0: permite uso comercial con atribución, pero el modelo es un artefacto de investigación sin garantías de robustez.
- Arquitectura no-transformer: la integración con ecosistemas estándar (vLLM, TGI, llama.cpp) no está confirmada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b-vs8-12-16-probe
- Tronco SR2-NP-L8-2B: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b
- SR2-NP-L8: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- Colección variable-depth: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-variable-depth-6b19a6d3d629280183be7439
- Colección 2B-token: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-2b-training-tokens-6ad56f3d2a560dd121e59b60
- Plan de paridad conservativa a 2B: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Conservative_Parity_at_2B_Plan.md
- Test de flujo por capa: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test.md
- Experimentos de refinamiento y entrenamiento con pasos variables: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md
- Celdas de diagnóstico del cuaderno ladder: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
