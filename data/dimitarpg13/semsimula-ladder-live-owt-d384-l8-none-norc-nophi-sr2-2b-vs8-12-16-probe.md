# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b-vs8-12-16-probe

## Resumen

`semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b-vs8-12-16-probe` es una sonda de investigación publicada por el usuario dimitarpg13 dentro del proyecto semsimula, una línea de trabajo sobre "modelos de lenguaje conservativos" de inspiración física. No es un transformer: se trata de un modelo de 8 capas, dimensión de modelo 384, entrenado sobre OpenWebText (2,13B tokens en el tronco) con un mecanismo de interacción sin bloque de atención y con potencial gaussiano anisotrópico, integrado de forma exacta mediante BAOAB y formulado sobre geometría riemanniana (métrica de Jacobi).

El checkpoint concreto es una rama ("branch") del tronco `SR2-NP-L8-2B` que parte del paso 75.000 y entrena 9.500 pasos adicionales hasta el 84.500, muestreando en cada paso del optimizador un número de pasos de integración N ∈ {8, 12, 16}. El objetivo es comprobar si entrenar con varios conteos de pasos corrige la deriva del tronco en el refinamiento de la pila completa (whole-stack refinement). El resultado declarado es que sí lo repara: con 12, 16 y 24 pasos el modelo queda en −0,027, −0,014 y +0,085 nats respecto a 8 pasos, frente a los 0,284, 0,717 y 2,288 nats del tronco en el mismo paso.

Su relevancia es estrictamente de investigación: es un artefacto de ablación pre-registrada, con presupuesto de tokens emparejado, pensado para estudiar arquitecturas alternativas al transformer y no para despliegue en producción. El coste a 8 pasos (el conteo entrenado del tronco) es de +0,0247 nats de media en la ventana evaluada, aproximadamente un 2,5 % en perplejidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atención; modelo de lenguaje conservativo (energía/potencial escalar, mecánica lagrangiana), 8 capas, dimensión 384, integrador exacto BAOAB, potencial gaussiano anisotrópico, formulación riemanniana (métrica de Jacobi) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (repo de 0,9 GB); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo pertenece a la familia semsimula de "conservative language models": en lugar de un transformer con atención, el paso de inferencia se plantea como la integración de un sistema dinámico conservativo con potencial escalar, resuelto con el integrador BAOAB y con una métrica de Jacobi sobre variedad riemanniana. La variante "-none-norc-nophi" indica ausencia de fuerza de pares ("no pair force") y de un componente concreto de fases; la etiqueta "fock-space" sugiere una formulación en espacio de Fock para el tratamiento de tokens. El modelo tiene 8 capas y dimensión 384, con profundidad variable.

