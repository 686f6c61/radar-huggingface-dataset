# mobilint/maxxvit_rmlp_small_rw_256_sw_in1k

## Resumen

`maxxvit_rmlp_small_rw_256_sw_in1k` es una conversión al formato MXQv7 (ONNX-like propietario de Mobilint) del conocido modelo de clasificación de imágenes MaxViT-Small de la librería timm, originalmente entrenado sobre ImageNet-1k. Lo publica la empresa Mobilint dentro de su catálogo de modelos verificados para su acelerador Aries-RB, con el objetivo de ofrecer una versión lista para desplegar en su toolchain de compilación e inferencia.

El modelo original es un híbrido de atención por ventanas (windowed attention) y atención global en bloque (grid attention), con aproximadamente 30 millones de parámetros y entrada de 256×256 píxeles. La conversión mantiene una precisión top-1 de 0,84574 sobre las 50.000 imágenes de validación de ImageNet, lo que supone una retención del 99,92 % respecto al checkpoint original de timm.

Su relevancia es acotada: no es un modelo novedoso de IA generativa, sino un artefacto de despliegue para hardware específico. Resulta útil para desarrolladores que integren el SDK de Mobilint y necesiten un backbone de clasificación de imágenes ya validado y con hash verificable, pero no aporta innovaciones de arquitectura ni datos de entrenamiento nuevos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MaxViT (híbrido de atención por ventanas y atención global en bloque, con RMLP y squeeze-excitation) |
| Parametros totales | no disponible en la ficha (la variante Small de MaxViT ronda los 30 M, dato no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 256×256) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (120.481.656 bytes; SHA-256 `0a98acf9932e5728b35fe193bbbfd68e3f7dc2ce98abf30f204ab729c0607667`) |

## Arquitectura y entrenamiento

El modelo subyacente es un MaxViT-Small con entrenamiento en dos fases (RMLP) y pesos preentrenados con el esquema `sw_in1k` de timm, es decir, entrenado sobre ImageNet-1k con la receta estándar de la librería. La arquitectura combina bloques de atención local por ventanas con bloques de atención global sobre una rejilla reducida, lo que permite capturar dependencias de largo alcance sin la complejidad cuadrática de la atención completa. Incluye capas RMLP (Residual Multi-Layer Perceptron) y squeeze-excitation en los bloques, según la definición estándar de MaxViT en timm.

