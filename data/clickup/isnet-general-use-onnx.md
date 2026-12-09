# clickup/isnet-general-use-onnx

## Resumen

IS-Net general use ONNX es una exportación a formato ONNX de los pesos `isnet-general-use` del modelo IS-Net (Highly Accurate Dichotomous Image Segmentation, DIS), publicado originalmente por los autores del paper DIS y empaquetado por la comunidad. El repositorio lo mantiene ClickUp como copia byte a byte del artefacto que distribuye la herramienta rembg, con el objetivo de que la función de eliminación de fondo de su producto Creative Studio no dependa de un repositorio de terceros.

No se trata de un modelo de lenguaje ni de un transformer generativo: es una red de segmentación de imágenes de propósito específico que produce una máscara de probabilidad por píxel para separar un objeto salient del fondo. El modelo recibe una imagen RGB redimensionada a 1×3×1024×1024 y devuelve una máscara de 1024×1024 con la sigmoide incluida en el grafo.

Su relevancia es práctica: al estar en ONNX y ser un artefacto estable (las revisiones no se sobrescriben), se puede desplegar en entornos de producción sin depender de frameworks de deep learning pesados, usando ONNX Runtime en CPU o GPU. El tamaño del repositorio es de 0,2 GB y el modelo ONNX ocupa 178.648.008 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IS-Net (DIS, dichotomous image segmentation); exportacion ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 1×3×1024×1024) |
| Tipos de cuantizacion | no disponible (el artefacto publicado es FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`), mas `config.json` y `preprocessor_config.json` |

## Arquitectura y entrenamiento

IS-Net es la red propuesta en el paper "Highly Accurate Dichotomous Image Segmentation" (Qin et al., ECCV 2022). Está diseñada para segmentación dicotómica de alta precisión, es decir, separar un objeto concreto del fondo con bordes finos. La arquitectura combina un encoder tipo U-Net con módulos de atención y refinamiento de bordes (el nombre "IS-Net" hace referencia a Intermediate Supervision). No se dispone en la información proporcionada de detalles sobre el número de parámetros, la composición del dataset de entrenamiento ni el proceso de optimización.

El artefacto aquí publicado no incluye entrenamiento propio: es una copia sin modificar de los pesos `isnet-general-use` en la exportación ONNX que distribuye rembg. El preprocesado está definido en `preprocessor_config.json`: la imagen se redimensiona a 1024×1024 y cada valor se normaliza como `(v / 255 − 0.5) / 1`. La salida es una probabilidad por píxel con la función sigmoide integrada en el grafo, lo que simplifica la integración en producción.

## Capacidades

- Segmentación de imágenes: genera una máscara de probabilidad 1024×1024 para separar el objeto principal del fondo.
- Eliminación de fondo (background removal): caso de uso principal, con bordes finos gracias al diseño de IS-Net.
- Entrada de imagen RGB de tamaño fijo 1×3×1024×1024; no acepta otros tamaños sin redimensionar.
- Salida con sigmoide incluida en el grafo ONNX, lista para umbralizar o usar como canal alfa.
- Ejecución mediante ONNX Runtime en CPU o GPU, sin dependencia de PyTorch en inferencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual y de una sola pasada.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Eliminación de fondo en herramientas de diseño: integrar el modelo en un editor gráfico para recortar productos o retratos automáticamente, aprovechando que la salida ya incluye la sigmoide y se puede usar directamente como canal alfa.
- Generación de miniaturas de catálogo: procesar lotes de imágenes de producto para obtener fondos transparentes de forma homogénea, con una entrada fija de 1024×1024 que simplifica el pipeline.
- Automatización de marketing: crear variantes de imágenes con fondo neutro para campañas, ejecutando el ONNX en CPU en servidores sin GPU dedicada.
- Preprocesado para otros modelos de visión: usar la máscara como paso previo para aislar el objeto antes de tareas de clasificación o detección.
- Edición fotográfica en aplicaciones de escritorio o web: empaquetar el ONNX con ONNX Runtime para ofrecer recorte local sin enviar imágenes a la nube.
- Procesamiento por lotes en pipelines de CI/CD: al ser un artefacto estable con SHA-256 fijado, se puede verificar la integridad del modelo en cada build y garantizar reproducibilidad.
- Composición en vídeo o streaming: aplicar la segmentación fotograma a fotograma para efectos de fondo en tiempo real, siempre que la latencia del ONNX Runtime en el hardware objetivo sea aceptable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el modelo ONNX ocupa 178.648.008 bytes (unos 170 MB) en FP32, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; para uso intensivo, A100, H100 o RTX 4090 ofrecen mayor throughput, aunque el modelo es pequeño y probablemente esté limitado por el preprocesado de imagen.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en iGPU con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA/TensorRT), integración con rembg, y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| IS-Net general use ONNX (este) | no disponible | 1×3×1024×1024 | Apache-2.0 | ONNX | Hugging Face (clickup) |
| BritishWerewolf/IS-Net | no disponible | 1×3×1024×1024 | Apache-2.0 | pesos originales | Hugging Face |
| rembg (exportacion ONNX) | no disponible | 1×3×1024×1024 | Apache-2.0 (segun artefacto) | ONNX | GitHub / PyPI |
| U2-Net (referencia del tag) | no disponible | variable | Apache-2.0 | varios | Hugging Face / GitHub |

La comparativa se limita a variantes del mismo modelo o de la misma familia, ya que no se dispone de datos de benchmarks ni de parámetros para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni razonamiento multi-paso.
- Entrada de tamaño fijo 1024×1024; imágenes de otras proporciones requieren redimensionado, lo que puede afectar a la precisión en objetos muy alargados.
- Modelo especializado en un único objeto salient; puede fallar en escenas con múltiples objetos o fondos complejos.
- Riesgo de alucinación en el sentido de máscaras incorrectas en imágenes ambiguas; no hay mecanismo de confianza más allá de la probabilidad por píxel.
- No se documentan sesgos específicos, pero al ser un modelo entrenado con un dataset no descrito en la información disponible, pueden existir sesgos en función del tipo de imagen.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo `LICENSE` incluido y mantener la atribución a Qin et al., rembg y BritishWerewolf.
- El repositorio no se actualiza: una nueva exportación sería una nueva revisión, por lo que hay que fijar la revisión o el SHA-256 en producción.
- No se dispone de información sobre cuantizaciones ni sobre rendimiento en hardware específico.

## Enlaces

- Hugging Face: https://huggingface.co/clickup/isnet-general-use-onnx
- Repositorio fuente: https://huggingface.co/BritishWerewolf/IS-Net/tree/9783722d9f964c0286a411e7e8e6fede947d5a53
- Paper DIS (ECCV 2022): https://arxiv.org/abs/2204.07465
- Repositorio DIS: https://github.com/xuebinqin/DIS
- rembg: https://github.com/danielgatis/rembg
- ClickUp: https://clickup.com/
