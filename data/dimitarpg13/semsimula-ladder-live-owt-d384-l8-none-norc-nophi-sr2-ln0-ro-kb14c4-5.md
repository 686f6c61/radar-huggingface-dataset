# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5

## Resumen

El modelo `semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5` es una rama experimental del modelo de lenguaje conservativo SR2-NP-L8-LN0, desarrollado por el autor independiente dimitarpg13 dentro de su línea de investigación "semsimula". No es un transformer ni usa atención: es un modelo de lenguaje generativo basado en mecánica lagrangiana, con un potencial escalar y una dinámica de profundidad integrada mediante un esquema BAOAB exacto sobre un espacio de Fock. El checkpoint parte del modelo base en el paso 22.500 y continúa hasta el 32.500 sobre OpenWebText, con el objetivo de convertir el número de pasos de profundidad en un "dial" (depth knob) que permita ejecutar el mismo conjunto de pesos con más o menos pasos por capa.

La contribución concreta de esta rama es que el modelo puede "engrosarse" (coarsen) de forma controlada: leerlo con 4 pasos sobre las capas 1 a 7 cuesta solo un 1,6% de perplejidad frente a la caminata entrenada de 7 pasos, y todos los recuentos entre 4 y 28 quedan a menos de 0,016 nats del modelo base, excepto 7. No refina: ejecutar más pasos que los entrenados no mejora la perplejidad. Es un resultado de ablación de mecanismos, pre-registrado, no una ventaja reivindicada del diseño, y así lo declara explícitamente el autor.

