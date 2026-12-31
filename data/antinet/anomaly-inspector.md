# Antinet/anomaly-inspector

## Resumen

Anomaly inspector es un modelo de deteccion de anomalias visuales y segmentacion de defectos desarrollado por Antinet. Se basa en un codificador DINOv2 congelado (`timm/vit_base_patch14_reg4_dinov2.lvd142m`) y un decodificador entrenado con el metodo Dinomaly, que reconstruye la descripcion de cada parche de la imagen para localizar regiones anomalas. El modelo se entrena exclusivamente con imagenes de productos correctos (aprendizaje de una sola clase) y nunca ve defectos durante el entrenamiento.

El modelo tiene 61.390.848 parametros y un tamano de repositorio de 0,1 GB. Su proposito es señalar visualmente las zonas sospechosas de una fotografia industrial para que una persona las revise, no aceptar o rechazar piezas de forma autonoma. Segun la model card, alcanza un AUROC de imagen de 98,7 y un AUROC de pixel de 98,8 en el conjunto de test oficial de VisA (2.162 fotos de 12 productos), con una tasa de falsas alarmas del 3,0 % cuando se detecta el 90 % de los defectos.

Es relevante ahora porque ofrece una alternativa entrenada frente al enfoque few-shot del mismo autor (few-shot inspector), reduciendo las falsas alarmas del 10,6 % al 2,6 % en 8 productos cuando se detecta el 90 % de los defectos, a cambio de necesitar cientos de fotos buenas por producto y aproximadamente 4 horas de entrenamiento en una T4. El estado del proyecto es experimental y solo se ha medido en el dataset publico VisA, no en una linea de produccion real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT (DINOv2 congelado como codificador) con decodificador Dinomaly para reconstruccion de caracteristicas |
| Parametros totales | 61.390.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; procesa parches de 14x14 px, entrenado a 392x392 px y evaluado en el centro del 87,5 % de la imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el metodo Dinomaly: un codificador DINOv2 congelado (`vit_base_patch14_reg4_dinov2.lvd142m`, pesos sin modificar de 346 MB descargados en el primer uso) describe cada cuadrado de 14x14 pixeles de la imagen. Un decodificador pequeno, que es la unica parte entrenada, intenta reconstruir esa descripcion; como solo ha visto productos correctos, reconstruye mal las zonas con defectos. El mapa de anomalias es la diferencia entre la descripcion reconstruida y la original, y la puntuacion de la imagen es la media del 1 % mas alto de ese mapa. Respecto a Dinomaly2, el modelo resta el resumen de toda la imagen a cada cuadrado. Con pesos iguales, el código reproduce las puntuaciones de Dinomaly de anomalib 2.9.1 salvo por redondeo.

El entrenamiento utilizo 7.795 fotos correctas de doce productos y 8.250 pasos con 16 fotos por paso, con optimizador StableAdamW y resolucion de 392x392 pixeles en una GPU T4 gratuita de Kaggle. El autor original emplea 10.000 pasos; aqui se recortaron para ajustarse a las horas gratuitas. Una de cada diez fotos correctas se reservo para fijar el umbral de alarma (el valor por debajo del cual queda el 95 % de las fotos buenas no usadas en entrenamiento).

## Capacidades

- Deteccion de anomalias de una sola clase: identifica defectos sin haber visto ninguno durante el entrenamiento.
- Segmentacion de defectos a nivel de pixel: genera un mapa que marca donde parece haber una anomalia.
- Puntuacion por imagen: calcula la media del 1 % mas alto del mapa de anomalias.
- Generacion de copias anotadas de cada foto con las zonas marcadas en rojo y un CSV de resultados por imagen.
- Entrenamiento con productos nuevos: permite reentrenar el decodificador con fotos buenas de un producto propio (por ejemplo, botellas) mediante los comandos `dinomaly.py prepare` y `dinomaly.py train`.
- Funciona con los doce productos de VisA: candle, capsules, cashew, chewinggum, fryum, macaroni1, macaroni2, pcb1, pcb2, pcb3, pcb4 y pipe_fryum.
- No soporta generacion de texto, tool calling ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Inspeccion visual asistida en linea de produccion: el modelo procesa cada foto de la pieza y señala las zonas sospechosas para revision humana; con 98,7 de AUROC de imagen y 3,0 % de falsas alarmas al 90 % de deteccion en VisA, es adecuado como filtro previo a un operador. En la model card se advierte de que no debe usarse para aceptar o rechazar piezas de forma autonoma.
- Control de calidad de PCB: los cuatro productos de circuited impreso de VisA (pcb1 a pcb4) obtienen AUROCs de imagen entre 97,4 y 99,6, por lo que el modelo sirve para localizar soldaduras o pistas defectuosas.
- Entrenamiento por producto: para una nueva referencia basta con reunir cientos de fotos buenas (el autor uso entre 405 y 815 por producto), entrenar el decodificador con `dinomaly.py train --recentre --steps 8000` y calibrar el umbral con 20 o mas fotos buenas adicionales.
- Pre-revision de lotes con camara fija: si se mantienen camara, distancia e iluminacion, el modelo marca las zonas anomalas y genera copias anotadas para que un operador las valide; la latencia es de unos 0,13 segundos por foto en un Apple M4.
- Analisis exploratorio de datos de inspeccion: los mapas de anomalias permiten priorizar que imagenes revisar manualmente y construir un conjunto de casos dudosos.
- Prototipado de sistemas de vision: el repositorio incluye `check_photos.py` y `dinomaly.py`, de modo que un equipo puede integrar el flujo en un script propio o compararlo con anomalib 2.9.1.

