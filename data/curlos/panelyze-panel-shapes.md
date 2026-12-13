# curlos/panelyze-panel-shapes

## Resumen

Panelyze-panel-shapes es una conversión a TorchScript del modelo YOLO26s de segmentación desarrollado por ShadowB, entrenado para delimitar viñetas, bocadillos de diálogo y texto en páginas de manga. El autor de esta ficha, curlos, publica los pesos sin modificar en formato TorchScript para que su aplicación Panelyze pueda ejecutar la inferencia con PyTorch puro, sin depender del paquete `ultralytics`. El modelo resuelve un problema concreto de preprocesado en herramientas de lectura de manga: determinar con precisión dónde termina cada viñeta para poder recortarla o aislarla sin arrastrar fragmentos de viñetas vecinas.

La arquitectura subyacente es YOLO26s en su variante de segmentación de instancias, con una cabeza de detección que produce simultáneamente cajas, puntuaciones de clase y coeficientes de máscara. Trabaja sobre una única imagen RGB redimensionada con letterbox a 1024 x 1024 píxeles y devuelve las salidas en crudo de la cabeza de detección, delegando la supresión de no máximos y la decodificación de máscaras al código que lo consume.

Es relevante para desarrolladores que construyen lectores de manga, pipelines de traducción automática de cómics o sistemas de análisis de layout de página, porque ofrece un modelo de segmentación específico de dominio en un formato portable y con licencia MIT, aunque con la advertencia de que los datos de entrenamiento derivan de Manga109 y arrastran sus restricciones de uso académico y no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (variante de segmentacion de instancias, Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 1024 x 1024) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos TorchScript en precision original) |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | MIT (pesos), con restricciones heredadas de Manga109 sobre los datos de entrenamiento |
| Formato de pesos | TorchScript (`panel_shapes_yolo26s.torchscript`, 42 MB) |

## Arquitectura y entrenamiento

El modelo es un YOLO26s de segmentación de instancias, la variante small de la familia YOLO26 de Ultralytics. La entrada es una página RGB con letterbox a 1024 x 1024 y relleno gris de valor 114, con valores normalizados entre 0 y 1. La salida consta de dos tensores: la cabeza de detección en crudo con forma `[1, 39, 21504]`, que empaqueta las coordenadas de caja, tres puntuaciones de clase (marco de viñeta, texto y bocadillo) y 32 coeficientes de máscara, y los prototipos de máscara con forma `[1, 32, 256, 256]`. La supresión de no máximos y la decodificación de máscaras no están incluidas en el grafo exportado y debe realizarlas el código llamante.

No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste fino con refuerzo. El modelo base fue entrenado por ShadowB con el software de Ultralytics (licencia AGPL-3.0) y los datos derivan de Manga109. La conversión a TorchScript se realizó con Ultralytics 8.4.235 mediante `model.export(format="torchscript", imgsz=1024)`, manteniendo los pesos sin cambios; la exportación conserva los puntos de anclaje en CPU, por lo que el modelo se ejecuta en procesador.

## Capacidades

- Segmentación de instancias de viñetas de manga, con máscara por instancia además de la caja delimitadora.
- Detección y segmentación de bocadillos de diálogo.
- Detección y segmentación de texto dentro de la página.
- Tres clases de salida: marco de viñeta, texto y bocadillo.
- Ejecución en CPU con PyTorch estándar, sin dependencia de `ultralytics`.
- Entrada de una sola imagen RGB a 1024 x 1024 con letterbox.
- Salidas en crudo que permiten al consumidor aplicar su propia supresión de no máximos y decodificación de máscaras.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo puramente visual.

## Casos de uso

