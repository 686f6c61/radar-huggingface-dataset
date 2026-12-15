# mobilint/maxvit_tiny_tf_512_in1k

## Resumen

`mobilint/maxvit_tiny_tf_512_in1k` es una conversión del checkpoint `timm/maxvit_tiny_tf_512.in1k`, un clasificador de imágenes basado en la arquitectura MaxViT (Multi-Axis Vision Transformer) en su variante "tiny" entrenada sobre ImageNet-1k con resolución de entrada de 512x512 píxeles. Lo publica la empresa Mobilint como parte de su catálogo de modelos empaquetados en su formato propietario MXQ (versión 7) para su plataforma de aceleración hardware Aries-RB, y se distribuye a través de Hugging Face bajo licencia Apache-2.0.

El modelo resuelve la tarea de clasificación de imágenes en 1.000 clases de ImageNet. Su relevancia práctica radica en que ofrece un checkpoint listo para desplegar en el runtime de Mobilint con métricas de validación verificadas (top-1 accuracy de 0,85666 sobre las 50.000 muestras de validación de ImageNet), lo que permite a desarrolladores que trabajan con la plataforma Aries-RB disponer de un clasificador precompilado y reproducible sin necesidad de reconvertir el modelo original de PyTorch/timm.

No se trata de un modelo de lenguaje ni multimodal generativo: es exclusivamente un backbone de visión para clasificación, con un tamaño de repositorio de aproximadamente 0,1 GB y un único artefacto de pesos en formato MXQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MaxViT (Multi-Axis Vision Transformer), variante tiny, con entrada de 512x512 |
| Parametros totales | no disponible (el modelo card no los declara explícitamente) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 512x512) |
| Tipos de cuantizacion | no disponible (formato MXQv7; no se detallan niveles de cuantización en la información) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin componente lingüístico) |
| Licencia | Apache-2.0 (el código timm es Apache-2.0; el checkpoint declara apache-2.0) |
| Formato de pesos | MXQv7 (formato propietario de Mobilint), 125.880.167 bytes; SHA-256 `d9aa5da70cb2acaacb0006ce59bdfd23eef5b43c6edf614008e89844903e2874` |

## Arquitectura y entrenamiento

MaxViT es un transformer de visión que combina atención de ventana local con atención de cuadrícula global en un esquema de bloques multi-eje, lo que le permite capturar dependencias tanto locales como de largo alcance en la imagen con un coste computacional más controlado que la atención global completa. La variante "tiny" de la familia MaxViT está diseñada para un compromiso entre precisión y coste de inferencia, y en este caso opera con resolución de entrada de 512x512 píxeles (el sufijo `tf` indica TensorFlow-compatible en la nomenclatura de timm, y `512` la resolución de entrenamiento/evaluación).

El entrenamiento se realizó sobre ImageNet-1k según la model card del autor original. No se dispone en la información proporcionada de detalles sobre el número de tokens o épocas, composición del dataset, ni si hubo técnicas de ajuste adicionales (RLHF, DPO u otras, que no aplican a un clasificador de imágenes). La innovación técnica destacable en esta publicación concreta no está en la arquitectura sino en el pipeline de despliegue: el checkpoint se ha convertido al formato MXQv7 de Mobilint y se ha validado mediante un "release check" (versión 1.5.1, run `20261205T111608Z-dbc94da0`, toolchain `2ce0bc8a4676`) sobre las 50.000 muestras de validación de ImageNet, con modos de ejecución soportados `single`, `multi`, `global4` y `global8`.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia sobre imágenes de entrada de 512x512 píxeles.
- Ejecución en la plataforma Aries-RB de Mobilint con cuatro modos de core soportados: `single`, `multi`, `global4` y `global8`.
- Extracción de características de imagen (el backbone MaxViT puede emplearse como extractor, aunque la model card no lo declara explícitamente como capacidad soportada).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües ni modos de pensamiento: es un modelo puramente discriminativo de visión.
- No dispone de capacidades de visión generativa, detección de objetos, segmentación ni audio.

## Casos de uso

