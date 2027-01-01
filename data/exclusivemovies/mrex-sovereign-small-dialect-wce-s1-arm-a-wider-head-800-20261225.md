# ExclusiveMovies/mrex-sovereign-small-dialect-wce-s1-arm-a-wider-head-800-20261225

## Resumen

mrex-sovereign-small-dialect-wce-s1-arm-a-wider-head-800-20261225 es un checkpoint experimental de clasificación de dialectos del árabe publicado por ExclusiveMovies el 28 de diciembre de 2026. Se trata de la "arm A" de un estudio de ablación sobre el modelo base `mrex-sovereign-small-dialect-wce-s1`: un backbone congelado al que se le sustituye la cabeza de clasificación por una más ancha (256-512-5) y se entrena durante 800 pasos adicionales sobre el conjunto ArSarcasm-v2, con el mismo split, semilla y pérdida balanceada por clase que el resto de variantes.

El objetivo del experimento era comprobar si la capacidad de la cabeza era el cuello de botella del rendimiento en clasificación de dialectos. La conclusión publicada por el autor es negativa: la cabeza más ancha obtiene los peores resultados de las cuatro variantes probadas, con un macro-F1 de 0,2118 en cinco clases y 0,2648 en cuatro clases, ligeramente por debajo del checkpoint base (0,2176 y 0,2720). Además, el modelo no supera la línea base mayoritaria en accuracy (0,3560 frente a 0,7743 si se predice siempre `msa`), aunque sí la supera en macro-F1.

Es relevante ahora como evidencia negativa documentada en un contexto de modelos "soberanos" para árabe: muestra que ampliar la cabeza de clasificación sin ajustar el backbone congelado no mejora la discriminación dialectal, y que el conjunto de evaluación presenta clases con muy pocos ejemplos (magreb con 2 filas de test, levant con 47) que hacen inviable medir su rendimiento. El repositorio ocupa 0,1 GB y se distribuye bajo licencia propietaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone congelado con cabeza de clasificación lineal multicapa (256-512-5); arquitectura del backbone no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Árabe (dialectos: msa, egypt, gulf, levant, magreb) |
| Licencia | Propietaria, Exclusive Movies Ltd. (`proprietary-exclusive-movies-ltd`) |
| Formato de pesos | PyTorch (`library_name: pytorch`); formatos concretos no disponibles |

## Arquitectura y entrenamiento

El checkpoint parte del modelo `mrex-sovereign-small-dialect-wce-s1` en el paso 1412 y se entrena durante 800 pasos adicionales sobre ArSarcasm-v2, manteniendo el mismo split, la misma semilla y la misma pérdida balanceada por clase que las otras variantes del estudio. La única modificación respecto al base es la cabeza de clasificación, que pasa a tener dimensiones 256-512-5 (dos capas ocultas de 256 y 512 unidades y una salida de 5 clases correspondientes a los dialectos). El backbone permanece congelado durante todo el entrenamiento.

No se dispone de información sobre el número de tokens de entrenamiento del backbone original, la composición de su dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El propio autor concluye que la capacidad de la cabeza no era el factor limitante, ya que esta variante rinde peor que el checkpoint base en todas las medidas macro.

## Capacidades

- Clasificación de dialectos del árabe en cinco clases: `msa`, `egypt`, `gulf`, `levant` y `magreb`.
- Evaluación con métricas desagregadas por clase (recall y precisión) además de macro-F1 en cinco y cuatro clases.
- No se documenta generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al árabe y sus dialectos; otros idiomas no disponibles.
- No se documentan modos especiales como thinking mode, audio o visión.

## Casos de uso

- Investigación de ablaciones sobre cabezas de clasificación: el checkpoint sirve como referencia documentada para comparar el efecto de ampliar la cabeza (256-512-5) frente al base (256-512-5 no ampliada) y frente a otras variantes del mismo estudio, con métricas publicadas de macro-F1 y accuracy.
- Análisis de desequilibrio de clases en corpus dialectales: el modelo permite reproducir el análisis por clase (recall y precisión de `msa`, `egypt`, `gulf`, `levant`) y estudiar por qué `levant` y `magreb` resultan problemáticos en ArSarcasm-v2.
- Establecimiento de líneas base de referencia en tareas de dialect classification: sus cifras (macro-F1 0,2118 en cinco clases, 0,2648 en cuatro) sirven como suelo para comparar futuros modelos entrenados sobre el mismo split.
- Evaluación de estrategias de manejo de clases minoritarias: el comportamiento del modelo con `magreb` (2 filas de test, no medible) y `levant` (47 filas, con sobrepredicción de 10 a 12 veces por cada fila real) ofrece evidencia empírica sobre los riesgos de entrenar con pérdida balanceada cuando hay clases casi ausentes.
- Auditoría de resultados publicados: dado que el autor documenta explícitamente que no se supera la línea base mayoritaria en accuracy, el checkpoint puede usarse para verificar la reproducibilidad de esas cifras y del protocolo de evaluación.
- Docencia y formación sobre métricas: el caso ilustra la discrepancia entre accuracy y macro-F1 en datasets desbalanceados (0,3560 frente a 0,7743 de una predicción trivial; 0,2118 de macro-F1 frente a 0,174563 de la línea base), útil en materiales sobre evaluación de clasificadores.

