# Gertrude01/3Class-Gel-Segmentation-Expanded-Aug-2026

## Resumen

3Class-Gel-Segmentation-Expanded-Aug-2026 es un modelo de segmentación semántica de imágenes de geles de electroforesis, publicado en Hugging Face por el usuario Gertrude01 bajo licencia Apache 2.0. Se trata de un modelo SMP-UNet (UNet con encoder de la librería Segmentation Models PyTorch) entrenado sobre un subconjunto de 185 imágenes del dataset de entrenamiento de GelGenie, y deriva del checkpoint GelGenie-Universal-Dec-2023, al que extiende de 2 a 3 clases: fondo, bandas y pocillos (wells).

La relevancia del modelo es acotada y muy específica de dominio: automatiza la anotación de geles de electroforesis, una tarea habitual en biología molecular donde la interpretación manual de bandas es lenta y propensa a error. La distinción explícita de pocillos como clase propia es una mejora práctica frente al modelo base, ya que permite separar el artefacto del carril de las bandas reales.

No es un modelo de lenguaje ni un modelo generativo: es un segmentador de imágenes distribuido en formato ONNX, con un repositorio de 0,9 GB y sin descargas ni valoraciones registradas en el momento de la consulta. La información pública disponible es escasa y no incluye métricas de rendimiento, composición detallada del dataset ni detalles del preprocesado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SMP-UNet (UNet con encoder de Segmentation Models PyTorch) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | no disponible (pesos exportados a ONNX) |
| Idiomas soportados | no aplica (modelo de segmentacion de imagenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Clases de salida | 3 (fondo, bandas, pocillos) |
| Tamano del repositorio | 0,9 GB |
| Entrada | imagenes de geles de electroforesis |
| Fecha de creacion | 2026-08-23 |
| Ultima actualizacion | 2026-10-26 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura UNet implementada mediante Segmentation Models PyTorch (SMP), con un encoder no especificado en la model card. La salida es una segmentación densa de tres clases: fondo, bandas y pocillos. El checkpoint se inicializó a partir de GelGenie-Universal-Dec-2023 (modelo de 2 clases) y se afinó para la tercera clase desde la época 579 hasta la época 1000, seleccionándose la época 998 como checkpoint final.

El entrenamiento se realizó sobre un subconjunto de 185 imágenes del dataset de GelGenie, lo que constituye un conjunto de datos muy reducido y limita la generalización esperable. No se documentan en la información disponible el número de tokens ni de pasos, la composición del dataset, técnicas de aumento de datos, función de pérdida, resolución de entrada ni si hubo ajuste fino supervisado adicional. El cómputo se realizó con Cloud TPUs de Google mediante el programa TPU Research Cloud (TRC).

## Capacidades

- Segmentación semántica de imágenes de geles de electroforesis en tres clases: fondo, bandas y pocillos.
- Detección y delimitación de bandas, útil para cuantificación posterior de intensidades y tamaños.
- Localización de pocillos como clase independiente, lo que facilita el alineamiento por carril.
- Exportación a ONNX, lo que permite inferencia en CPU, GPU o aceleradores compatibles con ONNX Runtime.
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades.

## Casos de uso

- Análisis de geles de PCR y electroforesis en laboratorio: el modelo segmenta bandas y pocillos para automatizar la lectura de resultados y reducir el tiempo de anotación manual por imagen.
- Cuantificación relativa de bandas: a partir de la máscara de clase banda, se puede calcular el área o la intensidad integrada por carril y comparar muestras dentro de un mismo gel.
- Control de calidad de geles: la detección de pocillos permite verificar que el número y la posición de carriles coinciden con el diseño experimental previsto.
- Preprocesado para pipelines de biología molecular: la máscara de bandas puede alimentar etapas posteriores de análisis de imagen, como el cálculo de pesos moleculares por comparación con un marcador.
- Herramienta de anotación asistida: dado el bajo coste computacional de un UNet y la exportación ONNX, puede desplegarse localmente para preanotar imágenes que después revise un técnico.
- Integración en aplicaciones de escritorio o web de laboratorio mediante ONNX Runtime, sin dependencia de GPU dedicada ni de servicios en la nube.
- Docencia y prototipado en bioimagen: sirve como punto de partida para experimentos de segmentación con tres clases sobre datasets propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de un UNet exportado a ONNX y con un repositorio de 0,9 GB, es esperable que quepa en GPU de consumo, pero no se documentan medidas.
- GPU recomendadas: no disponible en la información proporcionada. Por la naturaleza del modelo, cualquier GPU con soporte ONNX Runtime o CUDA debería ser suficiente.
- Cabe en GPU de consumo: previsiblemente sí, aunque no se confirma con datos del autor.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), TensorRT, OpenVINO y otros runtimes compatibles con ONNX. No hay indicios de soporte nativo en vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Clases | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 3Class-Gel-Segmentation-Expanded-Aug-2026 | no disponible | 3 (fondo, bandas, pocillos) | imagen de gel | Apache 2.0 | ONNX en Hugging Face |
| GelGenie-Universal-Dec-2023 | no disponible | 2 (fondo, bandas) | imagen de gel | no disponible en la informacion | checkpoint base citado por el autor |
| GelGenie (modelo y dataset originales) | no disponible | 2 | imagen de gel | no disponible en la informacion | referenciado como origen del dataset |

La comparación se limita al linaje declarado por el autor. No se dispone de datos de rendimiento ni de otros segmentadores de geles comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenamiento sobre solo 185 imágenes, un volumen reducido que puede provocar sobreajuste y mala generalización a geles con condiciones de imagen distintas (tinción, resolución, ruido, tipo de gel).
- El modelo se afinó únicamente desde la época 579 a la 1000 partiendo de un checkpoint de 2 clases; no se documenta validación independiente ni métricas de segmentación (IoU, Dice) en la información disponible.
- No se especifican sesgos conocidos, pero al derivar de un dataset concreto puede heredar sesgos de dominio hacia el tipo de gel y protocolo de GelGenie.
- Riesgo de falsos positivos y negativos en la detección de bandas débiles o saturadas; se recomienda revisión humana en contextos críticos.
- No se documentan limitaciones de idioma porque el modelo no procesa texto.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar la licencia del dataset GelGenie subyacente antes de un uso comercial.
- El pipeline no está declarado en Hugging Face, por lo que la integración con `transformers` no está garantizada; el consumo debe hacerse directamente con ONNX Runtime.
- No hay descargas ni validación comunitaria registradas, lo que reduce la evidencia sobre su robustez en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gertrude01/3Class-Gel-Segmentation-Expanded-Aug-2026
- GelGenie (proyecto y dataset de referencia): no disponible en la información proporcionada
- Segmentation Models PyTorch (SMP): no disponible en la información proporcionada
- Google TPU Research Cloud: no disponible en la información proporcionada
