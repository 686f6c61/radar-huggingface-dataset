# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vs234

## Resumen

`semsimula-ladder-live-code-d384-l2-none-norc-sr2-vs234` (abreviado SR4a-CODE) es un modelo de lenguaje experimental de tipo *conservative language model* desarrollado por el usuario de Hugging Face `dimitarpg13` dentro de la familia SemSimula. No es un transformer: cada capa avanza los estados de los tokens un paso Δt de un flujo amortiguado de segundo orden derivado de un potencial escalar lagrangiano, sin bloques de atención. El modelo tiene dos capas, 76.572.110 parámetros y se ha entrenado sobre código Python del dataset CodeParrot clean.

La aportación principal es un estudio de ablación pre-registrado sobre *whole-stack refinement*: si las capas fuesen una discretización de un flujo continuo, dividir el mismo tiempo de integración T = 8 en más pasos debería dar resultados casi idénticos. SR4a-CODE se entrena sorteando el número de pasos N en {2, 3, 4} en cada paso de optimizador, y el veredicto del autor es que la refinación funciona dentro de la banda entrenada (N = 3 y 4) pero no más allá (N = 8 pierde 1,39 nats). Es relevante como evidencia empírica sobre modelos de lenguaje no-transformer basados en mecánica lagrangiana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conservative language model no-transformer, sin bloques de atencion; flujo amortiguado de segundo orden sobre potencial escalar lagrangiano (BAOAB, potencial gaussiano anisotropo, geometria riemanniana con metricas de Jacobi) |
| Parametros totales | 76.572.110 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (repo de 0,3 GB, library_name: pytorch) |

## Arquitectura y entrenamiento

El modelo sustituye el bloque de atención por un flujo de segundo orden amortiguado: cada capa aplica un paso Δt de integración (esquema BAOAB) sobre un potencial escalar gaussiano anisotropo definido en una variedad riemanniana con métricas de Jacobi. Con L = 2 capas y T = 8, el paso nominal es Δt = 4. El número de pasos N se sortea por paso de optimizador entre {2, 3, 4}, y el paso j de la caminata usa la capa entrenada ⌊jL/N⌋, sin añadir parámetros. El entrenamiento consume exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) sobre `codeparrot/codeparrot-clean-train`, con schedule WSD durante 16.250 pasos y 3.000 pasos adicionales en el suelo de learning rate, desde el paso 0 con semilla 0 y lotes emparejados con el modelo de referencia SO-CODE. No se menciona RLHF ni DPO.

El run se completó en 8,3 horas en una sola sesión (1,55 s por paso), con pico de memoria de 60,5 GB en entrenamiento (un paso con N = 4 mantiene activaciones de cuatro pasos de capa) y 46,2 GB en evaluación. No hubo normas de gradiente no finitas; la mediana tras el paso 2.000 fue 0,45 y el máximo 1,94. La pérdida de entrenamiento en los pasos 16.000–19.250 fue 1,712 (N = 2), 1,677 (N = 3) y 1,688 (N = 4): el modelo se ajusta mejor a N = 3 que al N = 2 con el que se evalúa.

## Capacidades

- Generación de texto autoregresiva en inglés (pipeline `text-generation`).
- Modelado de lenguaje sobre código Python (entrenado con CodeParrot clean).
- Inferencia con número variable de pasos de integración N sobre el mismo tiempo T = 8, dentro de la banda entrenada {2, 3, 4}.
- Evaluación de *whole-stack refinement* y *per-layer refinement* como capacidad diagnóstica del propio modelo.
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso explícito, visión ni audio según la información disponible.
- Capacidad multilingüe: no disponible (solo inglés declarado).

## Casos de uso

- Investigación en arquitecturas no-transformer: sirve como punto de comparación controlado frente a SO-CODE para medir el efecto de entrenar con varios recuentos de pasos sobre el mismo presupuesto de tokens (315,4 M).
- Estudio de refinación de discretización: permite reproducir el experimento de N = 2, 3, 4, 6 y 8 sobre 12 lotes fijos de validación y verificar la degradación fuera de la banda entrenada.
- Modelado de lenguaje sobre código en entornos de investigación: con perplejidad de validación de 6,14 en bloques de 512 tokens sobre CodeParrot clean, es adecuado para experimentos de ablación de mecanismos, no para generación de código en producción.
- Reproducción de resultados pre-registrados: el emparejamiento de lotes con SO-CODE y la semilla fija permiten replicar las tablas de diferencias pareadas por tramos de pasos.
- Análisis de salud de entrenamiento: los registros de norma de gradiente, memoria y monitor SCAF permiten estudiar la estabilidad de flujos lagrangianos amortiguados a escala de 76 M de parámetros.
- Base para experimentos de física informada: la formulación con potencial escalar y métricas de Jacobi se puede reutilizar para probar otras formas de potencial (por ejemplo, el variante de ocho capas con dos pozos de la colección).

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | CodeParrot clean (Python), validation | Perplejidad (bloque 512, asentada: media de las tres evaluaciones de 500 pasos en bloque 512) | 6,1423 |