## Benchmarks y rendimiento

Datos publicados en la model card (test set de ArSarcasm-v2):

| Metrica | Arm A (este modelo) | Arm B | Base (step 1412) | Prediccion mayoritaria (`msa`) |
|---|---|---|---|---|
| Accuracy | 0,3560 | 0,4403 | no disponible | 0,7743 |
| Macro-F1 (5 clases) | 0,2118 | 0,2375 | 0,2176 | 0,174563 |
| Macro-F1 (4 clases) | 0,2648 | 0,2968 | 0,2720 | 0,218204 |

Rendimiento por clase en test (recall / precisión):

| Clase | Arm A | Arm B |
|---|---|---|
| msa | 0,3590 / 0,9368 | 0,4757 / 0,8500 |
| egypt | 0,6405 / 0,2121 | 0,6405 / 0,2121 |
| gulf | 0,2640 / 0,2591 | 0,2516 / 0,2605 |
| levant | 0,2979 / 0,0203 | 0,2553 / 0,0264 |
| magreb | 0/0 (2 filas de test, no medible) | no disponible |

El autor declara que la variante A es la peor de las cuatro ejecuciones en todas las medidas macro y que no supera la línea base mayoritaria en accuracy. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,1 GB, lo que sugiere que el checkpoint completo cabe holgadamente en cualquier GPU moderna, pero no se documenta la huella real de memoria.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: presumiblemente sí en cualquier GPU con más de 1 GB de VRAM por el tamaño del repositorio, pero no está confirmado.
- Opciones de despliegue: no se documentan (ni vLLM, ni llama.cpp, ni Ollama, ni TGI). El modelo está en formato PyTorch y no se indica conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Macro-F1 (5 clases) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (arm A) | Clasificador de dialectos, backbone congelado | no disponible | no disponible | 0,2118 | Propietaria (Exclusive Movies Ltd.) | Hugging Face |
| Arm B (mismo estudio) | Clasificador de dialectos, backbone congelado | no disponible | no disponible | 0,2375 | Propietaria (Exclusive Movies Ltd.) | Citado en la model card |
| Base `mrex-sovereign-small-dialect-wce-s1` (step 1412) | Clasificador de dialectos, backbone congelado | no disponible | no disponible | 0,2176 | Propietaria (Exclusive Movies Ltd.) | Citado en la model card |

No se dispone de información sobre otros modelos comparables de clasificación de dialectos árabes en la documentación proporcionada.

## Limitaciones y advertencias

- No supera la línea base mayoritaria en accuracy: 0,3560 frente a 0,7743 si se predice siempre `msa`. En un entorno de producción con clases desbalanceadas, la predicción trivial sería más precisa en términos brutos.
- Sesgo severo hacia `msa`: recall de 0,3590 pero precisión de 0,9368, lo que indica que cuando predice `msa` acierta casi siempre, pero deja sin detectar la mayor parte de las instancias de `msa`.
- Sobreprecisión de `levant`: en test se predice `levant` entre 10 y 12 veces por cada fila real de esa clase, con precisión de 0,0203. El autor declara `levant` como no medible con 47 filas de test.
- `magreb` no es medible: solo hay 2 filas de test y el modelo obtiene recall y precisión de 0.
- Riesgo de alucinación: no aplica como generador de texto, pero sí existe riesgo de clasificaciones erróneas sistemáticas en las clases minoritarias.
- Restricciones de licencia: licencia propietaria de Exclusive Movies Ltd.; el uso comercial requiere revisar el archivo `LICENSE` del repositorio. No es open source.
- Caveat de producción: el checkpoint es el resultado de una ablación con resultado negativo; el propio autor desaconseja implícitamente su uso al señalar que rinde peor que el base del que parte.
- Contexto e idiomas: no se documenta la longitud de contexto ni el soporte de idiomas distintos del árabe.
- Metadatos incompletos: sin pipeline declarado, sin descargas ni likes, sin información de cuantización ni de formatos de pesos más allá de PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ExclusiveMovies/mrex-sovereign-small-dialect-wce-s1-arm-a-wider-head-800-20261225
- Modelo base citado: `mrex-sovereign-small-dialect-wce-s1` (checkpoint del paso 1412, sin enlace directo en la información disponible)
- Dataset citado: ArSarcasm-v2 (sin enlace directo en la información disponible)
- Licencia: archivo `LICENSE` dentro del repositorio de Hugging Face
