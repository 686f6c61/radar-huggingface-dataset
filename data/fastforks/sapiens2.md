# fastforks/sapiens2

## Resumen

Sapiens2 es un modelo de segmentación semántica de partes del cuerpo humano desarrollado por Meta (publicado en 2026). Se trata de un Vision Transformer (ViT) que incorpora RoPE, atención de consultas agrupadas (grouped-query attention) y SwiGLU, preentrenado sobre 1.000 millones de imágenes humanas y afinado con una cabeza de deconvolución para clasificar 29 clases de partes del cuerpo (cara, pelo, gafas, extremidades izquierda y derecha, ropa, labios, dientes, lengua, entre otras). Trabaja con entradas de 1024 x 768 píxeles y produce logits a resolución completa de la imagen de entrada.

El repositorio `fastforks/sapiens2` no es un modelo con pesos propios, sino una model card que actúa como envoltorio del proyecto fastforks: descarga los pesos originales de Meta desde sus repositorios de autor y los verifica mediante SHA-256. Ofrece dos variantes, `sapiens2-seg-0.4b` y `sapiens2-seg-1b`, con distintos compromisos de velocidad y memoria. La librería `fastforks` proporciona dos backends de ejecución, `portable` y `kernels`, con kernels CUDA optimizados.

La relevancia actual del modelo reside en su especialización: la segmentación de partes del cuerpo a nivel de píxel con 29 clases y resolución completa es una tarea poco cubierta por los modelos de segmentación genéricos, y resulta útil en aplicaciones de análisis de imagen, edición, realidad aumentada o investigación en visión por computador. La licencia es personalizada de Meta, con restricciones de uso notables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con RoPE, grouped-query attention y SwiGLU; cabeza de deconvolución para segmentación |
| Parametros totales | 0,4 B (`sapiens2-seg-0.4b`) y 1 B (`sapiens2-seg-1b`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen de cualquier H x W >= 1, resized o padded internamente; probado hasta 3000x4000) |
| Tipos de cuantizacion | No disponible (los benchmarks usan fp16 y fp32; no se documentan cuantizaciones de pesos) |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Other (Sapiens2 License, personalizada de Meta; uso comercial permitido con restricciones) |
| Formato de pesos | safetensors (`sapiens2_0.4b_seg.safetensors`, `sapiens2_1b_seg.safetensors`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura ViT con innovaciones propias de los transformers modernos: codificación posicional rotatoria (RoPE), atención de consultas agrupadas (grouped-query attention) para reducir el coste de atención, y activación SwiGLU en las capas feed-forward. Sobre el tronco ViT se añade una cabeza de deconvolución que produce logits de segmentación a la resolución completa de la imagen de entrada, con 29 clases de partes del cuerpo. La entrada de referencia es 1024 x 768, aunque el modelo admite cualquier tamaño H x W >= 1, redimensionando o rellenando internamente.

El preentrenamiento se realizó sobre Humans-1B, un dataset interno de Meta con 1.000 millones de imágenes humanas que no se ha publicado. El afinamiento para segmentación utilizó anotaciones de partes del cuerpo de Shutterstock y Goliath, también de Meta y no liberadas. No se documentan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO (técnicas no aplicables a un modelo de segmentación). La innovación técnica destacable es la combinación de RoPE y grouped-query attention en un ViT de segmentación de alta resolución, junto con los kernels CUDA del backend `kernels` de fastforks, que aceleran la inferencia respecto al código original.

## Capacidades

- Segmentación semántica de partes del cuerpo humano con 29 clases: cara, pelo, gafas, extremidades izquierda y derecha, ropa, labios, dientes, lengua, entre otras.
- Salida de logits por píxel a resolución completa de la imagen de entrada (o etiquetas de clase por píxel con `logits=True`).
- Procesamiento de una imagen RGB por inferencia.
- Entrada de tamaño flexible: cualquier H x W >= 1, con redimensionado o padding interno; probado hasta 3000x4000 píxeles.
- Dos backends de ejecución: `portable` (PyTorch) y `kernels` (kernels CUDA optimizados).
- Compatibilidad con `torch.compile` y exportación a ONNX y TensorRT (fp16).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.
- No dispone de modo de razonamiento (thinking mode), visión generativa, audio ni generación de texto.

## Casos de uso

- Análisis de imagen de moda y comercio electrónico: el modelo segmenta ropa, pelo, cara y extremidades en fotografías de productos o modelos, lo que permite recortes precisos, pruebas virtuales de prendas o etiquetado automático de catálogo; su resolución completa de salida (hasta 3000x4000 probados) conserva el detalle en imágenes de alta calidad.
- Edición fotográfica asistida: la segmentación por partes del cuerpo (labios, dientes, lengua, pelo, gafas) permite aplicar retoques localizados, como blanqueamiento dental o cambio de color de pelo, sin intervención manual; el modelo devuelve logits por píxel que se pueden umbralizar por clase.
- Realidad aumentada y filtros: la identificación de partes del cuerpo en tiempo real (con el backend `kernels`, que procesa 2048x1536 en 102 ms para la variante 0.4b) facilita el anclaje de elementos virtuales sobre cara, gafas o extremidades.
- Investigación en visión por computador: el modelo sirve como base o punto de comparación para estudios de segmentación de partes del cuerpo, con pesos verificados por SHA-256 y reproducibilidad garantizada por fastforks.
- Anonimización selectiva en vídeo o imagen: la segmentación de cara y pelo permite aplicar desenfoque o pixelado solo sobre regiones identificadas, útil en pipelines de privacidad; debe tenerse en cuenta la restricción de licencia sobre identificación biométrica.
- Generación de máscaras para pipelines de posproducción: la salida a resolución completa (logits por píxel) se integra en herramientas de composición (After Effects, Nuke) para rotoscopia automatizada de personas.
- Control de calidad en captura de imagen: la detección de partes del cuerpo permite verificar encuadres, oclusiones o presencia de personas en flujos de fotografía automatizada.

## Benchmarks y rendimiento

Los datos disponibles son de velocidad y memoria, no de precisión (métricas como mIoU no se incluyen en la información proporcionada). Se presentan a continuación los resultados de latencia y memoria en una RTX 5060 Ti de 16 GB (sm_120).

Segmentación sobre imagen de COCO val2017 (000000003156.jpg, una persona) redimensionada a 2048x1536:

| Modelo | Tiempo original fp32 (ms) | Tiempo original (ms) | Tiempo portable (ms) | Memoria pico original (MiB, alloc/reserved) | Memoria pico portable (MiB, alloc/reserved) |
|---|---|---|---|---|---|
| `sapiens2-seg-0.4b` | 479 | 137 | 122 | 2670 / 3206 | 1082 / 1264 |
| `sapiens2-seg-1b` | 1520 | 396 | 333 | 8766 / 9664 | 3111 / 3412 |

Segmentación sintética a 2048x1536 con backend `kernels`:

| Modelo | Tiempo (ms) | Memoria pico (MiB, alloc/reserved) |
|---|---|---|
| `sapiens2-seg-0.4b` | 102 | 1045 / 1200 |
| `sapiens2-seg-1b` | 287 | 3075 / 3206 |

Comparativa de `torch.compile` y TensorRT a 1024x768:

| Modelo | Portable (ms) | Compile (ms) | TensorRT fp16 (ms) | Kernels (ms) | Memoria pico portable (MiB) | Memoria pico TensorRT (MiB) |
|---|---|---|---|---|---|---|
| `sapiens2-seg-0.4b` | 119 | 95,0 | 291 | 98,2 | 1055 / 1264 | 1928 / 1958 |
| `sapiens2-seg-1b` | 331 | 282 | 403 | 284 | 3084 / 3412 | 5974 / 6020 |

Tiempos de carga y primera llamada:

| Modelo | Carga original (s) | Carga portable (s) | Primera llamada original (s) | Primera llamada portable (s) |
|---|---|---|---|---|
| `sapiens2-seg-0.4b` | 4,17 (2048x1536) | 0,48 (2048x1536) | 0,27 (2048x1536) | 0,25 (2048x1536) |
| `sapiens2-seg-1b` | 4,78 (2048x1536) | 1,19 (2048x1536) | 0,54 (2048x1536) | 0,46 (2048x1536) |

No se han publicado resultados de benchmarks de precisión (mIoU, accuracy por clase) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: `sapiens2-seg-0.4b` requiere unos 1,0-1,1 GiB de memoria pico con backend `kernels` a 2048x1536, y unos 1,05 GiB con portable a 1024x768; `sapiens2-seg-1b` requiere unos 3,0-3,1 GiB con `kernels` a 2048x1536 y unos 3,08 GiB con portable a 1024x768.
- Entradas grandes: a 3000x4000, `sapiens2-seg-0.4b` alcanza 1,4 GiB pico asignados (1,5 reservados) y `sapiens2-seg-1b` 3,4 GiB pico (3,6 reservados), en fp16 con backend portable.
- GPU recomendadas: los benchmarks se realizaron en una RTX 5060 Ti de 16 GB (sm_120). Cualquier GPU consumer con al menos 4-6 GB de VRAM puede ejecutar la variante 0.4b; la variante 1b necesita al menos 8 GB para entradas grandes.
- Cabe en GPU consumer: sí, ambas variantes, en tarjetas como RTX 3060, RTX 4060, RTX 5060 Ti o superiores.
- Opciones de despliegue: librería `fastforks` (backends `portable` y `kernels`), PyTorch nativo, `torch.compile`, exportación a ONNX y TensorRT (fp16). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: a 2048x1536, la variante 0.4b tarda 102 ms con `kernels` y la 1b 287 ms; a 1024x768, 98,2 ms y 284 ms respectivamente. La compilación con `torch.compile` tarda 37,8 s (0.4b) y 50,5 s (1b); la construcción de ONNX + engine de TensorRT, 47,4 s y 122 s respectivamente.

## Comparativa con modelos similares

No se dispone de datos de otros modelos de segmentación de partes del cuerpo en la información proporcionada para establecer una comparativa rigurosa. Se ofrece una comparación interna entre las dos variantes del propio modelo:

| Modelo | Parametros | Entrada de referencia | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sapiens2-seg-0.4b` | 0,4 B | 1024 x 768 (probado hasta 3000x4000) | No aplica (visión) | Sapiens2 License (Meta) | Pesos en `facebook/sapiens2-seg-0.4b` |
| `sapiens2-seg-1b` | 1 B | 1024 x 768 (probado hasta 3000x4000) | No aplica (visión) | Sapiens2 License (Meta) | Pesos en `facebook/sapiens2-seg-1b` |

La variante 0.4b es aproximadamente 2,8 veces más rápida y usa aproximadamente un tercio de la memoria de la 1b en los benchmarks disponibles, a costa de una capacidad de representación presumiblemente menor (no se aportan métricas de precisión para cuantificar la diferencia). Para alternativas de otros autores (por ejemplo, modelos de segmentación genérica como SAM), no hay datos en la información proporcionada.

## Limitaciones y advertencias

- Licencia: Sapiens2 License personalizada de Meta. Permite uso comercial pero con restricciones explícitas: prohibido el uso para vigilancia, identificación biométrica, deepfakes, inferencia de atributos sensibles y uso militar. La redistribución debe incluir la licencia. El repositorio fastforks marca el uso comercial como "unclear (treat as no)" para los pesos, por lo que conviene verificar la licencia antes de cualquier despliegue comercial.
- Los datos de preentrenamiento (Humans-1B) y de afinamiento (Shutterstock, Goliath) son internos de Meta y no se han liberado, lo que impide auditar sesgos de composición del dataset.
- Riesgo de sesgo: al entrenarse sobre imágenes humanas de origen no público, puede presentar sesgos demográficos, de vestimenta o de contexto no documentados.
- Riesgo de error en la segmentación: la precisión por clase no se ha publicado; en imágenes con oclusiones, ropa poco habitual o personas parcialmente visibles, la segmentación de partes del cuerpo puede fallar.
- Restricciones de uso: la prohibición de identificación biométrica limita aplicaciones de reconocimiento de personas, aunque la segmentación de partes del cuerpo no sea identificación per se; debe evaluarse caso por caso.
- Modelo puramente de visión: no procesa texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- El repositorio `fastforks/sapiens2` no aloja pesos: depende de la descarga desde los repositorios de Meta y de la verificación SHA-256; si los enlaces cambian, el flujo de descarga puede romperse.
- El backend `kernels` requiere compilación y tiene un tiempo de carga mayor (38,20 s para la variante 1b en la primera llamada), lo que puede penalizar despliegues con arranques frecuentes.
- TensorRT no aporta ventajas de latencia frente a `portable` o `kernels` en los benchmarks disponibles (291 ms frente a 119 ms y 98,2 ms para la 0.4b), y además incrementa el consumo de memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/sapiens2
- Pesos originales 0.4b: https://huggingface.co/facebook/sapiens2-seg-0.4b
- Pesos originales 1b: https://huggingface.co/facebook/sapiens2-seg-1b
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de Meta: https://github.com/facebookresearch/sapiens2 (commit `7e5bae88456a`)
- Licencia Sapiens2: https://github.com/facebookresearch/sapiens2/blob/main/LICENSE.md
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Fichero de especificación de la variante: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/segmentation/models/sapiens2/card.toml
