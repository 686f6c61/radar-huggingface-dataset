# fastforks/sapiens2

## Resumen

Sapiens2 es un modelo de segmentación semántica de partes del cuerpo humano desarrollado por Meta. Emplea una arquitectura ViT (Vision Transformer) con RoPE, atención por grupos de consultas (grouped-query attention) y activaciones SwiGLU, preentrenada sobre 1.000 millones de imágenes humanas (conjunto interno Humans-1B de Meta, no publicado) y afinada con una cabeza de deconvolución sobre 29 clases (rostro, pelo, gafas, extremidades izquierda y derecha, ropa, labios, dientes, lengua, etc.).

El modelo se distribuye en dos variantes, de 0,4 y 1 mil millones de parámetros, con entrada de 1024 x 768 píxeles y salida de logits a resolución completa de entrada. Este repositorio concreto (fastforks/sapiens2) no aloja los pesos: es una tarjeta de modelo que facilita la descarga de los pesos originales de Meta desde enlaces externos con verificación de hash SHA-256, y ofrece dos backends (`portable` y `kernels`) para inferencia en PyTorch y CUDA.

Su relevancia radica en el rendimiento de los kernels propios, que según la tarjeta aceleran la inferencia entre 1,9 y 2,0 veces respecto al backend portable, con consumos de memoria que permiten ejecutar el modelo de 1.000 millones de parámetros en una GPU de consumo de 16 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT con RoPE, grouped-query attention y SwiGLU; cabeza de deconvolución para segmentación |
| Parámetros totales | 0,4 B (`sapiens2-seg-0.4b`) y 1 B (`sapiens2-seg-1b`) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión por imagen); entrada RGB de cualquier H x W >= 1, redimensionada o rellenada internamente; probado hasta 3000x4000 |
| Tipos de cuantización | no disponible (la tarjeta menciona ejecución en fp16 y fp32; no enumera cuantizaciones GGUF/INT8) |
| Idiomas soportados | no disponible |
| Licencia | other (Sapiens2 License); uso comercial permitido con restricciones |
| Formato de pesos | safetensors (pesos alojados en los repositorios de Meta, no en este repo) |

## Arquitectura y entrenamiento

Sapiens2 se basa en un Vision Transformer con embeddings posicionales rotatorios (RoPE), atención grouped-query y capas feed-forward con SwiGLU. Para la tarea de segmentación se añade una cabeza de deconvolución que produce logits por píxel a la resolución de la imagen de entrada, con salida por defecto de 29 clases correspondientes a partes anatómicas y elementos asociados (rostro, pelo, gafas, extremidades izquierda y derecha, ropa, labios, dientes, lengua).

El preentrenamiento se realizó sobre Humans-1B, un conjunto interno de Meta con 1.000 millones de imágenes humanas que no se ha publicado. El afinamiento para segmentación se hizo sobre anotaciones de partes corporales de Shutterstock y Goliath, también propiedad de Meta y no distribuidas. La entrada de referencia es de 1024 x 768 píxeles. La tarjeta no detalla si se empleó RLHF, DPO ni otros métodos de alineación.

El repositorio de fastforks no contiene los pesos originales: descarga los ficheros safetensors desde los repositorios de Meta y los valida contra hashes SHA-256. Ofrece dos backends, `portable` (PyTorch) y `kernels` (CUDA), este último con kernels propios en un repositorio aparte. Los datos de memoria y latencia indican que el backend `kernels` consume ligeramente menos memoria y reduce la latencia aproximadamente a la mitad.

## Capacidades

- Segmentación semántica por píxel de partes del cuerpo humano: 29 clases (rostro, pelo, gafas, extremidades izquierda y derecha, ropa, labios, dientes, lengua, entre otras).
- Entrada de una imagen RGB única; salida de logits de segmentación a resolución completa (o etiquetas por píxel con `logits=True`).
- Resolución de entrada flexible (cualquier H x W >= 1, con redimensionado o relleno interno); probado hasta 3000x4000 en fp16.
- Soporte de dos backends de inferencia: `portable` y `kernels` (CUDA).
- No dispone de generación de texto, razonamiento, código, tool calling ni capacidades de agente: es un modelo puramente visual de segmentación.
- No se documentan capacidades multilingües (la tarea no implica procesamiento de lenguaje).

