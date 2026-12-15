# mobilint/hrnet_w44_ms_in1k

## Resumen

`mobilint/hrnet_w44_ms_in1k` es una conversión y empaquetado del modelo de clasificación de imágenes HRNet-W44 entrenado con recetas de `timm` sobre ImageNet-1k, publicado por Mobilint como artefacto ONNX/MXQ para su cadena de herramientas y su hardware Aries-RB. No es un modelo de lenguaje: es una red convolucional de visión dedicada a clasificación de imágenes en 1.000 clases, con un tamaño de repositorio de aproximadamente 0,1 GB y un único fichero de pesos de 90.178.022 bytes.

Su relevancia es de despliegue: Mobilint no entrena un modelo nuevo, sino que verifica y empaqueta el checkpoint de `timm/hrnet_w44.ms_in1k` en formato MXQv7 con modos de ejecución `single`, `multi`, `global4` y `global8`, y publica una medición reproducible de precisión top-1 sobre las 50.000 imágenes de validación de ImageNet (0,78882, con una retención del 99,997 % respecto al modelo de referencia). La licencia declarada en la model card del checkpoint es MIT, mientras que el código de `timm` es Apache-2.0.

Para un desarrollador, el interés está en disponer de un clasificador de imágenes con precisión conocida y verificada, listo para integrarse en pipelines de inferencia sobre aceleradores Aries-RB, sin necesidad de reentrenar ni de reconstruir el grafo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HRNet (High-Resolution Network), variante W44, con receta de entrenamiento `ms_in1k` de timm |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (el artefacto publicado es MXQv7; no se detallan niveles de cuantización) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente lingüístico) |
| Licencia | MIT declarada en la model card del checkpoint; código de timm bajo Apache-2.0 |
| Formato de pesos | ONNX y MXQv7 (fichero de 90.178.022 bytes, SHA-256 `b9be3c139b081f09bbb9222231ba17c53380c2882197caf924550b3db42a9aca`) |

## Arquitectura y entrenamiento

HRNet (High-Resolution Network) es una red convolucional que mantiene en paralelo ramas de alta resolución a lo largo de toda la red, en lugar de reducir la resolución y recuperarla mediante decodificadores. La variante W44 indica el ancho de los canales de las ramas; la receta `ms_in1k` de `timm` corresponde a un entrenamiento sobre ImageNet-1k con un esquema de aumento de datos y regularización estandarizado (random erasing, mixup/cutmix, etiquetado suave y decodificación por media móvil de pesos, según la receta habitual de timm para `ms_in1k`). No se dispone de detalles adicionales del entrenamiento en la información proporcionada.

El artefacto publicado no añade entrenamiento: es una conversión del checkpoint original a ONNX y su empaquetado en MXQv7 mediante la cadena de herramientas de Mobilint (release check 1.5.1, run `20261205T111608Z-e1d35fc9`, toolchain `2ce0bc8a4676`). El paquete declara soporte para los modos de ejecución `single`, `multi`, `global4` y `global8`, que corresponden a distintas configuraciones de paralelismo o reparto de cómputo en el hardware Aries-RB. No se documentan innovaciones técnicas propias más allá del proceso de compilación y verificación.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k, con salida de probabilidades por clase.
- Extracción de características visuales intermedias, aprovechable para tareas downstream (detección, segmentación, recuperación de imágenes) si se accede a capas internas del grafo ONNX.
- Inferencia sobre aceleradores Aries-RB mediante la librería `mobilint`, con cuatro modos de ejecución declarados.
- No soporta generación de texto, razonamiento, código, matemáticas ni diálogo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de visión-lenguaje: es un clasificador puro de imagen a etiqueta.
- No dispone de modo de pensamiento ni de procesamiento de audio.

## Casos de uso

- Moderación de contenido en plataformas de imágenes: el modelo clasifica cada imagen en las 1.000 categorías de ImageNet y permite filtrar categorías sensibles antes de la publicación, con una precisión top-1 verificada de 0,78882 sobre el conjunto de validación estándar.
- Etiquetado automático de catálogos de producto: para inventarios fotográficos, la salida top-k puede usarse como sugerencia de categoría que un operador confirma, reduciendo el tiempo de catalogación manual.
- Clasificación en el borde sobre Aries-RB: al estar empaquetado en MXQv7 con modos `single`, `multi`, `global4` y `global8`, puede desplegarse en dispositivos con ese acelerador para tareas de inspección visual en planta o en cámara.
- Preprocesado para pipelines de visión: como extractor de características previo a un modelo de recuperación o de detección, usando las representaciones de las ramas de alta resolución de HRNet.
- Control de calidad en líneas de fabricación: clasificación de piezas o defectos en categorías predefinidas, siempre que las clases relevantes estén cubiertas por el vocabulario de ImageNet o se realice un ajuste fino posterior.
- Filtrado y organización de grandes archivos fotográficos: clasificación por lotes para agrupar imágenes por contenido antes de un análisis más costoso, aprovechando el tamaño reducido del artefacto (90 MB) para procesar volúmenes altos.
- Evaluación comparativa de aceleradores: el modelo sirve como referencia reproducible (SHA-256 y run de verificación publicados) para medir latencia y throughput de un despliegue Aries-RB frente a la línea base del release check 1.5.1.

