# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b-vs8-12-16-probe

## Resumen

SR2-NP-L8-2B-vs8-12-16-probe es una rama experimental del modelo conservador SR2-NP-L8-2B, desarrollado por dimitarpg13 dentro del proyecto de investigación SemSimula. Se trata de un modelo de lenguaje no transformer y sin mecanismo de atención, basado en un potencial escalar y en mecánica lagrangiana, que se entrena sobre OpenWebText. El modelo troncal acumula 2,13 mil millones de tokens con una profundidad fija de 8 capas, y esta rama parte de su checkpoint en el paso 75.000 para entrenar 9.500 pasos adicionales con un número de pasos variable por pasada.

La innovación concreta que explora esta ficha es el entrenamiento con profundidad variable: en cada paso del optimizador se sortea N entre {8, 12, 16} y la pasada recorre N subpasos de longitud 8/N sobre el mismo tiempo total T=8, de modo que la capa j-ésima se mantiene durante N/8 subpasos. El objetivo es comprobar si entrenar con varios recuentos de pasos corrige la deriva de un tronco ya entrenado a 8 pasos y a qué coste se hace en el recuento entrenado.

El resultado preliminar es que a 8 pasos la sonda queda +0,0247 nats por encima del tronco sobre los mismos lotes (aproximadamente un 2,5 % en perplejidad), mientras que a 12 y 16 pasos el coste se anula tras los primeros 1.000 pasos y las penalizaciones fuera de los recuentos entrenados (24 y 32 pasos) disminuyen a lo largo del entrenamiento. Es un artefacto de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservador (potencial escalar, mecánica lagrangiana), no transformer y sin atención; integrador exacto con potencial gaussiano anisotrópico y geometría riemanniana (métrica de Jacobi) |
| Parametros totales | no disponible (el identificador indica 2B tokens de entrenamiento, no parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | pesos PyTorch (librería pytorch); no se especifican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula de modelos de lenguaje conservadores: en lugar de una pila transformer con atención, emplea un potencial escalar y formulación lagrangiana, con un integrador exacto (BAOAB, con potencial gaussiano anisotrópico) y una métrica de Jacobi sobre geometría riemanniana. La profundidad es de 8 capas y no usa fuerzas de par (etiqueta no-pair-force). El entrenamiento se realiza sobre Skylion007/openwebtext con un presupuesto de 2,13 mil millones de tokens y una fase estable a la tasa de aprendizaje máxima que termina en el paso 84.500.

Esta rama concreta parte del checkpoint completo del tronco SR2-NP-L8-2B en el paso 75.000 y entrena 9.500 pasos más hasta el 84.500. En cada paso del optimizador se sortea N en {8, 12, 16} y la pasada recorre N subpasos de longitud 8/N sobre T=8; el subpaso j usa la capa entrenada min(⌊8j/N⌋, 7), de modo que cada capa se mantiene N/8 subpasos. El resto de la configuración, incluidos los lotes, es idéntica a la del tronco, lo que permite emparejar cada evaluación con la del tronco en el mismo paso. El estudio está pre-registrado y se enmarca en una ablación de mecanismos con presupuesto de tokens emparejado.

## Capacidades

- Generación de texto en inglés mediante el pipeline text-generation.
- Modelo de investigación orientado a medir propiedades de refinamiento y profundidad variable; no se documentan capacidades de razonamiento, código o matemáticas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidad especial: profundidad variable en inferencia (N pasos de 8/N sobre T=8), con evaluación del coste en nats según N.

## Casos de uso

- Investigación sobre profundidad variable: comparar la perplejidad a 8, 12, 16, 24 y 32 pasos sobre el mismo checkpoint para estudiar cómo se degrada un modelo conservador al refinar su integración.
- Reproducción de estudios pre-registrados: el modelo sirve para replicar las lecturas VB1 a VB5 registradas en el plan del proyecto sobre el checkpoint del paso 84.500.
- Ablación de mecanismos: usar esta rama junto al tronco SR2-NP-L8-2B para aislar el efecto del entrenamiento multi-paso con lotes idénticos.
- Análisis de estabilidad de entrenamiento: estudiar la deriva del tronco respecto al flujo por capa y si el entrenamiento con varios recuentos de pasos la corrige.
- Docencia e investigación en modelos no transformer: ejemplificar una arquitectura sin atención basada en mecánica lagrangiana con métricas de perplejidad comparables.
- Evaluación de coste computacional en inferencia: medir la penalización en nats de aumentar N (de +0,124 nats a 24 pasos hasta +0,476 a 32 pasos en el paso 84.000) para decidir si el refinamiento compensa.

## Benchmarks y rendimiento

Perplejidad de validación a N = 8 sobre los mismos lotes de evaluación que el tronco (celda 6, cada 500 pasos). La diferencia es el logaritmo del cociente de perplejidades de la sonda y el tronco en el mismo paso.

| Paso | Tokens | Sonda | Tronco (SR2-NP-L8-2B) | Diferencia (nats) |
| ---: | ---: | ---: | ---: | ---: |
| 75.500 | 1,24B | 49,76 | 48,24 | +0,0310 |
| 78.000 | 1,28B | 50,43 | 48,76 | +0,0336 |
| 80.000 | 1,31B | 50,13 | 49,07 | +0,0213 |
| 82.000 | 1,34B | 49,45 | 48,10 | +0,0276 |
| 84.000 | 1,38B | 50,19 | 49,11 | +0,0219 |
| 84.500 | 1,38B | 48,52 | 47,27 | +0,0261 |

Ventana puntuada (pasos 80.000 a 84.500): media +0,0247 nats, desviación típica 0,0036, error estándar 0,0011 sobre 10 evaluaciones. Las primeras 9 evaluaciones (75.500 a 79.500) son de adaptación y no puntúan: media +0,0286. La evaluación más baja es 47,34 en el paso 79.000, frente a 45,96 del tronco.

Penalización de refinamiento (ln de la perplejidad a N pasos entre la perplejidad a 8 pasos, en nats, con T = 8 fijo):

| Paso | PPL a 8 pasos | 12 pasos | 16 pasos | 24 pasos | 32 pasos |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 76.000 | 48,33 | −0,011 | +0,019 | +0,378 | +1,516 |
| 78.000 | 48,47 | −0,023 | −0,003 | +0,231 | +1,114 |
| 80.000 | 48,25 | −0,013 | +0,010 | +0,217 | +0,938 |
| 82.000 | 48,64 | −0,028 | −0,013 | +0,141 | +0,669 |
| 84.000 | 47,89 | −0,022 | −0,002 | +0,124 | +0,476 |
| Mejor checkpoint del tronco (paso 126.500, tras el decaimiento) | 38,62 | +0,442 | +0,967 | +2,603 | +3,376 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,9 GB, lo que sugiere un checkpoint de tamaño moderado, pero no se especifica el número de parámetros ni los requisitos de memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: pesos PyTorch con librería pytorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. Al ser una arquitectura no transformer, es improbable que esos motores la soporten sin adaptación.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SR2-NP-L8-2B-vs8-12-16-probe | Conservador, sin atención, profundidad variable | no disponible | PPL 48,52 a N=8 en el paso 84.500 | cc-by-4.0 | Hugging Face |
| SR2-NP-L8-2B (tronco) | Conservador, sin atención, 8 capas fijas | no disponible | PPL 47,27 en el paso 84.500; 38,62 en el mejor checkpoint | cc-by-4.0 | Hugging Face |
| SR2-NP-L8 | Conservador, sin atención, 0,53B tokens | no disponible | Penalización de refinamiento de 0,28, 0,65 y 1,47 nats a 12, 16 y 24 pasos | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para tareas de usuario final.
- Rendimiento limitado: perplejidad de validación en torno a 48 en el paso 84.500, lejos del mejor checkpoint del tronco (38,62 tras el decaimiento).
- La sonda paga un coste persistente de +0,0247 nats a 8 pasos que apenas se reduce a lo largo de los 9.500 pasos de entrenamiento.
- Solo inglés; no se documentan capacidades multilingües.
- Longitud de contexto no especificada, lo que impide evaluar su idoneidad para conversaciones o documentos largos.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; al entrenarse sobre OpenWebText, hereda los sesgos de ese corpus.
- Licencia cc-by-4.0: permite uso comercial con atribución, pero el estado experimental del artefacto desaconseja su uso en producción.
- Las lecturas registradas VB1 a VB3 y VB5 sobre el checkpoint del paso 84.500 seguían ejecutándose en CPU en el momento de publicación, por lo que parte de los resultados son preliminares.
- La arquitectura no transformer y sin atención limita la compatibilidad con herramientas y motores de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b-vs8-12-16-probe
- Tronco SR2-NP-L8-2B: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b
- SR2-NP-L8 (0,53B tokens): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- Plan de paridad conservadora a 2B: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Conservative_Parity_at_2B_Plan.md
- Test de flujo por capa: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test.md
- Experimentos de refinamiento y entrenamiento con pasos variables: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md
- Celdas de diagnóstico del cuaderno de la escalera: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md
- Colección de profundidad variable (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-variable-depth-6b19a6d3d629280183be7439
- Colección de entrenamiento a 2B tokens (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-2b-training-tokens-6ad56f3d2a560dd121e59b60
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
