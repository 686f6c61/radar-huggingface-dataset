# fastforks/sapiens2-normal

## Resumen

Sapiens2-normal es un modelo de estimación de normales de superficie para personas, desarrollado por Meta (el repositorio `fastforks/sapiens2-normal` es un contenedor de terceros que no aloja pesos, sino que descarga los pesos originales de Meta y los verifica por SHA-256). El modelo toma una imagen RGB de una persona y devuelve un mapa de normales de superficie en el marco de cámara (x derecha, y abajo, z hacia delante), es decir, la orientación tridimensional de cada punto de la superficie visible. Es la variante "normals" de la familia Sapiens2, que también incluye modelos de profundidad, segmentación y otras tareas de análisis del cuerpo humano.

La arquitectura es un Vision Transformer (ViT) con RoPE (rotary position embeddings), atención de consultas agrupadas (grouped-query attention) y activación SwiGLU, preentrenado sobre 1.000 millones de imágenes de personas (dataset interno Humans-1B) y afinado con una cabeza de upsampling PixelShuffle sobre personas renderizadas. Se ofrece en dos tamaños: 0,4B y 1B de parámetros. La entrada recomendada es de 1024x768 (manteniendo relación de aspecto con padding), y la salida de normales se genera a la resolución de la imagen de entrada.

El modelo resulta relevante para pipelines de reconstrucción 3D de personas, captura de movimiento, avatares digitales y análisis de forma corporal, donde la estimación de normales complementa a la profundidad. Su licencia es personalizada (Sapiens2 License de Meta), con restricciones de uso y uso comercial calificado como "poco claro" por el propio contenedor de fastforks, que recomienda tratarlo como no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con RoPE, grouped-query attention y SwiGLU; cabeza de upsampling PixelShuffle |
| Parametros totales | 0,4B y 1B (dos variantes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | fp32 (original), fp16 (portable y kernels); no se documentan otras |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Sapiens2 License (custom, Meta); uso comercial restringido, redistribución con licencia |
| Formato de pesos | safetensors (pesos originales de Meta, no alojados en el repo) |
| Entrada | imagen RGB, cualquier H x W >= 1, redimensionada o con padding internamente; probado hasta 3000x4000 |
| Salida | normales de superficie `[B, H, W, 3]` (vectores unitarios, marco de cámara) |
| Tarea | depth / normals (pipeline: depth-estimation) |
| Backends | `portable`, `kernels` (kernels CUDA propios) |
| Modelo base | facebook/sapiens2-normal-0.4b, facebook/sapiens2-normal-1b |

## Arquitectura y entrenamiento

El modelo es un ViT con RoPE para codificar la posición espacial, atención de consultas agrupadas (que reduce el coste de memoria de las cabezas de atención) y SwiGLU como función de activación en el bloque feed-forward. Sobre el tronco del ViT se añade una cabeza de upsampling basada en PixelShuffle que reconstruye el mapa de normales a la resolución de la imagen de entrada. El preentrenamiento se realizó sobre Humans-1B, un dataset interno de Meta con 1.000 millones de imágenes de personas que no se ha publicado. El afinamiento para la tarea de normales se hizo sobre personas renderizadas, usando los escaneos de MetaSim y RenderPeople (tampoco publicados).

No se documentan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO (poco habituales en modelos de visión de este tipo). La innovación técnica destacable es la combinación de RoPE con atención de consultas agrupadas en un ViT de escala 0,4B-1B, junto con la cabeza PixelShuffle para salida densa a resolución completa, y la disponibilidad de kernels CUDA optimizados (`kernels`) que aceleran la inferencia frente al backend `portable`.

## Capacidades

- Estimación de normales de superficie de personas a partir de una única imagen RGB.
- Salida de vectores unitarios en el marco de cámara (x derecha, y abajo, z hacia delante), aptos para integración en pipelines de reconstrucción 3D.
- Procesamiento de imágenes de alta resolución (probado hasta 3000x4000) con gestión interna de redimensionado y padding.
- Dos tamaños de modelo (0,4B y 1B) para equilibrar precisión y coste computacional.
- Backends `portable` y `kernels` para despliegue en GPU CUDA.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo puramente visual).
- No tiene capacidades multilingües ni de generación de texto.
- No incluye modo "thinking", visión adicional más allá de la entrada RGB, ni audio.

## Casos de uso

- Reconstrucción 3D de personas: las normales de superficie alimentan algoritmos de integración de normales (por ejemplo, Poisson) para reconstruir la geometría de la persona a partir de una sola foto, útil en escaneo corporal sin hardware especializado.
- Avatares digitales y telepresencia: generar la orientación superficial del cuerpo para animar avatares en tiempo real a partir de vídeo monocámara, aprovechando la salida densa a resolución de imagen.
- Captura de movimiento sin marcadores: combinar las normales con la profundidad de la familia Sapiens2 para estimar la pose y la forma del cuerpo en aplicaciones de animación y VFX.
- Análisis de forma corporal en investigación clínica o ergonómica: medir orientaciones superficiales para estudiar postura y morfología, con la cautela de que el uso comercial está restringido.
- Preprocesado para modelos de prueba virtual de ropa: las normales permiten estimar cómo se asienta una prenda sobre el cuerpo en aplicaciones de comercio electrónico (sujeto a la licencia).
- Aumento de datos sintéticos: generar normales de personas renderizadas para entrenar otros modelos de visión (segmentación, profundidad) en pipelines de investigación.
- Integración en herramientas de edición 3D: exportar el mapa de normales como textura para su uso en Blender u otros entornos de modelado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (tipo MMLU, HumanEval o métricas de normales como ángulo medio de error) en la información disponible. Sí se documentan métricas de velocidad y memoria en una RTX 5060 Ti de 16 GB:

