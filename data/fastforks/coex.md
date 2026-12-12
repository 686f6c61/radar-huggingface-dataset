# fastforks/coex

## Resumen

CoEx es un modelo de estimación de disparidad estéreo (stereo matching) publicado originalmente por Bangunharcana et al. en 2021, distribuido aquí a través del ecosistema fastforks como referencia de inferencia optimizada. El modelo calcula un mapa de disparidad a partir de un par de imágenes rectificadas izquierda/derecha, resolviendo el problema de correspondencia densa entre vistas, paso previo habitual en pipelines de profundidad estéreo, reconstrucción 3D y robótica. La arquitectura combina características de MobileNetV2 con un volumen de correlación ponderado por atención, agregación 3D con excitación guiada de coste, soft-argmax top-2 y sobremuestreo por superpíxeles, con una disparidad máxima de 192 píxeles.

El repositorio de Hugging Face es únicamente una model card: no aloja pesos. fastforks descarga los pesos de los autores desde su enlace original y los valida contra el SHA-256 registrado en la card. Existe una única variante, `coex-sceneflow@1`, entrenada sobre Freiburg SceneFlow (FlyingThings3D, Driving, Monkaa), lo que la hace útil principalmente como referencia de latencia y no como modelo listo para producción sobre imágenes reales.

La relevancia actual del artefacto es de ingeniería más que de investigación: la card documenta con detalle las mediciones de latencia y memoria de tres backends (original, portable y kernels CUDA propios), así como la paridad numérica con el código original, lo que permite evaluar el coste real de desplegar CoEx en GPUs de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN estéreo: MobileNetV2 como extractor de características, volumen de correlación ponderado por atención, agregación 3D con guided cost excitation, soft-argmax top-2 y upsampling por superpíxeles |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | fp32 y fp16 (documentados); no se mencionan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Código GPL-3.0-only; los autores no declaran licencia separada para los pesos. La card indica "commercial use: yes" para `coex-sceneflow@1`, pero la licencia de pesos se describe como "assumed from code" |
| Formato de pesos | Checkpoint `.ckpt` de PyTorch descargado del enlace de los autores (no alojado en Hugging Face); no se ofrece GGUF ni safetensors |
| Tarea | Stereo matching (pipeline `depth-estimation`) |
| Salida | Mapa de disparidad `[H, W]` float32 a la resolución de entrada, vista izquierda, en píxeles |
| Disparidad máxima | 192 |
| Tamaño de entrada | Cualquier H x W >= 32, con padding a múltiplo de 32 |
| Backends | `portable` y `kernels` (kernels CUDA propios: `igev`, `cutlass_conv`, `cudnn_*`) |

## Arquitectura y entrenamiento

CoEx sigue el diseño presentado por Bangunharcana et al. (2021). Un extractor MobileNetV2 genera características de ambas imágenes; sobre ellas se construye un volumen de correlación ponderado por atención que reduce el coste de agregación en regiones ambiguas. La agregación 3D se realiza mediante guided cost excitation, y la disparidad se obtiene con un soft-argmax top-2 seguido de un módulo de upsampling basado en superpíxeles que refina el mapa a resolución completa. La disparidad máxima está acotada a 192 píxeles, lo que condiciona el rango de profundidades resolubles según la línea base y la focal de la cámara.

El entrenamiento se realizó exclusivamente sobre Freiburg SceneFlow, compuesto por FlyingThings3D, Driving y Monkaa. No se documentan en la información disponible detalles sobre número de tokens o épocas, composición exacta del dataset, ni si hubo ajuste fino con RLHF/DPO (no aplicable en un modelo de visión). La innovación destacable del paquete fastforks no está en el modelo sino en la implementación: kernels CUDA propios y una ruta `portable` que reproducen el comportamiento del código original con paridad numérica verificada (máximo |diff| <= 0.002 en CPU float32; media |diff| <= 0.02 px y p99 <= 0.25 px en GPU float16).

## Capacidades