Comparación pareada con SO-CODE (diferencia media de log-perplejidad, nats):

| Pasos | SR4a-CODE − SO-CODE (nats) | SD | Evaluaciones |
|---|---:|---:|---:|
| 2.000–4.000 | +0,052 | 0,019 | 5 |
| 8.000–10.500 | +0,049 | 0,011 | 6 |
| 11.000–16.000 | +0,034 | 0,007 | 11 |
| 16.000–19.000 | +0,025 | 0,002 | 7 |

Penalización ln(PPL_N / PPL_2) en nats sobre 12 lotes fijos de validación (4 × 512 tokens):

| N | Δt | Entrenado en N | PPL SR4a-CODE | Penalizacion | PPL SO-CODE | Penalizacion |
|---:|---:|---|---:|---:|---:|---:|
| 2 | 4,00 | si | 5,21 | 0 | 5,06 | 0 |
| 3 | 2,67 | si | 5,01 | −0,039 | 9,59 | +0,639 |
| 4 | 2,00 | si | 5,07 | −0,027 | 20,91 | +1,418 |
| 6 | 1,33 | no | 8,17 | +0,450 | 50,95 | no disponible |

Evolución de la perplejidad durante el entrenamiento (SO-CODE frente a SR4a-CODE): paso 500: 44,02 vs 49,55; paso 1.000: 25,13 vs 28,93; paso 2.000: 17,67 vs 18,91; paso 5.000: 9,27 vs 9,68; paso 10.000: 7,45 vs 7,91; paso 16.000: 6,12 vs 6,27; paso 18.000: 5,87 vs 6,03; paso 19.000: 6,10 vs 6,24. El coste de entrenar con tres recuentos de pasos bajó del +12,6 % al +2,5 % a lo largo del run.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el autor reporta 46,2 GB de pico en evaluación con N = 4, lo que sugiere que la inferencia con lotes grandes y varios pasos necesita memoria de decenas de GB.
- Memoria de entrenamiento reportada: 60,5 GB de pico (N = 4, sin checkpointing de capas).
- GPU recomendadas: no disponible; por el consumo reportado, una A100 80 GB o H100 encajan, mientras que GPUs de consumo (RTX 4090 de 24 GB) no cubrirían los picos medidos sin reducir lote o pasos.
- Opciones de despliegue: no disponible (el repo es PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato no es GGUF).
- Latencia y throughput: no disponible; el entrenamiento corrió a 1,55 s por paso con lote 32 × 512.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (CodeParrot clean, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SR4a-CODE (este modelo) | 76.572.110 | no disponible | 6,14 (asentada); 5,21 con N = 2 en 12 lotes fijos | cc-by-4.0 | Hugging Face |
| SO-CODE | 76.572.110 | no disponible | 6,00 (asentada); 5,06 con N = 2 en 12 lotes fijos | no disponible | Hugging Face |
| Variante de 8 capas con dos pozos (coleccion depth-on-code) | no disponible | no disponible | no disponible | no disponible | Hugging Face (coleccion del autor) |

No se dispone de comparación con modelos transformer de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: el autor lo etiqueta como `research` y `pre-registered`; no está pensado para producción.
- Solo inglés declarado; no hay soporte multilingüe.
- La refinación de pila completa falla fuera de la banda entrenada: con N = 8 pierde 1,39 nats, y esa pérdida creció durante el entrenamiento.
- El modelo se ajusta mejor a N = 3 que al N = 2 con el que se evalúa, por lo que la perplejidad reportada no es la óptima del modelo.
- La perplejidad del model-index está marcada como `verified: false`.
- La auditoría del paso 19.250 imprimió perplejidades `nan`, igual que en la mayoría de runs del cuaderno del autor.
- El entrenamiento con N = 4 requiere mantener activaciones de cuatro pasos de capa (60,5 GB de pico), lo que limita el hardware.
- Sesgos conocidos y riesgo de alucinación: no disponible; al estar entrenado solo con código Python de CodeParrot, la generación de texto general será de baja calidad.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no hay garantías de idoneidad para aplicaciones reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vs234
- Modelo de referencia SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Coleccion depth-on-code: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Notas de refinamiento y entrenamiento con paso variable: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md#n-gates
- Celdas diagnosticas del cuaderno de la escalera de profundidad: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md#n-cell-6b-7
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validacion: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
