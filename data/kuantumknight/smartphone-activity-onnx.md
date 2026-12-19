# KuantumKnight/smartphone-activity-onnx

## Resumen

`KuantumKnight/smartphone-activity-onnx` es un clasificador tabular exportado a ONNX que reconoce seis actividades humanas (tumbado, sentado, de pie, caminando, bajando escaleras y subiendo escaleras) a partir de las 561 características ingenierizadas del dataset UCI Human Activity Recognition Using Smartphones. Lo desarrolla Sarvesh M (usuario KuantumKnight) y está pensado para ejecutarse en CPU con `onnxruntime`, sin dependencias de GPU.

El modelo es una regresión logística multinomial con estandarización ajustada, ambas incluidas dentro del grafo ONNX. Sobre nueve participantes mantenidos fuera del entrenamiento obtuvo 2.814 aciertos de 2.947 ventanas (95,5 % de macro F1), con el error más frecuente siendo confundir "sentado" con "de pie" (60 casos). Su relevancia radica en ser un ejemplo reproducible y auditado de un clasificador de sensores ligerísimo, útil como línea base para comparar modelos más complejos de reconocimiento de actividad.

No es un modelo de lenguaje: no genera texto ni procesa lenguaje natural. Trabaja sobre vectores de 561 características extraídas de ventanas de 2,56 segundos de acelerómetro y giroscopio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión logística multinomial con estandarización previa, exportada como grafo ONNX |
| Parametros totales | no disponible (el repo ocupa 0.0 GB; el modelo es de tamaño muy reducido) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación tabular por ventana de 2,56 s; entrada fija de 561 características) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa texto; las etiquetas de salida son nombres de actividad en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`activity.onnx`), acompañado de `features.json` con el esquema de columnas |

## Arquitectura y entrenamiento

El modelo es una regresión logística multinomial ajustada sobre las 561 características del dataset UCI HAR (acelerómetro y giroscopio de smartphone, ventanas de 2,56 s con 50 % de solapamiento). El grafo ONNX incluye tanto la estandarización ajustada como el clasificador, de modo que la entrada son directamente las 561 características crudas en el orden especificado por `features.json` y la salida es un vector de probabilidades de forma `(N, 6)`.

El autor comparó tres clasificadores sobre 7.352 ventanas de entrenamiento de 21 personas, manteniendo siete participantes fuera en cada pliegue: la regresión logística promedió 92,3 % de macro F1 y la red neuronal 92,1 %. Eligió la regresión logística por su ligera ventaja y la reajustó sobre las 21 personas completas. El modelo exportado se generó con un reajuste local del experimento publicado en Kaggle (pandas 3.1.2, scikit-learn 1.10.0) y sus etiquetas predichas coinciden con las 2.947 predicciones del conjunto de validación publicado. No se menciona uso de RLHF, DPO ni técnicas de aumentación de datos.

## Capacidades

