# Antinet/few-shot-inspector

## Resumen

Few-shot inspector es una herramienta experimental de detección de anomalías visuales publicada por Antinet en Hugging Face. No es un modelo entrenado propiamente dicho: el repositorio contiene codigo, configuracion y resultados, y en la primera ejecucion descarga sin modificar el modelo base `facebook/dinov2-base`. Su proposito es senalar defectos en fotografias de piezas industriales tras mostrarle apenas unas 10 imagenes de piezas correctas, sin necesidad de entrenamiento ni de ejemplos de defectos.

El metodo combina dos enfoques de deteccion de anomalias few-shot basados en DINOv2: la busqueda del parche mas cercano propuesta por AnomalyDINO y el modelado por subespacios PCA de SubspaceAD. La relevancia actual reside en que permite prototipar inspeccion visual de calidad en entornos con muy pocos datos etiquetados, aunque su estado es experimental y solo se ha evaluado sobre el dataset publico VisA.

La arquitectura subyacente es un ViT de DINOv2-base, que extrae caracteristicas por parche de 14x14 pixeles con una imagen de 672 pixeles de lado corto. El contexto no es aplicable al tratarse de un modelo de vision por parches.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (DINOv2-base) para extraccion de caracteristicas por parche; deteccion de anomalias mediante parche mas cercano y PCA de subespacios |
| Parametros totales | No disponible en la informacion proporcionada (corresponde a DINOv2-base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; procesa imagenes de 672 pixeles de lado corto en parches de 14x14) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | No incluye pesos; descarga `facebook/dinov2-base` en el primer uso |

## Arquitectura y entrenamiento

La herramienta no entrena ningun modelo. Parte de `facebook/dinov2-base`, que convierte cada cuadrado de 14x14 pixeles de la imagen (con 672 pixeles de lado corto) en un vector de caracteristicas calculado como la media de sus capas intermedias. Sobre esas caracteristicas se aplican dos puntuaciones complementarias: por un lado, la distancia al parche mas cercano entre todas las imagenes buenas y sus rotaciones de 90, 180 y 270 grados (idea de AnomalyDINO); por otro, un modelo PCA que captura como varian los parches buenos y usa la parte no explicada como puntuacion de anomalia (idea de SubspaceAD).

Ambas puntuaciones se escalan y promedian, y la puntuacion final de la imagen es la del 1% de parches mas alto. El umbral de alarma se calcula como la media mas `margin` desviaciones estandar de las puntuaciones de las imagenes buenas, evaluando cada una contra las demas. El codigo es una implementacion propia de estas ideas y no realiza fine-tuning de DINOv2.

## Capacidades

- Deteccion de defectos en imagenes de piezas industriales a partir de unas 10 fotos de piezas correctas, sin ejemplos de defectos.
- Extraccion de caracteristicas visuales por parche con DINOv2-base (pipeline `image-feature-extraction`).
- Localizacion aproximada del defecto mediante mapa de parches sospechosos y generacion de copias marcadas de cada imagen.
- Salida por linea de comandos con `results/results.csv` y una imagen anotada por cada foto analizada.
- Ajuste de sensibilidad mediante el parametro `--margin` (por defecto 1.0).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas; es una herramienta de vision pura.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Inspeccion visual asistida en linea de produccion: el operador fotografia piezas con camara y luz fijas; la herramienta marca regiones sospechosas para revision humana, sin aceptar ni rechazar automaticamente.
- Control de calidad de componentes electronicos (PCBs): con 10 fotos de placas correctas se pueden senalar pistas o soldaduras anomalas, gracias a los resultados medidos sobre pcb1-pcb4 en VisA.
- Deteccion de defectos en alimentos procesados: aplicable a productos como anacardos, macarrones o chicles, con tasas de deteccion entre el 37% y el 98% segun el producto en VisA.
- Prototipado rapido de sistemas de inspeccion: permite validar la viabilidad de una camara y un montaje de iluminacion antes de invertir en un modelo entrenado especificamente.
- Preetiquetado para revisores humanos: genera copias marcadas que reducen el tiempo de inspeccion manual al dirigir la atencion a las zonas de mayor anomalia.
- Integracion en scripts de control de calidad: la interfaz de linea de comandos (`check_photos.py`) facilita su incorporacion en pipelines internos que generen CSV y evidencias visuales.
- Evaluacion comparativa de metodos few-shot: el repositorio incluye `results.json` con protocolo y hash de datos, util para reproducir y comparar frente a AnomalyDINO o SubspaceAD.

## Benchmarks y rendimiento

Resultados sobre el split de test oficial one-class de VisA (2.162 imagenes), con 10 imagenes normales por producto y media de tres conjuntos aleatorios. El metodo se selecciono sobre los cuatro productos marcados como "dev".

