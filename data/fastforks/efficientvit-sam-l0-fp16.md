# fastforks/efficientvit-sam-l0-fp16

## Resumen

EfficientViT-SAM L0 es un modelo de segmentación promptable (promptable segmentation) que combina el backbone EfficientViT con el decodificador de máscaras de Segment Anything (SAM). Desarrollado originalmente por el laboratorio MIT HAN Lab, resuelve la tarea de segmentar objetos en imágenes a partir de indicaciones como puntos, cajas o máscaras, ofreciendo una alternativa mucho más ligera que el SAM original de Meta. Esta ficha describe la variante `efficientvit-sam-l0-fp16`, una conversión a float16 del checkpoint original realizada por el autor `fastforks`, sin reentrenamiento.

El modelo base EfficientViT-SAM L0 es la variante más pequeña de la familia (niveles L0, L1 y L2) y está pensado para despliegue en entornos con recursos limitados, incluyendo GPUs de consumo. La conversión a float16 reduce el tamaño del checkpoint de 139,4 MB a 117,3 MB, manteniendo determinados tensores en float32 por razones de estabilidad numérica. Es relevante para quienes necesitan un segmentador promptable de bajo coste computacional integrable en pipelines de visión por computador.

Esta ficha se centra en la variante cuantizada publicada en Hugging Face. Los detalles de arquitectura y entrenamiento provienen del modelo base original; la información específica de la conversión (tensores preservados en float32, verificación de equivalencia) procede de la model card del autor de la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientViT (backbone) + prompt encoder y mask decoder tipo SAM |
| Parametros totales | no disponible (checkpoint de 139,4 MB en float32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de imagen no especificada en la información disponible) |
| Tipos de cuantizacion | float16 (con 9 de 373 tensores flotantes preservados en float32) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float16), derivado de un checkpoint original en torch pickle float32 |

## Arquitectura y entrenamiento

El modelo base EfficientViT-SAM sustituye el backbone ViT pesado de SAM por una arquitectura EfficientViT, un diseño de transformer eficiente con atención lineal y bloques convolucionales, orientado a reducir el coste computacional manteniendo la calidad de segmentación. Sobre ese backbone se montan el codificador de prompts (puntos, cajas, máscaras) y el decodificador de máscaras heredados conceptualmente de SAM. El resultado es un segmentador promptable mucho más ligero que el SAM original.

Esta variante concreta no introduce cambios de arquitectura ni reentrenamiento: es una conversión determinista de float32 a float16. Según la model card, cada valor float16 es el redondeo del float32 original, y se mantienen en float32 las estadísticas de normalización, los embeddings de posición y token, los tensores 0-d y 1-d, las matrices que float16 alteraría de forma apreciable (|x| > 65504 o error relativo > 1e-3) y los tensores de las etapas tempranas del backbone, el cuello (`image_encoder.neck.`), el decodificador de máscaras y el codificador de prompts. Los nombres de claves, las formas y los tensores enteros no cambian. La verificación reportada compara la salida con el original en CUDA y reporta equivalencia byte a byte de los tensores cargados por el runner.

## Capacidades

- Segmentación promptable de imágenes: genera máscaras a partir de puntos, cajas delimitadoras o máscaras de entrada.
- Segmentación de objetos individuales y de múltiples objetos mediante prompts sucesivos.
- Integración en pipelines de visión por computador como módulo de segmentación previo a tareas de recorte, conteo o análisis.
- Inferencia en precisión float16 con equivalencia numérica verificada frente al checkpoint original.
- No dispone de generación de texto, razonamiento lingüístico, código ni matemáticas: es exclusivamente un modelo de visión.
- No se documenta soporte de tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Segmentación interactiva en herramientas de edición de imagen: el modelo recibe un clic o una caja del usuario y devuelve la máscara del objeto, lo que permite selecciones precisas sin delineado manual.
- Preprocesado en pipelines de visión industrial: segmentar piezas o regiones de interés en imágenes de inspección antes de aplicar clasificación o medición, aprovechando el bajo coste del backbone EfficientViT.
- Anonimización y recorte automático: generar máscaras de personas u objetos para desenfocar o recortar regiones en flujos de publicación de contenido.
- Segmentación en dispositivos de borde o GPU de consumo: el checkpoint de 117,3 MB y la precisión float16 permiten desplegarlo en estaciones con recursos modestos, como la RTX 5060 Ti usada en la verificación del autor.
- Etiquetado asistido de datasets: producir máscaras iniciales que un humano revisa, acelerando la creación de conjuntos de datos de segmentación.
- Investigación en segmentación promptable: servir como referencia ligera para comparar variantes de backbone o estudiar el efecto de la cuantización float16 en la calidad de las máscaras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una verificación de equivalencia numérica entre este archivo float16 y el original float32 (error medio y máximo frente a una salida de referencia, con resultado favorable), pero la tabla aparece truncada en la información proporcionada y no incluye métricas de calidad de segmentación como mIoU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un checkpoint de 117,3 MB en float16, el modelo cabe holgadamente en cualquier GPU con al menos 1-2 GB de VRAM libre, aunque la memoria real depende de la resolución de imagen y del tamaño de lote.
- GPU recomendadas: cualquier GPU NVIDIA con soporte de float16; el autor verificó en una GeForce RTX 5060 Ti con CUDA y torch 2.14.1+cu130.
- Cabe en GPU de consumo: sí, dado el reducido tamaño del checkpoint.
- Opciones de despliegue: el runner de `fastforks` (repositorio en GitHub); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| efficientvit-sam-l0-fp16 (esta ficha) | checkpoint 117,3 MB float16 | Segmentación promptable | Apache-2.0 | Hugging Face (fastforks) |
| mit-han-lab/efficientvit-sam (L0 original) | checkpoint 139,4 MB float32 | Segmentación promptable | Apache-2.0 | Hugging Face (MIT HAN Lab) |
| Segment Anything (SAM) de Meta | no disponible en la información | Segmentación promptable | no disponible en la información | no disponible en la información |

No se dispone de datos de rendimiento comparativo (mIoU, latencia) en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Es una conversión de precisión, no un modelo nuevo: hereda íntegramente las limitaciones del EfficientViT-SAM L0 original.
- La variante L0 es la más pequeña de la familia; puede ofrecer menor calidad de máscara que las variantes L1 y L2 en escenas complejas.
- La cuantización float16 puede introducir diferencias numéricas mínimas frente al original; el autor reporta equivalencia verificada, pero conviene validar en el dominio de aplicación concreto.
- No procesa lenguaje ni texto: no debe usarse para tareas de generación, razonamiento o código.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí puede producir máscaras incorrectas ante prompts ambiguos o imágenes fuera de distribución.
- Sesgos: no documentados en la información disponible; al ser un modelo de visión, puede reflejar sesgos de los datos de entrenamiento del modelo base.
- Licencia Apache-2.0, que permite uso comercial; el autor de la conversión declara no estar afiliado a los autores originales.
- No se documentan idiomas ni resolución de entrada recomendada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/efficientvit-sam-l0-fp16
- Modelo base original: https://huggingface.co/mit-han-lab/efficientvit-sam
- Repositorio de la herramienta de conversión: https://github.com/kleinicke/fastforks
