# grrvk/dynamic-labyrinth-models

## Resumen

Dynamic Labyrinth Models es un conjunto de tres pesos entrenados (un segmentador, un detector y un clasificador) publicados por el usuario grrvk para el proyecto dynamic-labyrinth-recognition. El sistema convierte una fotografía de un tablero de laberinto dinámico de la Universidad de Colonia en un fichero de disposición utilizable por un simulador web. No es un modelo de lenguaje: es una cadena de visión por computador especializada en un dominio muy concreto, con fines educativos y matemáticos.

El paquete incluye un U-Net con encoder ResNet-34 (segmentación del tablero a 384×384), un YOLO11s de Ultralytics para detección de piezas con cajas orientadas a 960 píxeles y una CNN pequeña de dos capas convolucionales que clasifica la orientación de rectas y giros a 32×32. El repositorio ocupa 0,1 GB y se distribuye bajo licencia AGPL-3.0.

Su relevancia es acotada: no compite con modelos generales, sino que resuelve un problema de digitalización de material didáctico físico. Resulta interesante como ejemplo de pipeline híbrido entre datos sintéticos y fotografías reales, con calibración de confianza fuera de los pesos y un solver de restricciones para resolver ambigüedades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres modelos: U-Net con encoder ResNet-34 (segmentación); YOLO11s de Ultralytics (detección); CNN de 2 capas convolucionales (clasificación de dirección) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelos de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch: `.pth` y `.pt`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pth` para U-Net y CNN; `.pt` para YOLO11s) |

## Arquitectura y entrenamiento

La segmentación del tablero emplea un U-Net con encoder ResNet-34 de la librería segmentation-models-pytorch, con entrada de 384×384 píxeles, y se entrenó con renders sintéticos combinados con fotografías reales. La detección de piezas usa YOLO11s de Ultralytics con cajas orientadas y entrada de 960 píxeles, entrenado exclusivamente con 3050 renders sintéticos; las confidencias se calibran sobre fotografías reales mediante escalado de Platt en el código, no dentro de los pesos. La clasificación de dirección es una CNN de dos capas convolucionales con entrada de 32×32, entrenada con 240 recortes etiquetados a mano a partir de fotografías reales.

Las siete clases detectadas por YOLO son Forward, Turn, Cross, Branch, FlipFlop, TripleSwitch y Clock. La CNN de dirección cubre las cuatro rotaciones de rectas y giros, pero no se usa de forma autónoma: actúa como prior para un solver de restricciones que resuelve las poses y consulta al usuario cuando hay piezas ambiguas. El método completo está descrito en un manuscrito en revisión, sin cita publicada todavía.

## Capacidades

- Segmentación binaria del tablero (máscara de tablero) sobre imágenes de entrada de 384×384.
- Detección de objetos con cajas orientadas para siete clases de piezas del laberinto, a resolución de entrada de 960 píxeles.
- Clasificación de orientación de piezas rectas y giros en cuatro rotaciones, a partir de recortes de 32×32.
- Integración con un solver de restricciones para resolver poses de piezas y detectar casos ambiguos.
- Calibración de confianza mediante escalado de Platt aplicada en el código del pipeline.
- Generación de ficheros de disposición compatibles con el simulador web del proyecto.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Digitalización de tableros didácticos: a partir de una fotografía cenital de un tablero de laberinto dinámico de la Universidad de Colonia, el pipeline segmenta el tablero con el U-Net, detecta las piezas con YOLO11s y resuelve la orientación con la CNN y el solver, generando un fichero de disposición para el simulador web.
- Investigación en didáctica de las matemáticas: permite convertir rápidamente registros fotográficos de sesiones de aula en representaciones digitales analizables, aprovechando que el proyecto nace del Institut für Mathematikdidaktik.
- Herramienta educativa interactiva: un docente fotografía un tablero físico y obtiene en segundos la versión simulable, lo que facilita demostraciones y ejercicios sin reconstrucción manual.
- Validación de pipelines sintético-a-real: el detector entrenado solo con 3050 renders y calibrado sobre fotos reales sirve como caso de estudio de transferencia de dominio en visión por computador.
- Prototipado de reconocimiento de objetos con cajas orientadas: el YOLO11s con cajas orientadas y entrada de 960 píxeles puede reutilizarse como referencia para tareas de detección de piezas con rotación arbitraria.
- Asistencia a la catalogación de material físico: el segmentador U-Net y el clasificador de dirección pueden adaptarse para inventariar componentes de tableros en colecciones docentes.
- Integración en aplicaciones de escritorio o web con asistente guiado: el proyecto incluye un asistente (wizard) que pregunta al usuario por piezas ambiguas cuando el solver de restricciones no puede decidir.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un conjunto de test real independiente (49 fotogramas, 20 tableros):

| Modelo | Metrica | Valor |
|---|---|---|
| Segmentación del tablero | IoU | 0,98 |
| Detección de piezas (validación sintética) | mAP50 / mAP50-95 | 0,995 / 0,919 |
| Detección de piezas (fotos reales cenitales, por celda de rejilla) | precision / recall | 0,92 / 0,89 |
| CNN de dirección | — | usada solo como prior del solver de poses; ver el manuscrito |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño de los modelos (U-Net ResNet-34, YOLO11s y una CNN de dos capas) el consumo es bajo y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas por el autor; cualquier GPU con soporte CUDA es suficiente para ejecutar el pipeline, y los modelos también pueden correr en CPU con latencia mayor.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna con al menos unos pocos GB de VRAM; no se dan cifras exactas.
- Opciones de despliegue: PyTorch (librería declarada), Ultralytics para el detector YOLO11s y segmentation-models-pytorch para el U-Net; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de visión de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. Como referencia de categoría, el detector YOLO11s de Ultralytics es un modelo genérico de detección de objetos que aquí se especializa en siete clases de piezas de laberinto; el U-Net con encoder ResNet-34 es una arquitectura estándar de segmentación binaria. No hay datos de comparación con alternativas concretas.

## Limitaciones y advertencias

- Entrenado específicamente para fotografías cenitales de este tablero y este conjunto de piezas; no generaliza a otros tableros ni a otras clases.
- El recall cae en fotografías oblicuas y en tableros rotados dentro de la imagen.
- La CNN de dirección no es fiable por sí sola: el sistema resuelve poses con un solver de restricciones y pregunta al usuario sobre piezas ambiguas.
- El detector de piezas se entrenó solo con renders sintéticos; la calibración de confianza se aplica en el código (escalado de Platt) y no está incorporada en los pesos, por lo que reutilizar los pesos sin ese paso altera las confidencias.
- Licencia AGPL-3.0, heredada además del uso de Ultralytics para los pesos YOLO; implica obligaciones de copyleft para uso en red y puede restringir la integración en productos propietarios.
- El método está descrito en un manuscrito en revisión; la cita y los detalles completos no están publicados todavía.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/grrvk/dynamic-labyrinth-models
- Repositorio del proyecto: https://github.com/grrvk/dynamic-labyrinth-recognition
- Dataset de segmentación del tablero: https://www.kaggle.com/datasets/viktoriiahranadzer/dynamic-labyrinth-board-segmentation
- Dataset de detección de componentes: https://www.kaggle.com/datasets/viktoriiahranadzer/dynamic-labyrinth-component-detection