El interés para investigadores es metodológico: demuestra que un objetivo de destilación entre una caminata fina y una gruesa puede entrenar un dial de profundidad en un modelo no-transformer, y que la geometría riemanniana del potencial conservativo permite que la energía cinética caiga sin término cinético explícito. El modelo es de investigación, en inglés, con licencia CC-BY-4.0 y tamaño de repo de 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer, sin atención, con potencial escalar gaussiano anisotrópico y dinámica lagrangiana sobre espacio de Fock; integrador BAOAB exacto |
| Parametros totales | no disponible (repo de 0,3 GB, 8 capas, dimensión 384) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (validación con 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | checkpoint PyTorch (pytorch); no disponible el formato exacto de fichero |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje conservativo de 8 capas con dimensión 384, sin atención y sin transformer. La capa 0 aplica una proyección con LayerNorm (la variante "LN0" del nombre) y conserva un único paso entrenado; las capas 1 a 7 se recorren como una caminata de profundidad en N pasos, con el código de profundidad interpolado en tiempo de profundidad. La dinámica se integra con el esquema BAOAB (integrador exacto de la mecánica lagrangiana) sobre un potencial escalar gaussiano anisotrópico, en un espacio de Fock, con geometría riemanniana (métrica de Jacobi) y geodésicas riemannianas. El nombre codifica las ablaciones: sin pair force, sin Phi, LayerNorm solo en capa 0, sin término cinético explícito.

El entrenamiento parte del checkpoint completo de SR2-NP-L8-LN0 en el paso 22.500 y continúa sobre los mismos batches hasta el 32.500, con OpenWebText como dataset y perplejidad como métrica. Cada paso del optimizador recorre cada batch dos veces: una caminata fina de 14 pasos toma la pérdida de entrenamiento, y una caminata gruesa de 4 o 5 pasos toma 0,3 veces su propia pérdida de lenguaje más su divergencia KL respecto a la caminata fina, sin gradiente hacia la fina. Es un objetivo de destilación de profundidad, pre-registrado, con gradientes "live" (generación 3). El autor señala explícitamente que no reivindica ventaja frente a LayerDrop o LayerSkip, que logran resultados comparables en transformers.

## Capacidades

- Generación de texto en inglés sobre OpenWebText, con perplejidad de validación en torno a 48,7-49,6 nats en la caminata de referencia.
- Dial de profundidad ajustable en tiempo de inferencia mediante el atributo `depth_walk` (N pasos sobre capas 1 a 7), de 4 a 28 pasos.
- Ejecución con menos pasos de capa que el modelo base (4 o 5 pasos) con coste acotado de perplejidad (1,6% y 0,8% respectivamente).
- Mezcla de recuentos entre dos valores para presupuestos intermedios (por ejemplo, 5 pasos en tres de cada cinco entradas y 10 en las otras dos).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito: la model card no los menciona.
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.
- No es un modelo de instrucciones: no se documenta ajuste por RLHF ni DPO.

## Casos de uso

- Investigación en arquitecturas no-transformer: el modelo sirve como banco de pruebas para estudiar dinámicas lagrangianas conservativas en generación de lenguaje, comparando perplejidad frente a transformers de tamaño similar.
- Estudio de diales de profundidad en inferencia: permite medir empíricamente el coste de reducir pasos de capa (1,6% a 4 pasos, 0,8% a 5) y validar objetivos de destilación de profundidad en modelos sin atención.
- Ablación de mecanismos pre-registrada: el checkpoint documenta qué variantes (sin pair force, sin Phi, LayerNorm solo en capa 0) se activaron, lo que permite reproducir el estudio escalera (ladder study) del autor.
- Análisis de geometría riemanniana en modelos generativos: la caída de energía cinética (0,716 a 14 pasos frente a 0,837 del base) sin término cinético explícito es un caso de estudio para medir métricas geométricas durante la inferencia.
- Reproducción de experimentos con presupuesto de cómputo ajustado: al poder mezclar recuentos de pasos (5 y 10) para un presupuesto de ocho pasos de capa por token, encaja en entornos de CPU donde el coste por paso es el cuello de botella.
- Docencia y divulgación sobre modelos de energía y mecánica estadística: el modelo ilustra de forma concreta cómo un potencial escalar y un integrador BAOAB producen texto, útil en cursos de física computacional aplicada a IA.
- Evaluación de robustez de checkpoints de investigación: al ser un branch de un modelo base, permite comparar caminatas y detectar el "agujero" en 7 pasos, un caso práctico de análisis de sensibilidad a hiperparámetros de inferencia.

## Benchmarks y rendimiento

Resultados de perplejidad de validación leídos en CPU en el paso 31.000, sobre 12 batches de 4 × 512 tokens de validación (Cell 6b-7). La energía cinética es Σ‖Δh‖² / (dτ) sobre los pasos posteriores a la capa 0, promediada por token.

| Pasos N sobre capas 1 a 7 | 4 | 5 | 7 | 10 | 14 | 21 | 28 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Este modelo, perplejidad | 49,37 | 48,96 | 49,63 | 48,68 | 48,67 | 48,75 | 48,81 |
| SR2-NP-L8-LN0, perplejidad | 66,70 | 53,42 | 48,58 | 50,27 | 51,02 | 51,40 | 52,35 |
| Este modelo por encima del base a 7 pasos, nats | 0,016 | 0,008 | 0,021 | 0,002 | 0,002 | 0,003 | 0,005 |
| Este modelo, energía cinética | 0,610 | 0,627 | 0,617 | 0,712 | 0,716 | 0,677 | 0,660 |
| SR2-NP-L8-LN0, energía cinética | 0,389 | 0,619 | 0,774 | 0,856 | 0,837 | 0,771 | 0,735 |

Distancias frente a la propia caminata de 14 pasos de este modelo: 6 pasos 0,0110 nats; 7 pasos 0,0194; 8 pasos 0,0035; 9 pasos 0,0016; 10 pasos 0,0002; 12 pasos 0,0003. El agujero se sitúa en un paso de aproximadamente una capa, entre los recuentos que recorre el objetivo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo pesa 0,3 GB, lo que sugiere que cabe holgadamente en GPUs de consumo, pero no se documenta la huella exacta.
- GPU recomendadas: no disponible; la model card reporta lecturas en CPU, lo que indica que la inferencia es viable sin GPU.
- Cabe en GPU de consumo: probablemente sí por tamaño de checkpoint, pero no confirmado en la información disponible.
- Opciones de despliegue: PyTorch con el código de reproducción del autor (`semsimula-paper`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que el ahorro en tiempo al reducir pasos es menor que el ahorro en pasos de capa porque el embedding y la cabeza de lectura no se reducen, y que no se ha medido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (validación) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (KB) | no disponible (8 capas, d=384) | no disponible | 48,67-49,63 según N | CC-BY-4.0 | Hugging Face |
| SR2-NP-L8-LN0 (base) | no disponible (8 capas, d=384) | no disponible | 48,58 a 7 pasos; 51,02-66,70 en otras caminatas | CC-BY-4.0 | Hugging Face |
| Transformers con LayerDrop (referencia) | variable | variable | no comparable directamente | variable | papers |
| Transformers con LayerSkip (referencia) | variable | variable | no comparable directamente | variable | papers |

La comparación con transformers estándar no es directa: el autor cita LayerDrop y LayerSkip como trabajos que logran reducciones de capas con pérdida pequeña, y declara que un transformer entrenado con este objetivo rendiría de forma parecida. No se dispone de una comparativa numérica homogénea con modelos de la misma categoría.

## Limitaciones y advertencias

- Modelo de investigación, no de producción: sin ajuste por instrucciones, sin RLHF/DPO y sin evaluación en tareas downstream más allá de perplejidad.
- Solo inglés; no se declaran capacidades multilingües.
- El dial de profundidad tiene un agujero en 7 pasos (2,15% peor que el base, 0,0194 nats frente a su propia caminata de 14), y el autor recomienda evitar 6 y 7 pasos.
- No refina: ejecutar más pasos que los entrenados no mejora la perplejidad (14 pasos: 48,67 frente a 48,58 del base a 7).
- El atributo `depth_walk` no se guarda con los pesos y debe fijarse tras cargar el checkpoint; si se deja en `None`, el modelo ejecuta la caminata de 7 pasos, precisamente la que falla.
- `reencode_velocity` debe mantenerse en `True`; la caminata es incorrecta sin él.
- Riesgo de alucinación no evaluado en la información disponible; al ser un modelo de lenguaje entrenado en OpenWebText sin alineación, es esperable.
- Sesgos conocidos: no documentados; OpenWebText hereda los sesgos de los enlaces de Reddit.
- Licencia CC-BY-4.0 permite uso comercial con atribución, pero el estado experimental y la ausencia de garantías desaconsejan su uso en producción.
- No se documenta soporte para tool calling, agentes ni integración con frameworks de despliegue estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5
- Modelo base SR2-NP-L8-LN0: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro
- Colección variable-depth (generación 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-variable-depth-6b19a6d3d629280183be7439
- Teoría del depth knob: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/depth_knob_theory/README.md
- Notebook de diagnóstico (Cell 6b-7): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md#n-cell-6b-7
- Paper LayerDrop (arXiv:1909.11556): https://arxiv.org/abs/1909.11556
- Paper LayerSkip (arXiv:2404.16710): https://arxiv.org/abs/2404.16710
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
