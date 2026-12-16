# mobilint/tf_efficientnet_em_in1k

## Resumen

`tf_efficientnet_em_in1k` es una reempaquetación del conocido modelo de clasificación de imágenes EfficientNet-EM (variante "efficientnet-edgetpu-medium" de la familia EfficientNet) publicado originalmente en la librería `timm` (PyTorch Image Models) de Hugging Face y entrenado sobre ImageNet-1k. El repositorio, alojado bajo la cuenta `mobilint`, distribuye el checkpoint en formato MXQv7 (formato propietario de Mobilint) para su uso en el acelerador NPU ARIES-RB, en lugar de los pesos originales en PyTorch o safetensors.

El modelo resuelve la tarea de clasificación de imágenes en 1.000 clases de ImageNet con un coste computacional muy reducido, lo que lo hace apto para despliegue en dispositivos de borde. La versión publicada por mobilint reporta una precisión top-1 de 0,7814 sobre las 50.000 imágenes de validación de ImageNet, evaluada con la toolchain 1.5.1 de Mobilint.

Es relevante ahora porque ejemplifica la tendencia a publicar checkpoints ya compilados y cuantizados para NPUs específicas, lo que simplifica el despliegue en hardware de borde pero introduce dependencia del runtime del fabricante y limita la portabilidad frente a los pesos originales de `timm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-EM (familia EfficientNet, convolucional con compound scaling) |
| Parametros totales | no disponible (el tamaño del artefacto MXQ es de 9.394.797 bytes, no equivale a parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario; modos de ejecución: single, multi, global4, global8) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (propietario de Mobilint); el checkpoint original de timm está en PyTorch |

## Arquitectura y entrenamiento

El modelo pertenece a la familia EfficientNet, una arquitectura convolucional que aplica "compound scaling" para escalar de forma equilibrada profundidad, anchura y resolución de entrada. La variante EM ("efficientnet-edgetpu-medium") está optimizada para inferencia en aceleradores de borde, con bloques MBConv y Squeeze-and-Excitation, y una resolución de entrada reducida respecto a las variantes B de EfficientNet.

El entrenamiento se realizó sobre ImageNet-1k (1.000 clases, aproximadamente 1,28 millones de imágenes de entrenamiento). La model card no detalla el número exacto de épocas, el esquema de aumento de datos ni si se aplicaron técnicas de destilación o regularización específicas. El repositorio de mobilint no aporta información adicional sobre el proceso de entrenamiento; únicamente documenta el resultado de la compilación y evaluación del checkpoint en su toolchain.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet (top-1 reportado: 0,7814).
- Inferencia optimizada para el NPU ARIES-RB de Mobilint mediante el formato MXQv7.
- Modos de ejecución soportados: `single`, `multi`, `global4` y `global8` (esquemas de paralelismo/agrupación del runtime de Mobilint).
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües: es exclusivamente un clasificador de imágenes.
- No dispone de modo "thinking" ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde con NPU ARIES-RB: el checkpoint ya está compilado en MXQv7, por lo que puede cargarse directamente en el runtime de Mobilint sin conversión adicional, reduciendo el tiempo de integración en productos embebidos.
- Filtrado previo en pipelines de visión: usar el modelo como primera etapa para descartar o etiquetar imágenes en cámaras inteligentes, con un coste computacional bajo gracias a la variante EM de EfficientNet.
- Moderación de contenido en entornos con recursos limitados: clasificar imágenes entrantes en categorías amplias de ImageNet para derivar casos sospechosos a etapas posteriores más costosas.
- Clasificación de productos en retail o logística: reconocer categorías de objetos en imágenes de inventario o líneas de envasado, aprovechando las 1.000 clases de ImageNet como base y, si es necesario, reentrenando la cabeza clasificadora.
- Benchmarking de hardware NPU: el repositorio incluye métricas de evaluación reproducibles (run `20261205T111608Z-85469693`, toolchain `2ce0bc8a4676`) que permiten validar el rendimiento de la NPU ARIES-RB frente a otras plataformas.
- Prototipado rápido de aplicaciones de visión: al estar disponible en el archivo `mblt-model-arxiv` de Mobilint, sirve como modelo de referencia para probar el flujo completo de compilación y despliegue en ARIES-RB antes de pasar a modelos propios.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet (val, 50.000 muestras) | Top-1 accuracy | 0,7814 | Release check 1.5.1, run `20261205T111608Z-85469693`, toolchain `2ce0bc8a4676` |
| ImageNet (val) | Retention top-1 | 100,01 % | Respecto al checkpoint de referencia |

No se han publicado resultados adicionales de benchmarks (top-5, latencia, throughput) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible. El artefacto MXQv7 ocupa 9.394.797 bytes (aproximadamente 9 MB), lo que sugiere un modelo muy ligero, pero no se especifica el consumo de memoria en tiempo de ejecución.
- GPU recomendadas: no aplica para el formato MXQv7; el checkpoint está pensado para el NPU ARIES-RB de Mobilint. Para usar los pesos originales de `timm` sería necesario descargar el checkpoint PyTorch desde `timm/tf_efficientnet_em.in1k`.
- Cabe en GPU consumer: no disponible para el formato MXQ; el checkpoint original de EfficientNet-EM es lo suficientemente pequeño para caber en cualquier GPU consumer, pero no se aportan cifras.
- Opciones de despliegue: runtime de Mobilint para ARIES-RB (modos `single`, `multi`, `global4`, `global8`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de imágenes).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tf_efficientnet_em_in1k (mobilint, MXQv7) | no disponible | no aplica | 0,7814 (reportado) | Apache-2.0 | Hugging Face (mobilint) |
| tf_efficientnet_em.in1k (timm, PyTorch) | no disponible en la información | no aplica | no disponible en la información | Apache-2.0 | Hugging Face (timm) |
| Otras variantes EfficientNet de timm (p. ej. B0, B3) | no disponible en la información | no aplica | no disponible en la información | Apache-2.0 | Hugging Face (timm) |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El checkpoint está en formato MXQv7, propietario de Mobilint, y solo es utilizable con el runtime y el NPU ARIES-RB; no es portable a PyTorch, ONNX Runtime genérico ni otras NPUs sin reconversión.
- La licencia Apache-2.0 del código de `timm` y la declaración Apache-2.0 del checkpoint permiten uso comercial, pero la model card advierte de que "la licencia upstream sigue siendo aplicable; la publicación no concede derechos adicionales".
- No se registraron términos específicos del dataset de entrenamiento (ImageNet-1k) en el onboarding, lo que puede ser relevante para usos comerciales que requieran verificar las condiciones de ImageNet.
- Sesgos conocidos: los heredados de ImageNet-1k (sesgos de representación de clases, geográficos y culturales); no se documentan análisis específicos.
- Riesgo de alucinación: no aplica en el sentido habitual, pero el modelo puede asignar una clase de ImageNet con alta confianza a imágenes fuera de distribución; no se reportan métricas de calibración ni de detección de out-of-distribution.
- Limitaciones de idioma: no aplica (modelo de visión).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo se reporta como 0.0 GB pese a que el artefacto MXQ ocupa ~9 MB; conviene verificar la integridad del paquete antes de usarlo en producción.
- No se documentan requisitos de versión mínima del runtime de Mobilint ni compatibilidad con versiones futuras del toolchain.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/tf_efficientnet_em_in1k
- Checkpoint original en timm: https://huggingface.co/timm/tf_efficientnet_em.in1k
- Repositorio timm (PyTorch Image Models): https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/tf_efficientnet_em_in1k
