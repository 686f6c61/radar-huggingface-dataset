# braindecode/acrnn-replicated-faced

## Resumen

ACRNN (Replicated on FACED) es un checkpoint de replicación supervisada del modelo ACRNN, una red neuronal convolucional recurrente con mecanismos de atención por canal y autoatención, desarrollada originalmente para el reconocimiento de emociones a partir de señales EEG (el artículo asociado es "EEG-Based Emotion Recognition via Channel-Wise Attention and Self Attention", IEEE Trans. Affect. Comput. 2023). El modelo que nos ocupa lo publica el proyecto braindecode dentro de su suite NeuralBench y se ha entrenado desde cero sobre el dataset FACED (Chen2023Large) en la tarea de clasificación de emociones.

No es un modelo de lenguaje ni un transformer generativo: es un clasificador pequeño de señales biomédicas con 465.184 parámetros totales, entrenado con ventanas de 5,0 segundos muestreadas a 120 Hz y sin pesos preentrenados. Su relevancia es metodológica: forma parte de los experimentos de replicación de NeuralBench, cuyo objetivo es medir de forma reproducible cuánto rinden los modelos de la literatura EEG bajo protocolos estandarizados y splits definidos por el estudio.

Los resultados publicados por el autor son muy bajos (exactitud de test de 0,1185 en la semilla subida, es decir, 11,85 %, y AUROC de 0,5257), lo que el propio autor atribuye al protocolo cross-subject de NeuralBench: los modelos entrenados desde cero sin pesos liberados suelen quedar cerca del azar en este escenario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACRNN: red neuronal convolucional recurrente con atencion por canal y autoatencion |
| Parametros totales | 465.184 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de ventanas de 5,0 s a 120 Hz, configuracion de estudio) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en punto flotante; no se publican versiones cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; la model card no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 1,87 MB) y `config.yaml` |

## Arquitectura y entrenamiento

ACRNN combina capas convolucionales y recurrentes con dos tipos de atención: atención por canal, que pondera la relevancia de cada electrodo, y autoatención, que modela dependencias entre la secuencia temporal de la señal EEG. La entrada se procesa en ventanas de 5,0 segundos a una frecuencia de muestreo de 120 Hz, con inicio en 0,0 s. El modelo se inicializa aleatoriamente, sin cargar pesos preentrenados aguas arriba, y se optimiza con un límite de 60 épocas y parada temprana con paciencia 15 supervisada sobre `val/bal_acc`.

El entrenamiento se realizó con las herramientas NeuralBench/`neuraltrain` (commit `a70d83f546228b706e474f8d3342e82c2894f63e`) y braindecode (commit `7b062b84f0b71730967f36e7dde620da3a297d75`). El checkpoint subido corresponde a la semilla 34, seleccionada como mejor resultado de una ejecución de tres semillas (33, 34 y 35) dentro del directorio de experimentos `wave2a/acrnn_faced`. No consta uso de RLHF, DPO ni datos de entrenamiento adicionales fuera del dataset FACED con el reparto predefinido del estudio. El repositorio pesa 0,0 GB y contiene únicamente el checkpoint y la configuración, por lo que no hay un pipeline publicable en Hugging Face (campo `pipeline` no disponible).

## Capacidades

- Clasificación de emociones a partir de señales EEG (tarea `emotion` del dataset FACED).
- Procesamiento de ventanas de 5,0 s a 120 Hz como unidad de inferencia.
- Atención por canal para ponderar la importancia de los electrodos.
- Autoatención temporal sobre la secuencia de la señal.
- Entrenamiento y evaluación reproducibles con NeuralBench y braindecode.
- No es un modelo de lenguaje: no genera texto, no hace razonamiento, matemáticas ni código.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multimodales (ni visión, ni audio, ni texto) ni modo de razonamiento explícito.

## Casos de uso

- Evaluación basada en cerebros (EEG-based emotion recognition) en investigación académica: el modelo actúa como línea base supervisada para comparar arquitecturas de atención en EEG dentro de NeuralBench usando el split predefinido de FACED.
- Reproducción de experimentos de la literatura: sirve para verificar el protocolo de entrenamiento del artículo IEEE TAFFC 2023 bajo un entorno y una configuración fijos (semilla 34, 60 épocas, parada temprana 15).
- Estudio de atención por canal en neurociencia: las ponderaciones de atención pueden usarse para inspeccionar qué electrodos contribuyen a la predicción en cada ventana, con utilidad para hipótesis de localización funcional.
- Auditoría de metodologías de replicación: permite documentar que un modelo entrenado desde cero sin pesos preentrenados rinde cerca del azar (exactitud 0,1185, AUROC 0,5257) en configuración cross-subject, útil para calibrar expectativas de otros modelos.
- Prototipado de pipelines de señal EEG: el checkpoint y el `config.yaml` sirven como ejemplo reproducible de preprocesado y entrenamiento con braindecode y NeuralBench en ventanas de 5 s a 120 Hz.
- Comparativa controlada de modelos EEG: combinado con otras entradas de NeuralBench, permite comparar exactitud balanceada, F1 macro/micro, AUROC y AUPRC bajo idénticas condiciones de datos y split.

