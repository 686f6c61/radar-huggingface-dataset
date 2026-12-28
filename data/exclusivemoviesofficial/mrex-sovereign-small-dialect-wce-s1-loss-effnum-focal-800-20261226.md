# ExclusiveMoviesOfficial/mrex-sovereign-small-dialect-wce-s1-loss-effnum-focal-800-20261226

## Resumen

`mrex-sovereign-small-dialect-wce-s1-loss-effnum-focal-800-20261226` es un artefacto de clasificación de dialectos del árabe publicado por ExclusiveMoviesOfficial bajo el paraguas de la serie "sovereign-arabic-llm". No se trata de un modelo nuevo entrenado desde cero: es un experimento de ajuste fino sobre el checkpoint `mrex-sovereign-small-dialect-wce-s1` (paso 1412), en el que se sustituye la función de pérdida por una combinación de pesos por clases con effective-number (Cui et al., 2019, beta 0.999) y focal loss con gamma 2 (Lin et al., 2017) durante 800 pasos.

Su relevancia es metodológica más que práctica: el autor publica el run precisamente porque falló su test de aceptación pre-registrado. Las métricas registradas muestran que la nueva pérdida subió el macro-F1 de 4 clases de 0,2720 a 0,3195, pero a costa de colapsar la recuperación de la clase gulf (recall de 0,3385 a 0,0901, predicciones de 469 a 116) y de duplicar las predicciones de msa (de 966 a 2011 de 3000), lo que convierte el artefacto en un detector de msa mejor y en un clasificador de dialectos peor.

