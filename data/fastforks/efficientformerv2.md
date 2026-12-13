# fastforks/efficientformerv2

## Resumen

EfficientFormerV2 es una familia de clasificadores de imágenes móviles publicada originalmente por Snap Research (Li et al., 2022). Combina etapas convolucionales con atención en las dos últimas etapas, un diseño híbrido pensado para maximizar la relación precisión/latencia en dispositivos con recursos limitados. El repositorio `fastforks/efficientformerv2` no contiene pesos propios: es una model card de integración que descarga los pesos oficiales de los repositorios `timm` del autor y los valida mediante SHA-256.

Este repositorio pertenece al proyecto fastforks, un framework de inferencia que ofrece dos backends (`portable` y `kernels`) y publica mediciones reproducibles de latencia y memoria en una RTX 5060 Ti de 16 GB. La relevancia actual reside en que documenta con detalle el rendimiento real de las cuatro variantes (L, S0, S1 y S2) sobre ImageNet-1k, incluyendo aceleraciones de hasta 7,3x con el backend `kernels` frente al código original en fp32, y latencias de 0,55 ms con TensorRT para la variante S0.

El modelo resuelve clasificación de imágenes en 1.000 clases de ImageNet-1k con entrada fija de 224x224 píxeles. Su licencia Apache-2.0 permite uso comercial. Es una opción adecuada para pipelines de visión en producción donde el coste por inferencia y la huella de memoria son críticos, no para tareas generativas ni multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida convolucional + atención (transformer híbrido móvil); atención en las dos últimas etapas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (visión; entrada fija 224x224) |
| Tipos de cuantizacion | fp32, fp16 (TensorRT fp16 documentado); no se detallan otras |
| Idiomas soportados | no disponible (tarea de clasificación de imágenes, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | safetensors (pesos oficiales alojados en repositorios `timm`) |

## Arquitectura y entrenamiento

EfficientFormerV2 es un transformer híbrido para visión que intercala etapas convolucionales con bloques de atención en las dos últimas etapas de la red. Este diseño reduce el coste cuadrático de la atención al aplicarla solo sobre mapas de características de baja resolución, manteniendo la eficiencia de las convoluciones en las etapas tempranas. El modelo se entrenó sobre ImageNet-1k (ILSVRC 2012) y los pesos publicados por el autor usan destilación (sufijo `dist_in1k` en los identificadores).

El repositorio de fastforks no entrena ni modifica los pesos: actúa como capa de integración que verifica la integridad de los ficheros oficiales mediante SHA-256 y ofrece dos backends de ejecución. El backend `portable` es una implementación en PyTorch puro; el backend `kernels` utiliza kernels optimizados publicados en `fastforks/kernels`. Se documentan además rutas de compilación con `torch.compile` y TensorRT. No se dispone de información sobre el número exacto de tokens de entrenamiento, composición del dataset más allá de ImageNet-1k, ni sobre si se aplicaron técnicas de RLHF o DPO (no aplicables a clasificación).

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k, con salida de logits por clase.
- Entrada RGB de tamaño fijo 224x224 (redimensionado con lado corto 235 y recorte central).
- Cuatro variantes de tamaño: L, S0, S1 y S2, con distintos compromisos de latencia y memoria.
- Ejecución en dos backends: `portable` (PyTorch) y `kernels` (kernels optimizados).
- Compatibilidad con `torch.compile` y exportación a ONNX con motor TensorRT en fp16.
- Verificación de integridad de pesos mediante SHA-256.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto ni capacidades multimodales más allá de la clasificación visual.

## Casos de uso

- Moderación de contenido visual a gran escala: la variante S0 procesa una imagen en 0,55 ms con TensorRT fp16, lo que permite clasificar decenas de miles de imágenes por segundo en una sola GPU y filtrar categorías sensibles antes de revisión humana.
- Etiquetado automático de catálogos de productos: las 1.000 clases de ImageNet cubren categorías genéricas útiles para preclasificar inventario; la variante L ofrece mayor precisión a 1,20 ms por imagen con TensorRT.
- Preprocesado en pipelines de visión por computador: usar el clasificador como etapa de enrutamiento que decide qué modelo especializado aplicar después, aprovechando su huella de memoria de 44-94 MiB.
- Clasificación en dispositivos de borde: las variantes S0 y S1 caben en GPUs de consumo y en entornos con poca VRAM (44-50 MiB asignados en el backend portable), lo que las hace viables para cámaras inteligentes o sistemas embebidos con GPU.
- Investigación en eficiencia de modelos: el repositorio documenta latencias y memorias comparadas entre backends, útil como referencia reproducible para estudiar el impacto de kernels y compilación.
- Servicio de clasificación como API interna: con `torch.compile` la variante S0 baja a 3,34 ms y con TensorRT a 0,55 ms, lo que permite desplegar un endpoint de clasificación con latencia inferior al milisegundo en hardware de consumo.
- Filtrado previo en datasets: clasificar imágenes de un corpus antes de anotación manual o entrenamiento, reduciendo el volumen a revisar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1, top-5) en la información disponible. Los datos proporcionados son de latencia y memoria en una RTX 5060 Ti de 16 GB (sm_120), con entrada 224x224 y fp16 en el backend portable:

