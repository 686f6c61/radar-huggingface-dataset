# Antinet/few-shot-inspector

## Resumen

Few-shot inspector es un detector de anomalías visuales «zero-training» publicado por el usuario Antinet. No es un modelo de pesos propio: el repositorio contiene código, configuraciones y resultados que orquestan el modelo preentrenado facebook/dinov2-base (descargado en el primer uso) para localizar defectos en fotografías de piezas industriales a partir de unas 10 imágenes de piezas correctas y sin ninguna imagen de defecto.

La propuesta combina dos ideas publicadas: la comparación de parches por vecino más cercano de AnomalyDINO y el modelado por subespacio PCA de SubspaceAD. El resultado es una puntuación por píxel y por imagen que permite señalar zonas sospechosas sobre la fotografía original, con un umbral ajustable mediante un margen estadístico calculado solo a partir de las imágenes buenas.

Es relevante porque demuestra que un flujo de inspección de calidad se puede montar sin entrenamiento, sin anotaciones de defectos y con hardware modesto (alrededor de 1 segundo por imagen en un Apple M4 en modo de bajo consumo). Su estado es experimental y el propio autor advierte de que sirve para señalar piezas sospechosas a una persona, no para aceptarlas o rechazarlas de forma autónoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de anomalías sobre característica ViT (DINOv2-base) + vecino más cercano por parche (AnomalyDINO) + PCA de subespacio (SubspaceAD); sin pesos propios entrenados |
| Parametros totales | No disponible para el detector; el backbone facebook/dinov2-base tiene 86 millones de parámetros (dato del modelo base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión); reescalado de imagen a 672 píxeles de lado corto, parches de 14x14 píxeles |
| Tipos de cuantizacion | No disponible (no se publican pesos propios; el backbone se ejecuta en precisión estándar del framework) |
| Idiomas soportados | No disponible (tarea de visión; el CLI no se declara multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible en este repositorio (contiene código, `detector.py`, `check_photos.py`, `results.json` y `example.png`); el backbone se descarga como pesos de facebook/dinov2-base |

## Arquitectura y entrenamiento

El método no entrena nada. DINOv2-base convierte cada cuadrado de 14x14 píxeles de la imagen (reescalada a 672 píxeles de lado corto) en un vector de características, tomando la media de sus capas intermedias. Sobre esos parches se calculan dos puntuaciones complementarias: la distancia al parche más parecido entre todas las imágenes buenas y sus rotaciones de 90, 180 y 270 grados (necesario para piezas orientadas de forma arbitraria), y la parte no explicada por un PCA que modela la variación normal de los parches buenos. Ambas puntuaciones se escalan, se promedian y la imagen recibe como puntuación el percentil más alto (el 1 % de parches con mayor valor).

El umbral de alarma es la media más `margin` desviaciones típicas de las puntuaciones de las propias imágenes buenas, evaluadas cada una contra las demás. El margen por defecto es 1,0. No hay entrenamiento supervisado, ni RLHF/DPO, ni ajuste con imágenes defectuosas; el único «ajuste» es elegir hiperparámetros y el método sobre cuatro productos marcados como «dev» del conjunto VisA.

## Capacidades

- Detección y localización de defectos visuales en modo few-shot: con aproximadamente 10 imágenes de piezas buenas, marca las regiones sospechosas sobre nuevas fotografías.
- Segmentación a nivel de parche (mapa de calor de anomalía), lo que permite señalar dónde está el problema y no solo si existe.
- Invarianza parcial a rotaciones de la pieza (0, 90, 180 y 270 grados) mediante comparación con parches rotados.
- Puntuación por imagen y por píxel, con control de sensibilidad mediante el parámetro `--margin`.
- Generación de informes: una línea por imagen en consola, un `results.csv` y una copia marcada en rojo de cada fotografía.
- No requiere imágenes de defectos ni entrenamiento; el backbone se descarga automáticamente.
- Capacidades de generación de texto, tool calling, agentes o multilingüismo: no disponibles; es un pipeline de visión exclusivamente.

## Casos de uso

- Inspección previa en línea de producción: fotografiar las piezas con cámara y luz fijas, pasar las imágenes por `check_photos.py` y usar las marcas rojas para que un operario revise solo las piezas sospechosas. Adecuado porque no necesita historial de defectos ni entrenamiento.
- Control de calidad en lote pequeño: empresas que fabrican series cortas (alimentos, componentes electrónicos, piezas mecanizadas) pueden calibrar el umbral con 20 a 30 fotos buenas adicionales y empezar a filtrar al instante.
- Revisión de PCB: con puntuaciones de AUROC de imagen entre 93,2 y 99,1 en los cuatro productos de placa del conjunto VisA, sirve como primera pasada para pilotos de revisión visual en placas.
- Auditoría de material a granel: productos como anacardos, macarrones, judías fritas o goma de mascar alcanzan AUROC de imagen de 84,6 a 99,4 en el conjunto de prueba, lo que hace viable una pasada de despistaje antes de la inspección manual.
- Etiquetado asistido para construir un dataset de defectos: las imágenes marcadas permiten a un anotador seleccionar candidatas y, más adelante, entrenar un modelo supervisado propio.
- Prototipado rápido de un sistema de inspección: al ser código Python con las dependencias en `requirements.txt`, permite validar la viabilidad de una tarea de inspección en una tarde antes de invertir en una solución industrial.

## Benchmarks y rendimiento

Resultados medidos por el autor en el conjunto de prueba oficial one-class de VisA (2.162 imágenes), con 10 imágenes normales por producto, media de tres conjuntos aleatorios. Se indica cuáles productos se usaron para elegir el método (dev).

| Producto | AUROC imagen | AUROC píxel | Defectos detectados | Falsas alarmas |
|---|---:|---:|---:|---:|
| candle | 95,8 | 99,5 | 85 % | 10 % |
| capsules (dev) | 98,5 | 99,1 | 86 % | 7 % |
| cashew (dev) | 98,1 | 98,7 | 94 % | 14 % |
| chewinggum | 99,4 | 99,6 | 98 % | 16 % |
| fryum | 96,5 | 96,8 | 89 % | 10 % |
| macaroni1 | 91,4 | 99,8 | 62 % | 7 % |
| macaroni2 (dev) | 84,6 | 99,8 | 37 % | 8 % |
| pcb1 | 95,6 | 99,4 | 81 % | 8 % |
| pcb2 (dev) | 93,2 | 97,8 | 82 % | 14 % |
| pcb3 | 95,5 | 97,8 | 90 % | 13 % |
| pcb4 | 99,1 | 97,5 | 100 % | 13 % |
| pipe_fryum | 95,3 | 99,1 | 86 % | 18 % |
| 8 productos no usados en la selección | 96,1 | 98,7 | 86 % | 12 % |
| Todos (12) | 95,2 | 98,7 | 82 % | 12 % |

Efecto del margen con el umbral calculado solo a partir de las 10 fotos buenas:

| Margen | Defectos detectados, 12 productos | Falsas alarmas, 12 productos |
|---:|---:|---:|
| 0,0 | 96 % | 34 % |
| 0,5 | 90 % | 19 % |
| 1,0 | 82 % | 12 % |
| 1,5 | 74 % | 7 % |
| 2,0 | 66 % | 5 % |

Referencias publicadas con solo 4 imágenes en VisA: 92,6 (AnomalyDINO con un DINOv2 pequeño) y 94,7 (SubspaceAD con el DINOv2-G, mucho mayor). El autor señala que no es una comparación en igualdad de condiciones porque estos métodos usan menos imágenes.

## Requisitos de hardware

- El detector no aporta pesos propios; la huella en memoria corresponde al backbone facebook/dinov2-base (86 millones de parámetros). El repositorio ocupa 0,0 GB.
- VRAM de inferencia: no disponible de forma explícita en la model card; por el tamaño del backbone es una tarea de inferencia con hardware modesto.
- Opciones de despliegue: ejecución directa con `pip install -r requirements.txt` una vez descargado el repositorio (no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al ser un pipeline de visión).
- Rendimiento medido: aproximadamente 1 segundo por imagen en un Apple M4 en modo de bajo consumo. No se midieron dispositivos de borde.
- GPU recomendadas: no disponible (no se publican benchmark de GPU).

## Comparativa con modelos similares

| Modelo | Enfoque | Backbone | Número de imágenes de referencia | Resultado publicado en VisA (AUROC imagen) | Licencia |
|---|---|---|---:|---:|---|
| Few-shot inspector (Antinet) | Vecino más cercano por parche + PCA de subespacio | DINOv2-base | 10 | 95,2 en 12 productos con margen 1,0 | Apache 2.0 |
| AnomalyDINO | Vecino más cercano por parche | DINOv2 pequeño | 4 | 92,6 | No disponible en la información proporcionada |
| SubspaceAD | Modelado por subespacio PCA | DINOv2-G (mucho mayor) | 4 | 94,7 | No disponible en la información proporcionada |

La comparación no es en igualdad de condiciones porque las cifras publicadas usan menos imágenes de referencia. No se dispone de datos adicionales del resto de modelos en la información proporcionada.

## Limitaciones y advertencias

- Estado experimental: solo se ha medido en el conjunto público VisA, no en una línea de producción real. El autor indica que debe usarse para señalar piezas sospechosas, no para aceptar o rechazar.
- El límite de alarma depende de las 10 fotos elegidas: en pipe_fryum las falsas alarmas variaron entre el 4 % y el 40 % entre conjuntos aleatorios. Recomienda validar el límite con 20 a 30 fotos buenas adicionales.
- Los defectos pequeños en piezas colocadas de forma laxa son difíciles: en macaroni2 solo se detecta el 37 % de los defectos con el margen por defecto.
- Los cambios de luz, cámara o fondo pueden notificarse como defecto; este efecto no se ha medido.
- Se debe mantener constante la cámara, la distancia y la iluminación, y las fotos buenas deben mostrar la variación normal de la pieza.
- No contiene pesos: depende de la descarga de facebook/dinov2-base en el primer uso.
- Licencia Apache 2.0 (igual que DINOv2); el conjunto VisA es CC BY 4.0. Aparte de la imagen de ejemplo, no se incluyen imágenes de VisA.
- Riesgo de alucinación del detector: no disponible como tal, pero el falseo se manifiesta como falsas alarmas acotadas por el margen elegido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Antinet/few-shot-inspector
- Modelo base DINOv2-base: https://huggingface.co/facebook/dinov2-base
- DINOv2, Oquab et al. (2023): https://arxiv.org/abs/2304.07193
- AnomalyDINO, Damm et al. (WACV 2025): https://arxiv.org/abs/2405.14529
- SubspaceAD (2026): https://arxiv.org/abs/2602.23013
- SPot-the-Difference / VisA, Zou et al. (ECCV 2022): https://arxiv.org/abs/2207.14315
