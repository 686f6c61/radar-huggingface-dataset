# mobilint/inception_next_atto_sail_in1k

## Resumen

`mobilint/inception_next_atto_sail_in1k` es una conversión a formato MXQ del checkpoint `inception_next_atto.sail_in1k` de la librería timm (PyTorch Image Models), publicada por Mobilint para su plataforma de aceleración Aries-RB. Se trata de un clasificador de imágenes basado en la arquitectura InceptionNeXt en su variante más pequeña ("atto"), entrenada sobre ImageNet-1k y con la receta de entrenamiento SAIL (timm).

El modelo no es una nueva arquitectura ni un entrenamiento propio de Mobilint: es un artefacto de despliegue que empaqueta los pesos originales de timm en el formato propietario MXQv7, con modos de ejecución precompilados (`single`, `multi`, `global4`, `global8`) para el hardware Aries-RB. Su relevancia es práctica: permite ejecutar un clasificador de imágenes ligero y bien conocido sobre el acelerador de Mobilint sin necesidad de recompilar el grafo.

El checkpoint ocupa unos 7,4 MB en disco (7.387.384 bytes) y alcanza un 74,862 % de top-1 accuracy sobre las 50.000 imágenes de validación de ImageNet, según la verificación de release 1.5.1 del propio autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | InceptionNeXt (variante atto), red convolucional híbrida Inception + ConvNeXt |
| Parámetros totales | no disponible (variante atto de InceptionNeXt en timm) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes) |
| Tipos de cuantización | no disponible (formato MXQv7 propietario; modos `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`); el checkpoint original de timm está en safetensors/PyTorch |
| Tarea | Clasificación de imágenes (ImageNet-1k, 1.000 clases) |
| Tamaño del artefacto | 7.387.384 bytes |
| SHA-256 | `359a1e1d25c1c490bba0304b99d1adea9c403db7053b2f760724e211748e4e9a` |

## Arquitectura y entrenamiento

InceptionNeXt es una arquitectura convolucional que combina la idea de los bloques Inception (convoluciones en paralelo de distintos tamaños de kernel) con el diseño de ConvNeXt. La clave es la descomposición de una convolución grande (por ejemplo, 7x7) en dos convoluciones en forma de banda (1x7 y 7x1) ejecutadas en paralelo, lo que reduce el coste computacional manteniendo el campo receptivo. La variante "atto" es la de menor profundidad y número de canales de la familia.

El entrenamiento corresponde a la receta SAIL de timm sobre ImageNet-1k, con los hiperparámetros estándar de esa familia (no se detallan en la información disponible el número de épocas, el optimizador, el uso de augmentations o de técnicas como EMA o mixup). No se indica que haya habido RLHF, DPO ni ajuste por preferencias, algo esperable en un clasificador supervisado.

La innovación relevante de esta publicación no está en el modelo sino en el empaquetado: Mobilint compila el grafo a MXQv7 y ofrece cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) que presumiblemente controlan el nivel de paralelismo o de agregación de operaciones sobre el acelerador Aries-RB. La verificación de release reporta una retención de top-1 del 99,347 % respecto al modelo de referencia, es decir, la conversión introduce una pérdida de precisión de aproximadamente 0,65 puntos porcentuales.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Extracción de características visuales intermedias (el backbone InceptionNeXt puede reutilizarse para tareas downstream si se accede a los pesos originales de timm).
- Inferencia sobre el acelerador Aries-RB de Mobilint mediante el formato MXQv7.
- Ejecución en cuatro modos precompilados (`single`, `multi`, `global4`, `global8`).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de visión generativo ni de salida en lenguaje natural: solo devuelve logits o etiquetas de clase.

## Casos de uso