- Estimación de disparidad densa a partir de un par de imágenes estéreo rectificadas.
- Generación de mapas de profundidad tras conversión de disparidad con los parámetros intrínsecos y la línea base de la cámara (la conversión no la realiza el modelo).
- Procesamiento a resolución arbitraria con H y W >= 32 (padding interno a múltiplo de 32), hasta 3000x4000 probado en fp16.
- Ejecución en dos backends: `portable` (PyTorch) y `kernels` (kernels CUDA propios), con selección automática del preferido según las mediciones registradas.
- Compatibilidad con `torch.compile` y exportación a TensorRT fp16 (documentadas con tiempos de compilación y construcción de motor).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de una sola pasada.
- No incluye modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Referencia de latencia para pipelines estéreo: sirve para medir el coste real de un matcher denso en una GPU concreta antes de adoptar un modelo mayor; la card aporta tiempos a 480x640, 720x1280, 1080x1920 y 12 MP en ambos backends.
- Validación de implementaciones propias: la paridad numérica documentada frente al código original permite usar CoEx como oráculo para verificar un port, una optimización o un cambio de precisión (fp32 a fp16).
- Prototipado de profundidad en robótica e interiores simulados: al estar entrenado solo con SceneFlow, encaja en entornos sintéticos o en pruebas de concepto donde la distribución de las imágenes se parezca a la del dataset de entrenamiento.
- Benchmarking de kernels CUDA: los kernels `igev`, `cutlass_conv` y `cudnn_*` documentados permiten comparar el rendimiento de implementaciones propias de convolución y correlación contra una línea base conocida.
- Evaluación de exportación a TensorRT y `torch.compile`: útil para estudiar la ganancia de latencia (49.9 ms portable frente a 20.6 ms TensorRT fp16 a 994x1482) y el coste de preparación (56.6 s de construcción de motor).
- Docencia y reproducción de resultados: al fijar el commit del código original y el SHA-256 de los pesos, facilita la reproducción exacta de las métricas publicadas en ETH3D y Middlebury 2014.
- No se recomienda como componente de producción sobre imágenes reales sin reentrenamiento o ajuste fino, dado el bajo rendimiento zero-shot declarado por el propio autor.

## Benchmarks y rendimiento

Precisión en datasets públicos (original = código original con el mismo checkpoint y protocolo):

| Variante | Dataset | Original fp32 | Original fp16 | Portable | Kernels |
|---|---|---|---|---|---|
| `coex-sceneflow` | ETH3D two-view train, bad > 1 px % / EPE | 33.43 / 16.021 | 33.46 / 15.995 | 33.46 / 15.989 | 33.46 / 16.000 |
| `coex-sceneflow` | Middlebury 2014 trainingH, bad > 2 px % / EPE | 32.25 / 7.417 | 32.24 / 7.418 | 32.32 / 7.428 | 32.31 / 7.421 |

Latencia y memoria en Middlebury 2014 half (994x1482), RTX 5060 Ti 16 GB:

| Modelo | Original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | vs portable | Memoria pico original (MiB) | Portable (MiB) | Kernels (MiB) |
|---|---|---|---|---|---|---|---|---|---|
| `coex-sceneflow` | 94.9 | 60.0 | 49.9 | 23.5 | 2.6x | 2.1x | 2098 / 2160 | 1136 / 1254 | 495 / 886 |

Latencia y memoria a tamaños fijos (tiempo ms / memoria asignada / reservada en MiB):

| Modelo | Modo | 480x640 | 720x1280 | 1080x1920 | 12 MP (3000x4000) |
|---|---|---|---|---|---|
| `coex-sceneflow` | portable | 11.2 / 225 / 312 | 28.5 / 671 / 890 | 70.0 / 1485 / 1916 | 554.7 / 8660 / 10964 |
| `coex-sceneflow` | kernels | 4.3 / 103 / 322 | 13.7 / 256 / 400 | 32.9 / 559 / 804 | 211.1 / 3190 / 4410 |

Otras mediciones documentadas:

| Métrica | Original | Portable | Kernels |
|---|---|---|---|
| Carga del modelo (s) | no disponible | 0.16 | 0.09 |
| Primera llamada (s) | 0.63 (375x1242) | 0.06 | 0.04 |
| `torch.compile` a 994x1482 (ms) | no aplica | 29.4 | no aplica |
| TensorRT fp16 a 994x1482 (ms) | no aplica | 20.6 | no aplica |
| Memoria pico TensorRT (MiB) | no aplica | 438 / 452 | no aplica |

