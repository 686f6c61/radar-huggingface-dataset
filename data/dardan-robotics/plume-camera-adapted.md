# dardan-robotics/plume-camera-adapted

## Resumen

Plume Camera Adapted es un modelo de deteccion de objetos en infrarrojos desarrollado por Dardan Robotics, Inc. y publicado en Hugging Face bajo el identificador `dardan-robotics/plume-camera-adapted`. Se trata de un fine-tuning del checkpoint `plume-multiscale-research` orientado a localizacion de penachos de gas en vistas de camara fijas mediante calibracion con fotogramas tempranos no etiquetados y anotaciones derivadas de las cajas fuente.

El modelo emplea la libreria `torchvision`, cuenta con 18.979.029 parametros en pesos completos, un tamano de repositorio de 0,1 GB y se distribuye en formato safetensors bajo licencia CC BY 4.0. Su proposito principal es servir como diagnostico offline de una misma camara sobre tres vistas conocidas, midiendo solapamiento con anotaciones fuente en 247 fotogramas posteriores.

Es relevante ahora porque plantea un caso realista y no inflado de adaptacion de un detector a un entorno de robotica industrial con camaras infrarrojas, y porque su model card documenta de forma inusualmente honesta las limitaciones del enfoque, incluyendo baselines triviales como copiar la ultima caja etiquetada y controles con imagenes planas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (detector de objetos basado en torchvision, derivado de `dardan-robotics/plume-multiscale-research`) |
| Parametros totales | 18.979.029 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible; pesos en safetensors |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 (contribuciones originales de Dardan Robotics, Inc.; derechos del video fuente en manos de sus titulares) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un detector de objetos para imagenes infrarrojas construido sobre `torchvision` y afinado a partir del checkpoint `plume-multiscale-research`. No se detalla en la informacion disponible la arquitectura interna (backbone, cabezas de deteccion ni resolucion de entrada). El pipeline declarado en Hub es `object-detection` y las etiquetas incluyen `infrared`, `robotics`, `camera-calibration` y `object-detection`.

El entrenamiento se realizo sobre `dardan-robotics/plume-camera-calibration`. El diseno experimental parte de tres componentes fuente (3, 11 y 39) del split de test del modelo padre. De cada componente, 12 fotogramas tempranos espaciados durante el primer tercio del video aportan 70 cajas en total como etiquetas de calibracion; los otros 210 fotogramas previos al punto medio se excluyen. La evaluacion cubre los 247 fotogramas a partir de `floor(length/2)`, incluidas dos vistas con banderas de revision geometrica. Los 493 hashes SHA-256 de fotogramas son distintos. No se menciona uso de RLHF, DPO ni tecnicas de alineacion.

Como metodos auxiliares, la model card describe registro de imagen mediante correlacion cruzada normalizada pasa-alta sobre un recorte central, umbral de registro inferior a 0,50 para descartar el prior en `guarded.py`, umbral de detector de al menos 0,50 para admitir propuestas, promedio de prior y propuesta cuando el IoU supera 0,15, y envio a revision o descarte cuando el rango de grises del fotograma es inferior a 25 o el del candidato inferior a 10.

## Capacidades

- Deteccion de objetos en imagenes infrarrojas en vistas de camara fijas, devolviendo cajas `xyxy` ordenadas por puntuacion.
- Localizacion de regiones compatibles con penachos de gas segun cajas derivadas de anotaciones fuente.
- Adaptacion a camara especifica mediante 12 fotogramas de calibracion con 70 cajas en total.
- Ejecucion offline mediante un unico script (`infer.py`) para la ruta del detector.
- Ruta de inferencia con comprobaciones de imagen y correccion de posicion de caja mediante un script adicional (`guarded.py`) que requiere imagen de referencia y rectangulos fuente con formato `[x, y, width, height]`.
- Registro de imagen entre referencia y fotograma actual mediante correlacion cruzada normalizada pasa-alta sobre recorte central.
- Gestion de entradas corruptas: rechazo de los nueve controles en blanco sinteticos (tres vistas por niveles de gris 0, 127 y 255), incluso cuando se les suministra una caja simulada de alta confianza.
- No se dispone de informacion sobre soporte multilingue, tool calling, agentes, modo de razonamiento, audio u otras modalidades.

## Casos de uso

