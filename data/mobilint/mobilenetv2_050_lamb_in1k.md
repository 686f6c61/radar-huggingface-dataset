# mobilint/mobilenetv2_050_lamb_in1k

## Resumen

`mobilint/mobilenetv2_050_lamb_in1k` es una conversión del conocido clasificador de imágenes MobileNetV2 con factor de ancho 0,50, entrenado originalmente con el optimizador LAMB sobre ImageNet-1k y distribuido por el proyecto `timm` (PyTorch Image Models) de Hugging Face. El modelo que nos ocupa no son los pesos originales de PyTorch, sino una compilación empaquetada en formato MXQv7 por la empresa Mobilint para su plataforma de aceleración `aries-rb`.

El interés de esta ficha es doble: por un lado, documenta un checkpoint de clasificación de imágenes muy ligero (el artefacto MXQ ocupa 3.103.276 bytes, aproximadamente 3 MB), pensado para inferencia en hardware de borde o aceleradores dedicados; por otro, sirve como ejemplo de publicación de modelos compilados con metadatos de verificación reproducibles (hash de toolchain, run_id, SHA-256 del artefacto y protocolo de evaluación). La precisión top-1 reportada sobre las 50.000 imágenes de validación de ImageNet es 0,65524, con una retención del 99,38 % respecto al modelo de referencia.

