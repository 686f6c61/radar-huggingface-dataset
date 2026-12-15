# mobilint/resnet50s_gluon_in1k

## Resumen

`mobilint/resnet50s_gluon_in1k` es una conversión y empaquetado del modelo de clasificación de imágenes ResNet-50s (variante "Gluon") entrenado sobre ImageNet-1k, originalmente publicado por el proyecto `timm` (Hugging Face PyTorch Image Models) y redistribuido por Mobilint en su formato propietario MXQv7 para su plataforma de aceleración NPU Aries-RB. No es un modelo de lenguaje: es una red convolucional clásica de visión por computador cuya finalidad es asignar una de las 1000 clases de ImageNet a una imagen de entrada.

El interés de esta ficha radica en que Mobilint publica el artefacto ya compilado y verificado ("release check 1.5.1"), con métricas reproducibles sobre el conjunto de validación completo de ImageNet (50.000 muestras) y un resultado de top-1 accuracy de 0,78664, además de modos de ejecución específicos para su hardware (`single`, `multi`, `global4`, `global8`). Es, por tanto, un modelo orientado a despliegue en inferencia de borde con aceleradores de Mobilint más que a investigación o ajuste fino.

La relevancia práctica es limitada fuera de ese ecosistema: el formato MXQv7 y la librería `mobilint` no son estándar, y el checkpoint no incluye pesos en safetensors ni GGUF. Quien necesite el ResNet-50s de Gluon en PyTorch debería acudir al repositorio original de `timm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50s (variante "Gluon" de ResNet-50, red convolucional residual) |
| Parametros totales | no disponible (el tamaño del artefacto MXQ es de 26.731.881 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7 precompilado; no se documentan niveles de cuantización) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es ResNet-50s, una variante de ResNet-50 con ajustes de "ResNet-D"/deep stem introducidos en los modelos Gluon de `timm`. Se trata de una red convolucional residual con bloques bottleneck, sin mecanismos de atención ni componentes transformer. El modelo original fue entrenado sobre ImageNet-1k (1000 clases) por el equipo de `timm`; la model card de Mobilint no aporta detalles adicionales sobre el número de épocas, el pipeline de aumentos de datos, la función de pérdida ni si hubo destilación o recorte de canales.

El artefacto publicado por Mobilint es el resultado de compilar el checkpoint original al formato MXQv7 mediante su toolchain (hash `2ce0bc8a4676`, release check 1.5.1, run `20261205T111608Z-c447728a`). La compilación soporta cuatro modos de ejecución en la NPU Aries-RB: `single`, `multi`, `global4` y `global8`. El SHA-256 del artefacto es `385e788b11a13ef2e0beb637df1b33a541be13e701859858842a1a69558e4500`. No se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.), lo cual es coherente con un modelo convolucional clásico.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k (pipeline `image-classification`).
- Inferencia sobre acelerador NPU Aries-RB de Mobilint en cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`).
- Ejecución compilada y verificada mediante release check, con métricas reproducibles sobre el conjunto de validación completo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo "thinking", visión generativa, audio ni otras capacidades multimodales más allá de la clasificación de imagen.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde con NPU Aries-RB: el modelo está compilado en MXQv7 y verificado para esa plataforma, por lo que puede desplegarse directamente en el runtime de Mobilint sin conversión adicional.
- Etiquetado automático de imágenes en pipelines de datos: con un top-1 de 0,78664 sobre ImageNet-1k, es adecuado para preetiquetar grandes volúmenes de imágenes antes de una revisión humana o de un ajuste fino posterior.
- Filtrado y moderación de contenido por categoría: al mapear la imagen a una de las 1000 clases de ImageNet, puede usarse como primera etapa para descartar o enrutar contenido (por ejemplo, detectar categorías no deseadas) antes de modelos más costosos.
- Control de calidad en líneas de producción industrial: clasificación de piezas o productos en categorías predefinidas cuando estas se alinean con clases de ImageNet o tras un ajuste fino de la cabeza clasificadora.
- Sistema de búsqueda visual por similitud: las representaciones intermedias de la red pueden extraerse (si el runtime lo permite) para indexar imágenes y recuperar vecinos cercanos.
- Benchmark de referencia en evaluación de hardware: al publicarse con protocolo y hashes de datos de evaluación, sirve como punto de comparación reproducible para medir el rendimiento de la NPU Aries-RB frente a otras plataformas.
- Prototipado de aplicaciones de visión en entornos con restricciones de cómputo: al ser una CNN de tamaño moderado (artefacto de ~26,7 MB), encaja en dispositivos con memoria limitada.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k (validación) | Top-1 accuracy | 0,78664 | 50.000 muestras | Release check 1.5.1, run `20261205T111608Z-c447728a` |
| ImageNet-1k (validación) | Retención top-1 | 99,954 % | 50.000 muestras | Respecto al modelo de referencia |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQv7 ocupa 26.731.881 bytes (~25,5 MiB), por lo que la huella de memoria del modelo es reducida, pero no se documenta el consumo total del runtime.
- GPU recomendadas: no aplica; el artefacto está compilado para la NPU Aries-RB de Mobilint y no se distribuyen pesos en formatos estándar (safetensors, GGUF) para GPU convencionales.
- Cabe en GPU de consumo: no disponible; no hay checkpoint en PyTorch/ONNX estándar en este repositorio que permita ejecutarlo en una RTX 4090 u otra GPU de consumo sin recurrir al repositorio original de `timm`.
- Opciones de despliegue: runtime y librería `mobilint` sobre NPU Aries-RB. No se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Top-1 ImageNet | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| mobilint/resnet50s_gluon_in1k | no disponible | imagen (clasificación) | 0,78664 (verificado) | Apache-2.0 | MXQv7, NPU Aries-RB |
| timm/resnet50s.gluon_in1k | no disponible | imagen (clasificación) | no disponible en esta ficha | Apache-2.0 | PyTorch (safetensors), público |
| ResNet-50 estándar (referencia) | ~25,6 M | imagen (clasificación) | no disponible en esta ficha | Apache-2.0 (timm) | PyTorch, público |

