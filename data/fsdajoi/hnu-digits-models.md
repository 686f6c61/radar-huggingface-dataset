# fsdajoi/HNU-Digits-Models

## Resumen

HNU Digits Models es un repositorio de pesos de conjuntos (ensembles) de redes convolucionales pequeñas de tipo ResNetSmall para clasificación de dígitos manuscritos en imágenes de 28x28 píxeles y 10 clases (dígitos 0-9). Lo publica el usuario fsdajoi en Hugging Face como material asociado a una competición del curso HNU Digits, y el cuaderno de la competición descarga automáticamente estos ficheros (con commit fijado y verificación SHA-256) cuando no están presentes en la carpeta del cuaderno.

El repositorio no contiene un único modelo, sino una secuencia de versiones (v4, v5, v6, v7, v7/e20, v8, v9 y v9/e60only) que documentan el proceso de selección: cada versión conserva los pesos de la anterior si los experimentos nuevos no superan los criterios de validación pre-registrados. La versión final v9/e60only es un ensemble de 10 modelos ResNetSmall con media softmax de pesos iguales, entrenados con preentrenamiento en MNIST y EMNIST Digits y ajuste fino posterior solo con los datos de entrenamiento de la competición. La predicción aplica test-time augmentation de 11 vistas (identidad, desplazamientos de 1 píxel, rotaciones de ±6°, escalas de ±6% y dilatación/erosión ligera) con una salvaguarda de tiempo de 20 minutos.

Es relevante ahora porque ilustra un flujo de trabajo reproducible y auditable para competiciones de visión por computador: los manifiestos incluyen SHA-256, tamaño y huella de datos/configuración, y se distingue explícitamente entre pesos entrenados solo con datos de entrenamiento (`*_public.npz`) y pesos que además usan las imágenes del test público con etiquetas aproximadas (`*_private.npz`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNetSmall (ensembles de 10 o 20 modelos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes de 28x28) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de visión, sin componente de texto) |
| Licencia | no disponible |
| Formato de pesos | ficheros `.npz` (NumPy) con tensores PyTorch; configuración en `model_config.json` y `ensemble_config.json`; manifiestos en `manifest.json` |
| Tarea | image-classification (dígitos manuscritos, 10 clases) |
| Entrada | imágenes de 28x28 píxeles |
| Tamaño del repositorio | 0,1 GB |
| Librería | pytorch |

## Arquitectura y entrenamiento

La arquitectura base es ResNetSmall, una red residual convolucional pequeña aplicada a imágenes de 28x28 píxeles con 10 clases de salida. El modelo final (`v9/e60only`) es un ensemble de 10 instancias de ResNetSmall combinadas mediante media softmax con pesos iguales. Los pesos se almacenan en ficheros `.npz` y se cargan en PyTorch; la configuración de arquitectura, formato de entrada, ajustes del ensemble y de entrenamiento está en `model_config.json` y `ensemble_config.json`.

El entrenamiento combina dos grupos de modelos. El grupo OB027 (10 modelos) se entrena con los datos de entrenamiento de la competición (`train_hnu.csv`) y MNIST. El grupo E_preMF-v8 (10 modelos) se preentrena durante 6 épocas con MNIST (70.000 imágenes) más el split de entrenamiento de EMNIST Digits (240.000 imágenes) y después se ajusta fino solo con los datos de entrenamiento de la competición durante 60 épocas. La versión `v9/e60only` conserva únicamente los 10 modelos E_preMF-v8 del ensemble de `v8`, eliminando el grupo OB027. Los experimentos descartados (EMNIST Digits adicional, características de forma, destilación de conocimiento, regularización de consistencia, reentrenamiento con reweighting de grupos, ajuste fino más largo, replay de MNIST/EMNIST, L2-SP y model soups) no superaron los criterios de validación por grupos de estilo pre-registrados.

La innovación destacable es metodológica más que arquitectónica: validación por splits de grupos de estilo retenidos, criterios de adopción escritos antes de ver resultados, y test-time augmentation de 11 vistas en inferencia con límite de tiempo de 20 minutos. Los ficheros `*_public.npz` nunca se entrenan con datos de test; los `*_private.npz` añaden las imágenes del test público con etiquetas de referencia aproximadas y solo deben usarse con nuevos ficheros de test que no solapen con el test público.

## Capacidades

