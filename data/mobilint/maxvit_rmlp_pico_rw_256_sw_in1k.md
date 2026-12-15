# mobilint/maxvit_rmlp_pico_rw_256_sw_in1k

## Resumen

`mobilint/maxvit_rmlp_pico_rw_256_sw_in1k` es una conversión a formato ONNX/MXQ del conocido modelo de clasificación de imágenes MaxViT en su variante "pico" con Relative Position Bias y ventana deslizante (sw), originalmente publicado por la librería `timm` de Hugging Face y entrenado sobre ImageNet-1k a resolución 256x256. El modelo lo redistribuye Mobilint dentro de su catálogo de modelos compilados para su runtime y aceleradores (etiqueta `aries-rb`), empaquetando los pesos en el formato propietario MXQv7.

Se trata de un clasificador de imágenes puro (no un modelo generativo): recibe una imagen y devuelve las probabilidades de las 1.000 clases de ImageNet. Su interés radica en que ofrece un backbone híbrido conv-attention muy eficiente en parámetros (variante "pico", la más pequeña de la familia MaxViT) con una precisión Top-1 de 0,80306 verificada sobre las 50.000 imágenes de validación de ImageNet, lo que lo hace atractivo para despliegue en dispositivos con recursos limitados.

La ficha es relevante para desarrolladores que evalúan modelos de visión compactos para producción: el checkpoint está listo para el runtime de Mobilint, mantiene la licencia Apache-2.0 del original y publica métricas reproducibles con hash de toolchain y de dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MaxViT (híbrida convolución + atención por bloques, variante pico con Relative Position Bias y ventana deslizante) |
| Parametros totales | no disponible (la variante pico de MaxViT en timm ronda los 9-10 M, dato no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 256x256) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario de Mobilint; no se detallan niveles de cuantización) |
| Idiomas soportados | no disponible (clasificación de imágenes; etiquetas de ImageNet en inglés) |
| Licencia | Apache-2.0 (código timm Apache-2.0; checkpoint declara apache-2.0) |
| Formato de pesos | MXQv7 (ONNX compilado para runtime Mobilint); tamaño 17.684.749 bytes |

## Arquitectura y entrenamiento

MaxViT es una arquitectura híbrida que combina bloques de convolución y bloques de atención multi-eje (MBConv + atención por ventanas locales y dilatadas) organizados en una jerarquía de cuatro etapas. La variante `rmlp` incorpora Relative Position Bias en los bloques de atención, y `rw`/`sw` indican ventana deslizante (shifted window) para capturar contexto entre ventanas adyacentes. La resolución de entrada es 256x256 y el modelo está entrenado sobre ImageNet-1k (1.000 clases).