Al ser un modelo de visión por computador y no un modelo de lenguaje, no dispone de ventana de contexto, parámetros activos ni capacidades de generación de texto; las secciones siguientes adaptan la plantilla habitual a esa naturaleza.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (CNN con bloques residuales invertidos y convoluciones separables en profundidad), factor de ancho 0,50 |
| Parámetros totales | no disponible (el artefacto MXQ pesa 3.103.276 bytes) |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes) |
| Tipos de cuantización | no disponible (formato compilado MXQv7; modos soportados: `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no aplica (entrada de imagen, salida de etiquetas de clase ImageNet-1k) |
| Licencia | Apache-2.0 (código de `timm` Apache-2.0; la model card del checkpoint declara `apache-2.0`) |
| Formato de pesos | MXQv7 (artefacto compilado para `aries-rb`); el checkpoint original de `timm` está en PyTorch |

## Arquitectura y entrenamiento

La red subyacente es MobileNetV2 con factor de ancho 0,50, una CNN diseñada para eficiencia computacional que emplea bloques residuales invertidos con convoluciones separables en profundidad y conexiones residuales lineales. El sufijo `lamb_in1k` indica que el entrenamiento se realizó con el optimizador LAMB sobre el conjunto ImageNet-1k (1.000 clases, aproximadamente 1,28 millones de imágenes de entrenamiento y 50.000 de validación). No se dispone de detalles adicionales sobre número de épocas, aumentos de datos, resolución de entrada o receta de entrenamiento en la información proporcionada.

La innovación relevante de esta publicación no está en la arquitectura, sino en el proceso de compilación y verificación: el artefacto MXQv7 se generó con la release 1.5.1 de la toolchain de Mobilint (run `20261205T111608Z-1ec5624e`, hash de toolchain `2ce0bc8a4676`) bajo el esquema de inferencia `all`, y se acompaña de metadatos JSON con SHA-256 del artefacto, identidad de los datos de evaluación (hashes de anotaciones y de la lista de muestras) y métricas de retención frente al modelo de referencia. Los modos `single`, `multi`, `global4` y `global8` corresponden a configuraciones de ejecución del acelerador `aries-rb`.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k (top-1 de 0,65524 sobre el conjunto de validación completo).
- Extracción de características visuales intermedias (el backbone MobileNetV2 es reutilizable para tareas downstream como detección o segmentación, aunque esta publicación no lo documenta explícitamente).
- Inferencia optimizada para el acelerador `aries-rb` de Mobilint en cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües ni modo de razonamiento extendido.
- No dispone de capacidades de visión-lenguaje: la salida es un vector de probabilidades sobre clases, no texto.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el artefacto de ~3 MB y la arquitectura MobileNetV2 0,50 permiten ejecutar inferencia en hardware con recursos muy limitados, integrándose en el acelerador `aries-rb` mediante los modos `single` o `multi` según el presupuesto de latencia.
- Filtrado previo en pipelines de visión: usar el modelo como primera etapa para descartar o etiquetar imágenes antes de pasar a modelos más costosos (detección, OCR, modelos multimodales), reduciendo el coste computacional global.
- Moderación y catalogación automática de contenido: clasificación rápida de imágenes subidas por usuarios en categorías genéricas de ImageNet para enrutamiento, indexación o alertas preliminares.
- Prototipado de modelos de visión en investigación: punto de partida ligero y con licencia permisiva para experimentos de destilación, ajuste fino o comparación de técnicas de compilación sobre `aries-rb`.
- Validación de toolchains de compilación: el paquete incluye metadatos reproducibles (hashes, run_id, protocolo de evaluación) que lo convierten en un caso de prueba útil para verificar que una toolchain de compilación preserva la precisión del modelo original (retención del 99,38 % en top-1).
- Benchmarking de aceleradores: modelo de referencia pequeño y bien conocido para medir throughput y latencia de `aries-rb` en los distintos modos soportados sin la variabilidad de arquitecturas más complejas.
- Educación y demostraciones: ejemplo compacto para explicar el flujo completo desde un checkpoint de `timm` hasta un artefacto compilado y verificado para hardware específico.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,65524 | Validación completa (50.000 muestras) | Release check 1.5.1, run `20261205T111608Z-1ec5624e` |
| ImageNet-1k | Retención top-1 | 99,378 % | Validación completa | Respecto al modelo de referencia |
| ImageNet-1k | Top-5 accuracy | no disponible | — | No reportado en la información proporcionada |

No se han publicado en la información disponible resultados adicionales (top-5, throughput, latencia) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible. El artefacto MXQ ocupa 3,1 MB, por lo que la huella de memoria es mínima, pero no se especifican requisitos de memoria del runtime.
- GPU recomendadas: el modelo está compilado específicamente para el acelerador `aries-rb` de Mobilint; no se documenta compatibilidad con GPU convencionales en el formato MXQv7.
- GPU de consumo: no disponible. Para ejecutar el checkpoint original de `timm` en PyTorch, cualquier GPU consumer moderna es sobrada dado el tamaño de MobileNetV2 0,50, pero esa ruta no está documentada en esta publicación.
- Opciones de despliegue: runtime de Mobilint para `aries-rb` (modos `single`, `multi`, `global4`, `global8`); el checkpoint original puede cargarse con `timm` en PyTorch, aunque no se detalla en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mobilint/mobilenetv2_050_lamb_in1k | MobileNetV2 0,50 (MXQv7) | no disponible (~3 MB el artefacto) | no aplica | 0,65524 (reportado) | Apache-2.0 | Hugging Face, compilado para `aries-rb` |
| timm/mobilenetv2_050.lamb_in1k | MobileNetV2 0,50 (PyTorch) | no disponible en la información | no aplica | no disponible en la información | Apache-2.0 | Hugging Face (`timm`) |
| Otras variantes MobileNetV2 de `timm` (p. ej. `mobilenetv2_100`) | MobileNetV2 con distinto factor de ancho | no disponible en la información | no aplica | no disponible en la información | Apache-2.0 | Hugging Face (`timm`) |

La comparativa se limita a variantes de la misma familia porque la información proporcionada no incluye datos de modelos alternativos (EfficientNet, ResNet, MobileNetV3). El modelo de esta ficha es, en esencia, el checkpoint de `timm` recompilado para `aries-rb`; la diferencia práctica está en el formato y el runtime, no en la arquitectura.

## Limitaciones y advertencias

- El artefacto está compilado para el acelerador `aries-rb` de Mobilint; no es portable a otras plataformas sin recompilación desde el checkpoint original de `timm`.
- La precisión top-1 de 0,65524 corresponde a un modelo con factor de ancho 0,50, por debajo de variantes más grandes de la familia MobileNetV2 y de arquitecturas más recientes; puede ser insuficiente para aplicaciones que exijan alta exactitud.
- Sesgos conocidos: hereda los sesgos de ImageNet-1k en cuanto a distribución de clases, predominancia de ciertas categorías y sesgos culturales o geográficos del dataset; no se documenta análisis de sesgo en la información disponible.
- Riesgo de error en clases fuera de la taxonomía de ImageNet-1k: el modelo siempre asigna una de las 1.000 clases, incluso ante entradas sin relación, sin mecanismo de abstención documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin garantías; la model card indica que la licencia upstream sigue siendo aplicable y que la publicación no concede derechos adicionales. No se registraron términos específicos del dataset de entrenamiento (ImageNet-1k) en el onboarding, lo que conviene verificar antes de un uso comercial a gran escala.
- El repositorio figura con 0 descargas y 0 likes y un tamaño de 0,0 GB en la ficha de Hugging Face, lo que sugiere una publicación muy reciente o de nicho; la comunidad y el soporte asociados son mínimos.
- No se documentan requisitos de resolución de entrada, normalización ni preprocesado; deben consultarse en la documentación de `timm` para el checkpoint original.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/mobilenetv2_050_lamb_in1k
- Checkpoint original en `timm`: https://huggingface.co/timm/mobilenetv2_050.lamb_in1k
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia de `timm` (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/mobilenetv2_050_lamb_in1k