- Clasificación de seis actividades humanas: tumbado, sentado, de pie, caminando, bajando escaleras y subiendo escaleras.
- Entrada tabular de 561 características por ventana de 2,56 segundos, en el orden exacto de `features.json`.
- Salida de probabilidades por clase, forma `(N, 6)`, con etiquetas almacenadas en los metadatos del modelo.
- Inferencia en CPU mediante `onnxruntime` (`CPUExecutionProvider`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No procesa audio, vídeo ni texto; requiere extracción previa de características si la entrada es una señal cruda de sensores.

## Casos de uso

- Monitorización de actividad en aplicaciones móviles: el modelo puede clasificar ventanas de 2,56 s de datos de sensores en el propio dispositivo con `onnxruntime` en CPU, sin necesidad de GPU ni de enviar datos a la nube, lo que reduce latencia y coste.
- Línea base en investigación de reconocimiento de actividad: sirve como referencia reproducible (95,5 % macro F1 en nueve participantes no vistos) contra la que comparar modelos más complejos como CNN, LSTM o transformers de sensores.
- Detección de sedentarismo en aplicaciones de salud: distinguir "sentado" o "tumbado" de "caminando" permite generar avisos de actividad física a partir de datos de smartphone.
- Clasificación por lotes de registros históricos: al ser un modelo tabular ligero, puede procesar grandes volúmenes de ventanas ya extraídas en pipelines de análisis offline con pandas y numpy.
- Integración en sistemas embebidos o de bajo consumo: el tamaño reducido del grafo ONNX y la ausencia de dependencias de GPU permiten desplegarlo en dispositivos con recursos limitados.
- Auditoría y validación de pipelines de sensores: el repositorio incluye un conjunto de validación con predicciones y un espacio para explorar errores, útil para verificar que una nueva extracción de características reproduce los resultados esperados.
- Educación y demostraciones de MLOps: el flujo completo (entrenamiento en Kaggle, exportación a ONNX, verificación de paridad de predicciones) sirve como ejemplo didáctico de empaquetado de modelos tabulares.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exactitud en 9 participantes no vistos | 2.814 / 2.947 ventanas correctas (95,5 %) |
| Macro F1 en 9 participantes no vistos | 95,5 % |
| Macro F1 medio en validación cruzada (7 participantes fuera por pliegue) | 92,3 % (regresión logística) |
| Macro F1 medio de la red neuronal comparada | 92,1 % |
| Rango de macro F1 individual por participante | 87,2 % a 99,5 % |
| Error más frecuente | "sentado" clasificado como "de pie" (60 casos) |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo está diseñado para ejecutarse en CPU con `onnxruntime`.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo: el repositorio ocupa 0.0 GB y el grafo ONNX de una regresión logística sobre 561 características es de tamaño mínimo.
- Opciones de despliegue: `onnxruntime` (Python, C++, Java, etc.) con `CPUExecutionProvider`; también es compatible con otros runtimes ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por la naturaleza del modelo (regresión logística sobre 561 entradas) se espera una latencia muy baja por ventana en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KuantumKnight/smartphone-activity-onnx | Regresión logística en ONNX | 561 características UCI HAR | 95,5 % macro F1 en 9 participantes no vistos | Apache 2.0 | Hugging Face |
| Red neuronal del mismo experimento | Red neuronal (arquitectura no detallada) | 561 características UCI HAR | 92,1 % macro F1 medio en validación cruzada | no disponible | Solo descrita en el notebook de Kaggle |
| Tercer clasificador comparado por el autor | no especificado | 561 características UCI HAR | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El estudio solo cubre seis actividades bajo las condiciones de grabación originales; la precisión con otros teléfonos, colocaciones del dispositivo o poblaciones es desconocida.
- La variabilidad entre participantes es alta: el macro F1 individual va de 87,2 % a 99,5 %, por lo que algunos usuarios pueden experimentar tasas de error notablemente mayores.
- Confusión sistemática entre "sentado" y "de pie" (60 errores en el conjunto de validación), relevante en aplicaciones donde distinguir ambas posturas sea crítico.
- Requiere exactamente las 561 características del dataset UCI HAR en el orden de `features.json`; cambiar el lector de CSV o el diseño de arrays alteró un resultado en un reajuste anterior, según el autor.
- No procesa señales crudas de sensores: hace falta un paso previo de extracción de características.
- Las cabeceras del CSV original repiten nombres de columna; hay que preservar el orden y omitir el ID de participante y la etiqueta de actividad.
- Licencia Apache 2.0: permite uso comercial, pero las características de entrenamiento provienen del dataset UCI HAR, publicado bajo CC BY 4.0, por lo que debe mantenerse la atribución correspondiente.
- Riesgo de alucinación no aplica (no es un modelo generativo), pero sí existe riesgo de clasificación errónea fuera de la distribución de entrenamiento.
- El modelo no tiene idiomas ni capacidades de texto; cualquier uso conversacional o de generación queda fuera de su alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KuantumKnight/smartphone-activity-onnx
- Conjunto de validación: https://huggingface.co/datasets/KuantumKnight/smartphone-activity-validation
- Visor de predicciones de test: https://huggingface.co/datasets/KuantumKnight/smartphone-activity-validation/viewer/final/test
- Space para explorar errores: https://huggingface.co/spaces/KuantumKnight/new-wearer
- Notebook de entrenamiento en Kaggle: https://www.kaggle.com/code/kuantumknight/activity-recognition-on-unseen-people
- Dataset UCI HAR en Kaggle: https://www.kaggle.com/datasets/uciml/human-activity-recognition-with-smartphones
- Dataset original UCI (DOI): https://doi.org/10.24432/C54S4K
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
- Perfil del autor: https://huggingface.co/KuantumKnight