El checkpoint original proviene de `pytorch-image-models` (timm) y fue entrenado por Hugging Face con la receta estándar de ImageNet-1k; no se documenta en la información disponible el número exacto de tokens/imágenes vistas, el uso de augmentations específicas ni si hubo fine-tuning adicional. Mobilint realiza una conversión y compilación al formato MXQv7 con modos de ejecución soportados `single`, `multi`, `global4` y `global8`, y publica una verificación de release (release 1.5.1, run `20261205T111608Z-ad8e040c`, toolchain `2ce0bc8a4676`) con retención de precisión del 99,709 % respecto al modelo de referencia.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k (entrada 256x256).
- Extracción de características visuales como backbone (la arquitectura MaxViT es reutilizable para detección, segmentación y tareas downstream, aunque este checkpoint está afinado para clasificación).
- Inferencia compilada para el runtime de Mobilint con modos `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües ni de procesamiento de audio o vídeo.
- No incluye modo "thinking" ni etiquetas think (es un modelo discriminativo, no generativo).

## Casos de uso

- Clasificación automática de imágenes en pipelines de visión por computador: el modelo devuelve probabilidades sobre 1.000 clases de ImageNet con 0,80306 de Top-1, adecuado como clasificador genérico de primer nivel en aplicaciones de etiquetado.
- Filtrado y moderación de contenido visual: puede usarse como primera etapa para descartar o marcar imágenes por categoría antes de un modelo más costoso, gracias a su tamaño compacto (17,7 MB en MXQv7).
- Backbone para fine-tuning en dominios específicos: al ser un MaxViT pico con licencia Apache-2.0, se puede reentrenar la cabeza de clasificación sobre datasets propios (productos, defectos industriales, especies) partiendo de los pesos preentrenados en ImageNet.
- Despliegue en dispositivos edge con aceleradores Mobilint: el formato MXQv7 y los modos `single`/`multi`/`global4`/`global8` están pensados para ejecución en hardware Aries-RB, útil en cámaras inteligentes o sistemas embebidos.
- Preprocesado en pipelines de búsqueda visual: generar embeddings o etiquetas de imágenes para indexación y recuperación, usando el modelo como extractor de características.
- Validación de calidad en líneas de producción: clasificación de imágenes de cámara industrial para detectar categorías conocidas, con la ventaja de una huella de memoria reducida.
- Benchmarking y verificación de toolchains: el checkpoint incluye hashes de dataset y toolchain, por lo que sirve como caso de prueba reproducible para validar compiladores y runtimes de inferencia.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto |
|---|---|---|---|
| ImageNet-1k (val) | Top-1 accuracy | 0,80306 | 50.000 muestras |
| Retención vs. referencia | Top-1 accuracy retention | 99,709 % | — |

No se han publicado en la información disponible resultados de otros benchmarks (Top-5, throughput, latencia) ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el checkpoint MXQv7 ocupa 17.684.749 bytes (~17,7 MB), por lo que la huella en memoria es muy reducida y cabe en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el modelo está orientado a aceleradores Mobilint (Aries-RB) y a ejecución vía runtime propietario. En GPU convencional requeriría exportación/ejecución ONNX compatible.
- Cabe en GPU consumer: sí, por tamaño (17,7 MB) es apto para cualquier GPU consumer (RTX 3060, RTX 4090, etc.) si se dispone de un runtime ONNX compatible.
- Opciones de despliegue: runtime Mobilint (`aries-rb`, modos `single`, `multi`, `global4`, `global8`); ONNX Runtime si se exporta el grafo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLM, no aplicables).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/maxvit_rmlp_pico_rw_256_sw_in1k | no disponible (variante pico) | 256x256 | 0,80306 | Apache-2.0 | Hugging Face (MXQv7) |
| timm/maxvit_rmlp_pico_rw_256.sw_in1k (original) | no disponible | 256x256 | no disponible en esta ficha | Apache-2.0 | Hugging Face (PyTorch) |
| Otras variantes MaxViT (timm) | no disponible | 224/256/384 | no disponible | Apache-2.0 | Hugging Face |

No se dispone en la información proporcionada de datos de benchmarks de los modelos comparables, por lo que la comparativa se limita a licencia y formato de publicación.

## Limitaciones y advertencias

- Es un clasificador de ImageNet-1k: no genera texto ni responde preguntas; cualquier uso fuera de clasificación requiere fine-tuning.
- Riesgo de sesgo heredado del dataset ImageNet-1k (desequilibrios de clases, sesgos culturales y de representación).
- Riesgo de alucinación en sentido estricto no aplica (modelo discriminativo), pero sí puede asignar etiquetas erróneas con alta confianza en imágenes fuera de distribución.
- Limitación de entrada: resolución fija 256x256; imágenes de mayor resolución deben redimensionarse.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte que "publication grants no additional rights" y que la licencia upstream de timm sigue siendo aplicable; conviene revisar los términos del dataset ImageNet-1k para usos comerciales.
- El formato MXQv7 es propietario de Mobilint: la portabilidad a otros runtimes depende de disponer de herramientas de conversión; no se garantiza ejecución directa en ONNX Runtime estándar.
- No se documentan términos del dataset de entrenamiento ("No dataset terms finding was recorded at onboarding"), lo que supone un caveat para auditorías de cumplimiento en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/maxvit_rmlp_pico_rw_256_sw_in1k
- Modelo original en timm: https://huggingface.co/timm/maxvit_rmlp_pico_rw_256.sw_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/maxvit_rmlp_pico_rw_256_sw_in1k
