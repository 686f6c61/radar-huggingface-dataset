# arsenics/quietink

## Resumen

QuietInk es un conjunto de 15 checkpoints de investigación publicados por el usuario arsenics en Hugging Face, derivados por fine-tuning del modelo Argus V3 de ruiconte para la tarea de detección de tinta en tomografías computarizadas (CT) de papiros carbonizados de Herculano, en el marco del Vesuvius Challenge. Los pesos están entrenados a 256 px sobre parches de 17 capas a aproximadamente 9 µm de resolución, e incorporan el formato de checkpoint propio de Argus V3 (claves `model`, `config` y `step`).

El propósito declarado del repositorio es puramente experimental: evaluar si entrenar el modelo con los reversos en blanco de las hojas de papiro etiquetados como "sin tinta" reduce la marca de tinta falsa (falsos positivos) en el anverso escrito. Los resultados publicados por el autor indican que, en los ajustes probados, no se produce esa mejora: con la mitad de cada lote compuesto por reversos en blanco, la tinta falsa aumentó 2,1 puntos (intervalo al 95 % de 1,0 a 3,3).

El propio autor advierte explícitamente en la model card que estos modelos no deben usarse para leer papiros, ya que ninguno supera a Argus V3, del que parten. Todos los pesos se publican bajo licencia MIT con el fin de permitir la verificación y reproducción del estudio. El repositorio ocupa 2,1 GB y aloja los 15 ficheros `.pth` con sus hashes sha256 parciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (formato de checkpoint compatible con Argus V3; 17 capas a ~9 µm, parches de 256 px) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el modelo opera sobre parches de imagen de 256 px, no sobre secuencias de texto) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en `.pth` sin cuantizar) |
| Idiomas soportados | no disponibles (modelo de visión para detección de tinta, no de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pth`, con diccionario `model`, `config`, `step` |
| Modelo base | ruiconte/argus-v3 |
| Tamano del repositorio | 2,1 GB (15 checkpoints) |
| Variantes publicadas | backs00, backs10, backs25, backs50, deep-backs (3 semillas cada una) |
| Entrenamiento | 1.000 pasos desde Argus V3, parches de 256 px |

## Arquitectura y entrenamiento

No se proporciona en la información disponible la arquitectura exacta (tipo de backbone, número de parámetros ni capas) del modelo subyacente. Los checkpoints heredan el formato de Argus V3 (`model`, `config`, `step`) y se aplican sobre parches de 256 px en volúmenes de 17 capas con una resolución de aproximadamente 9 µm. La salida es un mapa binario o probabilístico de tinta sobre el parche de CT de papiro carbonizado.

El entrenamiento consiste en un fine-tuning de 1.000 pasos partiendo de Argus V3, con tres semillas por variante. Las variantes se diferencian por el porcentaje de cada lote que se compone de reversos en blanco etiquetados como "sin tinta": `backs00` es el control sin reversos; `backs10`, `backs25` y `backs50` incorporan un 10 %, 25 % y 50 % de reversos respectivamente; `deep-backs` añade dos reversos extra por lote tomados de otras zonas y más lejos de la tinta. Las etiquetas de entrenamiento son de Domenico Russo y los escaneos pertenecen al Vesuvius Challenge.

La métrica principal es la "tinta falsa": el porcentaje de papiro en blanco etiquetado como tinta cuando se elige el umbral que detecta el 80 % de la tinta etiquetada (ocho pasadas, menor es mejor). El modelo base Argus V3 obtiene un 25,7 % en las cinco hojas de test de PHerc. 841 y 1447, y un 8,4 % en PHerc. 306B y 846B.

## Capacidades

- Detección de tinta en tomografías computarizadas de papiros carbonizados (dominio Herculano / Vesuvius Challenge).
- Operación sobre parches de imagen de 256 px y volúmenes de 17 capas a ~9 µm de resolución.
- Producción de mapas de tinta sobre el anverso escrito de las hojas a partir de la señal de CT.
- Evaluación reproducible con umbral calibrado para el 80 % de recuerdo sobre tinta etiquetada.
- No es un modelo de texto: no dispone de generación de lenguaje, tool calling, agentes, capacidades multilingües ni visión general.
- Los checkpoints permiten reproducir el experimento y ejecutar la inferencia mediante el paquete `quietink` del repositorio de código.

## Casos de uso

- Reproducción del estudio: ejecutar los 15 checkpoints con `python -m quietink.read sheet.zarr --model <checkpoint>.pth --out ink.png` sobre las mismas hojas de test y verificar las puntuaciones de tinta falsa publicadas, incluyendo la comprobación de los hashes sha256. Es el uso previsto por el autor.
- Investigación sobre falsos positivos en segmentación de tinta: usar las variantes `backs00` frente a `backs10`, `backs25` y `backs50` como grupo de control y grupo tratado para estudiar el efecto del entrenamiento con reversos en blanco sobre la tasa de falsos positivos.
- Estudio de técnicas de data augmentation en imagen científica: las variantes `deep-backs`, que añaden reversos extra por lote tomados de zonas más alejadas de la tinta, sirven para analizar si la distancia al anverso escrito modifica el comportamiento del modelo.
- Desarrollo de métricas de detección de tinta: las puntuaciones sobre las cinco hojas de test de PHerc. 841 y 1447 y sobre PHerc. 306B y 846B pueden emplearse como referencia para calibrar umbrales y comparar futuros modelos.
- Validación externa con el OneSheet Bench: el benchmark de praysimanjuntak (etiquetas de vincentl065) sobre PHerc. 306B y 846B se utilizó para evaluar generalización en ventanas no vistas en entrenamiento, por lo que los checkpoints pueden servir para contrastar metodologías de evaluación.
- Comparación de modelos base: al heredar el formato de Argus V3, estos checkpoints permiten cuantificar experimentalmente la contribución del preentrenamiento de Argus V3 frente a un fine-tuning corto de 1.000 pasos.

## Benchmarks y rendimiento

Métrica: porcentaje de tinta falsa (menor es mejor) al umbral que detecta el 80 % de la tinta etiquetada.

| Fichero | Cinco hojas de test (PHerc. 841, 1447) | PHerc. 306B y 846B | sha256 (inicio) |
|---|---|---|---|
| Argus V3 (referencia) | 25,7 % | 8,4 % | no disponible |
| backs00-seed0.pth | 26,5 % | 9,3 % | 6d222312776b |
| backs00-seed1.pth | 26,3 % | 9,6 % | 85455ea1cafe |
| backs00-seed2.pth | 26,0 % | 10,3 % | 950c2fa1664c |
| backs10-seed0.pth | 26,3 % | 9,1 % | 052b1821aaf3 |
| backs10-seed1.pth | 26,7 % | 9,7 % | fad5c0f521af |
| backs10-seed2.pth | 25,8 % | 9,0 % | b401e4ed606d |
| backs25-seed0.pth | 26,9 % | 9,9 % | 6a63befee24a |
| backs25-seed1.pth | 27,2 % | 10,2 % | a37b88c992c9 |
| backs25-seed2.pth | 26,3 % | 9,3 % | c6c2273dd446 |
| backs50-seed0.pth | 28,2 % | 9,7 % | 13ace0c69373 |
| backs50-seed1.pth | 29,0 % | 12,6 % | a277ab24ae4c |
| backs50-seed2.pth | 27,8 % | 10,4 % | 1d75ea06c478 |
| deep-backs-seed0.pth | 26,5 % | 9,6 % | 70637aa7b436 |
| deep-backs-seed1.pth | 26,0 % | 9,3 % | 11dce93649ba |
| deep-backs-seed2.pth | 26,2 % | 10,1 % | 6136f2bb3d26 |

El efecto agregado reportado por el autor para la variante con 50 % de reversos en blanco es un aumento de 2,1 puntos de tinta falsa (intervalo al 95 % de 1,0 a 3,3). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K o equivalentes) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño por checkpoint no se detalla; el repositorio completo ocupa 2,1 GB repartidos en 15 ficheros.
- GPU recomendadas: no disponibles en la documentación; el modelo procesa parches de CT de 256 px y 17 capas a ~9 µm, por lo que una GPU con memoria moderada debería poder ejecutar la inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia mediante el paquete `quietink` del repositorio de código, usando ficheros `.pth` en formato PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (tinta falsa) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuietInk (backs00-seed2) | no disponible | parches CT de 256 px, 17 capas a ~9 µm | 26,0 % / 10,3 % | MIT | Hugging Face (arsenics/quietink) |
| Argus V3 (ruiconte/argus-v3) | no disponible | parches CT de 256 px, 17 capas a ~9 µm | 25,7 % / 8,4 % | no disponible en la información aportada | Hugging Face |
| reader-v3-DR_SL_5050 (broekzak) | no disponible | no disponible | no disponible | no disponible en la información aportada | Hugging Face |

Argus V3 es el modelo base y obtiene mejor puntuación que cualquiera de las 15 variantes de QuietInk, tanto en las cinco hojas de test de PHerc. 841 y 1447 como en PHerc. 306B y 846B. El checkpoint `reader-v3-DR_SL_5050` de broekzak es la referencia indicada por el autor como origen de la idea de entrenar con reversos en blanco.

## Limitaciones y advertencias

- El autor advierte de forma explícita que estos modelos no deben emplearse para leer papiros: ninguno supera a Argus V3 en las métricas reportadas.
- El entrenamiento con reversos en blanco no reduce la tinta falsa en los ajustes probados; con un 50 % de reversos por lote la tinta falsa sube 2,1 puntos (intervalo al 95 % entre 1,0 y 3,3), lo que empeora la puntuación de referencia.
- El fine-tuning es corto (1.000 pasos) y con tres semillas por variante, por lo que la variabilidad entre semillas es no despreciable: dentro de `backs50` los resultados en PHerc. 306B y 846B oscilan entre el 9,7 % y el 12,6 %.
- El dominio está restringido a CT de papiros carbonizados de Herculano; no debe extrapolarse a otros tipos de documento, a lectura de texto o a detección en otras imágenes.
- No se documentan sesgos, idiomas ni comportamiento fuera del dominio de tinta en papiro.
- Riesgo de alucinación en el sentido de falsos positivos de tinta (marcar papiro en blanco como escrito), que es precisamente la magnitud medida: entre el 25,8 % y el 29,0 % en las cinco hojas de test y entre el 9,0 % y el 12,6 % en PHerc. 306B y 846B.
- Licencia MIT: permite uso comercial y modificación, pero el uso previsto por el autor es exclusivamente de verificación científica.
- Los resultados de generalización del conjunto PHerc. 306B y 846B provienen del OneSheet Bench (etiquetas de vincentl065) y ningún modelo fue entrenado con esas ventanas, por lo que son el indicador más fiable de transferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arsenics/quietink
- Modelo base Argus V3: https://huggingface.co/ruiconte/argus-v3
- Repositorio de código, reglas y puntuaciones: https://github.com/Ammar-S-Malik/QuietInk
- Referencia de la idea de entrenar con reversos en blanco: https://huggingface.co/broekzak/reader-v3-DR_SL_5050
- Vesuvius Challenge (escaneos): https://vesuviuschallenge.com
