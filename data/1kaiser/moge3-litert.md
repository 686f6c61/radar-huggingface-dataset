# 1kaiser/moge3-litert

## Resumen

MoGe-3 LiteRT es una conversión y cuantización para edge del modelo MoGe-3 (Monocular Geometry Estimation), un sistema de estimación de geometría monocular que, a partir de una sola imagen RGB, predice coordenadas 3D por píxel, normales de superficie, máscara de primer plano y un factor de escala métrica de la escena. El trabajo original se atribuye a Ruicheng Wang y otros, y esta versión concreta la publica el usuario 1kaiser en Hugging Face bajo licencia MIT.

El paquete no incluye el modelo completo: contiene únicamente la "dense stage", es decir, el backbone DINOv2 ViT-L, el cuello FPN multiescala y las cabezas de predicción geométrica intermedias. La fase de refinamiento volumétrico disperso auto-guiado que da nombre al paper queda fuera de estos artefactos, por lo que la salida es una geometría densa de menor detalle que la del modelo de referencia.

Su relevancia práctica está en el formato: tres variantes TFLite/LiteRT (FP16 de 631,7 MB, INT8 dinámico de 316,3 MB y FP32 de 1,26 GB) pensadas para ejecutarse en GPU móvil, WebGPU, Vulkan, Metal, NNAPI o CPU ARM64/x86_64 con AVX-VNNI. Esto permite llevar reconstrucción 3D monocular a dispositivos sin GPU dedicada, algo poco habitual en este tipo de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2 ViT-L (backbone) + cuello FPN multiescala + cabezas de geometría (solo dense stage) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 518x518) |
| Tipos de cuantizacion | FP32, FP16, INT8 dinámico |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | TFLite / LiteRT (.tflite) |

## Arquitectura y entrenamiento

La dense stage de MoGe-3 combina un Vision Transformer DINOv2 ViT-L como encoder de imagen con un cuello FPN que agrega características a varias escalas y varias cabezas de predicción. La entrada es un tensor `image` de forma [1, 3, 518, 518] en RGB float32 normalizado. Las salidas son `raw_points` [1, 3, 672, 672] con coordenadas factorizadas afines (x/z, y/z, log z), `normal` [1, 3, 672, 672] con vectores unitarios de normal de superficie, `mask` [1, 1, 672, 672] con la máscara de primer plano válido, `metric_scale` [1, 1] con el factor de escala métrica de la escena y `encoder_features` [1, 1024, 42, 42] con los tokens visuales que alimentarían la etapa de refinamiento disperso.

El título del paper asociado menciona un mecanismo de "self-guided sparse volumetric refinement" que aporta el detalle fino; según la model card, ese componente no está incluido en estos ficheros, que solo cubren la etapa densa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o preferencias, ya que se trata de un modelo de visión y la model card no lo detalla. La innovación técnica relevante aquí es la propia conversión a LiteRT con cuantización INT8 dinámica y FP16, que reduce el peso de 1,26 GB a 631,7 MB y 316,3 MB respectivamente.

## Capacidades

