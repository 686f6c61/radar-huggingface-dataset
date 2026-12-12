# mertefesensoy/SolGraph-6M-AqSolDB

## Resumen

SolGraph-6M es un modelo de predicción de propiedades moleculares desarrollado por el usuario de Hugging Face mertefesensoy como prototipo de investigación del curso CMPE 442 (Grupo 7). Se trata de un graph transformer de 6.403.953 parámetros que predice la solubilidad acuosa (logS, logaritmo en base 10 de la solubilidad en mol/L) directamente a partir de la estructura molecular representada como grafo. El modelo combina atención sobre el grafo molecular con 24 descriptores RDKit concatenados en la capa de predicción.

La relevancia del modelo radica en su enfoque: demuestra que un graph transformer de tamaño muy reducido, entrenado con preentrenamiento enmascarado de átomos sobre 400.000 grafos de MOSES y afinado sobre AqSolDB, puede igualar o superar ligeramente a una línea base de random forest con fingerprints de Morgan en la tarea de predicción de solubilidad. El modelo está pensado para ejecutarse en CPU, lo que lo hace accesible para experimentación rápida en química computacional.

No obstante, se trata de un prototipo académico sin validación prospectiva de laboratorio, con licencia no especificada y limitado a moléculas de hasta 128 átomos. Su interés es principalmente metodológico y educativo, no de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph transformer (8 bloques, anchura 256, 8 cabezas, feed-forward 1.024) |
| Parametros totales | 6.403.953 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (grafo molecular, máximo 128 átomos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (entrada: SMILES) |
| Licencia | no disponible |
| Formato de pesos | safetensors (state dict de PyTorch) |

## Arquitectura y entrenamiento

El modelo codifica cada átomo con un vector de características que incluye elemento, grado, número de hidrógenos, carga, aromaticidad, hibridación y pertenencia a anillo. Cada cabeza de atención recibe un sesgo aprendido según el tipo de enlace o la distancia de grafo discretizada. Ocho bloques transformer con anchura 256, ocho cabezas y feed-forward de 1.024 procesan el grafo. Tras el pooling medio de los nodos válidos, se concatenan 24 descriptores RDKit estandarizados con datos de entrenamiento y una cabeza de dos capas produce la predicción de logS.

El entrenamiento consta de dos fases. Primero, un preentrenamiento con enmascaramiento de atributos atómicos (aproximadamente el 15% de las posiciones, conservando conectividad y enlaces) sobre 400.000 grafos únicos muestreados de la partición de entrenamiento de MOSES, excluyendo estructuras coincidentes con AqSolDB y los núcleos de evaluación. Después, un afinamiento supervisado sobre AqSolDB con AdamW, precisión mixta y selección de checkpoint por validación. Los pesos subidos corresponden a la condición preentrenada, afinada con semilla 812 en la época 8. El hardware empleado fue una GPU NVIDIA RTX 4070 Laptop.

## Capacidades

- Predicción de solubilidad acuosa (logS) a partir de una cadena SMILES.
- Representación de moléculas como grafos con características atómicas y sesgos de atención por tipo de enlace y distancia de grafo.
- Preentrenamiento enmascarado de átomos con una precisión del 95,09% sobre 6.761 posiciones enmascaradas (frente al 72,98% de la línea base de clase mayoritaria).
- Integración de descriptores fisicoquímicos RDKit (24 descriptores) junto con la representación aprendida del grafo.
- Inferencia en CPU sin GPU dedicada.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es un modelo de regresión especializado.

## Casos de uso

- Filtrado temprano en descubrimiento de fármacos: dado un conjunto de candidatos en SMILES, el modelo estima logS para descartar compuestos con solubilidad extremadamente baja antes de síntesis, con la ventaja de ejecutarse en CPU y sin dependencias de GPU.
- Priorización de librerías químicas: procesar lotes de estructuras y ordenarlas por solubilidad predicha para guiar la selección experimental, usando la predicción como señal orientativa junto con otros filtros.
- Enseñanza de química computacional: el modelo sirve como ejemplo didáctico reproducible de graph transformers aplicados a propiedades moleculares, con código de inferencia y métricas detalladas incluidas en el repositorio.
- Comparación metodológica: evaluar el impacto del preentrenamiento enmascarado frente al entrenamiento desde cero en tareas de regresión molecular, gracias a los resultados pareados por semilla publicados.
- Prototipado de pipelines de featurización: reutilizar los módulos de grafos y descriptores RDKit como base para experimentar con otras propiedades moleculares.
- Investigación sobre sesgos de representación: analizar el rendimiento por elemento (recall alto en C, N, O; bajo en Cl y Br) para estudiar cómo el desbalance de elementos afecta al aprendizaje de grafos.

## Benchmarks y rendimiento

Resultados retrospectivos sobre 1.452 estructuras de 505 grupos de scaffolds retenidos (test):

| Modelo | MAE (logS) | RMSE (logS) | R² |
|---|---:|---:|---:|
| Random forest (400 árboles, 24 RDKit + Morgan 512 bits) | 0,853 | 1,181 | 0,787 |
| SolGraph desde cero | 0,810 | 1,104 | 0,814 |
| SolGraph preentrenado | 0,804 | 1,092 | 0,818 |

El intervalo de confianza bootstrap al 95% para la diferencia de MAE (desde cero menos preentrenado) es [-0,031, 0,050] logS, que incluye el cero, por lo que el split no resuelve claramente la dirección del efecto. La media de MAE en test por semilla fue 0,838 ± 0,061 desde cero y 0,803 ± 0,014 tras preentrenamiento.

Preentrenamiento enmascarado (mejor pérdida de validación, época 10 de 10): precisión global del 95,09% sobre 6.761 posiciones enmascaradas. Recall por elemento: C 98,3%, O 91,4%, F 92,4%, N 86,0%, S 77,5%, Cl 42,9%, Br 25,0%.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquiera; el autor entrenó en una NVIDIA RTX 4070 Laptop GPU. Para inferencia no se requiere GPU.
- Cabe en GPU consumer: sí, en cualquier modelo con suficiente memoria para PyTorch (prácticamente todas).
- Opciones de despliegue: PyTorch 2.9.1 con RDKit 2025.3.6, safetensors 0.8.0 y numpy 2.2.6; el repositorio incluye `predict.py`, `graphs.py` y `model.py` para inferencia directa.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto / límite | MAE (logS) | Licencia |
|---|---|---|---|---|---|
| SolGraph-6M (preentrenado) | 6,4 M | Regresión logS | 128 átomos | 0,804 | no disponible |
| SolGraph-6M (desde cero) | 6,4 M | Regresión logS | 128 átomos | 0,810 | no disponible |
| Random forest (línea base del autor) | no aplica | Regresión logS | no aplica | 0,853 | no aplica |

No se dispone de comparación con otros modelos públicos de predicción de solubilidad en la información proporcionada.

## Limitaciones y advertencias

- Prototipo de investigación académica (CMPE 442, Grupo 7); no validado prospectivamente en laboratorio.
- Predicciones potencialmente poco fiables para elementos poco frecuentes, sales, moléculas grandes y familias estructurales no vistas.
- No distingue estereoisómeros ni modela explícitamente pH, temperatura o forma sólida.
- Entrada limitada a 128 átomos.
- Recall bajo en elementos poco representados (Cl 42,9%, Br 25,0%), lo que puede sesgar predicciones en moléculas halogenadas.
- El intervalo bootstrap de la mejora por preentrenamiento incluye el cero; la ventaja no es concluyente.
- No debe usarse para inferir absorción, seguridad, eficacia ni dosificación.
- Licencia no especificada: verificar condiciones antes de cualquier uso comercial.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de predicciones erróneas fuera de la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mertefesensoy/SolGraph-6M-AqSolDB
- Vídeo de entrenamiento e inferencia: https://huggingface.co/mertefesensoy/SolGraph-6M-AqSolDB/resolve/main/SolGraph-6M.mp4
- Instrucciones de reproducción (RUN.md): https://huggingface.co/mertefesensoy/SolGraph-6M-AqSolDB/blob/main/RUN.md
- Métricas detalladas (evaluation.json): https://huggingface.co/mertefesensoy/SolGraph-6M-AqSolDB/blob/main/evaluation.json
- Paper de AqSolDB: https://doi.org/10.1038/s41597-019-0151-1
- Release de AqSolDB en Harvard Dataverse: https://doi.org/10.7910/DVN/OVHAW8
- MOSES (benchmark molecular): https://github.com/molecularsets/moses
- Paper de MOSES: https://doi.org/10.3389/fphar.2020.565644
