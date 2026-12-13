# dcrey7/kicky-ai-rfdetr-seg

## Resumen

Kicky AI RF-DETR-Seg-Small es un modelo de segmentación de instancias basado en la arquitectura RF-DETR de Roboflow, especializado en la detección de tres clases en vídeos de fútbol amateur: balón, jugador y portería. Lo desarrolla el autor independiente dcrey7 en el marco del hackathon Build Small (Hugging Face y Gradio, junio de 2026) y se publica bajo licencia CC BY-NC 4.0, restringido a investigación, pruebas y uso personal.

El modelo no parte de anotación manual: se ha destilado a partir de etiquetas automáticas generadas por dos modelos profesor, Meta SAM3 y NVIDIA LocateAnything-3B, sobre aproximadamente 1.800 fotogramas extraídos de una única sesión de entrenamiento grabada con un teléfono. El checkpoint resultante es un estudiante compacto que, según el autor, corre unas 50 veces más rápido que los profesores y mantiene una calidad competitiva en las tres clases.

Su relevancia práctica está en el despliegue en tiempo real sobre hardware modesto: con resolución de entrada de 384 px y un consumo de unos 0,2 segundos por fotograma de 1280x720 en CPU, es un candidato viable para análisis de vídeo deportivo en local, sin GPU dedicada. La contrapartida es un dominio muy estrecho (un solo campo, dos personas, condiciones de grabación concretas) y una licencia que impide el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR-Seg (transformer detector con cabecera de segmentación de instancias, familia RF-DETR de Roboflow) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en formato .pth) |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | CC BY-NC 4.0 (solo investigación, pruebas y uso personal; no comercial) |
| Formato de pesos | PyTorch `.pth` (`checkpoint_best_ema.pth`) |
| Libreria | rfdetr (versión probada 1.7.1) |
| Resolucion de entrada | 384 px |
| Clases | 0 balón, 1 jugador, 2 portería |
| Tamaño del repo | 0,1 GB |
| Fecha de creación | 2026-09-03 |
| Ultima actualización | 2026-11-06 |

## Arquitectura y entrenamiento

RF-DETR es un detector basado en transformer con decodificación de consultas de objetos, al que la variante Seg añade una rama de segmentación de instancias que produce máscaras por objeto además de las cajas delimitadoras. El checkpoint es la variante Small de esta familia, ajustada a tres clases específicas del dominio futbolístico.

El entrenamiento sigue un esquema de destilación sin anotación manual: los fotogramas se etiquetaron automáticamente con dos profesores, SAM3 de Meta (segmentación) y LocateAnything-3B de NVIDIA (localización), y el estudiante se entrenó sobre ese conjunto de aproximadamente 1.800 fotogramas. Los datos provienen de una única sesión de práctica de tiro filmada con un teléfono en un campo amateur en octubre de 2025, con el autor y un amigo como únicos sujetos. No se documentan detalles sobre número de épocas, aumentos de datos, función de pérdida ni composición exacta del dataset más allá del recuento de fotogramas.

La innovación destacable es metodológica: sustituir la anotación humana por un pipeline de etiquetado automático con dos profesores complementarios y comprimir el resultado en un modelo pequeño que supera a los profesores en algunas métricas (captura de pose) y corre órdenes de magnitud más rápido. El autor señala que la parte más difícil fue recuperar el balón, de solo 3 a 4 píxeles de ancho y con desenfoque de movimiento a 30 fps.

## Capacidades

- Detección de objetos en tres clases: balón, jugador y portería.
- Segmentación de instancias: genera máscaras por objeto, no solo cajas delimitadoras.
- Inferencia en tiempo real: aproximadamente 50 veces más rápida que los modelos profesor SAM3 y LocateAnything-3B.
- Ejecución en CPU: carga en menos de 1 segundo y procesa un fotograma de 1280x720 en unos 0,2 segundos.
- Recuperación de objetos pequeños: el autor reporta que detecta el balón en clips donde SAM3 falló por completo.
- Captura de pose: las máscaras de jugador son más limpias que las del profesor, con un 100 % en la métrica de captura de pose del conjunto de test.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Análisis de partidos amateur en local: procesar vídeo grabado con teléfono para extraer trayectorias de balón y jugadores sin subir material a la nube, gracias a su inferencia en CPU a unos 0,2 segundos por fotograma.
- Etiquetado asistido de nuevos clips: usar el modelo como preanotador en un pipeline de datos deportivos y revisar manualmente solo los casos dudosos, reduciendo el coste de anotación.
- Métricas de entrenamiento personal: contar tiros, medir posesión o detectar presencia del balón en el área a partir de las detecciones de balón y portería en secuencias de práctica.
- Prototipado rápido de aplicaciones de visión deportiva: el checkpoint se carga con la librería rfdetr en pocas líneas de Python, lo que permite validar ideas de producto en un fin de semana.
- Educación y demostraciones de destilación de modelos: sirve como ejemplo reproducible de cómo destilar dos profesores grandes en un estudiante pequeño con etiquetas automáticas.
- Investigación en detección de objetos pequeños: el caso del balón de 3 a 4 píxeles es un banco de pruebas útil para estudiar límites de resolución y desenfoque de movimiento.
- Despliegue en dispositivos sin GPU: portátiles, Mac o servidores sin CUDA pueden ejecutar el modelo pasando `device="cpu"`, lo que habilita demos y pruebas en hardware de consumo.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre un conjunto de test retenido de 12 clips:

| Detector | Portería | Pierna | Captura de pose |
|---|---|---|---|
| SAM3 + LocateAnything-3B (profesor) | 83 % | 82 % | 92 % |
| Kicky AI RF-DETR-Seg-Small (estudiante) | 75 % | 75 % | 100 % |

No se han publicado resultados de benchmarks estándar (COCO, LVIS u otros) en la información disponible. Las métricas anteriores son específicas del dominio y del conjunto de test del autor, por lo que no son directamente comparables con cifras de la literatura.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo (0,1 GB) sugiere un consumo muy bajo, pero no se publica la cifra exacta.
- GPU recomendadas: no se especifican; el modelo funciona en cualquier GPU con CUDA disponible a través de PyTorch.
- Cabe en GPU de consumo: sí, con alta probabilidad, dado el tamaño reducido del checkpoint y la resolución de entrada de 384 px; no se detallan modelos concretos.
- CPU: soportada explícitamente; carga en menos de 1 segundo y procesa un fotograma de 1280x720 en aproximadamente 0,2 segundos.
- Apple Silicon MPS: no probado según el autor.
- Opciones de despliegue: librería `rfdetr` con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: aproximadamente 0,2 segundos por fotograma en CPU, lo que equivale a unos 5 fps en ese hardware; en GPU no se publican cifras, aunque el autor afirma que es unas 50 veces más rápido que los profesores.
- Entorno probado: Python 3.12, torch 2.12.0, torchvision 0.27.0, transformers 5.10.2 y rfdetr 1.7.1.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kicky AI RF-DETR-Seg-Small | Detección y segmentación | 3 (balón, jugador, portería) | CC BY-NC 4.0 | Hugging Face | Estudiante destilado, muy rápido en CPU |
| Meta SAM3 | Segmentación | Abierta (promptable) | SAM License | Hugging Face | Profesor del anterior; más lento y con límites de uso de Meta |
| NVIDIA LocateAnything-3B | Localización | Abierta | Licencia NVIDIA (solo investigación y evaluación) | Hugging Face | Profesor del anterior; 3B parámetros, no comercial |
| RF-DETR (Roboflow) | Detección y segmentación | Configurable | Licencia propia de Roboflow | GitHub | Arquitectura base; requiere entrenamiento propio |

No se dispone de comparaciones cuantitativas con otros detectores deportivos específicos en la información proporcionada.

## Limitaciones y advertencias

- Dominio extremadamente estrecho: entrenado con una sola sesión de grabación, un campo, dos personas y condiciones de luz concretas; la generalización a otros campos, jugadores o cámaras no está validada.
- Riesgo de sobreajuste al escenario de entrenamiento: las métricas del 75-100 % proceden de un test de 12 clips del mismo entorno, no de un conjunto externo.
- El balón es el punto débil: 3 a 4 píxeles de ancho y desenfoque de movimiento a 30 fps; la precisión cae respecto a la portería y la pierna.
- Licencia no comercial: CC BY-NC 4.0 impide el uso comercial; además, las etiquetas de entrenamiento derivan de LocateAnything-3B, cuya licencia NVIDIA restringe el uso a investigación y evaluación, por lo que cualquier uso comercial requiere revisión legal propia.
- Cambio de licencia: la model card indica que hasta el 6 de noviembre de 2026 figuraba como Apache-2.0 y se cambió a CC BY-NC 4.0 por la licencia del profesor; conviene verificar la versión vigente antes de reutilizar el checkpoint.
- Sin garantías: los pesos se distribuyen tal cual, sin garantía de ningún tipo.
- Sesgos: no documentados, pero el dataset mínimo (dos personas) implica un riesgo alto de sesgo demográfico y de condiciones de iluminación.
- Alucinaciones: en detección de objetos se traducen en falsos positivos y máscaras espurias; no se reportan tasas de falsos positivos.
- Sin soporte de texto ni multilingüe: no es aplicable a tareas de lenguaje.
- Apple Silicon MPS no probado: el rendimiento en Mac con aceleración MPS es desconocido.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dcrey7/kicky-ai-rfdetr-seg
- Demo Space: https://huggingface.co/spaces/build-small-hackathon/kicky-ai
- Dataset: https://huggingface.co/datasets/build-small-hackathon/kicky-ai-spf
- Writeup del autor: https://dcrey7.substack.com/p/world-fut-coach
- Vídeo de demostración: https://www.youtube.com/watch?v=knL8shghyBU
- Repositorio RF-DETR de Roboflow: https://github.com/roboflow/rf-detr
- Meta SAM3: https://huggingface.co/facebook/sam3
- NVIDIA LocateAnything-3B: https://huggingface.co/nvidia/LocateAnything-3B
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