- Diagnostico offline de camaras infrarrojas en planta industrial: permite comparar las detecciones del modelo con las anotaciones fuente en 247 fotogramas posteriores y medir precision y recall con umbrales fijos, lo que sirve para decidir si conviene reentrenar o recalibrar una vista concreta.
- Revision humana asistida de penachos en grabaciones de turno: el script `guarded.py` entrega cajas corregidas por registro y marca como `review` los fotogramas con rango de grises bajo, de modo que el operador inspecciona solo los casos dudosos.
- Control de calidad de pipelines de etiquetado: el comparador de metodos (detector original, copiar ultimas etiquetas, adaptacion, transferencia tras alineamiento y sus combinaciones) permite auditar que metodo produce menos detecciones sin respaldo visual.
- Validacion de camaras recien instaladas: con 12 fotogramas de calibracion y sus cajas fuente se mide si la vista mantiene capacidad de localizacion en los fotogramas posteriores al punto medio del video.
- Filtrado de entradas corruptas en produccion: los umbrales de rango de grises (inferior a 25 en el fotograma, inferior a 10 en el candidato) permiten descartar frames negros o casi uniformes antes de ejecutar un modelo mayor.
- Investigacion en adaptacion de dominio con pocas etiquetas: el diseno documentado (70 cajas en 12 fotogramas de calibracion frente a 247 fotogramas de evaluacion) sirve como plantilla experimental reproducible para estudiar el comportamiento de priors temporales.
- Deteccion de regiones pequenas en vista de valvula: las cajas de referencia con area inferior a 1.024 pixeles nativos cuadrados se benefician de la adaptacion, que pasa de 0 a 136 aciertos en esa categoria (todas las 380 cajas pequenas provienen de una sola vista de valvula).

## Benchmarks y rendimiento

Resultados de la model card. Todas las filas usan los mismos 247 fotogramas posteriores y 675 cajas, con umbral de puntuacion mayor o igual a 0,50, emparejamiento greedy uno a uno con IoU mayor o igual a 0,50.

| Metodo | Aciertos | Sin emparejar | Aciertos pequenos | Precision | Recall |
|---|---:|---:|---:|---:|---:|
| Detector original | 2 | 219 | 0 | 0,91% | 0,30% |
| Copiar ultimas etiquetas | 274 | 414 | 138 | 39,83% | 40,59% |
| Detector adaptado | 238 | 151 | 136 | 61,18% | 35,26% |
| Transferencia tras alineamiento | 388 | 300 | 222 | 56,40% | 57,48% |
| Transferencia + detector, sin filtrar | 392 | 296 | 217 | 56,98% | 58,07% |
| Mediana de pistas alineadas | 294 | 176 | 187 | 62,55% | 43,56% |
| Mediana + detector | 283 | 189 | 174 | 59,96% | 41,93% |
| Detector con comprobaciones de imagen | 248 | 141 | 150 | 63,75% | 36,74% |

Desglose del metodo con comprobaciones de imagen: 248 referencias emparejadas y 427 perdidas; dos fotogramas completos quedaron diferidos y permanecen en el denominador. Por vista: valvulas cerradas 154/391, segunda vista de valvula 23/207 y secuencia nocturna 71/77. Los fotogramas casi negros tenian rangos de fotograma completo de 21 y 1 niveles de gris, y rangos de caja de 5 y 0.