## Benchmarks y rendimiento

| Benchmark | Conjunto | Metrica | Resultado |
|---|---|---|---|
| ImageNet top-1 | ImageNet val, 50.000 muestras | top1_accuracy | 0,78882 |
| Retencion respecto al modelo de referencia | ImageNet val | retention_percent | 99,9975 % |

Los datos provienen del release check 1.5.1 (run `20261205T111608Z-e1d35fc9`, toolchain `2ce0bc8a4676`). El protocolo declarado es `imagenet/imagenet-top1@1` sobre `imagenet/val/all-50000`, con hashes de anotaciones y de lista de muestras publicados. No se han publicado resultados adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero de pesos ocupa 90.178.022 bytes (aproximadamente 86 MiB), por lo que el modelo cabe holgadamente en cualquier GPU con más de 1 GB de memoria libre, incluidas las integradas.
- GPU recomendadas: el artefacto está orientado a aceleradores Aries-RB de Mobilint; para ejecución ONNX genérica puede usarse cualquier GPU NVIDIA con soporte CUDA, o CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo, series RTX 30/40) y en GPUs de gama baja, dado el tamaño del modelo.
- Opciones de despliegue: runtime `mobilint` para Aries-RB; ONNX Runtime, TensorRT o cualquier runtime compatible con ONNX para el fichero ONNX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imágenes.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mobilint/hrnet_w44_ms_in1k | HRNet-W44 | no disponible | no aplica | 0,78882 (verificado en este artefacto) | MIT (checkpoint), Apache-2.0 (código timm) | Hugging Face, formato ONNX/MXQv7 |
| timm/hrnet_w44.ms_in1k | HRNet-W44 | no disponible | no aplica | no disponible en esta ficha | MIT (checkpoint) | Hugging Face, pesos PyTorch |
| Otras variantes HRNet de timm (w18, w32) | HRNet | no disponible | no aplica | no disponible en esta ficha | MIT (checkpoint) | Hugging Face |
| ResNet-50 (referencia de la misma familia de recetas `ms_in1k`) | ResNet | no disponible | no aplica | no disponible en esta ficha | variable según checkpoint | Hugging Face |

La comparación se limita a la familia HRNet de timm, ya que no se dispone de cifras de benchmarks de los modelos alternativos en la información proporcionada. El artefacto de Mobilint se distingue del checkpoint original por el empaquetado MXQv7, los modos de ejecución para Aries-RB y la verificación reproducible con hash.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo en la información proporcionada; al estar entrenado sobre ImageNet-1k, hereda los sesgos de etiquetado y de representación de ese conjunto.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación incorrecta en clases poco representadas o en imágenes fuera de dominio; la precisión top-1 es 0,78882, lo que implica un 21 % de errores top-1 sobre ImageNet.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni tiene ventana de contexto; las etiquetas de salida están fijas a las 1.000 clases de ImageNet-1k y no se pueden ampliar sin reentrenar.
- Restricciones de licencia: la model card del checkpoint declara MIT, pero el código de timm es Apache-2.0 y la publicación de Mobilint indica que la licencia upstream sigue siendo aplicable y que la publicación no concede derechos adicionales. No se registró un hallazgo de términos del dataset ImageNet-1k en el onboarding, por lo que conviene revisar los términos de uso de ImageNet antes de un despliegue comercial.
- Caveats para producción: el artefacto está empaquetado para la cadena de herramientas y el hardware de Mobilint (modos `single`, `multi`, `global4`, `global8`); fuera de ese entorno debe usarse el fichero ONNX o el checkpoint original de timm. No se documentan requisitos de preprocesado (normalización, tamaño de entrada) en la información disponible, por lo que deben tomarse de la receta `ms_in1k` de timm. El modelo no incluye cabecera de detección ni segmentación.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/hrnet_w44_ms_in1k
- Checkpoint original en timm: https://huggingface.co/timm/hrnet_w44.ms_in1k
- Repositorio de pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/hrnet_w44_ms_in1k