- Clasificación de dígitos manuscritos en imágenes de 28x28 píxeles en 10 clases (0-9).
- Inferencia por ensemble con media softmax de pesos iguales (10 modelos en `v9/e60only`, 20 en `v7/e20` y `v8`).
- Test-time augmentation de 11 vistas en las versiones v7 en adelante: identidad, desplazamientos de 1 píxel, rotaciones de ±6°, escalas de ±6% y dilatación/erosión ligera, con salvaguarda de tiempo de 20 minutos.
- Verificación de integridad de pesos mediante SHA-256 y huella de datos/configuración en `manifest.json`.
- Descarga automática desde el cuaderno de la competición con commit fijado.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Competición HNU Digits: el cuaderno de la competición descarga estos pesos automáticamente (commit fijado, SHA-256 verificado) cuando no están en la carpeta local, de modo que la evaluación se reproduce sin intervención manual.
- Clasificación de formularios escaneados de un solo dígito: el ensemble de 10 modelos ResNetSmall con TTA de 11 vistas reduce la varianza de predicción en campos numéricos aislados de 28x28 píxeles, útil en digitalización de encuestas o boletas.
- Validación de pipelines de OCR numérico: los ficheros `*_public.npz`, entrenados solo con datos de entrenamiento, sirven como referencia limpia para medir la precisión de un lector de dígitos sin contaminación por el test público.
- Evaluación de robustez por estilo de escritura: el repositorio documenta splits de validación por grupos de estilo retenidos, lo que permite reutilizar el mismo protocolo para comparar modelos nuevos frente a `v9/e60only` bajo criterios pre-registrados.
- Auditoría de reproducibilidad en investigación: los manifiestos con SHA-256, tamaño y huella de datos/configuración permiten verificar que los pesos cargados corresponden exactamente a la versión declarada.
- Prototipado docente de ensembles en PyTorch: el repositorio incluye configuraciones separadas (`model_config.json`, `ensemble_config.json`) y una secuencia de versiones con decisiones documentadas, adecuado como ejemplo de gestión de experimentos en un curso.
- Benchmark interno de dígitos manuscritos: el modelo `v9/e60only` (10 modelos E_preMF-v8, preentrenados en MNIST + EMNIST Digits y ajustados 60 épocas) puede usarse como línea base para nuevas técnicas de aumento de datos o regularización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe criterios de validación por grupos de estilo y decisiones de adopción entre versiones, pero no incluye cifras de precisión, exactitud ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,1 GB en disco, por lo que el ensemble completo cabe holgadamente en cualquier GPU de consumo; la VRAM exacta depende de la implementación de carga de los ficheros `.npz`.
- GPU recomendadas: no disponible de forma explícita. Por el tamaño de las entradas (28x28) y el número de modelos (10 o 20 ResNetSmall), la inferencia es viable en CPU y en cualquier GPU de consumo (por ejemplo, RTX 3060 o superior); no se especifican modelos de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, según el tamaño del repositorio (0,1 GB) y la naturaleza de las redes.
- Opciones de despliegue: carga directa en PyTorch desde los ficheros `.npz` con `model_config.json` y `ensemble_config.json`; descarga automática desde el cuaderno de la competición. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles. La model card menciona una salvaguarda de 20 minutos para el TTA de 11 vistas, lo que sugiere que el coste de inferencia con aumento de test puede ser relevante según el volumen de imágenes.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Entrada | Ensemble | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HNU Digits Models (`v9/e60only`) | Clasificación de dígitos manuscritos (10 clases) | ResNetSmall x 10 | 28x28 | Sí, media softmax con pesos iguales | no disponible | Hugging Face (fsdajoi/HNU-Digits-Models) |
| MNIST CNN de referencia (LeCun et al.) | Clasificación de dígitos manuscritos (10 clases) | CNN | 28x28 | No | no disponible | Dato externo usado para entrenamiento |
| EMNIST Digits (Cohen et al., 2017) | Clasificación de dígitos manuscritos (10 clases) | Dataset de referencia | 28x28 | No aplica | no disponible | Split de entrenamiento usado para preentrenamiento |

No se dispone de datos de rendimiento de estos modelos en la información proporcionada, por lo que la comparativa se limita a arquitectura, entrada, uso de ensemble y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. El modelo se entrena con MNIST, EMNIST Digits y los datos de la competición, por lo que su comportamiento fuera de la distribución de estilos de escritura de esos conjuntos no está documentado.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea en dígitos ambiguos o con estilos de escritura no representados; no se publican tasas de error.
- Limitaciones de contexto o idioma: la entrada está restringida a imágenes de 28x28 píxeles y 10 clases; no procesa texto ni otros formatos.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no puede confirmarse el uso comercial.
- Los ficheros `*_private.npz` se entrenaron además con las imágenes del test público y etiquetas de referencia aproximadas; solo deben usarse con nuevos ficheros de test que no solapen con el test público. Para evaluación limpia deben usarse los `*_public.npz` o `v8/hnu_v8_weights.npz` / `v9/hnu_v9_weights.npz`.
- El TTA de 11 vistas añade coste computacional y una salvaguarda de 20 minutos; en volúmenes grandes de imágenes puede afectar al throughput.
- El repositorio no almacena datos crudos, datos de test, etiquetas ni información personal, pero los pesos derivan de datasets externos (MNIST, EMNIST Digits) cuyas condiciones de uso deben verificarse por separado.
- La selección de versiones se hizo con criterios de validación pre-registrados sobre splits de estilo propios; no hay garantía de que esos criterios generalicen a otros dominios.

## Enlaces

- Hugging Face: https://huggingface.co/fsdajoi/HNU-Digits-Models
- Paper EMNIST (Cohen, Afshar, Tapson, van Schaik, 2017): https://arxiv.org/abs/1702.05373
- MNIST (LeCun, Cortes, Burges): no se proporciona enlace en la información disponible.
- Repositorio de código o cuaderno de la competición: no disponible.