| Modelo | Entrada | Tiempo (ms) kernels | Memoria pico (MiB, alloc/reserved) |
|---|---|---|---|
| sapiens2-normal-0.4b | 2048x1536 (sintético) | 137 | 1422 / 1560 |
| sapiens2-normal-1b | 2048x1536 (sintético) | 327 | 3494 / 3626 |
| sapiens2-normal-0.4b | 2048x1536 (COCO, portable) | 159 | 1432 / 1900 |
| sapiens2-normal-1b | 2048x1536 (COCO, portable) | 374 | 3504 / 4156 |

| Modelo | Carga (s) portable | Primera llamada (s) portable |
|---|---|---|
| sapiens2-normal-0.4b | 0,65 | 0,31 |
| sapiens2-normal-1b | 1,29 | 0,48 |

## Requisitos de hardware

- VRAM estimada: 0,4B en fp16 ocupa aproximadamente 1,4-1,9 GiB de memoria pico a 2048x1536; 1B ocupa aproximadamente 3,5-4,2 GiB en las mismas condiciones.
- Probado en una RTX 5060 Ti de 16 GB; cabe holgadamente en GPU de consumo con 8 GB o más para la variante 0,4B, y con 6-8 GB para la 1B a resoluciones moderadas.
- GPU recomendadas: RTX 4090, RTX 3090, RTX 5060 Ti, A100 y H100 para lotes grandes o alta resolución; cualquier GPU CUDA con suficiente VRAM sirve para inferencia individual.
- Despliegue: el paquete `fastforks` (con backends `portable` y `kernels`), PyTorch, y soporte de `torch.compile` y TensorRT documentado en la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia: entre 137 y 374 ms por imagen a 2048x1536 según variante y backend; la primera llamada ronda 0,2-0,5 s tras la carga.
- Memoria en carga: 0,65-1,29 s con backend portable; el backend `kernels` para la variante 1B muestra una carga inicial de 40,73 s (compilación de kernels).

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sapiens2-normal-0.4b / 1b | 0,4B / 1B | Normales de superficie de personas | Imagen hasta 3000x4000 | Sapiens2 License (restrictiva) | Pesos en HF (facebook) |
| Sapiens2 depth (misma familia) | 0,4B / 1B | Profundidad | Imagen | Sapiens2 License | Pesos en HF |
| Depth Pro (Apple) | no disponible | Profundidad monocular métrica | Imagen | no disponible | Pesos en HF |
| Depth Anything V2 | no disponible | Profundidad monocular relativa | Imagen | no disponible | Pesos en HF |

La comparación directa con modelos de normales de propósito general no está disponible en la información proporcionada. Frente a los modelos de profundidad, Sapiens2-normal se especializa en personas y devuelve orientación superficial en lugar de distancia, por lo que son complementarios más que sustitutos.

## Limitaciones y advertencias

- Entrenado específicamente sobre personas: el rendimiento en escenas sin personas o con objetos no humanos no está documentado y probablemente sea deficiente.
- Riesgo de alucinación geométrica en oclusiones, ropa holgada o iluminación extrema, habitual en modelos de normales monoculares.
- Sesgos potenciales derivados del dataset Humans-1B (composición no publicada), que pueden afectar a la precisión según demografía, complexión o vestimenta.
- Licencia Sapiens2 License de Meta: permite uso comercial con restricciones (prohibido vigilancia, identificación biométrica, deepfakes, inferencia de atributos sensibles y uso militar); la redistribución debe incluir la licencia. El contenedor de fastforks califica el uso comercial como "poco claro (tratar como no)".
- Los pesos no se alojan en el repositorio de fastforks: se descargan de los repos de Meta y se verifican por SHA-256, lo que introduce dependencia de la disponibilidad de esos repos.
- El modelo solo devuelve normales; para obtener profundidad métrica hay que usar las variantes de profundidad de la familia.
- No dispone de contexto textual ni capacidades lingüísticas, por lo que no puede integrarse en flujos de razonamiento o agentes sin un modelo adicional.
- La carga inicial del backend `kernels` en la variante 1B (40,73 s) puede ser problemática en entornos con arranque en frío frecuente.

## Enlaces

- Repositorio del contenedor: https://huggingface.co/fastforks/sapiens2-normal
- Pesos originales 0.4B: https://huggingface.co/facebook/sapiens2-normal-0.4b
- Pesos originales 1B: https://huggingface.co/facebook/sapiens2-normal-1b
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels: https://huggingface.co/fastforks/kernels
- Código original de Meta: https://github.com/facebookresearch/sapiens2 (commit `7e5bae88456a`)
- Licencia Sapiens2: https://github.com/facebookresearch/sapiens2/blob/main/LICENSE.md
- Ficha de licencia del modelo base: https://huggingface.co/facebook/sapiens2-normal-0.4b/blob/52886591372f049acd4d59ae6d0a792ae1a61ac5/README.md