No se han publicado resultados de benchmarks de comparación con otros modelos estéreo en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (mediciones de memoria pico asignada, backend `portable`): 225 MiB a 480x640, 671 MiB a 720x1280, 1485 MiB a 1080x1920 y 8660 MiB a 12 MP (3000x4000). Con backend `kernels` baja a 103, 256, 559 y 3190 MiB respectivamente.
- GPU recomendada según las mediciones: NVIDIA RTX 5060 Ti 16 GB (sm_120). No se documentan pruebas en A100, H100 ni otras GPU, por lo que su comportamiento en ellas es no disponible.
- Cabe en GPU de consumo: sí, con 16 GB se ejecuta a 12 MP en fp16; a resoluciones de 1080p el consumo asignado ronda 1.5 GiB en `portable` y 0.6 GiB en `kernels`.
- Opciones de despliegue: paquete `fastforks` (`pip install fastforks`), con backend `portable` (PyTorch), backend `kernels` (CUDA propio), `torch.compile` y TensorRT fp16. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tipo.
- Latencia: 23.5 ms con kernels a 994x1482; 20.6 ms con TensorRT fp16 con backend portable. Throughput no expresado en imágenes por segundo en la información disponible.
- Coste de preparación: compilación con `torch.compile` de 22.4 s (primera llamada en frío) y construcción de ONNX más motor TensorRT de 56.6 s.

## Comparativa con modelos similares

No se dispone de datos de otros modelos estéreo en la información proporcionada. La comparación interna entre variantes de ejecución del propio CoEx es la siguiente:

| Criterio | Original (fp32) | Original (fp16) | Portable | Kernels |
|---|---|---|---|---|
| Latencia a 994x1482 (ms) | 94.9 | 60.0 | 49.9 | 23.5 |
| Memoria pico (MiB) | 2098 / 2160 | no disponible | 1136 / 1254 | 495 / 886 |
| Paridad numérica con el original | referencia | EPE 15.995 | EPE 15.989 | EPE 16.000 |
| Licencia | GPL-3.0-only | GPL-3.0-only | GPL-3.0-only | GPL-3.0-only |

Comparativa con alternativas de la misma categoría (IGEV, CREStereo, RAFT-Stereo, entre otras): no disponible en la información proporcionada.

## Limitaciones y advertencias

- Pesos entrenados solo con SceneFlow: el rendimiento zero-shot sobre imágenes reales es pobre, según declara el propio autor; el modelo funciona principalmente como referencia de latencia.
- Los pesos de KITTI del repositorio original no están incluidos en este paquete.
- Licencia ambigua: el código es GPL-3.0-only (copyleft) y los autores no declaran licencia separada para los pesos; la card asume GPL-3.0 para ellos y, a la vez, marca "commercial use: yes". Conviene verificar la licencia antes de cualquier uso comercial.
- El paquete se distribuye en la variante `fastforks-nc` (`pip install 'fastforks-core[nc]'`), lo que puede implicar restricciones adicionales de uso no comercial.
- El repositorio de Hugging Face no contiene pesos: la descarga depende de un enlace externo (Dropbox) y de la verificación SHA-256, lo que introduce un punto de fallo en la cadena de suministro.
- Disparidad máxima limitada a 192 píxeles: no cubre escenas con disparidades superiores sin reescalado de la entrada.
- Sin capacidades lingüísticas, de agente ni de tool calling; no es un modelo de propósito general.
- No se documentan sesgos ni tasas de alucinación, aunque en un modelo de correspondencia densa los errores se manifiestan como disparidades incorrectas en regiones oclusivas, texturas repetitivas y superficies sin textura.
- La validación de rendimiento se limita a una única GPU (RTX 5060 Ti, sm_120) y a una versión concreta de PyTorch (2.14.1+cu130); el comportamiento en otros entornos es no disponible.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/coex
- Repositorio de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de CoEx: https://github.com/antabangun/coex (commit `a98b37d33f37`)
- Licencia del código original: https://github.com/antabangun/coex/blob/a98b37d33f37754582b1e71f38216af8c69f2347/LICENSE
- Pesos `sceneflow.ckpt`: https://www.dropbox.com/s/c1v2r74tlbrrmsr/sceneflow.ckpt?dl=1
- Ficha de definición del modelo (`card.toml`): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/stereo/models/coex/card.toml
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Paper de CoEx (Bangunharcana et al., 2021): no disponible en la información proporcionada.