| Producto | AUROC imagen | AUROC pixel | Defectos detectados | Falsas alarmas |
|---|---:|---:|---:|---:|
| candle | 95.8 | 99.5 | 85% | 10% |
| capsules (dev) | 98.5 | 99.1 | 86% | 7% |
| cashew (dev) | 98.1 | 98.7 | 94% | 14% |
| chewinggum | 99.4 | 99.6 | 98% | 16% |
| fryum | 96.5 | 96.8 | 89% | 10% |
| macaroni1 | 91.4 | 99.8 | 62% | 7% |
| macaroni2 (dev) | 84.6 | 99.8 | 37% | 8% |
| pcb1 | 95.6 | 99.4 | 81% | 8% |
| pcb2 (dev) | 93.2 | 97.8 | 82% | 14% |
| pcb3 | 95.5 | 97.8 | 90% | 13% |
| pcb4 | 99.1 | 97.5 | 100% | 13% |
| pipe_fryum | 95.3 | 99.1 | 86% | 18% |
| 8 productos no usados para elegir | 96.1 | 98.7 | 86% | 12% |
| Todos los 12 | 95.2 | 98.7 | 82% | 12% |

Efecto del margen sobre los 12 productos:

| Margin | Defectos detectados | Falsas alarmas |
|---:|---:|---:|
| 0.0 | 96% | 34% |
| 0.5 | 90% | 19% |
| 1.0 | 82% | 12% |
| 1.5 | 74% | 7% |
| 2.0 | 66% | 5% |

Referencias publicadas con 4 imagenes en VisA: 92.6 (AnomalyDINO con un DINOv2 pequeno) y 94.7 (SubspaceAD con el mucho mayor DINOv2-G). Segun la model card, no es una comparacion equivalente al usar menos imagenes.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al usar DINOv2-base como extractor, la inferencia es ligera y no requiere entrenamiento.
- GPU recomendadas: no disponibles en la informacion proporcionada; la model card solo reporta tiempos en Apple M4.
- Cabe en GPU de consumo: no disponible de forma explicita; el tamano de DINOv2-base es compatible con GPUs de consumo, pero no se confirma en la documentacion.
- Opciones de despliegue: ejecucion local mediante Python con `requirements.txt` y `check_photos.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM).
- Latencia: aproximadamente 1 segundo por foto en un Apple M4 en modo de bajo consumo; no se midieron dispositivos edge.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | 4-imagenes VIS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Few-shot inspector (Antinet) | Base DINOv2-base, no disponible | Parche mas cercano + PCA subespacios | 95.2 (10 imagenes) | Apache 2.0 | Hugging Face (codigo, sin pesos) |
| AnomalyDINO | DINOv2 pequeno | Parche mas cercano | 92.6 | No disponible en la documentacion | Paper arXiv:2405.14529 |
| SubspaceAD | DINOv2-G | Modelado por subespacios | 94.7 | No disponible en la documentacion | Paper arXiv:2602.23013 |

La comparativa no es equivalente: Few-shot inspector usa 10 imagenes por producto, mientras que las referencias publicadas usan 4.

## Limitaciones y advertencias

- Estado experimental: solo se ha medido en el dataset publico VisA, no en una linea de produccion real. Sirve para senalar piezas sospechosas a una persona, no para aceptar o rechazar automaticamente.
- El umbral de alarma depende de las 10 fotos elegidas; en pipe_fryum las falsas alarmas variaron entre el 4% y el 40% segun el conjunto aleatorio. Se recomienda validar el umbral con 20 a 30 fotos buenas adicionales.
- Los defectos pequenos en piezas colocadas de forma holgada son dificiles de detectar; en macaroni2 solo se encuentra el 37% al margen por defecto.
- Un cambio de luz, camara o fondo puede reportarse como defecto; este efecto no se ha medido.
- Requiere mantener camara, distancia e iluminacion constantes entre todas las fotos.
- No incluye pesos en el repositorio: depende de la descarga de `facebook/dinov2-base`.
- Licencia Apache 2.0 para el codigo, compatible con uso comercial, pero el estado experimental y la falta de validacion industrial desaconsejan su uso como unico criterio de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/Antinet/few-shot-inspector
- Modelo base: https://huggingface.co/facebook/dinov2-base
- DINOv2 (Oquab et al., 2023): https://arxiv.org/abs/2304.07193
- AnomalyDINO (Damm et al., WACV 2025): https://arxiv.org/abs/2405.14529
- SubspaceAD (2026): https://arxiv.org/abs/2602.23013
- VisA / SPot-the-Difference (Zou et al., ECCV 2022): https://arxiv.org/abs/2207.14315
