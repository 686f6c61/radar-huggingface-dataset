# fastforks/vjepa2

## Resumen

V-JEPA 2 es una familia de codificadores de vídeo basados en Vision Transformers (ViT) desarrollada por Meta (Assran et al. 2025), entrenada de forma auto-supervisada mediante predicción en el espacio latente sobre más de un millón de horas de vídeo. El modelo no genera texto ni imágenes: su función es extraer representaciones densas de parches y una representación global agrupada (pooled) a partir de un clip de vídeo o de una imagen. Esta ficha documenta la variante `fastforks/vjepa2`, un repositorio de solo model card que no aloja pesos, sino que describe cómo descargar los checkpoints originales de Meta y verificarlos mediante SHA-256.

La arquitectura emplea ViT con embedding posicional rotatorio 3D, tubelets de 2 fotogramas y ausencia de token CLS. Existen dos variantes portadas: `vjepa2-vitg-fpc64-256` (ViT-gigante, licencia Apache-2.0) y `vjepa2-vitl-fpc64-256` (ViT-grande, licencia MIT). Ambas aceptan clips cuya dimensión temporal sea múltiplo de 2 y devuelven una rejilla de tokens `[T/2 * h * w, C]`; una imagen se trata repitiéndola para formar un único tubelet.

La relevancia actual reside en que el paquete `fastforks` ofrece una implementación portátil y kernels optimizados que aceleran la inferencia entre 7,3x y 12,6x frente al código original, con reducción de memoria de aproximadamente la mitad, lo que permite ejecutar estos codificadores en una GPU de consumo (RTX 5060 Ti 16 GB) incluso con entradas de hasta 3000x4000 píxeles. El repositorio es de nivel experimental y no incluye el predictor, el modelo del mundo condicionado por acciones ni las cabezas clasificadoras de SSv2 y Diving48.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) para vídeo, con embedding posicional rotatorio 3D, tubelets de 2 fotogramas, sin token CLS |
| Parametros totales | no disponible (variantes ViT-gigante y ViT-grande; cifra exacta no publicada en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de vídeo: T múltiplo de 2; resolución H x W >= 1, redimensionada o rellenada internamente) |
| Tipos de cuantizacion | fp32 (original), fp16 (portable y kernels), TensorRT fp16 |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | Mixta: código MIT; pesos `vjepa2-vitg-fpc64-256` Apache-2.0, pesos `vjepa2-vitl-fpc64-256` MIT; licencia global declarada "mixed-see-variant-table" |
| Formato de pesos | safetensors (descargados desde los repos de Meta, verificados por SHA-256) |

## Arquitectura y entrenamiento

El modelo es un codificador ViT puro para vídeo. Procesa clips dividiéndolos en tubelets de 2 fotogramas y aplica un embedding posicional rotatorio 3D, lo que permite manejar secuencias temporales sin token CLS. La salida es una rejilla de tokens de forma `[T/2 * h * w, C]`, donde T es el número de fotogramas y h, w la rejilla espacial de parches. Para una imagen individual, esta se repite hasta formar un único tubelet, de modo que el mismo codificador sirve tanto para imagen como para vídeo.

El entrenamiento es auto-supervisado mediante predicción en el espacio latente (latent prediction), sin etiquetas, sobre el conjunto VideoMix22M, que agrega Something-Something v2, Kinetics 400/600/700, HowTo100M, YT-Temporal-1B e ImageNet, sumando más de un millón de horas de vídeo según el paper. No se menciona RLHF ni DPO, al no tratarse de un modelo generativo de lenguaje. La innovación destacable del paquete `fastforks` es la separación entre un backend `portable` y un backend `kernels` (con kernels propios publicados en `fastforks/kernels`), que junto con `torch.compile` y TensorRT reduce tiempos de inferencia y memoria de forma sustancial.

## Capacidades

