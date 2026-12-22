# elifhazarr06/se-primer-takilma

## Resumen

SE Primer: yardım ihtiyacı tahmini (v2.0) es un modelo de clasificación tabular publicado por el usuario elifhazarr06 en Hugging Face. Su objetivo es predecir si un jugador necesitará ayuda en una pantalla de decisión del juego SE Primer; cuando la probabilidad estimada es igual o superior a 0,50, el juego muestra una pregunta de control concreta y elimina el contador de tiempo.

No es un modelo de lenguaje ni una red neuronal profunda: se trata de un pipeline clásico de `StandardScaler → LogisticRegression` exportado a ONNX, con siete características de entrada de tipo float32 y una salida de probabilidades de dos columnas. Su relevancia es principalmente educativa y de demostración de un flujo completo de entrenamiento, exportación y publicación en Hugging Face.

El repositorio tiene un tamaño de 0,0 GB, 0 descargas y 0 likes en el momento de la consulta, y está etiquetado con los tags `onnx`, `tabular-classification`, `scikit-learn`, `education` y `tr`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión logística con escalado previo (`StandardScaler → LogisticRegression`) |
| Parametros totales | 7 coeficientes más intercepto (no disponible el recuento exacto en el repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, sin contexto secuencial) |
| Tipos de cuantizacion | No disponible (exportado en ONNX) |
| Idiomas soportados | Turco (`tr`) en la documentación; las entradas son numéricas |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Pipeline | `tabular-classification` |
| Librería | `onnx` |
| Entrada | Tensor `input` float32 con 7 características en orden fijo |
| Salida | `probabilities[n, 2]`; la segunda columna es la probabilidad de necesitar ayuda |

## Arquitectura y entrenamiento

El modelo es un clasificador binario lineal. La entrada consta de siete características numéricas: `seviye` (nivel del jugador: 0 principiante, 1 experimentado), `sahne_no` (orden de la decisión: 1, 2, 3), `onceki_sure_sn` (tiempo empleado en la pantalla anterior, en segundos), `onceki_yanlis_sayisi` (número de veces que se eligió la opción B en decisiones previas), `ipucu_sayisi` (número de veces que se abrió el tutor), `geri_al_sayisi` (número de veces que se usó "deshacer") y `giris_degisim` (número de cambios de selección en las preguntas de entrada). Los coeficientes escalados publicados en la model card son -0,12, -0,30, +0,65, +0,22, -0,06, +0,03 y +0,21 respectivamente.

El entrenamiento se realizó con 0 sesiones reales y 600 sesiones sintéticas, lo que suma 1800 filas de decisión (881 positivas). La etiqueta es una medida proxy: vale 1 si el jugador abrió el tutor, usó deshacer, eligió B o agotó el tiempo en esa pantalla. Las filas reales tienen un peso 10 veces mayor en el entrenamiento. No se declara uso de RLHF, DPO ni técnicas de ajuste por preferencias, algo esperable en un modelo de esta naturaleza. La validación se hizo con 5 pliegues agrupados por sesión y semilla 13.

## Capacidades

- Clasificación binaria tabular: estima la probabilidad de que un jugador necesite ayuda en una pantalla de decisión concreta.
- Inferencia en ONNX: el modelo se puede ejecutar con el runtime de ONNX sin dependencias de frameworks de deep learning.
- Integración con scikit-learn: el pipeline original es reproducible con las librerías estándar de Python.
- Entrada estrictamente numérica de siete variables en orden fijo; no procesa texto, imágenes ni audio.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües más allá de la documentación en turco.
- Sin modo de pensamiento ni etiquetas think.

## Casos de uso

- Ajuste adaptativo de dificultad en un juego educativo: el modelo decide si mostrar una pregunta de control y retirar el contador de tiempo cuando la probabilidad de necesitar ayuda supera 0,50, lo que permite un andamiaje dinámico sin intervención manual.
- Telemetría de sesiones de juego: integrar la inferencia ONNX en el backend para etiquetar en tiempo real cada pantalla de decisión y alimentar paneles de analítica sobre dificultad percibida.
- Prototipado docente de pipelines de ML: sirve como ejemplo completo y reproducible de entrenamiento con scikit-learn, exportación a ONNX y publicación en Hugging Face para cursos de introducción al aprendizaje automático.
- Sistemas de tutoría embebidos en el cliente: al ser un modelo lineal de tamaño mínimo, puede ejecutarse en el propio dispositivo del jugador sin latencia de red ni requisitos de GPU.
- Investigación sobre etiquetas proxy: útil para estudiar cómo se comporta un clasificador entrenado con etiquetas derivadas de reglas heurísticas frente a datos reales, dado que la model card documenta explícitamente esta limitación.
- Validación de infraestructura de despliegue: como artefacto ONNX pequeño, permite probar pipelines de serving (por ejemplo, endpoints de inferencia tabular) antes de incorporar modelos más pesados.

## Benchmarks y rendimiento

| Metrica | Valor | Umbral fijado antes del entrenamiento |
|---|---|---|
| ROC-AUC, todos los datos | 0,7085 | ≥ 0,70 |
| Exactitud balanceada, todos los datos | 0,6572 | > 0,50 |

La validación se realizó con 5 pliegues agrupados por sesión y semilla 13. La propia model card advierte de que aún no hay sesiones reales y que estas cifras solo demuestran que la cadena de entrenamiento funciona; además, parte del resultado mide el re-aprendizaje de la regla sintética con la que se etiquetaron los datos.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el modelo es un clasificador lineal exportado a ONNX y cabe en memoria de CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU de consumo, aunque no es necesario utilizarla.
- Opciones de despliegue: ONNX Runtime (Python, C++, JavaScript), integración con scikit-learn en Python y cualquier servidor capaz de ejecutar modelos ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por la naturaleza del modelo (siete multiplicaciones y una suma por inferencia), la latencia será del orden de microsegundos a milisegundos en CPU.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia cualitativa, este modelo pertenece a la categoría de clasificadores tabulares lineales y podría compararse con otros pipelines de scikit-learn exportados a ONNX, pero no se dispone de datos de rendimiento de alternativas concretas.

## Limitaciones y advertencias

- Las etiquetas de las filas sintéticas provienen de una regla definida por el autor; el rendimiento sobre todos los datos mide en parte el re-aprendizaje de esa regla, no el comportamiento en producción.
- No existen sesiones reales en el entrenamiento; las métricas publicadas solo validan que la cadena de entrenamiento funciona.
- Si una misma persona tiene varias sesiones, estas no son independientes y el jugador puede recordar respuestas repetidas; como no se almacena la identidad de la persona, este efecto no se puede medir.
- Elegir la opción B no implica siempre necesidad de ayuda, lo que introduce ruido en la etiqueta proxy.
- El modelo está entrenado y documentado para un juego concreto (SE Primer); no debe usarse para calificación de estudiantes, contratación, medición de competencias ni ninguna decisión fuera de ese juego, según indica explícitamente la model card.
- Licencia MIT: permite uso comercial con atribución, pero las limitaciones anteriores siguen aplicando.
- El modelo solo acepta siete características numéricas en un orden fijo; cualquier cambio en el esquema de entrada invalida la inferencia.
- Idioma: la documentación está en turco y las entradas son numéricas; no hay soporte multilingüe.

## Enlaces

- Hugging Face: https://huggingface.co/elifhazarr06/se-primer-takilma
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
