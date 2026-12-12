# fastforks/any2full

## Resumen

Any2Full es un modelo de completado de profundidad (depth completion) de una sola etapa presentado en 2026 que utiliza Depth Anything V2 como base. Su innovación principal consiste en inyectar un mapa de profundidad disperso, de cualquier patrón y densidad, como prompt dentro del ViT: los tokens de profundidad modulan las características del ViT que alimentan la cabeza DPT, y la disparidad se ajusta al prompt. El resultado es un modelo que combina la robustez de un modelo fundacional monocular con la precisión de medidas dispersas reales (LiDAR, sensores de tiempo de vuelo o SLAM).

El modelo lo desarrollan los autores de Any2Full (repositorio `zhiyuandaily/Any2Full`); esta ficha concreta (`fastforks/any2full`) es una tarjeta de modelo del proyecto fastforks, que no aloja pesos, sino que descarga los pesos de los autores y los verifica mediante SHA-256. Se distribuye en tres variantes según el backbone ViT: `any2full-s` (ViT-S), `any2full-b` (ViT-B) y `any2full-l` (ViT-L).

Es relevante porque unifica en un único modelo tareas que tradicionalmente requerían pipelines separados (estimación monocular y fusión de profundidad dispersa), y porque ofrece un backend optimizado (`kernels`) con aceleraciones de hasta 6,4x frente al código original, con consumo de memoria reducido a la mitad. Está marcado como tier experimental y su licencia es mixta según variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT (Depth Anything V2) + cabeza DPT con modulacion por tokens de profundidad |
| Parametros totales | no disponible (variantes ViT-S, ViT-B y ViT-L) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen de cualquier H x W >= 1, parche ViT de 14) |
| Tipos de cuantizacion | fp32 (original) y fp16 (portable y kernels); no se documentan otras |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | mixta: `any2full-s` Apache-2.0; `any2full-b` y `any2full-l` CC-BY-NC-4.0; codigo Apache-2.0 |
| Formato de pesos | `.pth.tar` (PyTorch); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

Any2Full es un modelo de completado de profundidad de una sola etapa construido sobre Depth Anything V2. La imagen RGB pasa por el ViT, y un mapa de profundidad disperso (de cualquier patrón y densidad) se codifica en tokens que modulan las características del ViT antes de entrar en la cabeza DPT. La disparidad predicha se ajusta al prompt disperso, de modo que el modelo aprovecha tanto la información densa aprendida como las medidas reales disponibles. El ViT y la cabeza parten de los pesos de Depth Anything V2.

Los datos de entrenamiento y el código de entrenamiento no se han publicado todavía (referencia arXiv 2603.05711). No se dispone de información sobre número de tokens, composición del dataset ni uso de RLHF/DPO, que en un modelo de visión no serían aplicables en el sentido habitual. La innovación destacable es la modulación de características del ViT por tokens de profundidad, que permite un único pase sin etapas separadas de fusión.

## Capacidades

- Completado de profundidad monocular con prompt disperso de cualquier patrón y densidad.
- Estimación de profundidad densa a partir de una sola imagen RGB.
- Salida de profundidad métrica o relativa según la variante y el campo `kind` (`metric`, `scale_invariant`, `affine_invariant`, `affine_invariant_log`, `affine_invariant_inverse`).
- Soporte de intrínsecos de cámara (`model(image, intrinsics=K)`) en modelos métricos que lo requieren.
- Entrada de imagen de cualquier resolución H x W >= 1, con redimensionado o padding interno (parche ViT de 14).
- Backends `portable` y `kernels`, con aceleración por kernels CUDA.
- Exportación a ONNX y TensorRT (fp16) documentada.
- No soporta tool calling, agentes, texto ni audio: es un modelo puramente visual de profundidad.

## Casos de uso

- Fusión LiDAR-cámara en vehículos autónomos: el modelo toma la imagen RGB y el mapa disperso del LiDAR como prompt y devuelve profundidad densa en un solo pase, lo que simplifica el pipeline frente a la fusión en dos etapas.
- Reconstrucción 3D y SLAM: con medidas dispersas de SLAM o de sensores de tiempo de vuelo, Any2Full densifica la profundidad para generar nubes de puntos y mallas, aprovechando su tolerancia a patrones de prompt arbitrarios.
- Robótica móvil: la variante `any2full-s` (Apache-2.0) puede desplegarse en GPUs de consumo con 274 MiB de memoria en el backend portable a 994x1482, adecuada para navegación en tiempo real.
- Realidad aumentada y mixta: la profundidad métrica con intrínsecos permite ocluir objetos virtuales con geometría real; útil en visores y móviles con GPU integrada.
- Procesado de imágenes de alta resolución: soporta entradas de hasta 3000x4000 con picos de 0,5 a 1,2 GiB según variante, útil para fotogrametría y cartografía.
- Prototipado e investigación en visión: el tier experimental y la disponibilidad de los tres tamaños permiten comparar el equilibrio precisión/coste en un mismo pipeline.
- Generación de datasets de profundidad: el modelo puede densificar mapas dispersos de bajo coste para producir etiquetas densas en pipelines de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (como MMLU, HumanEval o GSM8K, no aplicables) en la información disponible. La model card incluye únicamente métricas de velocidad y memoria en una RTX 5060 Ti 16 GB (sm_120) con entrada de 994x1482:

| Modelo | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|---|
| `any2full-b` | 108 | 26,8 | 17,2 | 6,3x | 538 / 596 | 481 / 536 |
| `any2full-l` | 269 | 67,7 | 42,3 | 6,4x | 1178 / 1250 | 1115 / 1210 |
| `any2full-s` | 47,5 | 12,4 | 9,47 | 5,0x | 274 / 312 | 218 / 252 |

Con TensorRT (fp16) los tiempos bajan a 15,8 ms (`b`), 40,2 ms (`l`) y 6,72 ms (`s`). La memoria pico con entradas de 3000x4000 es de 0,7 GiB (`b`), 1,2 GiB (`l`) y 0,5 GiB (`s`) en backend portable fp16.

## Requisitos de hardware

- VRAM estimada: 218-536 MiB (`s`), 481-596 MiB (`b`) y 1115-1250 MiB (`l`) para entrada de 994x1482 en fp16; hasta 1,2 GiB en 3000x4000 para la variante `l`.
- GPU recomendadas: RTX 5060 Ti 16 GB es la referencia medida; cualquier GPU CUDA con suficiente VRAM sirve. Para `any2full-l` en alta resolución se recomienda 8 GB o más.
- Cabe en GPU de consumo: sí, las tres variantes caben en GPUs de 4-8 GB, incluidas RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: backend `portable` (PyTorch), backend `kernels` (kernels CUDA propios), `torch.compile`, exportación ONNX y TensorRT fp16. No se documentan vLLM, llama.cpp ni Ollama (no aplicables a un modelo de visión).
- Latencia y throughput: 9,47-42,3 ms por imagen a 994x1482 según variante con kernels; 6,72-40,2 ms con TensorRT. La primera llamada tarda entre 0,26 y 3,34 s según backend y variante.

## Comparativa con modelos similares

No se dispone de datos de precisión comparativos en la información proporcionada. A nivel de arquitectura, los modelos comparables de la familia Depth Anything V2 (base del propio Any2Full) y otros estimadores monoculares como Depth Pro, UniDepth v2 o Metric3D no se comparan numéricamente en la model card. La comparativa cualitativa disponible es la siguiente:

| Modelo | Tipo | Prompt disperso | Licencia | Disponibilidad |
|---|---|---|---|---|
| Any2Full | Completado de profundidad con prompt | Sí, cualquier patrón y densidad | Mixta (Apache-2.0 / CC-BY-NC-4.0) | Pesos en HF (autor) |
| Depth Anything V2 | Profundidad monocular | No | Según variante | Pesos públicos |
| Depth Pro | Profundidad monocular métrica | No | Según autor | Pesos públicos |
| UniDepth v2 | Profundidad monocular métrica | No | Según autor | Pesos públicos |

## Limitaciones y advertencias

- Tier experimental: la model card lo marca explícitamente como experimental; no se recomienda para producción crítica sin validación propia.
- Licencia restrictiva: `any2full-b` y `any2full-l` son CC-BY-NC-4.0, sin uso comercial. Solo `any2full-s` es Apache-2.0 y admite uso comercial.
- Datos de entrenamiento y código no publicados (arXiv 2603.05711), lo que impide auditar sesgos o composición del dataset.
- No se han publicado métricas de precisión en la información disponible; el rendimiento cualitativo no puede verificarse.
- La salida puede ser métrica o relativa según la variante; usar un modelo relativo como si fuera métrico produce errores de escala.
- Los modelos que requieren intrínsecos (`metric3d-vit-large`, `da3metric-large`) asumen una focal de 300 px si no se pasan, incorrecta para cámaras reales.
- Esta tarjeta no aloja pesos: depende de la descarga desde el repositorio del autor y de la verificación SHA-256.
- Riesgo de alucinación geométrica en regiones sin medidas dispersas o con patrones de prompt muy pobres; no cuantificado en la información disponible.

## Enlaces

- Tarjeta en Hugging Face: https://huggingface.co/fastforks/any2full
- Pesos del autor: https://huggingface.co/zhiyuandaily/Any2Full
- Código original: https://github.com/zhiyuandaily/Any2Full
- Código fastforks: https://github.com/kleinicke/fastforks
- Kernels: https://huggingface.co/fastforks/kernels
- Licencia: https://github.com/zhiyuandaily/Any2Full/blob/main/LICENSE
- Benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Paper: arXiv 2603.05711 (referenciado en la model card)