- Extracción de características de vídeo: codifica un clip completo en su rejilla de tokens y devuelve `last_hidden_state`, `pooler_output` y `hidden_states`.
- Extracción de características de imagen: reutiliza el mismo codificador repitiendo la imagen como un tubelet.
- Representaciones densas por parche y representación global agrupada, aptas para tareas aguas abajo (clasificación kNN, segmentación, recuperación).
- Manejo de resoluciones variables: cualquier H x W >= 1, redimensionada o rellenada internamente; probado hasta 3000x4000 píxeles.
- Soporte de dos backends: `portable` (portátil) y `kernels` (optimizado).
- No incluye tool calling, function calling, agentes, razonamiento multi-paso ni capacidades lingüísticas: es exclusivamente un codificador visual.
- No incorpora el predictor, el modelo del mundo condicionado por acciones ni cabezas clasificadoras (SSv2, Diving48).

## Casos de uso

- Recuperación de vídeo por similitud: extraer el `pooler_output` de cada clip y construir un índice vectorial para búsqueda semántica; el codificador produce representaciones globales comparables mediante coseno, como demuestra la evaluación kNN sobre ImageNet-1k.
- Clasificación de vídeo aguas abajo: usar las características densas como entrada a un clasificador ligero (kNN o lineal) para tareas como reconocimiento de acciones, aprovechando que el modelo fue preentrenado sobre Kinetics y Something-Something v2.
- Segmentación y seguimiento: las representaciones por parche (`last_hidden_state`) sirven como base para cabezas de segmentación densa en vídeo, útil en anotación automática o análisis de escenas.
- Preprocesado para pipelines multimodales: generar embeddings de vídeo que alimenten un modelo de lenguaje o un sistema de recomendación, dado que el codificador acepta clips largos y resoluciones altas sin reentrenamiento.
- Análisis de contenido audiovisual a gran escala: procesar lotes de clips en una GPU de consumo (RTX 5060 Ti 16 GB) con el backend `kernels`, que reduce el tiempo de 5089 ms a 796 ms en un clip DAVIS de 64x256x256 frente al código original en fp32.
- Prototipado en investigación: validar hipótesis de representación auto-supervisada sin depender del código original de Meta, gracias a la implementación portátil y a la verificación por SHA-256 de los pesos.
- Extracción de características de imágenes de alta resolución: con 3000x4000 píxeles el modelo gigante consume 4,4 GiB pico en fp16, lo que permite usarlo en inspección visual o teledetección en hardware moderado.

## Benchmarks y rendimiento

Rendimiento de inferencia (features sintéticas 224x224, RTX 5060 Ti 16 GB):

| Modelo | Original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|---|---|
| `vjepa2-vitg-fpc64-256` | 104 | 107 | 15,2 | 14,2 | 7,3x | 2081 / 2228 | 1969 / 1988 |
| `vjepa2-vitl-fpc64-256` | 64,6 | 82,1 | 9,63 | 5,13 | 12,6x | 717 / 746 | 617 / 626 |

Rendimiento con `torch.compile` y TensorRT (224x224):

| Modelo | Portable (ms) | Compile (ms) | TensorRT fp16 (ms) | Kernels (ms) |
|---|---|---|---|---|
| `vjepa2-vitg-fpc64-256` | 15,2 | 13,7 | 9,40 | 14,2 |
| `vjepa2-vitl-fpc64-256` | 9,63 | 4,83 | 2,98 | 5,13 |

Precisión en ImageNet-1k val (kNN top-1 %, k = 20, 10000 imágenes etiquetadas / 5000 de test):

