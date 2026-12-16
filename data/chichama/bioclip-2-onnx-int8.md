# chichama/bioclip-2-onnx-int8

## Resumen

BioCLIP 2 ONNX int8 es una exportación cuantizada del codificador de imágenes del modelo imageomics/bioclip-2, desarrollado originalmente por el equipo de Imageomics (Ohio State University) y empaquetado por el usuario chichama. Se trata de un modelo de visión por computador especializado en biología, concretamente en la identificación de organismos marinos, que genera embeddings de 768 dimensiones a partir de imágenes de 224x224 píxeles. Su propósito principal es facilitar la inferencia offline en dispositivos móviles, como demuestra su uso en Muckbook, una aplicación no comercial para buceadores.

El modelo se distribuye en formato ONNX con pesos cuantizados a int8 (308 MB) y también incluye una variante en Core ML (306 MB) para iOS 16 o superior. La cuantización reduce drásticamente el tamaño respecto al modelo original en PyTorch, manteniendo una alta fidelidad: según la model card, los vectores generados coinciden con el modelo original con una similitud coseno de al menos 0,9996 en 100 fotos de validación.

La relevancia actual radica en la creciente demanda de modelos de visión especializados que puedan ejecutarse en el borde (edge computing) sin conexión a internet, especialmente en aplicaciones de ciencia ciudadana y conservación de la biodiversidad. Al estar bajo licencia MIT y basarse en un modelo de código abierto, permite su integración en proyectos de investigación y aplicaciones móviles con requisitos de privacidad y conectividad limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) del codificador de imágenes de BioCLIP 2, exportado a ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen fija de 224x224) |
| Tipos de cuantización | int8 (pesos por canal en Core ML; en ONNX int8) |
| Idiomas soportados | no disponible (modelo de visión, no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (int8), Core ML ML program (int8, pesos por canal) |

## Arquitectura y entrenamiento

El modelo subyacente, BioCLIP 2, es un modelo de visión-lenguaje basado en la arquitectura de CLIP, entrenado específicamente para tareas de biología y biodiversidad. El codificador de imágenes utiliza un Vision Transformer (ViT) que procesa imágenes de 224x224 píxeles y produce embeddings de 768 dimensiones. La exportación a ONNX y la cuantización a int8 se realizaron para reducir el tamaño del modelo y permitir su ejecución en dispositivos con recursos limitados, como teléfonos móviles.

La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se utilizaron técnicas de RLHF o DPO. Se menciona que el modelo original fue entrenado por Imageomics y que el artículo asociado es arXiv:2505.23883. La cuantización int8 se aplicó a los pesos, mientras que el cómputo en la variante Core ML se mantiene en float32, lo que contribuye a la alta fidelidad de los embeddings resultantes.

## Capacidades

- Extracción de características de imágenes: genera un vector de 768 dimensiones por imagen, utilizable para tareas de similitud, clasificación y recuperación.
- Identificación de organismos marinos: especializado en biología marina, según la model card y su uso en la aplicación Muckbook.
- Procesamiento offline en dispositivos móviles: diseñado para ejecutarse sin conexión en teléfonos, gracias a su tamaño reducido (308 MB en ONNX, 306 MB en Core ML).
- Comparación por similitud coseno: los embeddings están normalizados (en Core ML, el output tiene longitud unitaria), lo que facilita la comparación directa.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso, al ser un modelo puramente de visión.
- Capacidades multilingües: no aplica, ya que no procesa texto.
- Capacidades especiales: exportación a Core ML para iOS 16+, con compilación en el dispositivo mediante `MLModel.compileModel(at:)`.

## Casos de uso

- Identificación de fauna marina en aplicaciones móviles offline: un buceador toma una foto de un animal marino y la aplicación genera un embedding que se compara con una base de datos local de especies, permitiendo la identificación sin conexión a internet. El modelo es adecuado por su tamaño reducido y su especialización en biología marina.
- Ciencia ciudadana y conservación: investigadores o voluntarios pueden recopilar imágenes de campo y clasificarlas automáticamente en dispositivos móviles, enviando solo los resultados o embeddings para su posterior análisis, lo que reduce el consumo de datos y protege la privacidad.
- Sistemas de recuperación de imágenes por similitud: dado un conjunto de imágenes de referencia, el modelo permite construir un índice de embeddings y realizar búsquedas por similitud coseno en aplicaciones de catálogo biológico.
- Clasificación de imágenes en el borde para monitorización ambiental: cámaras trampa o dispositivos IoT con recursos limitados pueden ejecutar el modelo para filtrar imágenes relevantes antes de transmitirlas.
- Integración en pipelines de investigación con ONNX Runtime: el formato ONNX permite desplegar el modelo en servidores o entornos de escritorio con ONNX Runtime, facilitando la reproducibilidad en estudios científicos.
- Aplicaciones educativas de biología: una app puede mostrar al usuario imágenes de especies y utilizar el modelo para verificar si la identificación propuesta por el usuario es correcta, comparando embeddings.
- Prototipado rápido en iOS con Core ML: desarrolladores pueden integrar el paquete Core ML en aplicaciones iOS 16+ para pruebas de concepto de identificación de especies sin necesidad de entrenar un modelo propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un modelo de 308 MB en int8, requiere aproximadamente 0,3-0,5 GB de memoria para los pesos, más el espacio para activaciones (dependiente del tamaño de lote). En dispositivos móviles, cabe en la memoria RAM de un teléfono moderno.
- GPU recomendadas: no se especifican. Para inferencia en servidor, cualquier GPU con al menos 1 GB de VRAM es suficiente; en dispositivos móviles, se ejecuta en CPU o en la NPU/GPU integrada según el backend (ONNX Runtime o Core ML).
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (por ejemplo, GTX 1050 o superior) y en teléfonos iOS 16+ con Core ML.
- Opciones de despliegue: ONNX Runtime (para ONNX), Core ML (para iOS), y potencialmente otras herramientas compatibles con ONNX como ONNX Runtime Mobile. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no son aplicables a un modelo de visión de este tipo.
- Latencia y throughput estimados: no disponible. La model card no proporciona datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chichama/bioclip-2-onnx-int8 | no disponible | Imagen 224x224 | no disponible | MIT | Hugging Face (ONNX, Core ML) |
| imageomics/bioclip-2 (original) | no disponible | Imagen 224x224 | no disponible | MIT | Hugging Face (PyTorch) |
| CLIP (OpenAI) | ~150M (ViT-B/32) | Imagen 224x224 | benchmarks públicos | MIT | Hugging Face, múltiples formatos |
| BioCLIP (v1) | no disponible | Imagen 224x224 | no disponible | MIT | Hugging Face |

La comparativa se limita a modelos de la misma categoría (visión-lenguaje para biología). El modelo original BioCLIP 2 es la referencia directa; la versión ONNX int8 es una optimización para despliegue en el borde. CLIP de OpenAI es un modelo generalista, no especializado en biología, pero comparte arquitectura y se usa como línea base en muchos estudios. No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al ser un modelo entrenado para biología, puede tener sesgos hacia las especies presentes en su dataset de entrenamiento, que no se detalla. No se han publicado análisis de sesgos en la información disponible.
- Riesgo de alucinación: como modelo de visión, no genera texto, por lo que el riesgo de alucinación textual no aplica. Sin embargo, la clasificación o recuperación basada en embeddings puede producir falsos positivos si las especies son visualmente similares.
- Limitaciones de contexto o idioma: no procesa texto, por lo que no hay limitaciones de idioma. La entrada de imagen está fija a 224x224, lo que puede perder detalles en imágenes de alta resolución.
- Restricciones de licencia para uso comercial: la licencia MIT permite uso comercial, pero la model card indica que la aplicación Muckbook es no comercial. Se debe citar el artículo de BioCLIP 2 (arXiv:2505.23883) si se utiliza el modelo.
- Caveats para producción: la cuantización int8 puede introducir una ligera degradación en la precisión respecto al modelo original, aunque la model card reporta una similitud coseno ≥ 0,9996 en la variante Core ML. No se proporcionan métricas de precisión para la variante ONNX. El modelo está pensado para inferencia en el borde, no para servidores de alto rendimiento. La fecha de creación (2026) sugiere que es un modelo reciente, pero no hay información sobre mantenimiento o soporte.

## Enlaces

- Hugging Face: https://huggingface.co/chichama/bioclip-2-onnx-int8
- Modelo base: https://huggingface.co/imageomics/bioclip-2
- Artículo BioCLIP 2: https://arxiv.org/abs/2505.23883
- Model card original (con BibTeX): https://huggingface.co/imageomics/bioclip-2