No se dispone de información sobre el número exacto de tokens vistos, composición del dataset más allá de ImageNet-1k, ni sobre si hubo etapas de ajuste fino adicionales. El proceso de conversión a MXQv7 lo realiza el toolchain de Mobilint (hash `2ce0bc8a4676`, release 1.5.1, run `20261205T111608Z-aaa200fd`), que soporta los modos de ejecución `single`, `multi`, `global4` y `global8`. La retención de precisión tras la conversión es del 99,92 % en top-1, lo que indica que la cuantización aplicada por el toolchain no degrada de forma apreciable el rendimiento del checkpoint original.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Entrada de imagen de 256×256 píxeles (resolución fija del checkpoint).
- Inferencia optimizada para el acelerador Aries-RB de Mobilint mediante el formato MXQv7.
- Soporte de cuatro modos de ejecución en el runtime de Mobilint: `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de pensamiento ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Aries-RB: el modelo se carga directamente en el runtime de Mobilint con el formato MXQv7 y ofrece una precisión top-1 de 0,84574 sobre ImageNet, adecuada para tareas de etiquetado genérico de imágenes en entornos donde ya se dispone del acelerador.
- Backbone de extracción de características para modelos de visión posteriores: al ser un MaxViT-Small preentrenado en ImageNet-1k, puede servir como base congelada o ajustable para tareas de detección, segmentación o clasificación fine-grained, siempre que se reexporte a un formato utilizable por el framework de destino.
- Filtrado y moderación de contenido visual en pipelines internos: la clasificación en 1.000 categorías permite descartar o etiquetar imágenes automáticamente antes de almacenarlas o procesarlas, con la ventaja de que el modelo cabe en 120 MB y se ejecuta en el acelerador dedicado.
- Validación de pipelines de despliegue: el hash SHA-256 y la retención del 99,92 % lo convierten en una referencia útil para comprobar que el toolchain de Mobilint compila y ejecuta correctamente un modelo de visión conocido antes de pasar a modelos propios.
- Benchmarking de hardware Aries-RB: al ser un modelo con precisión conocida y reproducible, sirve para medir latencia y throughput del acelerador en los distintos modos (`single`, `multi`, `global4`, `global8`) y comparar configuraciones.
- Investigación en eficiencia de inferencia: permite estudiar el impacto de la conversión a MXQv7 y de los distintos modos de ejecución sobre la precisión y el rendimiento en un modelo de referencia ampliamente documentado en timm.
- Clasificación offline en dispositivos edge con acelerador Mobilint: al tratarse de un modelo pequeño (120 MB) y con licencia Apache-2.0, es apto para escenarios de borde donde no se quiere depender de servicios en la nube.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,84574 | Release check 1.5.1, run `20261205T111608Z-aaa200fd` |
| ImageNet-1k (val) | Retención top-1 | 99,922 % | Respecto al checkpoint original de timm |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del artefacto es de 120.481.656 bytes (aproximadamente 115 MiB), por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el modelo está pensado para el acelerador Aries-RB de Mobilint. No se proporcionan requisitos para GPU NVIDIA/AMD en la ficha.
- Cabe en GPU consumer: sí, por tamaño (115 MiB), aunque el formato MXQv7 requiere el runtime de Mobilint y no es directamente ejecutable en PyTorch/ONNX Runtime estándar.
- Opciones de despliegue: runtime y toolchain de Mobilint (release 1.5.1). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de clasificación de imágenes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maxxvit_rmlp_small_rw_256_sw_in1k (Mobilint, MXQv7) | no disponible en la ficha | 256×256 | 0,84574 | Apache-2.0 | Hugging Face (mobilint) |
| maxxvit_rmlp_small_rw_256.sw_in1k (timm, original) | no disponible en la ficha | 256×256 | no disponible en la información proporcionada | Apache-2.0 | Hugging Face (timm) |
| Otras variantes MaxViT-Small de timm | no disponible | 224×224 / 256×256 | no disponible | Apache-2.0 | Hugging Face (timm) |

No se dispone de datos suficientes para comparar con alternativas de otras familias (ConvNeXt, Swin, EfficientNet) más allá de la referencia cualitativa a que MaxViT-Small es un modelo de aproximadamente 30 M de parámetros.

## Limitaciones y advertencias

- El formato MXQv7 es propietario de Mobilint y requiere su runtime; no es directamente cargable en PyTorch, ONNX Runtime, TensorFlow ni otros frameworks estándar.
- El modelo está optimizado para el acelerador Aries-RB; su rendimiento en otras plataformas no está documentado.
- La licencia Apache-2.0 permite uso comercial, pero el checkpoint original proviene de timm y su model card declara Apache-2.0; el aviso de licencia de la ficha indica que la publicación no otorga derechos adicionales sobre el modelo upstream.
- Los términos del dataset de entrenamiento (ImageNet-1k) no están registrados en el onboarding; conviene revisar las condiciones de uso de ImageNet-1k para usos comerciales.
- No se documentan sesgos específicos, pero al estar entrenado únicamente sobre ImageNet-1k hereda los sesgos de dicha taxonomía (clases desbalanceadas, sesgo geográfico y cultural en las anotaciones).
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en clases poco representadas o imágenes fuera de dominio.
- No hay información sobre cuantización, latencia, throughput ni requisitos de memoria más allá del tamaño del artefacto.
- El modelo no soporta texto, audio ni vídeo; su uso está restringido a clasificación de imágenes de 256×256.
- La fecha de creación (2026-12-15) y la ausencia de descargas y likes indican que es una publicación reciente y sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/maxxvit_rmlp_small_rw_256_sw_in1k
- Modelo original en timm: https://huggingface.co/timm/maxxvit_rmlp_small_rw_256.sw_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/maxxvit_rmlp_small_rw_256_sw_in1k