| Variante | Original fp32 | Portable | Portable fp32 |
|---|---|---|---|
| `vjepa2-vitl-fpc64-256` | 33,28 | 33,34 | 33,24 |
| `vjepa2-vitg-fpc64-256` | no disponible (dato truncado en la información) | no disponible | no disponible |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: en fp16, el modelo gigante requiere unos 2,0 GiB pico para 224x224 y 4,4 GiB pico para 3000x4000; el modelo grande, unos 0,7 GiB y 2,5 GiB respectivamente.
- GPU recomendadas: RTX 5060 Ti 16 GB (hardware usado en las pruebas, sm_120); cualquier GPU con al menos 8 GB de VRAM puede ejecutar ambas variantes en fp16.
- Cabe en GPU de consumo: sí, ambas variantes, incluso con entradas de alta resolución.
- Opciones de despliegue: backend `portable` (PyTorch), backend `kernels` (kernels propios), `torch.compile` y TensorRT (exportación ONNX + engine).
- Latencia y throughput: 14,2 ms (gigante) y 5,13 ms (grande) por clip 224x224 con kernels; 9,40 ms y 2,98 ms con TensorRT fp16; carga del modelo entre 1,0 y 2,2 s; primera llamada entre 0,07 y 0,29 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `vjepa2-vitg-fpc64-256` (esta ficha) | ViT-gigante (cifra no disponible) | Vídeo T múltiplo de 2, H x W >= 1 | Apache-2.0 (pesos) | Pesos en HF de Meta; card en fastforks | Codificador auto-supervisado, backend portable y kernels |
| `vjepa2-vitl-fpc64-256` (esta ficha) | ViT-grande (cifra no disponible) | Vídeo T múltiplo de 2, H x W >= 1 | MIT (pesos) | Pesos en HF de Meta; card en fastforks | Más ligero y rápido que el gigante |
| V-JEPA 2 original (Meta) | Mismas variantes | Mismo protocolo | Según variante | Repos `facebook/vjepa2-*` | Incluye predictor, world model y cabezas; no portado aquí |

No se dispone en la información proporcionada de comparaciones con otros codificadores de vídeo auto-supervisados (por ejemplo, VideoMAE o DINOv2) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El repositorio no aloja pesos: es solo una model card; la descarga y verificación de SHA-256 corre a cargo del usuario.
- Nivel experimental: el paquete `fastforks` se declara "Tier: experimental", por lo que no se recomienda para producción sin validación propia.
- Licencia mixta: el código es MIT, pero los pesos tienen licencias distintas (Apache-2.0 para el gigante, MIT para el grande); la licencia global "mixed-see-variant-table" obliga a revisar cada variante antes de uso comercial.
- No incluye predictor, world model condicionado por acciones ni cabezas clasificadoras, por lo que no puede usarse para predicción de vídeo futuro ni clasificación directa sin añadir cabezas propias.
- Ausencia de capacidades lingüísticas: no procesa texto, no responde preguntas y no soporta tool calling ni agentes.
- Riesgo de sesgo heredado de los datos de entrenamiento (Kinetics, HowTo100M, YT-Temporal-1B, ImageNet), con posible infrarrepresentación de ciertas culturas, idiomas y contextos visuales.
- La precisión kNN en ImageNet-1k es baja (33,3 % top-1), lo que refleja que las características son genéricas y requieren adaptación para tareas específicas.
- El dato de precisión del modelo gigante está truncado en la información disponible; no debe asumirse un valor.
- Los benchmarks de velocidad se midieron únicamente en una RTX 5060 Ti 16 GB (sm_120); el rendimiento en otras GPU puede variar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/vjepa2
- Pesos originales ViT-gigante: https://huggingface.co/facebook/vjepa2-vitg-fpc64-256
- Pesos originales ViT-grande: https://huggingface.co/facebook/vjepa2-vitl-fpc64-256
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de Meta: https://github.com/facebookresearch/vjepa2 (commit `204698b45b37`)
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Definición de variantes y hashes: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/features/models/vjepa2/card.toml
- Licencia de referencia (ViT-grande): https://huggingface.co/facebook/vjepa2-vitl-fpc64-256/blob/b3c1679b7c34d3255ef3547f27c7b226aefab26f/README.md
