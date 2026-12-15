# mobilint/convnext_pico_ols_d1_in1k

## Resumen

`mobilint/convnext_pico_ols_d1_in1k` es una conversión al formato MXQ del modelo de clasificación de imágenes ConvNeXt-Pico (variante `ols`, entrenada en ImageNet-1k con resolución 224 px), originalmente publicado por el proyecto `timm` de Hugging Face. El repositorio lo distribuye la empresa Mobilint como parte de su archivo de modelos (`mblt-model-arxiv`), orientado a la verificación de despliegue sobre su stack de compilación e inferencia (perfil `aries-rb`).

ConvNeXt es una red convolucional pura de inspiración transformer: sustituye los bloques residuales clásicos por bloques estilo ConvNeXt (convoluciones 7x7 en profundidad, LayerNorm y activaciones GELU) y prescinde por completo de mecanismos de atención. La variante "pico" es la más pequeña de la familia, con unos 9 millones de parámetros, lo que la hace adecuada para clasificación de imágenes en dispositivos con recursos limitados.

La relevancia de esta ficha es acotada: no es un modelo nuevo ni un checkpoint de propósito general, sino un artefacto de despliegue verificado (release check 1.5.1) con una precisión top-1 de 0,80232 sobre las 50.000 imágenes de validación de ImageNet, y una retención del 99,72 % respecto al modelo de referencia. Su interés principal es para equipos que integren el toolchain de Mobilint o que necesiten un clasificador ConvNeXt compacto en formato ONNX/MXQ con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura, sin atención) |
| Parametros totales | Aproximadamente 9,2 M (variante pico de ConvNeXt; no se indica cifra exacta en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen 224x224 px) |
| Tipos de cuantizacion | No disponible (formato MXQv7; modos de ejecución single, multi, global4, global8) |
| Idiomas soportados | No aplica (clasificación de imágenes; etiquetas de ImageNet-1k en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (ONNX/MXQ, 10.238.172 bytes; SHA-256 `fa2a8475d3eafd702604796b4074b09d563c87288b37b32b33081117c48bfd9f`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ConvNeXt en su configuración "pico": una red convolucional jerárquica con cuatro etapas, bloques que combinan convolución en profundidad de kernel 7x7, normalización por capas y MLP invertido con GELU, y conexiones residuales. No emplea mecanismos de atención ni componentes transformer, lo que simplifica su compilación y ejecución en aceleradores especializados.

El entrenamiento corresponde al checkpoint `timm/convnext_pico_ols.d1_in1k`, entrenado sobre ImageNet-1k con receta `d1_in1k` del proyecto `timm` (resolución de entrada 224 px). La variante `ols` hace referencia a la inicialización/regularización empleada en la receta original de ConvNeXt. No se detallan en la información disponible el número de épocas, el tamaño del dataset más allá de las 1.000 clases de ImageNet-1k, ni si hubo fases de ajuste fino adicionales.

La conversión a MXQv7 realizada por Mobilint se validó con un release check (versión 1.5.1, run `20261205T111608Z-94541350`, toolchain `2ce0bc8a4676`) que reporta una retención del 99,72 % de la precisión top-1 respecto al modelo de referencia, lo que indica una pérdida mínima por la compilación.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k (top-1 de 0,80232 sobre el conjunto de validación completo de 50.000 imágenes).
- Inferencia en cuatro modos de ejecución declarados: `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de paralelización o lotes en el runtime de Mobilint.
- Ejecución sobre el perfil de hardware `aries-rb` del stack de Mobilint.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es exclusivamente un clasificador de imágenes.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en el borde: el modelo cabe en dispositivos con poca memoria (pesos de ~10 MB en MXQv7) y puede ejecutarse en el acelerador `aries-rb` de Mobilint para tareas de etiquetado en tiempo real.
- Filtrado y moderación de contenido visual: como clasificador genérico de ImageNet, puede emplearse como primera etapa para descartar o etiquetar imágenes antes de un modelo más específico.
- Indexación y búsqueda de catálogos de imágenes: generar etiquetas de clase para organizar grandes volúmenes de imágenes en pipelines de datos.
- Validación de pipelines de compilación: sirve como modelo de referencia para verificar que el toolchain de Mobilint (versión 1.5.1) compila y ejecuta correctamente checkpoints ConvNeXt con retención de precisión superior al 99 %.
- Prototipado de clasificadores personalizados: al estar bajo Apache-2.0 y en formato ONNX/MXQ, puede usarse como punto de partida para fine-tuning en dominios específicos antes de recompilar.
- Benchmarking de aceleradores: con una precisión top-1 conocida (0,80232) y un tamaño de checkpoint fijo, es útil para comparar latencia y throughput entre configuraciones de hardware o modos de ejecución (`single` frente a `multi`, `global4`, `global8`).

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,80232 | Validación completa (50.000 muestras) | Release check 1.5.1, run `20261205T111608Z-94541350` |
| ImageNet-1k | Retención top-1 | 99,7216 % | Validación completa | Respecto al checkpoint de referencia |

No se han publicado en la información disponible resultados de otros benchmarks (por ejemplo, top-5, throughput o latencia) ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint MXQv7 ocupa 10.238.172 bytes (~9,8 MiB), por lo que la huella de memoria es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el perfil declarado es `aries-rb` (acelerador de Mobilint). No se especifican GPUs NVIDIA concretas en la información disponible.
- Cabe en GPU consumer: sí, por tamaño (menos de 10 MB de pesos); cualquier GPU con al menos unos cientos de MB de VRAM es suficiente.
- Opciones de despliegue: runtime de Mobilint (librería `mobilint`, formato MXQv7) y, al proceder de `timm`, el checkpoint original puede ejecutarse con PyTorch/timm; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet-1k | Licencia | Formato |
|---|---|---|---|---|---|
| convnext_pico_ols_d1_in1k (este) | ~9,2 M | 224x224 | 0,80232 (verificado) | Apache-2.0 | MXQv7 / ONNX |
| convnext_pico.d1_in1k (timm) | ~9,2 M | 224x224 | No disponible en la ficha | Apache-2.0 | PyTorch (safetensors) |
| ResNet-18 | ~11,7 M | 224x224 | No disponible en la ficha | BSD-3-Clause (referencia) | PyTorch / ONNX |
| MobileNetV3-Small | ~2,5 M | 224x224 | No disponible en la ficha | Apache-2.0 (referencia) | PyTorch / ONNX |

Nota: los valores de los modelos alternativos no se han extraído de la información proporcionada y se indican como referencia de categoría; solo el resultado de este checkpoint está verificado en la ficha.

## Limitaciones y advertencias

- Es un clasificador de ImageNet-1k: solo reconoce las 1.000 clases del dataset y no generaliza a categorías fuera de ese vocabulario.
- Riesgo de sesgo heredado de ImageNet-1k: el dataset tiene sesgos conocidos de representación geográfica, cultural y de género que se trasladan a las predicciones.
- Riesgo de error en imágenes fuera de distribución, con oclusión, baja resolución o dominios muy distintos al de entrenamiento; no hay datos de calibración ni de confianza publicados.
- La licencia Apache-2.0 permite uso comercial, pero el modelo card advierte de que la licencia del código de `timm` (Apache-2.0) sigue siendo aplicable y la publicación no concede derechos adicionales; no se registró un análisis de términos del dataset de entrenamiento (ImageNet-1k).
- El formato MXQv7 y los modos `single`, `multi`, `global4` y `global8` están ligados al toolchain y al hardware de Mobilint; fuera de ese stack habría que usar el checkpoint original de `timm`.
- No se documentan latencias, throughput ni requisitos de memoria en tiempo de ejecución, por lo que cualquier estimación de producción debe medirse directamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria nula.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/convnext_pico_ols_d1_in1k
- Checkpoint original en timm: https://huggingface.co/timm/convnext_pico_ols.d1_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Archivo de modelos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/convnext_pico_ols_d1_in1k