- Clasificación de imágenes en el borde sobre hardware Aries-RB: el modelo cabe en 7,4 MB y está precompilado para el acelerador, lo que permite desplegar un clasificador de 1.000 clases en dispositivos con recursos limitados sin necesidad de toolchain de compilación en el dispositivo.
- Filtrado y enrutado de imágenes en pipelines de datos: usar el top-1 para descartar o etiquetar imágenes antes de pasarlas a un modelo mayor (por ejemplo, un VLM), reduciendo el coste computacional del pipeline.
- Moderación de contenido por categoría visual: clasificar imágenes entrantes en clases de ImageNet y aplicar reglas sobre las categorías sensibles como primera capa de un sistema de moderación.
- Indexación y búsqueda visual: emplear las características del backbone para construir un índice vectorial de imágenes y recuperar vecinos cercanos por similitud.
- Control de calidad en líneas de inspección: clasificar productos o defectos en categorías predefinidas cuando el dominio se alinea con las clases de ImageNet o tras un ajuste fino del checkpoint original de timm.
- Benchmarking de la plataforma Aries-RB: el modelo sirve como referencia reproducible (top-1 74,862 % sobre ImageNet val) para validar el rendimiento y la fidelidad numérica del compilador MXQv7 frente al checkpoint de timm.
- Prototipado de aplicaciones de visión en investigación: punto de partida ligero para experimentos de clasificación antes de escalar a variantes mayores de InceptionNeXt.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 74,862 % | Release check 1.5.1, run `20261205T111608Z-ea897bce`, toolchain `2ce0bc8a4676` |
| Retención frente al modelo de referencia | Top-1 | 99,347 % | Pérdida de ~0,65 puntos por la conversión a MXQv7 |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el artefacto pesa 7,4 MB, por lo que el consumo de memoria será muy reducido, pero no se especifica la huella real en el acelerador.
- GPU recomendadas: el modelo está compilado específicamente para el acelerador Aries-RB de Mobilint; no se indica compatibilidad con GPU NVIDIA o AMD.
- Cabe en GPU consumer: no disponible (el formato MXQv7 es propietario y no se distribuye en GGUF ni en safetensors en este repositorio).
- Opciones de despliegue: runtime de Mobilint para Aries-RB con los modos `single`, `multi`, `global4` y `global8`. Para ejecutar el modelo original en GPU convencional habría que usar el checkpoint de timm (`timm/inception_next_atto.sail_in1k`) con PyTorch o exportarlo a ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inception_next_atto_sail_in1k (este) | no disponible (atto) | imagen 224x224 (estándar timm) | 74,862 % (MXQv7, Aries-RB) | Apache-2.0 | Hugging Face (MXQv7) |
| timm/inception_next_atto.sail_in1k | no disponible (atto) | imagen 224x224 | no disponible en la información | Apache-2.0 | Hugging Face (safetensors/PyTorch) |
| Otras variantes InceptionNeXt de timm (tiny, small, base) | mayores que atto | imagen 224x224 | no disponible en la información | Apache-2.0 | Hugging Face |
| ConvNeXt atto/femto (timm) | similar orden de magnitud | imagen 224x224 | no disponible en la información | Apache-2.0 | Hugging Face |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; solo se conoce el resultado de este artefacto concreto.

## Limitaciones y advertencias

- El modelo solo clasifica en las 1.000 clases de ImageNet-1k; cualquier dominio fuera de esas categorías requerirá ajuste fino del checkpoint original de timm.
- La conversión a MXQv7 introduce una pérdida de precisión de aproximadamente 0,65 puntos de top-1 respecto al modelo de referencia (retención del 99,347 %).
- El formato MXQv7 es propietario de Mobilint y está compilado para Aries-RB; no es portable a otras plataformas sin volver al checkpoint original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el artefacto no incluye documentación sobre sesgos, robustez ni evaluación fuera de ImageNet.
- No se registraron términos de uso del dataset de entrenamiento (ImageNet-1k) en el onboarding; conviene revisar las condiciones de ImageNet para usos comerciales.
- La licencia Apache-2.0 cubre el código de timm y el checkpoint según la model card, pero la publicación no otorga derechos adicionales sobre los datos de entrenamiento.
- No hay información sobre calibración, comportamiento ante imágenes fuera de distribución ni métricas de robustez (corrupción, adversariales).

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/inception_next_atto_sail_in1k
- Checkpoint original de timm: https://huggingface.co/timm/inception_next_atto.sail_in1k
- Repositorio timm (PyTorch Image Models): https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/inception_next_atto_sail_in1k