La comparativa se limita a señalar que este artefacto es una recompilación del modelo de `timm` para hardware específico; no se dispone de métricas de los modelos alternativos en la información proporcionada, por lo que no se ofrece una comparación numérica detallada.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado sobre ImageNet-1k, hereda los sesgos de ese conjunto (desequilibrio de clases, sesgos geográficos y culturales en las anotaciones). No se documenta un análisis de sesgo específico.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea en imágenes fuera de dominio o ambiguas; el top-1 de 0,78664 implica aproximadamente un 21 % de errores en ImageNet-1k.
- Limitaciones de contexto o idioma: no aplica (modelo de visión); la entrada debe ser una imagen compatible con el preprocesado esperado por el runtime de Mobilint.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte de que la licencia del upstream (código de `timm`) sigue siendo aplicable y que la publicación no concede derechos adicionales. No se registró un hallazgo sobre los términos del dataset de entrenamiento (ImageNet-1k) en el onboarding.
- Caveats para producción: el formato MXQv7 y la librería `mobilint` son propietarios y específicos de la NPU Aries-RB; el modelo no es portable a otros runtimes sin reconversión. No se documentan niveles de cuantización ni precisión numérica del artefacto compilado. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB pese a que el artefacto declarado ocupa ~26,7 MB, lo que sugiere que los pesos pueden no estar incluidos en el repositorio de Hugging Face y residir únicamente en el repositorio de arXiv de Mobilint.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/resnet50s_gluon_in1k
- Modelo original en timm: https://huggingface.co/timm/resnet50s.gluon_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en Mobilint arXiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnet50s_gluon_in1k
