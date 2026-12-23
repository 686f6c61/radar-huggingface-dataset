# abhinavabhilash/Unified-disease-prediction-model

## Resumen

UDPE-UnifiedNet es una red neuronal de tipo MLP residual multi-tarea con conciencia de valores ausentes (*missingness-aware*), desarrollada por el usuario abhinavabhilash dentro del proyecto UDPE (Unified Disease Prediction Engine). Resuelve un problema concreto de la predicción clínica tabular: en lugar de entrenar un modelo independiente por enfermedad, unifica cinco conjuntos de datos clásicos (anemia, diabetes, enfermedad renal crónica, enfermedad hepática y enfermedad tiroidea) en un único esquema canónico de 46 características y produce las cinco predicciones en una sola pasada hacia delante.

El modelo tiene 151.173 parámetros y se distribuye en formato `safetensors` (sin pickle) bajo licencia MIT. Su innovación principal es la fusión de entrada `[x_scaled, obs_mask]` de 92 dimensiones: cada valor estandarizado se concatena con una máscara binaria de observación, de modo que la red aprende a operar con paneles de laboratorio parciales, algo habitual en entornos clínicos reales. Está pensado exclusivamente para investigación y educación sobre datos tabulares médicos pequeños (3.387 filas en total), no como dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP residual multi-tarea con conciencia de ausencias (`UnifiedDiseaseNet`) |
| Parametros totales | 151.173 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin contexto secuencial) |
| Tipos de cuantizacion | no disponible; pesos en `safetensors` (float32 presumiblemente) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (framework PyTorch) |

## Arquitectura y entrenamiento

La red es un MLP residual con dimensión oculta 128 y dos bloques residuales con pre-normalización (`LayerNorm` → `SiLU` → `Dropout` → `Linear`). La entrada tiene 92 dimensiones: 46 características clínicas estandarizadas (con transformación `log1p` en analitos con cola derecha) concatenadas con una máscara binaria de observación de 46 bits. Sobre el tronco compartido se montan cinco cabezas específicas por enfermedad, cada una con conexiones residuales directas desde la entrada para preservar umbrales clínicos nítidos (por ejemplo, valores de hemoglobina o creatinina).

El entrenamiento emplea pérdida BCE enmascarada por enfermedad, muestreo equilibrado de tareas, optimizador AdamW con decaimiento coseno del learning rate, aumento de datos mediante *feature-mask dropout* (simulando paneles de sangre parciales) y *early stopping* sobre una partición interna de validación, dejando intacta la partición de test. El conjunto total de datos son 3.387 filas repartidas entre los cinco datasets clásicos (anemia 1.421, diabetes 768, enfermedad renal 400, enfermedad hepática 583, tiroides 215).

## Capacidades

- Predicción simultánea de cinco enfermedades (anemia, diabetes, enfermedad renal crónica, enfermedad hepática y enfermedad tiroidea) en una única pasada hacia delante.
- Manejo explícito de valores ausentes mediante máscara de observación binaria, lo que permite inferencia con paneles de laboratorio incompletos.
- Soporte de nombres canónicos `snake_case` y alias clínicos comunes (`Hb`, `SGPT`, `SGOT`, `BUN`, `Serum Creatinine`, `Total Bilirubin`, etc.).
- Devuelve un campo `feature_coverage` por enfermedad que indica cuántas características observadas respaldan cada predicción.
- Clasificación tabular binaria por enfermedad con salida de probabilidad.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades multilingües: es un modelo puramente tabular.

## Casos de uso

- Investigación sobre modelos multi-tarea en datos clínicos tabulares: sirve como referencia reproducible para estudiar cómo un tronco compartido con máscara de ausencias se comporta frente a modelos independientes por enfermedad.
- Prototipado de cribado exploratorio en paneles de laboratorio parciales: el modelo acepta subconjuntos de analitos (por ejemplo, solo hemoglobina, MCV y MCH) y devuelve predicciones con su `feature_coverage` asociado, útil para estudiar el efecto de la cobertura de variables.
- Docencia y demostración de *missingness-aware learning*: el diseño `[x_scaled, obs_mask]` es un ejemplo didáctico claro de cómo codificar ausencias sin imputación.
- Evaluación comparativa de pipelines tabulares: los resultados publicados con partición 80/20 estratificada (`random_state=42`) y validación cruzada de 5 pliegues permiten replicar y comparar frente a baselines tipo Random Forest.
- Análisis de subconjuntos de panel reducido (16 analitos del formulario web original de UDPE): el modelo reporta exactitud específica para ese escenario, útil para estudiar degradación por pérdida de variables.
- Integración en cuadernos de investigación sanitaria: al ser un modelo de 151.173 parámetros y 0,0 GB de repositorio, se carga y ejecuta en CPU sin requisitos de GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card (partición 80/20 estratificada con `random_state=42` y validación cruzada estratificada de 5 pliegues):