El repositorio ocupa 0,1 GB, está etiquetado como `pytorch` y su licencia es propietaria (Exclusive Movies Ltd.), lo que limita su uso a quien obtenga permiso expreso del titular. No hay información pública sobre arquitectura de red, número de parámetros ni ventana de contexto.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoint derivado de `mrex-sovereign-small-dialect-wce-s1`, librería pytorch) |
| Parametros totales | No disponible (tamaño del repo: 0,1 GB) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible (secuencia máxima de entrenamiento: <= 64 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Árabe (etiqueta `arabic`); dialectos gulf, levant y msa en la tarea de clasificación |
| Licencia | Propietaria, Exclusive Movies Ltd. (`proprietary-exclusive-movies-ltd`) |
| Formato de pesos | Pesos PyTorch (`pytorch`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

No se detalla la arquitectura del modelo base en la model card: solo se identifica el punto de partida (`mrex-sovereign-small-dialect-wce-s1`, paso 1412) y la librería de serialización (pytorch). Lo que sí se documenta es el procedimiento de ajuste: AdamW con learning rate 3e-4, planificador OneCycle de 800 pasos, tamaño de batch 32, secuencias de hasta 64 tokens y semilla 13. La pérdida es la combinación de pesos de clase por effective-number con beta 0.999 y focal loss con gamma 2.

El dato técnico más informativo es la pérdida del primer batch: 0,388894 frente a 1,29 en los runs con entropía cruzada simple. El autor aclara explícitamente que esa diferencia no indica un modelo mejor, sino que el término focal reduce el peso de los ejemplos fáciles; al cambiar el objetivo, una pérdida más baja no es comparable con la de los runs anteriores. La tarea subyacente es clasificación de 4 clases de dialecto árabe evaluada sobre un conjunto de 3000 ejemplos.

## Capacidades

- Clasificación de texto árabe en 4 categorías: dialecto del golfo (gulf), levantino (levant), árabe estándar moderno (msa) y una cuarta clase no identificada en la información disponible.
- Detección de msa con precisión relativamente alta (0,8240 en este run, frente a 0,8634 en el base).
- No se documenta generación de texto: el artefacto se describe como clasificador, no como modelo generativo.
- No hay soporte declarado de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se declaran capacidades multimodales (visión, audio) ni modo de razonamiento explícito.
- Entrada limitada a secuencias cortas: el entrenamiento se realizó con longitud <= 64 tokens.

## Casos de uso

- Enrutado previo de consultas en árabe hacia módulos especializados: el clasificador puede etiquetar cada entrada como msa, gulf o levant antes de enviarla a un traductor, a un sistema de respuesta o a un pipeline de moderación distinto por variedad. Su alta precisión en msa lo hace adecuado solo para separar msa del resto, no para distinguir dialectos entre sí.
- Filtrado de contenido en árabe estándar: con precisión de 0,8240 en msa, puede usarse como filtro de primera etapa para descartar entradas no estándar en corpus de entrenamiento o en colas de anotación.
- Priorización de datos para anotación humana: las predicciones disponible permiten ordenar muestras por probabilidad de pertenecer a una clase y enviar solo las dudosas a revisión, reduciendo el coste de etiquetado.
- Investigación reproducible sobre pérdidas desbalanceadas: el artefacto sirve como referencia pública de un run fallido con números completos, útil para comparar el efecto de effective-number + focal frente a entropía cruzada en tareas con desbalance severo.
- Auditoría de sesgo de clasificador: los ratios de predicción por clase (2011 de 3000 para msa frente a 116 para gulf) permiten estudiar colapso de clases y calibrar umbrales o pesos de decisión.
- Monitorización de deriva en producción: si se aplica a un flujo de texto árabe, el seguimiento de la distribución de etiquetas predichas puede alertar de cambios en la mezcla de variedades recibidas.
- Baseline en experimentos de clasificación de dialectos: sirve como punto de comparación con métricas conocidas (macro-F1 0,3195) para futuros ajustes sobre el mismo checkpoint base.

## Benchmarks y rendimiento

Los únicos datos publicados son los del test de aceptación pre-registrado, medidos sobre 3000 ejemplos:

| Medida | Base (paso 1412) | Este run | Condición | Veredicto |
|---|---|---|---|---|
| Macro-F1 de 4 clases | 0,2720 | 0,3195 | >= 0,2720 | PASS |
| Precisión gulf | 0,2324 | 0,2500 | - | - |
| Recall gulf | 0,3385 | 0,0901 | recall igual o mejor con precisión igual o mejor | FAIL |
| Predicciones gulf | 469 | 116 | - | - |
| Precisión levant | 0,0155 | 0,0259 | > 0,10 | FAIL |
| Predicciones levant | 388 | 232 | - | - |
| Precisión msa | 0,8634 | 0,8240 | >= 0,8634 | FAIL |
| Predicciones msa | 966 | 2011 | - | - |
| Exactitud global (implícita) | - | 0,6173 | - | - |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 0,1 GB, lo que sugiere que el checkpoint completo cabe holgadamente en cualquier GPU de consumo, aunque no se especifica si esos 0,1 GB corresponden a pesos en precisión completa o reducida.
- GPU recomendadas: no disponibles; no se declaran requisitos mínimos.
- Compatibilidad con GPU de consumo: previsiblemente sí por el tamaño del artefacto (0,1 GB), pero no está confirmado en la documentación.
- Opciones de despliegue: no se documentan (no hay referencias a vLLM, llama.cpp, Ollama ni TGI). El formato es PyTorch, por lo que la carga estándar sería mediante `torch`.
- Latencia y throughput: no disponibles. La ventana de entrenamiento (<= 64 tokens) sugiere inferencia de coste bajo por muestra, sin cifras publicadas.

## Comparativa con modelos similares

No se declaran alternativas en la información proporcionada. La única comparación disponible es interna, entre este artefacto y su checkpoint base `mrex-sovereign-small-dialect-wce-s1`:

| Modelo | Macro-F1 (4 clases) | Recall gulf | Precisión levant | Precisión msa | Licencia |
|---|---|---|---|---|---|
| `mrex-sovereign-small-dialect-wce-s1` (base, paso 1412) | 0,2720 | 0,3385 | 0,0155 | 0,8634 | Propietaria Exclusive Movies Ltd. |
| Este run (effnum + focal, 800 pasos) | 0,3195 | 0,0901 | 0,0259 | 0,8240 | Propietaria Exclusive Movies Ltd. |

## Limitaciones y advertencias

- El run falla tres de las cuatro condiciones del test de aceptación pre-registrado; no debe tratarse como una mejora sobre el base.
- Colapso de la clase gulf: el recall cae de 0,3385 a 0,0901 y las predicciones pasan de 469 a 116, lo que convierte al modelo en un clasificador casi ciego al dialecto del golfo.
- La precisión en levant (0,0259) sigue muy por debajo del umbral de 0,10, por lo que las etiquetas levant no son fiables.
- El aumento de exactitud global hasta 0,6173 proviene de predecir msa en 2011 de 3000 muestras, no de una mejor discriminación entre dialectos; es un efecto de sesgo hacia la clase mayoritaria.
- La pérdida del primer batch (0,388894 frente a 1,29) no es comparable con los runs de entropía cruzada: el objetivo es distinto por el término focal.
- La licencia es propietaria (Exclusive Movies Ltd.): cualquier uso comercial requiere autorización expresa del titular; no se especifican términos adicionales en la información disponible.
- Entrada limitada a secuencias cortas (<= 64 tokens en entrenamiento); los textos largos quedan fuera del régimen de uso.
- No hay información sobre sesgos lingüísticos más allá de las métricas por clase, ni sobre el origen y composición del conjunto de 3000 ejemplos.
- No se detalla el formato de salida ni el tokenizador, lo que complica la integración directa en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/mrex-sovereign-small-dialect-wce-s1-loss-effnum-focal-800-20261226
- Referencia a la pérdida de pesos por effective-number: Cui et al., 2019 (no se proporciona enlace)
- Referencia a focal loss: Lin et al., 2017 (no se proporciona enlace)