- Lectores de manga con modo "mostrar solo esta viñeta": el modelo localiza el contorno real de cada viñeta para recortarla y pintar fuera los fragmentos de viñetas vecinas, que es exactamente el uso que le da Panelyze.
- Reconstrucción de layout de página: a partir de las máscaras de viñetas, bocadillos y texto se puede generar un árbol de lectura (orden de viñetas) para visores que guían al lector panel a panel.
- Preprocesado para traducción automática de cómics: separar las regiones de texto y bocadillo permite enviar solo esas zonas a un OCR y a un motor de traducción, y después recomponer la página.
- Limpieza y borrado de texto original: las máscaras de texto permiten enmascarar e inpintar los bocadillos antes de superponer la traducción, sin tocar el dibujo.
- Extracción de viñetas para datasets: generar recortes de viñetas etiquetados automáticamente para entrenar otros modelos de visión o para catalogar colecciones.
- Análisis de densidad y ritmo de página: contar viñetas, medir su área y posición para estudios de estilo o para indexar páginas por complejidad visual.
- Integración en pipelines de CI/CD de herramientas de manga: al ser TorchScript y ejecutarse en CPU, puede incorporarse a pruebas automatizadas o a servicios sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo se ejecuta en CPU; en GPU el consumo sería bajo (pesos de 42 MB), pero no se han publicado cifras de memoria.
- GPU recomendadas: no disponible; el autor indica explícitamente ejecución en CPU.
- Cabe en cualquier equipo consumer: los pesos ocupan 42 MB y la inferencia corre en CPU con PyTorch.
- Opciones de despliegue: PyTorch con el fichero TorchScript; no se distribuyen pesos GGUF, ONNX ni otros formatos, y no se ha verificado compatibilidad con vLLM, llama.cpp, Ollama o TGI (son herramientas de texto y no aplican).
- Latencia y throughput: no disponibles; dependen del hardware y de la implementación de la supresión de no máximos y decodificación de máscaras del consumidor.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Formato | Licencia |
|---|---|---|---|---|---|
| curlos/panelyze-panel-shapes | no disponible | 1024 x 1024 | viñeta, texto, bocadillo | TorchScript | MIT (datos Manga109 con uso academico/no comercial) |
| ShadowB/Manga109-panel-balloon-text-yolov26-segmentation | no disponible | 1024 x 1024 | viñeta, texto, bocadillo | PyTorch (`best.pt`) | MIT (mismas restricciones de datos) |
| Otros segmentadores de layout de manga | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento derivan de Manga109, cuya licencia permite uso académico y no comercial; esas condiciones siguen aplicando al uso del modelo aunque los pesos se publiquen bajo MIT.
- El modelo se entrenó con el software de Ultralytics (AGPL-3.0); conviene revisar las implicaciones de licencia si se redistribuye o se integra en productos derivados.
- Solo detecta tres clases (marco de viñeta, texto y bocadillo); no cubre personajes, fondos ni otros elementos de página.
- Está especializado en manga; su rendimiento en cómics occidentales, webtoons o ilustraciones genéricas no está documentado.
- La supresión de no máximos y la decodificación de máscaras no están incluidas: un consumidor que no las implemente correctamente obtendrá detecciones duplicadas o máscaras mal formadas.
- La entrada está fijada a 1024 x 1024 con letterbox; páginas de proporciones extremas pueden sufrir pérdida de detalle tras el reescalado.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí de falsos positivos o máscaras imprecisas en páginas con layouts atípicos o ruido visual.
- No se han publicado métricas de precisión, recall ni IoU, por lo que no es posible evaluar su calidad objetiva antes de desplegarlo.
- El repositorio no tiene descargas ni likes y fue creado en diciembre de 2026; se trata de una conversión reciente sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/curlos/panelyze-panel-shapes
- Modelo base: https://huggingface.co/ShadowB/Manga109-panel-balloon-text-yolov26-segmentation
- Repositorio Panelyze: https://github.com/curlos/panelyze
- CuratorML (proyecto de ShadowB): https://github.com/sadowb/CuratorML
- Ultralytics: https://github.com/ultralytics/ultralytics
- Dataset Manga109: http://www.manga109.org/
