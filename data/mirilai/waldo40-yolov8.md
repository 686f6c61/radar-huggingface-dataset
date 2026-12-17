# MirilAI/WALDO40-YOLOv8

## Resumen

WALDO40-YOLOv8 es un conjunto de detectores de objetos basados en la arquitectura YOLOv8 P2, entrenados a 640 px sobre el dataset WALDO 4.0 con etiquetas depuradas. Lo publica MirilAI y su dominio de aplicación es la imagen aérea (detección de vehículos, personas, embarcaciones y estructuras en escenas vistas desde arriba). El repositorio reúne ocho checkpoints: cuatro escalas (N, S, M y L), cada una en dos variantes de entrenamiento, Standard y Obnubilated.

La variante Obnubilated sustituye el aumento de color convencional por una pila de aumentos basada en reiluminación geométricamente coherente, niebla con profundidad variable y degradaciones de cámara e imagen, aplicada sobre la mitad de las entradas de entrenamiento. La escala L en variante Obnubilated alcanza 0,5529 de mAP50-95 y 0,7800 de mAP50 en la partición de validación limpia de WALDO 4.0, la mejor cifra del conjunto.

El modelo es relevante porque ofrece una familia completa y directamente comparable de detectores aéreos con licencia MIT, desde una variante N de despliegue en borde hasta una L de máxima precisión, y porque documenta de forma explícita las condiciones de medición de sus métricas (una semilla determinista, validación limpia, sin partición de test reclamada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 P2 (detector de objetos de una etapa, cabeza P2 para objetos pequeños) |
| Parametros totales | No disponible (cuatro escalas: N, S, M y L) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión) |
| Resolucion de entrada | 640 px (entrenamiento); 672 px rectangular por defecto en Ultralytics |
| Tipos de cuantizacion | No disponible (checkpoints en PyTorch `.pt`; la cuantizacion depende del runtime de despliegue) |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (checkpoints Ultralytics) |
| Tamano del repositorio | 0,4 GB |
| Pipeline | object-detection |
| Variantes | Standard y Obnubilated para cada escala N, S, M y L |

## Arquitectura y entrenamiento

Se trata de detectores YOLOv8 con cabeza P2, lo que añade una escala de detección adicional sobre el mapa de características de mayor resolución y mejora la localización de objetos pequeños, un requisito habitual en imagen aérea. El entrenamiento se realiza a 640 px sobre el dataset WALDO 4.0 con etiquetas limpias y un contrato de clases común con las generaciones anteriores (WALDOv3.0) y con la línea YOLOv26 de WALDO 4.1.

La diferencia entre las dos variantes está en la pila de aumentos. Standard emplea el aumento de color convencional. Obnubilated lo reemplaza por reiluminación aleatoria geométricamente coherente, niebla con variación de profundidad y degradaciones de cámara e imagen, muestreada en la mitad de las entradas de entrenamiento, manteniendo las transformaciones espaciales ordinarias. El objetivo es mejorar la robustez ante condiciones de iluminación y visibilidad degradadas típicas de capturas aéreas reales. Los resultados publicados proceden del mejor checkpoint de una semilla determinista sobre una partición de validación limpia; el dataset congelado declara solo particiones de entrenamiento y validación, sin resultados de test.

## Capacidades

- Detección de objetos en imagen aérea a 640 px con cajas delimitadoras y clases del contrato WALDO 4.0 (vehículos ligeros, personas, embarcaciones, estructuras y similares).
- Localización de objetos pequeños gracias a la cabeza P2.
- Robustez ante degradaciones de iluminación, niebla y calidad de imagen en la variante Obnubilated.
- Cuatro escalas de precisión y coste computacional intercambiables (N, S, M, L).
- Salida compatible con el ecosistema Ultralytics (inferencia, validación y exportación a formatos de despliegue).
- No dispone de generación de texto, razonamiento, código, tool calling, capacidades de agente ni soporte multilingüe: es exclusivamente un modelo de visión.

## Casos de uso

- Inventario de vehículos en aparcamientos y vías: la variante L detecta hasta 93 cajas en una imagen de aparcamiento de la galería; sirve para conteo y ocupación en estudios de movilidad a partir de ortofotos o capturas de dron.
- Monitorización de infraestructuras industriales: detección de camiones y remolques en patios logísticos (30 cajas en el ejemplo de la galería) para control de flota y ocupación de explanadas.
- Vigilancia de zonas portuarias: detección de embarcaciones (22 cajas en el ejemplo de puerto) para seguimiento de atraques y ocupación de dársenas con imágenes satelitales o aéreas.
- Análisis urbanístico y catastral: conteo de viviendas y estructuras en polígonos residenciales (141 cajas en el ejemplo de urbanización) para planificación y actualización de cartografía.
- Detección de personas en escenas aéreas: las cajas de persona se muestran en rojo en la galería; útil en gestión de aglomeraciones, seguridad de eventos o búsqueda y rescate con dron.
- Despliegue en borde con la variante N: con 0,4425 de mAP50-95 y 0,6520 de mAP50, es la opción para plataformas con recursos limitados donde prima la velocidad sobre la precisión.
- Procesado por lotes de ortofotos en servidor con la variante L: 0,5529 de mAP50-95 para pipelines de teledetección donde el coste por imagen es aceptable.
- Escenarios de baja visibilidad con la variante Obnubilated: entrenada con niebla y degradaciones, es la elección cuando las capturas provienen de condiciones atmosféricas adversas o cámaras de baja calidad.

## Benchmarks y rendimiento

Métricas de validación limpia de WALDO 4.0 (mejor checkpoint, una semilla determinista):