## Benchmarks y rendimiento

| Metrica | Semilla subida (34) | Media ± desviacion (3 semillas) |
|---|---:|---:|
| `test/acc` | 0,1185 | 0,1160 ± 0,0026 |
| `test/bal_acc` | 0,1185 | 0,1160 ± 0,0026 |
| `test/f1_score_macro` | 0,0757 | 0,0859 ± 0,0089 |
| `test/f1_score_micro` | 0,1185 | 0,1160 ± 0,0026 |
| `test/auroc` | 0,5257 | 0,5065 ± 0,0171 |
| `test/auprc` | 0,1194 | 0,1174 ± 0,0030 |
| `test/loss` | 2,1943 | 2,1970 ± 0,0023 |
| `val/bal_acc` | 0,1938 | 0,1944 ± 0,0085 |

La model card cita benchmarks del artículo original sobre DEAP (valence y arousal) y DREAMER (valence) con segmentos EEG de 3 s sin línea base, pero los valores numéricos no aparecen en la información disponible. Tampoco se proporcionan resultados de benchmarks frente a modelos comparables en NeuralBench.

## Requisitos de hardware

- VRAM estimada: muy baja. Con 465.184 parámetros, el checkpoint en punto flotante ocupa aproximadamente 1,87 MB; la memoria de activaciones para ventanas de 5 s a 120 Hz es del orden de megabytes, no de gigabytes.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (incluso integrada o de gama entrada) es más que suficiente.
- Cabe en cualquier GPU consumer: sí, con holgura en RTX 3060, RTX 4090, RTX 4070, etc., y en CPU sin aceleración.
- Opciones de despliegue: carga directa como checkpoint de PyTorch Lightning; inferencia con el paquete `braindecode` y el entorno NeuralBench/`neuraltrain`. No se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo de lenguaje y el formato no es GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo y la ventana de 5 s, se espera una inferencia del orden de milisegundos en CPU y sub-milisegundo en GPU, pero esto no está medido en la documentación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACRNN (Replicated on FACED) | 465.184 | Ventana EEG de 5,0 s a 120 Hz | test/acc 0,1185; AUROC 0,5257 (semilla 34) | MIT | Hugging Face (braindecode) |
| ACRNN (original, articulo IEEE TAFFC 2023) | no disponible | Segmentos EEG de 3 s sin línea base | no disponible (valores no incluidos en la info) | no disponible | no disponible |
| Otros modelos de NeuralBench en FACED | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de datos comparables para ACRNN original y para la familia de modelos de NeuralBench en FACED; en ambos casos faltan las cifras concretas en la información proporcionada, por lo que la comparación numérica no está disponible.

## Limitaciones y advertencias

- Rendimiento casi aleatorio: la exactitud de test de 0,1185 y el AUROC de 0,5257 indican un clasificador prácticamente sin capacidad predictiva en el split cross-subject de FACED. No debe usarse en producción sin reentrenamiento y validación.
- Protocolo cross-subject: los resultados no son comparables con configuraciones within-subject o subject-dependent del artículo original; la model card lo advierte explícitamente.
- Modelo entrenado desde cero: sin pesos preentrenados aguas arriba, lo que el autor asocia a un rendimiento cercano al azar en modelos fundacionales sin pesos liberados.
- Tamaño mínimo: 465.184 parámetros y un único dataset (FACED) limitan la generalización a otros sujetos, dispositivos o paradigmas de EEG.
- Sesgos conocidos: no se documentan sesgos en la model card; al tratarse de un experimento de replicación, la variabilidad entre semillas es pequeña pero la métrica de exactitud balanceada macro-F1 (0,0757) sugiere un comportamiento desequilibrado entre clases.
- Riesgo de alucinación: no aplica como modelo generativo, pero la salida de clasificación puede ser incorrecta con alta frecuencia (más del 88 % de errores en test).
- Licencia MIT: permite uso comercial y modificación, siempre que se conserve el aviso de copyright; no hay restricciones adicionales documentadas.
- Uso clínico: no está validado ni certificado como dispositivo médico; no debe emplearse para diagnóstico o toma de decisiones clínicas.
- Repositorio sin pipeline: el campo `pipeline` de Hugging Face no está disponible, por lo que no se puede invocar mediante la API de inferencia estándar.
- Idiomas: no aplica, pero la ausencia de metadatos de idioma impide cualquier evaluación multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/braindecode/acrnn-replicated-faced
- Articulo original: https://doi.org/10.1109/TAFFC.2020.3025777
- Repositorio braindecode (PR/issue #2026): https://github.com/braindecode/braindecode
- Organizacion braindecode en Hugging Face: https://huggingface.co/braindecode
- Dataset FACED (Chen2023Large): no disponible como enlace en la informacion proporcionada.