| Enfermedad | Filas | Características | Exactitud RF baseline | Exactitud test Unified (Δ) | ROC-AUC test | F1 test | Exactitud CV 5 pliegues | AUC CV 5 pliegues | Exactitud subconjunto 16 analitos |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Anemia | 1421 | 5 | 97,89 % | 99,65 % (+1,76 pp) | 0,9999 | 0,9960 | 98,88 % ± 0,98 % | 0,9996 | 91,23 % |
| Diabetes | 768 | 8 | 66,23 % | 74,03 % (+7,80 pp) | 0,8120 | 0,6296 | 75,52 % ± 1,60 % | 0,8225 | 70,78 % |
| Enfermedad renal | 400 | 24 | 87,50 % | 100,00 % (+12,50 pp) | 1,0000 | 1,0000 | 100,00 % ± 0,00 % | 1,0000 | 87,50 % |
| Enfermedad hepática | 583 | 10 | 66,67 % | 70,09 % (+3,42 pp) | 0,7902 | 0,8000 | 70,84 % ± 3,62 % | 0,7624 | 67,52 % |
| Enfermedad tiroidea | 215 | 5 | 88,37 % | 95,35 % (+6,98 pp) | 0,9974 | 0,9231 | 98,60 % ± 2,79 % | 0,9979 | 86,05 % |

La columna de subconjunto de 16 analitos mide la exactitud cuando solo se aportan los campos solapados del formulario web original (glucosa, hemoglobina, recuento de glóbulos rojos, MCV, MCH, ALT, AST, bilirrubina, albúmina, TSH, T3, T4, creatinina y urea) y el resto se enmascara como ausente.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos (151.173 parámetros en float32 ≈ 0,6 MB); la memoria real depende del tamaño del lote y del framework, pero es despreciable.
- GPU recomendadas: no requiere GPU; funciona en CPU sin problemas. Cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: inferencia directa en PyTorch mediante `UnifiedDiseasePredictor.from_pretrained()` o `from_local()`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo tabular).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de microsegundos a milisegundos por muestra en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| UDPE-UnifiedNet | MLP residual multi-tarea tabular | 151.173 | no aplica | Ver tabla de benchmarks | MIT | Hugging Face |
| UDPE Random Forest baseline | 5 Random Forest independientes | no disponible | no aplica | Inferior en las 5 enfermedades (ver tabla) | no disponible | Proyecto UDPE |
| Modelos tabulares genéricos (XGBoost, LightGBM) | Árboles por enfermedad | no disponible | no aplica | No comparado en la información disponible | depende de la librería | Librerías estándar |

No se han publicado comparativas frente a otros modelos tabulares neuronales (TabNet, FT-Transformer, etc.) en la información disponible.

## Limitaciones y advertencias

- Entrenado con solo 3.387 filas repartidas en cinco datasets pequeños; el rendimiento en poblaciones reales puede degradarse notablemente.
- El modelo no es un dispositivo médico y no debe usarse para diagnóstico clínico ni decisiones de tratamiento; la model card lo restringe a fines educativos y de investigación.
- La exactitud del 100 % en enfermedad renal (400 filas) es sospechosa de sobreajuste o de una partición demasiado favorable; debe interpretarse con cautela.
- El rendimiento en diabetes (ROC-AUC 0,8120, F1 0,6296) y enfermedad hepática (ROC-AUC 0,7902) es moderado y refleja la dificultad de estos datasets.
- Cuando la cobertura de características es baja, las predicciones dependen principalmente de los priors poblacionales aprendidos; el campo `feature_coverage` debe inspeccionarse siempre.
- No hay información sobre sesgos demográficos ni sobre representatividad de las poblaciones de entrenamiento.
- La licencia MIT permite uso comercial, pero la advertencia médica de la model card desaconseja explícitamente cualquier aplicación clínica.
- No se especifican idiomas ni soporte multilingüe porque el modelo no procesa texto libre.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; no hay evidencia de validación independiente por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/abhinavabhilash/Unified-disease-prediction-model
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información proporcionada.