- Clasificación automática de imágenes en pipelines de producción sobre hardware Aries-RB: el modelo llega precompilado en MXQv7 y validado con un top-1 de 0,85666, por lo que puede desplegarse directamente en el runtime de Mobilint sin reconversión.
- Moderación de contenido basada en categorías de ImageNet: como filtro preliminar para etiquetar imágenes entrantes en 1.000 clases y derivar reglas de moderación sobre las clases detectadas.
- Etiquetado asistido de datasets: generación de etiquetas top-1 para grandes volúmenes de imágenes antes de una revisión humana, aprovechando la resolución 512x512 para mayor detalle en objetos pequeños.
- Sistemas de búsqueda visual por similitud: uso del backbone como extractor de embeddings para indexar imágenes y recuperar vecinos cercanos en un espacio de características.
- Clasificación en el borde (edge) con aceleradores dedicados: el tamaño de 0,1 GB y los modos `global4`/`global8` permiten repartir la carga entre varios cores del acelerador para escenarios de bajo consumo.
- Control de calidad industrial por categoría visual: clasificación de piezas o productos en líneas de inspección donde las categorías coinciden con clases de ImageNet o con un subconjunto de ellas.
- Benchmarking y validación de toolchains: el release check documentado (versión 1.5.1, run y toolchain con hash) sirve como referencia reproducible para verificar el comportamiento de nuevas versiones del compilador de Mobilint.

## Benchmarks y rendimiento

Los únicos datos de evaluación disponibles provienen del release check de Mobilint sobre el conjunto de validación completo de ImageNet (50.000 muestras):

| Metrica | Valor |
|---|---|
| Top-1 accuracy (ImageNet, 50.000 muestras) | 0,85666 |
| Retention percent (top-1) | 100,016 % |
| Protocolo | `imagenet/imagenet-top1@1` |
| Conjunto de evaluación | `imagenet/val/all-50000` |

No se han publicado en la información disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el artefacto de pesos ocupa 125.880.167 bytes (aproximadamente 120 MB), por lo que el requisito de memoria es bajo.
- GPU recomendadas: el modelo está empaquetado para la plataforma Aries-RB de Mobilint (acelerador dedicado); no se documentan requisitos para GPU convencionales (A100, H100, RTX 4090) en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; al estar en formato MXQv7 propietario, no es ejecutable directamente con runtimes estándar como PyTorch, ONNX Runtime o llama.cpp sin el runtime de Mobilint.
- Opciones de despliegue: runtime de Mobilint para Aries-RB con modos `single`, `multi`, `global4` y `global8`; no se mencionan vLLM, TGI, Ollama ni llama.cpp (no aplican a un clasificador de imágenes en formato propietario).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Top-1 ImageNet | Licencia | Formato |
|---|---|---|---|---|---|
| mobilint/maxvit_tiny_tf_512_in1k | no disponible | 512x512 | 0,85666 (validado en release check) | Apache-2.0 | MXQv7 |
| timm/maxvit_tiny_tf_512.in1k | no disponible en la informacion | 512x512 | no disponible en la informacion | Apache-2.0 | safetensors/PyTorch (timm) |
| Otras variantes MaxViT de timm (small, base, large) | no disponible en la informacion | 224/512 | no disponible en la informacion | Apache-2.0 | safetensors/PyTorch (timm) |

La comparativa directa con el checkpoint original de timm es la más relevante: misma arquitectura y mismos pesos de origen, pero distinto formato de empaquetado y distinto runtime de ejecución. No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo clasifica en las 1.000 clases de ImageNet-1k; no es aplicable a categorías fuera de ese conjunto sin reentrenamiento o ajuste fino.
- No se documentan sesgos específicos, pero al estar entrenado sobre ImageNet-1k hereda los sesgos de etiquetado y representación de dicho dataset.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en imágenes fuera de distribución o con clases ambiguas.
- El formato MXQv7 es propietario de Mobilint: requiere el runtime y el hardware Aries-RB para su ejecución, lo que limita la portabilidad frente al checkpoint original de timm.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte que "la licencia upstream sigue siendo aplicable; la publicación no otorga derechos adicionales" y que no se registraron términos de dataset en el onboarding, por lo que conviene revisar las condiciones de uso de ImageNet-1k para usos comerciales.
- No se dispone de información sobre cuantización, latencia ni throughput, lo que dificulta estimar el rendimiento en producción sin medirlo directamente en el hardware objetivo.
- El modelo no soporta entrada de texto ni tareas multimodales; cualquier uso que requiera comprensión lingüística queda fuera de su alcance.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/maxvit_tiny_tf_512_in1k
- Checkpoint original en timm: https://huggingface.co/timm/maxvit_tiny_tf_512.in1k
- Repositorio pytorch-image-models (timm): https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Repositorio de modelos de Mobilint (arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/maxvit_tiny_tf_512_in1k