## Benchmarks y rendimiento

Resultados en el conjunto de test oficial de una clase de VisA (2.162 fotos). La eleccion entre dos versiones del modelo se hizo con los productos marcados "dev"; el resto se midio una sola vez.

| Producto | AUROC imagen | AUROC pixel | Falsas alarmas al 90 % detectado | Detectado en el umbral | Falsas alarmas en el umbral |
|---|---:|---:|---:|---:|---:|
| candle | 98,6 | 99,6 | 3,0 % | 94 % | 8 % |
| capsules (dev) | 98,8 | 99,7 | 3,3 % | 93 % | 5 % |
| cashew (dev) | 98,3 | 98,5 | 2,0 % | 93 % | 6 % |
| chewinggum | 99,7 | 99,7 | 0,0 % | 97 % | 0 % |
| fryum | 99,2 | 96,2 | 0,0 % | 94 % | 2 % |
| macaroni1 | 98,8 | 99,8 | 3,0 % | 93 % | 4 % |
| macaroni2 (dev) | 98,0 | 99,8 | 7,0 % | 90 % | 7 % |
| pcb1 | 98,4 | 99,4 | 5,0 % | 97 % | 11 % |
| pcb2 (dev) | 98,0 | 97,7 | 3,0 % | 95 % | 9 % |
| pcb3 | 97,4 | 97,9 | 6,9 % | 93 % | 8 % |
| pcb4 | 99,6 | 98,7 | 1,0 % | 99 % | 4 % |
| pipe_fryum | 99,6 | 98,9 | 2,0 % | 100 % | 20 % |
| **8 productos no usados para elegir** | 98,9 | 98,8 | 2,6 % | 96 % | 7 % |
| **Los 12 productos** | 98,7 | 98,8 | 3,0 % | 95 % | 7 % |

Comparado con el few-shot inspector del mismo autor en las mismas fotos de los ocho productos, el AUROC de imagen sube de 96,1 a 98,9 (con remuestreo de 300 veces, la ganancia esta entre 2,2 y 3,6 puntos). El autor advierte de que ambos metodos no vieron el mismo numero de fotos buenas, por lo que la comparacion mezcla el efecto de mas fotos y el del entrenamiento.

## Requisitos de hardware

- El repositorio ocupa 0,1 GB y los pesos DINOv2 congelados 346 MB, descargados en el primer uso.
- Entrenamiento: unas 4 horas en una GPU NVIDIA T4 (el autor lo ejecuto en una T4 gratuita de Kaggle).
- Inferencia medida: aproximadamente 0,13 segundos por foto en un Apple M4.
- GPU recomendadas, opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) y VRAM estimada para inferencia: no disponibles; la model card solo menciona un script de linea de comandos con `huggingface_hub`, y los dispositivos de borde no se midieron.

## Comparativa con modelos similares

| Modelo | Fotos buenas necesarias | Entrenamiento | Falsas alarmas al 90 % detectado (8 productos) | AUROC imagen (8 productos) | Licencia |
|---|---|---:|---:|---:|---|
| Antinet/anomaly-inspector | cientos (405 a 815 por producto) | ~4 h en una T4 para los 12 productos | 2,6 % | 98,9 | Apache 2.0 |
| Antinet/few-shot-inspector | unas 10 | ninguno | 10,6 % | 96,1 | no disponible |

No se dispone de comparacion con otros modelos de deteccion de anomalias en la informacion proporcionada.

## Limitaciones y advertencias

- El umbral de alarma no encaja en todos los productos: en pipe_fryum provoca alarma en el 20 % de los productos buenos, aunque las puntuaciones separan bien buenos y defectuosos. Hay que verificar el umbral con fotos buenas de la propia linea.
- Se pierden las marcas muy tenues (la ultima fila de la imagen de ejemplo muestra el fallo mas claro).
- Indica donde algo parece inusual, no que tipo de defecto es.
- Un cambio de luz, camara o fondo puede reportarse como defecto; este efecto no se midio.
- El modelo no conoce productos con los que no se ha entrenado: cada producto nuevo requiere un entrenamiento nuevo.
- Las camaras, la distancia y la luz deben mantenerse constantes; el modelo solo examina el centro del 87,5 % del ancho y del alto, de modo que la pieza no debe tocar el borde.
- Los comandos de entrenamiento con productos propios solo se probaron para verificar que se ejecutan; no se midio la calidad en productos fuera de VisA.
- Estado experimental: medido solo en VisA, no en una linea de produccion real.
- El entrenamiento se recorto a 8.250 pasos frente a los 10.000 del autor original.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la procedencia de las imagenes de entrenamiento y los datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Antinet/anomaly-inspector
- Modelo few-shot del mismo autor: https://huggingface.co/Antinet/few-shot-inspector
- Modelo base DINOv2 (timm): https://huggingface.co/timm/vit_base_patch14_reg4_dinov2.lvd142m
- Paper arXiv 2405.14325: https://arxiv.org/abs/2405.14325
- Paper arXiv 2510.17611: https://arxiv.org/abs/2510.17611
- Paper arXiv 2304.07193: https://arxiv.org/abs/2304.07193
- Paper arXiv 2207.14315: https://arxiv.org/abs/2207.14315