| Variante | Tiempo original fp32 (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB, asignada/reservada) |
|---|---|---|---|---|---|
| L | 19,9 | 17,1 | 3,05 | 6,5x | 93 / 144 |
| S0 | 8,16 | 7,62 | 1,20 | 6,8x | 44 / 64 |
| S1 | 10,1 | 8,91 | 1,39 | 7,3x | 50 / 88 |
| S2 | 15,2 | 13,9 | 2,17 | 7,0x | 64 / 104 |

Con `torch.compile` y TensorRT fp16 (misma GPU):

| Variante | Portable (ms) | Compile (ms) | TensorRT fp16 (ms) | Kernels (ms) |
|---|---|---|---|---|
| L | 17,1 | 7,32 | 1,20 | 3,05 |
| S0 | 7,62 | 3,34 | 0,550 | 1,20 |
| S1 | 8,91 | 3,91 | 0,632 | 1,39 |
| S2 | 13,9 | 5,55 | 0,919 | 2,17 |

Tiempos de arranque: carga entre 0,17 s (S0 original) y 2,91 s (L con kernels); primera llamada entre 0,08-0,09 s con kernels y 0,43-0,50 s con portable. La compilación en frío tarda entre 11,3 s (S0) y 20,7 s (L), y la construcción de ONNX más motor TensorRT entre 36,3 s y 45,1 s.

## Requisitos de hardware

- VRAM estimada: 44-94 MiB de memoria asignada en inferencia para las variantes S0-S2 y L respectivamente, según mediciones del autor en RTX 5060 Ti.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el autor valida en RTX 5060 Ti 16 GB (sm_120). Para TensorRT se requiere una GPU compatible con TensorRT fp16.
- Cabe en GPU de consumo: sí, todas las variantes caben en GPUs de consumo con varios GB de VRAM; el cuello de botella no es la memoria sino la latencia.
- Opciones de despliegue: backend `portable` (PyTorch), backend `kernels` (kernels optimizados de fastforks), `torch.compile`, exportación ONNX y motor TensorRT fp16. No se mencionan vLLM, llama.cpp ni Ollama (no aplicables a clasificación de imágenes).
- Latencia y throughput: 0,550 ms por imagen (S0 con TensorRT fp16) hasta 3,05 ms (L con kernels); el throughput teórico por GPU se deriva de estos tiempos, aunque el autor no publica cifras de imágenes por segundo agregadas.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros clasificadores comparables (MobileNetV3, EfficientNet, DeiT-Tiny, etc.) ni de sus parámetros, contexto o rendimiento medido en el mismo protocolo. Por tanto, la comparativa cuantitativa se marca como no disponible.

| Modelo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| EfficientFormerV2 (L/S0/S1/S2) | no disponible | 224x224 fijo | Apache-2.0 | pesos en repositorios `timm`; integración en fastforks |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo clasifica en las 1.000 clases de ImageNet-1k; no detecta objetos, no segmenta y no genera texto.
- Entrada fija de 224x224: imágenes de otra resolución deben redimensionarse y recortarse, lo que puede perder detalle en escenas amplias.
- No se han publicado métricas de precisión (top-1/top-5) en la información disponible; no se puede evaluar su calidad frente a alternativas sin consultar los repositorios originales de `timm`.
- El repositorio es una model card sin pesos: requiere descargar los ficheros oficiales de `timm` y verificar el SHA-256; un fallo de red o un cambio en el repositorio del autor rompe la integración.
- El backend `kernels` está validado en una arquitectura concreta (sm_120, RTX 5060 Ti); su comportamiento en otras GPUs no está documentado.
- Los tiempos de compilación en frío (11-21 s) y de construcción de TensorRT (36-45 s) deben tenerse en cuenta en despliegues con arranque frecuente.
- Riesgo de sesgo heredado de ImageNet-1k: las clases y su distribución pueden infrarrepresentar categorías y contextos culturales o geográficos.
- Riesgo de alucinación en el sentido de confianza alta en clases incorrectas ante imágenes fuera de distribución; se recomienda umbral de confianza y validación en producción.
- Licencia Apache-2.0 permite uso comercial, pero la model card advierte de que las cadenas de licencia del código original se registran tal cual y deben revisarse antes de otros usos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/efficientformerv2
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original (pytorch-image-models, commit `0df212b369a5`): https://github.com/huggingface/pytorch-image-models
- Pesos variante L: https://huggingface.co/timm/efficientformerv2_l.snap_dist_in1k
- Pesos variante S0: https://huggingface.co/timm/efficientformerv2_s0.snap_dist_in1k
- Pesos variante S1: https://huggingface.co/timm/efficientformerv2_s1.snap_dist_in1k
- Pesos variante S2: https://huggingface.co/timm/efficientformerv2_s2.snap_dist_in1k
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Evidencia de licencia: https://huggingface.co/timm/efficientformerv2_s0.snap_dist_in1k/blob/aa226e91a076e760bc7957e5990f19f6ae322c5f/README.md