El entrenamiento usa OpenWebText (2,13B tokens en el tronco) con métrica de perplejidad. Esta rama arranca del checkpoint completo del tronco `SR2-NP-L8-2B` en el paso 75.000 y añade 9.500 pasos hasta 84.500, dentro de la fase estable y con el learning rate máximo. En cada paso del optimizador se sortea N ∈ {8, 12, 16}; el recorrido ejecuta N pasos de longitud 8/N sobre el mismo tiempo T = 8, y el paso j emplea la capa entrenada min(⌊8j/N⌋, 7), de modo que cada capa se mantiene durante N/8 pasos. Los lotes y el resto de hiperparámetros son idénticos a los del tronco, lo que permite emparejar evaluaciones paso a paso. No se menciona RLHF ni DPO; el entrenamiento es de modelado de lenguaje autoregresivo puro con "live gradients" y estudio de escalera ("ladder study") pre-registrado.

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`), con métrica de perplejidad en el conjunto de validación de OpenWebText.
- Profundidad variable: el número de pasos de integración N es un hiperparámetro en tiempo de inferencia (entrenado con 8, 12 y 16; evaluado también con 24 y 32).
- Intercambio explícito entre coste computacional y precisión: más pasos de refinamiento de la pila completa mejoran la perplejidad hasta ~16 pasos y la degradan a partir de 24.
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso explícito ni capacidades multimodales o de audio.
- Multilingüe: no; únicamente inglés.

## Casos de uso

- Estudio de ablaciones de mecanismo: comparar el efecto de entrenar con varios conteos de pasos frente a un tronco de pasos fijos, usando lotes idénticos y checkpoints emparejados por paso para aislar la variable.
- Investigación en arquitecturas alternativas al transformer: servir como referencia reproducible de un modelo conservativo de 8 capas y dimensión 384 con potencial gaussiano anisotrópico e integrador BAOAB.
- Validación de formulaciones físicas del modelado de lenguaje: evaluar la hipótesis de que el refinamiento de la pila completa (whole-stack refinement) puede repararse mediante entrenamiento con N variable, midiendo la penalización en nats frente a N = 8.
- Reproducción de resultados pre-registrados: los VB1 a VB4 se cumplen y VB5 (criterio por capa FL1) falla; el checkpoint permite verificar tanto los aciertos como el fallo en la capa 2.
- Análisis de escalado de cómputo en inferencia: medir la curva de perplejidad frente a N (8, 12, 16, 24, 32) con tiempo total T = 8 fijo, útil para decidir si conviene gastar más integraciones por token.
- Docencia y divulgación técnica: ejemplo concreto y ejecutable de un modelo de lenguaje fuera de la familia transformer, con métricas publicadas paso a paso cada 500 evaluaciones.

## Benchmarks y rendimiento

Perplejidad de validación a N = 8 (conteo de pasos entrenado del tronco), sobre los mismos lotes de evaluación que el tronco (celda 6, cada 500 pasos). La diferencia es el logaritmo del cociente de perplejidades de la sonda frente al tronco en el mismo paso.

| Paso | Tokens | Sonda | Tronco (SR2-NP-L8-2B) | Diferencia (nats) |
| ---: | ---: | ---: | ---: | ---: |
| 75.500 | 1,24B | 49,76 | 48,24 | +0,0310 |
| 76.000 | 1,25B | 49,37 | 48,04 | +0,0272 |
| 76.500 | 1,25B | 48,66 | 47,33 | +0,0280 |
| 77.000 | 1,26B | 49,62 | 48,18 | +0,0294 |
| 77.500 | 1,27B | 50,20 | 49,06 | +0,0230 |
| 78.000 | 1,28B | 50,43 | 48,76 | +0,0336 |
| 78.500 | 1,29B | 49,18 | 47,51 | +0,0346 |
| 79.000 | 1,29B | 47,34 | 45,96 | +0,0296 |
| 79.500 | 1,30B | 49,38 | 48,37 | +0,0208 |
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

Ventana puntuada (pasos 80.000 a 84.500): media +0,0247 nats, desviación estándar 0,0036, error estándar 0,0011 sobre 10 evaluaciones. Las 9 primeras evaluaciones (75.500 a 79.500) son la adaptación y no se puntúan: media +0,0286. La peor y mejor evaluación en perplejidad absoluta: 47,34 en el paso 79.000, donde el tronco leía 45,96.

Penalización de refinamiento de pila completa, ln(PPL con N pasos / PPL con 8 pasos) en nats, con T = 8 fijo:

| Paso | PPL a 8 pasos | 12 pasos | 16 pasos | 24 pasos | 32 pasos |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 76.000 | 48,33 | −0,011 | +0,019 | +0,378 | +1,516 |
| 78.000 | 48,47 | −0,023 | −0,003 | +0,231 | +1,114 |
| 80.000 | 48,25 | −0,013 | +0,010 | +0,217 | +0,938 |
| 82.000 | 48,64 | −0,028 | −0,013 | +0,141 | +0,669 |
| 84.000 | 47,89 | −0,022 | −0,002 | +0,150 aprox. | no disponible en el extracto |

Resumen declarado en el paso 84.500: 12, 16 y 24 pasos cuestan −0,027, −0,014 y +0,085 nats frente a 8, frente a 0,284, 0,717 y 2,288 del tronco. La pila completa se acerca 3,0 veces a su flujo por capa (0,461 nats frente a 1,406), casi todo en la capa 0. Los criterios VB1 a VB4 se cumplen; VB5 (criterio por capa FL1) sigue fallando por el orden de la capa 2 y la mediana de la brecha. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,9 GB en pesos PyTorch, lo que sugiere un modelo pequeño (del orden de centenares de millones de parámetros en FP32, aunque el número exacto de parámetros no se publica). La memoria efectiva depende de la formulación en espacio de Fock y del número de pasos de integración N.
- GPU recomendadas: no se especifican. Por tamaño de pesos, cualquier GPU consumer con 2-4 GB de VRAM libres debería poder cargarlo, pero no hay mediciones publicadas.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del repositorio, sin datos de rendimiento que lo confirmen.
- Opciones de despliegue: `pytorch` es la única librería declarada. No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI; el tag `non-transformer` y la ausencia de bloque de atención hacen improbable el soporte directo en servidores estándar de transformers.
- Latencia y throughput: no disponible. El coste por token escala con el número de pasos de integración N (8, 12, 16 o más), cada uno de los cuales recorre 8 capas.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| `dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b-vs8-12-16-probe` (esta sonda) | Conservativo, sin atención, BAOAB, N variable | no disponible (repo 0,9 GB) | no disponible | cc-by-4.0 | Publicado, 302 descargas |
| `dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b` (tronco) | Igual, con N fijo a 8 pasos | no disponible | no disponible | cc-by-4.0 | Publicado |
| `dimitarpg13/semsimula-...-sr2` (gen anterior, 0,53B tokens) | Igual, presupuesto menor | no disponible | no disponible | cc-by-4.0 | Publicado |
| Transformers de tamaño comparable (~0,5-1B) | Transformer con atención | ~0,5-1B | típicamente ≥1k-2k tokens | variable | Ampliamente disponibles |

No hay comparativas de rendimiento publicadas frente a transformers convencionales en la información disponible; la única comparación numérica es interna, frente al tronco del mismo proyecto.

## Limitaciones y advertencias

- Es una sonda de investigación, no un modelo de propósito general: no hay evidencia de calidad de generación útil más allá de la métrica de perplejidad en OpenWebText.
- Solo inglés. No hay datos de comportamiento multilingüe ni de otros dominios.
- La brecha de perplejidad frente al tronco (+0,0247 nats, ~2,5 %) es persistente y apenas se reduce a lo largo de los 9.500 pasos adicionales.
- El criterio por capa VB5 (FL1) no se cumple: el fallo se concentra en el orden y la mediana de la capa 2, por lo que la mejora de refinamiento no es homogénea entre capas.
- Con 24 y 32 pasos, nunca entrenados, la penalización crece (hasta +1,516 nats a 32 pasos en el paso 76.000), así que no conviene inferir con N fuera de {8, 12, 16} esperando ganancias.
- No se han publicado especificaciones de contexto, tipos de cuantización ni benchmarks estándar (MMLU, HumanEval, GSM8K).
- Riesgo de alucinación no caracterizado.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero al ser un artefacto de investigación no hay garantía de idoneidad para producción.
- El soporte de despliegue en servidores estándar es dudoso: sin bloque de atención ni formatos GGUF publicados, la integración en pipelines convencionales requiere trabajo propio.
- Cero "likes" y 302 descargas indican una adopción muy limitada, lo que reduce las probabilidades de soporte comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b-vs8-12-16-probe
- Tronco: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b
- Generación anterior SR2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- Colección de profundidad variable (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-variable-depth-6b19a6d3d629280183be7439
- Colección de entrenamiento a 2B tokens (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-2b-training-tokens-6ad56f3d2a560dd121e59b60
- Plan de paridad conservativa a 2B: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Conservative_Parity_at_2B_Plan.md
- Test de flujo por capa: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test.md
- Experimentos de refinamiento y entrenamiento con paso variable: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md
- Celdas de diagnóstico del cuaderno de escalera: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