Analisis de fallos: la combinacion sin filtrar emite priors de camara sin soporte en exactamente 0,50 y devolvio 24 cajas en nueve imagenes planas (tres vistas por niveles 0, 127 y 255); el detector adaptado por si solo produjo cero cajas por encima del umbral. El baseline de copiar la ultima etiqueta empareja las 77 anotaciones posteriores de la secuencia nocturna, y una de esas cajas contiene un unico nivel de gris. Los valores AP50 disponibles en `comparison.json` usan salidas ordenadas y 101 puntos de recall, pero los empates de puntuacion hacen el ranking sensible al orden; la model card recomienda comparar primero los recuentos a umbral fijo. Las puntuaciones de candidatos no estan calibradas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 18.979.029 parametros y pesos de 0,1 GB en el repositorio, la huella en memoria es pequena, pero no se especifica el pico de VRAM incluyendo buffers de la imagen y del pipeline de torchvision.
- GPU recomendadas: no disponibles; no se indica ninguna GPU concreta en la model card.
- Cabida en GPU de consumo: no verificada. El tamano del checkpoint (0,1 GB) sugiere que cualquier GPU de consumo con CUDA de capacidad suficiente puede almacenar los pesos, pero la informacion disponible no confirma el consumo total ni la compatibilidad con hardware concreto.
- Opciones de despliegue: inferencia local con los scripts `infer.py` y `guarded.py` tras instalar `requirements.txt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision de este tipo; el despliegue previsto es directo con torchvision y PyTorch.
- Latencia y throughput: no disponibles.
- Reproduccion: `python infer.py clean.png` devuelve cajas `xyxy` ordenadas; para prueba calibrada, `python guarded.py reference.png current.png '[[10,20,30,40]]'` con cajas `[x, y, width, height]` reales del ultimo fotograma de calibracion de la misma vista, usando las dimensiones originales de la imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| dardan-robotics/plume-camera-adapted | 18.979.029 | Deteccion de objetos en infrarrojos; ajuste a camara fija | CC BY 4.0 | Hugging Face, 0 descargas, 0 likes en el momento de la consulta |
| dardan-robotics/plume-multiscale-research | no disponible | Checkpoint padre; deteccion multi-escala en el benchmark temporal | no disponible | Hugging Face |
| Detector no adaptado (ruta `infer.py` original del padre) | no disponible | Deteccion de penachos en la vista original | no disponible | Reproducible desde la benchmark |

No se han identificado en la informacion proporcionada otros modelos comparables de la misma categoria o tamano.

## Limitaciones y advertencias

- Diagnostico offline: el modelo fue desarrollado y evaluado sobre tres vistas de camara familiares dentro de una misma organizacion; no hay ninguna afirmacion de generalizacion a otras instalaciones.
- No usar la salida para autorizar viajes, activar alarmas de fuga ni inferir ausencia de gas. Las referencias son poligonos derivados de la fuente convertidos a cajas ajustadas, sin medicion independiente de gas, sin campana de cero emisiones verificada y sin validacion de campo independiente.
- Riesgo de confiar en una ubicacion recordada: copiar la ultima etiqueta empareja las 77 anotaciones posteriores de la secuencia nocturna, y una de esas cajas tiene un unico nivel de gris, por lo que un emparejamiento de caja puede premiar memoria posicional sin detalle visible del penacho.
- Las detecciones sin emparejar pueden corresponder a regiones no anotadas; es decir, los conteos de precision pueden subestimar el rendimiento real.
- Umbrales exploratorios definidos tras examinar el material: los limites de rango de grises (25 en fotograma, 10 en candidato) se fijaron a posteriori, y las puntuaciones de candidatos no estan calibradas.
- El corte por defecto de 0,50 incluye cajas solo-prior en las dos combinaciones sin filtrar.
- Sesgos de evaluacion: los escenarios de test del modelo padre se inspeccionaron antes del experimento y se probaron varios metodos sobre los fotogramas posteriores; conviene excluir estos identificadores de cualquier evaluacion independiente de los pesos.
- Controles sinteticos: los nueve fotogramas en blanco se rechazaron, pero la model card advierte que esto prueba el manejo de entradas corruptas y no ofrece estimacion de falsos positivos por hora.
- Cajas pequenas: las 380 cajas de referencia pequenas (area inferior a 1.024 pixeles nativos cuadrados) provienen de una sola vista de valvula, por lo que el rendimiento en objetos pequenos no esta distribuido entre vistas.
- Descriptores de etiquetas como `infrared` y `camera-calibration` implican condiciones de captura especificas; no hay informacion sobre rendimiento en espectro visible ni en otras condiciones de iluminacion.
- Licencia CC BY 4.0: requiere atribucion a Dardan Robotics, Inc. para los splits de calibracion, benchmark, herramientas, resultados derivados y entrenamiento, y conservar la atribucion fuente en `LICENSE.md` y los terminos de `UPSTREAM-LICENSE.txt`. Los derechos del video subyacente permanecen con sus titulares y los fotogramas fuente no se redistribuyen.
- Datos de telemetria del Hub en el momento de la consulta: 0 descargas y 0 likes, por lo que existe validacion externa practicamente nula.
- La model card esta en ingles; la informacion sobre arquitectura interna, idiomas y cuantizacion es escasa, por lo que conviene revisar `infer.py`, `guarded.py` y `registration.py` antes de integrarlo en cualquier pipeline critico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dardan-robotics/plume-camera-adapted
- Dataset de benchmark y calibracion: https://huggingface.co/datasets/dardan-robotics/plume-camera-calibration
- Checkpoint padre: https://huggingface.co/dardan-robotics/plume-multiscale-research
- Anotaciones del modelo padre: https://huggingface.co/datasets/dardan-robotics/plume-temporal-masks
- Terminos y licencia del modelo: `LICENSE.md` (en el repositorio del modelo)
- Terminos upstream: `UPSTREAM-LICENSE.txt` (en el repositorio del modelo)
- Scripts de reproduccion: `infer.py`, `guarded.py`, `registration.py` y `requirements.txt` (en el repositorio del modelo)