## Casos de uso

- Segmentación de partes del cuerpo en imágenes de moda: el modelo puede etiquetar ropa, pelo y extremidades en fotografías de producto, facilitando búsqueda visual por prenda o filtros automáticos. Es adecuado porque ofrece 29 clases orientadas a cuerpo humano y funciona a resoluciones altas.
- Edición fotográfica automática: permitir la selección y retoque independiente de regiones como rostro, pelo o ropa mediante máscaras generadas por el modelo. Su entrada de hasta 3000x4000 permite trabajar con imágenes de alta resolución.
- Análisis de datos de vídeo o imagen en investigación: extracción de métricas de composición corporal o proporciones en conjuntos de imágenes, aprovechando la detección por píxel de extremidades y regiones.
- Anonimización de rostros en pipelines de privacidad: usar la máscara de la clase «rostro» para aplicar desenfoque antes de almacenar o publicar imágenes.
- Prototipado rápido de aplicaciones de visión: el repositorio fastforks descarga y verifica los pesos automáticamente, y los dos backends permiten ejecutar en una GPU de consumo, lo que reduce la fricción inicial para desarrolladores.
- Generación de datasets de reetiquetado (pseudoetiquetas): aplicar el modelo a imágenes sin anotar para producir máscaras de entrenamiento de modelos downstream. Los kernels propios reducen el tiempo por imagen a 61,7 ms (0,4 B) o 173 ms (1 B) a 2048x1536 en una RTX 5060 Ti.
- Estimación de atributos para sistemas de recomendación: clasificar piezas de ropa y accesorios detectados sobre fotografías de usuario en entornos de comercio electrónico.

## Benchmarks y rendimiento

No se han publicado resultados de precisión detallados en la información disponible (la sección de accuracy aparece truncada). Los datos publicados son de latencia y memoria en una RTX 5060 Ti 16 GB (sm_120):

| Variante | Entrada | Backend | Tiempo (ms) | Memoria pico asignada (MiB) | Memoria reservada (MiB) |
|---|---|---|---|---|---|
| sapiens2-seg-0.4b | 1024x768 | portable | 120 | 1045 | 1140 |
| sapiens2-seg-0.4b | 1024x768 | compile | 95,0 | 1044 | 1142 |
| sapiens2-seg-0.4b | 1024x768 | kernels | 59,0 | 989 | 1160 |
| sapiens2-seg-0.4b | 2048x1536 | portable | 123 | 1072 | 1180 |
| sapiens2-seg-0.4b | 2048x1536 | kernels | 61,7 | 1016 | 1200 |
| sapiens2-seg-1b | 1024x768 | portable | 334 | 3075 | 3166 |
| sapiens2-seg-1b | 1024x768 | kernels | 169 | 3020 | 3168 |
| sapiens2-seg-1b | 2048x1536 | portable | 337 | 3102 | 3206 |
| sapiens2-seg-1b | 2048x1536 | kernels | 173 | 3047 | 3228 |

Mejoras de latencia del backend `kernels` frente a `portable`: 2,0x en el modelo de 0,4 B y 1,9x en el de 1 B (entrada 2048x1536). La ruta TensorRT empeora la latencia en esta plataforma (291-405 ms) y exige costo de preparación de 47-130 s. En la prueba de entrada máxima 3000x4000, el pico asignado fue de 1,4 GiB (0,4 B) y 3,4 GiB (1 B).

## Requisitos de hardware