- Estimación de geometría monocular densa: mapa de puntos 3D por píxel a resolución 672x672 a partir de una imagen 518x518.
- Predicción de normales de superficie como vectores unitarios.
- Segmentación de primer plano mediante máscara de validez.
- Estimación de escala métrica global de la escena (`metric_scale`).
- Extracción de tokens visuales (`encoder_features`) para alimentar etapas posteriores de refinamiento 3D.
- Generación de nubes de puntos y mallas a partir de las coordenadas y la máscara (según los tags del repositorio: `pointcloud`, `mesh`).
- Ejecución en dispositivos edge: GPU móvil, WebGPU, Vulkan, Metal, NNAPI y CPU ARM64/x86_64.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Reconstrucción 3D en móvil: capturar una foto con la cámara del teléfono y generar una nube de puntos de la escena en el propio dispositivo usando la variante FP16 con NNAPI o Metal, sin enviar imágenes a la nube.
- Realidad aumentada: estimar normales y profundidad de la escena para anclar objetos virtuales sobre superficies reales, aprovechando la máscara de primer plano y la escala métrica.
- Escaneo de interiores para inventario: procesar fotos de una habitación en un dispositivo ARM64 y obtener una malla aproximada para calcular dimensiones o volumetría.
- Digitalización de patrimonio o productos: generar mallas 3D de objetos pequeños a partir de fotografías, con la variante FP32 como referencia de precisión y la INT8 para lotes masivos en CPU.
- Robótica de bajo consumo: dotar a un robot móvil con CPU ARM64 de percepción de profundidad monocular para navegación básica y evitación de obstáculos, usando el modelo INT8 de 316 MB.
- Aplicaciones web interactivas: desplegar la variante FP16 con WebGPU en el navegador para visualización 3D en tiempo real sin backend.
- Preprocesado en pipelines de visión: usar `encoder_features` como representación intermedia para tareas posteriores de reconstrucción o segmentación en servidores x86_64 con AVX-VNNI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: en torno a 1,3-1,5 GB para FP32, 700-800 MB para FP16 y 350-450 MB para INT8 dinámico, considerando pesos más activaciones de una entrada 518x518 y salidas 672x672.
- GPU recomendadas: cualquier GPU móvil con soporte Metal, Vulkan o WebGPU para la variante FP16; GPU de escritorio (RTX 3060 o superior) si se usa un runtime LiteRT con delegado GPU.
- Cabe en GPU de consumo: sí, la variante INT8 y FP16 caben en GPUs integradas y en móviles de gama media-alta; la FP32 requiere al menos 2 GB de memoria libre.
- Opciones de despliegue: LiteRT (antes TensorFlow Lite) con delegados GPU/NNAPI/XNNPACK, TensorFlow Lite Interpreter, y runtimes compatibles con TFLite en Android, iOS, Linux y web vía WebGPU/WASM.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del delegado y del SoC.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Formato edge | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoGe-3 LiteRT (este) | no disponible (ViT-L) | imagen 518x518 | TFLite/LiteRT FP32, FP16, INT8 | MIT | Hugging Face |
| MoGe-3 original | no disponible (ViT-L) | imagen de entrada variable | PyTorch | no disponible en la informacion | Repositorio del paper |
| Depth Anything V2 | ~25M-1.3B según variante | imagen variable | ONNX, CoreML, TFLite en conversiones comunitarias | Apache 2.0 / CC-BY-NC según variante | Hugging Face |
| Metric3D v2 | ViT-S a ViT-g | imagen variable | PyTorch, ONNX | BSD-2-Clause | GitHub y Hugging Face |

La comparación con Depth Anything V2 y Metric3D v2 se ofrece como referencia de categoría (estimación monocular de geometría/profundidad); no se dispone de datos de rendimiento comparativo para este paquete concreto.

## Limitaciones y advertencias

- Solo incluye la dense stage: no incorpora el refinamiento volumétrico disperso del paper, por lo que el detalle fino será inferior al del MoGe-3 de referencia.
- Entrada fija de 518x518: imágenes de otra resolución deben redimensionarse, lo que puede degradar la precisión en escenas muy panorámicas o con objetos pequeños.
- La escala métrica es una estimación global; en escenas con múltiples planos o composiciones complejas puede ser imprecisa.
- Riesgo de artefactos en superficies reflectantes, transparentes, sin textura o con oclusión severa, habitual en estimación monocular.
- No procesa texto ni lenguaje: no admite prompts, tool calling ni razonamiento; no debe presentarse como un modelo de lenguaje.
- Licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo MoGe-3 original y del backbone DINOv2, cuyas licencias pueden imponer restricciones adicionales según el caso de uso.
- Los ficheros son conversiones de terceros (usuario 1kaiser), no publicadas por los autores originales; no hay garantía de equivalencia numérica con el modelo PyTorch.
- No se dispone de información sobre sesgos del dataset de entrenamiento ni de evaluaciones de robustez en dominios específicos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1kaiser/moge3-litert
- Paper citado (referencia bibliográfica de la model card): MoGe-3: Fine-Detail Monocular Geometry Estimation with Self-Guided Sparse Volumetric Refinement, Wang, Ruicheng and others, arXiv preprint, 2026 (no se proporciona URL directa en la información disponible)
- LiteRT (documentación oficial): https://ai.google.dev/edge/litert
- DINOv2 (backbone): https://github.com/facebookresearch/dinov2