| Escala | Variante | mAP50-95 | mAP50 |
|---|---|---:|---:|
| N | Standard | 0,4425 | 0,6520 |
| N | Obnubilated | 0,4377 | 0,6501 |
| S | Standard | 0,4978 | 0,7191 |
| S | Obnubilated | 0,5002 | 0,7225 |
| M | Standard | 0,5312 | 0,7525 |
| M | Obnubilated | 0,5451 | 0,7684 |
| L | Standard | 0,5438 | 0,7677 |
| L | Obnubilated | 0,5529 | 0,7800 |

Comparación entre generaciones (mAP50-95):

| Escala | WALDOv3.0 P2 (val nativa) | WALDO 4.0 YOLOv8 Standard | WALDO 4.0 YOLOv8 Obnubilated | WALDO 4.1 YOLOv26 Obnubilated |
|---|---:|---:|---:|---:|
| N | 0,3865 | 0,4425 | 0,4377 | 0,4366 |
| S | No disponible | 0,4978 | 0,5002 | 0,4817 |
| M | 0,5161 | 0,5312 | 0,5451 | 0,5186 |
| L | 0,5385 | 0,5438 | 0,5529 | 0,5181 |

Advertencias del autor sobre estas cifras: los valores de WALDOv3.0 se midieron sobre su validación original, no sobre la partición limpia de WALDO 4.0, por lo que no deben restarse como mejora controlada; las cifras de YOLOv26 provienen de la validación propia de cada checkpoint en el repositorio WALDO 4.1; y la entrada rectangular por defecto de 672 px de Ultralytics desplaza los valores de YOLOv8 entre 0,005 y 0,01 respecto a la tabla del repositorio de WALDO 4.1.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia de escala, el repositorio completo ocupa 0,4 GB, por lo que cada checkpoint individual es de decenas de megabytes.
- GPU recomendadas: no disponibles en la información proporcionada. El autor cita A100, FP16 y batch 32 como condiciones de medida de la comparativa de velocidad de WALDO 4.1, no de este repositorio.
- GPU de consumo: no disponible. Con escalas N y S y checkpoints de decenas de megabytes, el despliegue en GPU de consumo es plausible, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: inferencia y exportación mediante el ecosistema Ultralytics (PyTorch, ONNX, TensorRT y similares según el runtime); no se documentan integraciones específicas con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: no disponibles para este repositorio. El autor indica que WALDO 4.1 YOLOv26 es más rápido que la generación anterior en todas las escalas y que no requiere paso de NMS, sin cifras concretas para WALDO40-YOLOv8.

## Comparativa con modelos similares

| Modelo | Escalas | Resolucion | mAP50-95 (L) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WALDO40-YOLOv8 (este) | N, S, M, L (Standard y Obnubilated) | 640 px | 0,5529 (Obnubilated) | MIT | Hugging Face, 8 checkpoints |
| WALDOv3.0 YOLOv8 P2 | N, M, L (sin S) | 640 px | 0,5385 (val nativa) | No disponible en la información | Hugging Face (StephanST/WALDO30) |
| WALDO 4.1 YOLOv26 | N, S, M, L (solo Obnubilated) | 640 px | 0,5181 | No disponible en la información | Hugging Face (MirilAI/WALDO41-YOLOv26) |

La comparación con WALDOv3.0 y WALDO 4.1 está tomada de la propia model card y no constituye una comparación controlada: las particiones de validación difieren entre WALDOv3.0 y WALDO 4.0, y las métricas de YOLOv26 se midieron con otro evaluador. No se dispone de datos de modelos externos (por ejemplo, detectores genéricos de Ultralytics o modelos de detección aérea de terceros) en la información proporcionada.

## Limitaciones y advertencias

- Las métricas publicadas provienen de una única semilla determinista y de una partición de validación limpia; el autor las califica explícitamente como resultados de ingeniería, no como una afirmación científica multi-semilla.
- No hay resultados sobre partición de test: el dataset congelado solo declara entrenamiento y validación.
- Las cifras de WALDOv3.0 no son comparables directamente con las de WALDO 4.0 porque cambiaron la composición del dataset y la partición; el autor retiró unas cifras previas de WALDOv3.0 sobre WALDO 4.0 pendientes de investigación.
- La entrada rectangular por defecto de 672 px de Ultralytics introduce diferencias de 0,005 a 0,01 en mAP respecto a las cifras de la model card, que usan 640 px.
- El modelo está especializado en imagen aérea y en el contrato de clases de WALDO 4.0; su rendimiento fuera de ese dominio (imagen terrestre, otras clases) no está documentado.
- No hay información sobre sesgos del dataset, riesgo de alucinación (no aplica en el sentido generativo, pero sí falsos positivos y falsos negativos en detección) ni sobre el equilibrio de clases.
- La licencia MIT permite uso comercial sin restricciones declaradas, pero no se documentan términos adicionales del dataset WALDO 4.0 ni de los pesos de Ultralytics que puedan afectar al despliegue.
- No se documentan requisitos de hardware, latencias ni throughput para este repositorio concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MirilAI/WALDO40-YOLOv8
- WALDO 4.1 YOLOv26 (generación siguiente): https://huggingface.co/MirilAI/WALDO41-YOLOv26
- WALDOv3.0 (generación anterior): https://huggingface.co/StephanST/WALDO30
- Galería de ejemplos: https://huggingface.co/MirilAI/WALDO40-YOLOv8/resolve/main/assets/gallery/l/01.jpg (y siguientes en `assets/gallery/`)
- Animaciones comparativas de escalas: https://huggingface.co/MirilAI/WALDO40-YOLOv8/resolve/main/assets/loops/sizes-01.gif