- VRAM estimada en inferencia (fp16): aproximadamente 1,0-1,2 GiB para el modelo de 0,4 B y 3,0-3,3 GiB para el de 1 B a resoluciones de hasta 2048x1536; 1,4 GiB y 3,4 GiB respectivamente a 3000x4000.
- GPU de referencia de las pruebas: RTX 5060 Ti 16 GB (sm_120). Cabe holgadamente en GPUs de consumo de 8 GB o más, incluido el modelo de 1 B.
- GPU de centro de datos (A100, H100) no han sido probadas explícitamente en la documentación disponible.
- Opciones de despliegue: librería `fastforks` con backends `portable` (PyTorch) y `kernels` (CUDA); soporte de `torch.compile`; exportación a ONNX y motor TensorRT (con la advertencia de que TensorRT resultó más lento en esta plataforma).
- Latencia: 59-123 ms por imagen a 2048x1536 con el modelo de 0,4 B según backend; 169-337 ms con el de 1 B.
- Tiempo de carga: 0,34-0,45 s para 0,4 B; 7,46-54,50 s para 1 B en los backends portable y kernels.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks de precisión para comparar con alternativas como SAM (Segment Anything) o DensePose. La única comparación documentada es entre las dos propias variantes:

| Aspecto | sapiens2-seg-0.4b | sapiens2-seg-1b |
|---|---|---|
| Parámetros | 0,4 B | 1 B |
| Latencia (2048x1536, kernels) | 61,7 ms | 173 ms |
| Memoria pico (2048x1536, kernels) | 1016 MiB | 3047 MiB |
| Precisión | no disponible | no disponible |
| Licencia | other (Sapiens2 License) | other (Sapiens2 License) |

Para modelos comparables de segmentación general (SAM, SAM 2, Mask2Former), la información disponible no incluye cifras de precisión ni comparación directa; debe tratarse como no disponible.

## Limitaciones y advertencias

- Licencia: Sapiens2 License (personalizada de Meta). El uso comercial está permitido, pero con restricciones: prohibido para vigilancia, identificación biométrica, deepfakes, inferencia de atributos sensibles y uso militar. La redistribución debe incluir la licencia. La tarjeta de fastforks marca el uso comercial como «unclear (treat as no)», por lo que conviene revisar la licencia original antes de producción.
- Los conjuntos de entrenamiento (Humans-1B, Shutterstock, Goliath) no se han publicado, lo que impide auditar la composición de los datos y los sesgos asociados.
- La sección de precisión en datasets públicos aparece incompleta en la información disponible; no hay métricas verificadas de exactitud.
- No se documentan sesgos específicos, pero el preentrenamiento sobre 1.000 millones de imágenes humanas de origen no publicado obliga a evaluar sesgos de representación en los casos de uso propios.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; sin embargo, en segmentación pueden aparecer máscaras falsas en regiones ocultas o anómalas.
- La documentación no indica compatibilidad con cuantizaciones de bajo bit ni con otros formatos de pesos distintos de safetensors.
- La versión de este repositorio es «experimental» y sin pesos propios: depende de la disponibilidad y estabilidad de los enlaces de Meta.
- La latencia TensorRT resultó superior a la de los kernels propios en las pruebas, por lo que no es la ruta recomendada en esa plataforma.

## Enlaces

- Repositorio Hugging Face de este proyecto: https://huggingface.co/fastforks/sapiens2
- Pesos originales (Meta, 0,4 B): https://huggingface.co/facebook/sapiens2-seg-0.4b
- Pesos originales (Meta, 1 B): https://huggingface.co/facebook/sapiens2-seg-1b
- Código original de Meta: https://github.com/facebookresearch/sapiens2 (commit `7e5bae88456a`)
- Licencia Sapiens2: https://github.com/facebookresearch/sapiens2/blob/main/LICENSE.md
- Librería fastforks: https://github.com/kleinicke/fastforks
- Kernels CUDA: https://huggingface.co/fastforks/kernel-libs
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Fichero de definición de modelo: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/segmentation/models/sapiens2/card.toml
