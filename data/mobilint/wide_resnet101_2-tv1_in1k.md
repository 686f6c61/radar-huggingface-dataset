# mobilint/Wide_ResNet101_2.tv1_in1k

## Resumen

Wide_ResNet101_2_IMAGENET1K_V1 es una versión cuantizada y compilada del modelo de clasificación de imágenes Wide ResNet-101_2 de torchvision, publicada por Mobilint para su plataforma de aceleración NPU (aries-rb). No es un modelo de lenguaje: es una red convolucional de visión entrenada sobre ImageNet-1K que Mobilint redistribuye en formato propietario MXQv7, listo para ejecutarse en sus aceleradores.

El modelo base (timm/wide_resnet101_2.tv_in1k) es una Wide ResNet con 101 capas y factor de ensanchamiento 2, un backbone clásico de visión por computador ampliamente utilizado como extractor de características y clasificador. La versión de Mobilint mantiene una precisión top-1 de 0,78516 sobre las 50.000 muestras de validación de ImageNet, lo que supone una retención del 99,58 % respecto al modelo original.

Su relevancia es práctica: permite desplegar un clasificador de imágenes robusto en hardware edge/NPU de Mobilint con modos de ejecución single, multi, global4 y global8, y con un tamaño de artefacto de aproximadamente 129 MB. Está orientado a desarrolladores que integran clasificación de imágenes en dispositivos con aceleradores aries-rb, no a usuarios que buscan un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wide ResNet-101_2 (CNN con conexiones residuales, factor de ensanchamiento 2) |
| Parametros totales | no disponible (el modelo base Wide ResNet-101_2 tiene del orden de 126,9 M, dato no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | Cuantización asimétrica GPTAQ (variante c0923-asym-gptaq) en formato MXQv7 |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas de ImageNet en inglés) |
| Licencia | BSD-3-Clause |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el repo incluye también artefactos ONNX según los tags |

## Arquitectura y entrenamiento

La arquitectura subyacente es Wide ResNet-101_2, una red convolucional residual con 101 capas y factor de ensanchamiento 2, procedente de torchvision y empaquetada por timm como `wide_resnet101_2.tv_in1k`. El entrenamiento original se realizó sobre ImageNet-1K (1.000 clases), con el protocolo estándar de torchvision/timm. No se dispone de detalles sobre el dataset exacto, número de épocas, aumentos de datos ni si hubo fases de ajuste adicionales en la información proporcionada.

La innovación de esta publicación es la cadena de compilación y cuantización de Mobilint: el modelo se convierte a formato MXQv7 mediante su toolchain (hash `2ce0bc8a4676`) y se cuantiza con el esquema asimétrico GPTAQ. El artefacto resultante ocupa 129.462.822 bytes (SHA-256 `fa39d25ca76772b9f17818d23a0dfd1aeb58c89a4f7d05847e5461cb721a8d63`) y soporta los modos de ejecución `single`, `multi`, `global4` y `global8` del core aries-rb. La verificación de release (versión 1.5.1, run `20261205T091501Z-d8241e91`) reporta una retención de precisión top-1 del 99,58 % frente al modelo de referencia.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1K.
- Extracción de características visuales (el backbone Wide ResNet es reutilizable para tareas downstream, aunque esta publicación está orientada a clasificación).
- Inferencia cuantizada en NPU aries-rb con cuatro modos de ejecución: `single`, `multi`, `global4` y `global8`.
- Ejecución en formato MXQv7 optimizado para el toolchain de Mobilint.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües: es exclusivamente un clasificador de imágenes.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con NPU aries-rb: el modelo se carga en formato MXQv7 y se ejecuta en los modos soportados para etiquetar imágenes localmente sin depender de la nube, con un artefacto de unos 129 MB.
- Filtrado y moderación de contenido visual en pipelines de ingesta: usar la salida top-1/top-k para descartar o enrutar imágenes según categorías de ImageNet antes de un procesamiento más costoso.
- Etiquetado automático de datasets de visión: generar etiquetas preliminares sobre grandes colecciones de imágenes para acelerar la anotación humana, aprovechando la precisión top-1 de 0,785 en ImageNet.
- Verificación de calidad en líneas de producción industrial: clasificar piezas o productos en categorías predefinidas en un dispositivo con acelerador aries-rb, con latencia baja al ejecutarse en NPU.
- Clasificación de imágenes en aplicaciones móviles o embebidas: integrar el modelo en un pipeline ONNX/MXQ para tareas de reconocimiento de escenas u objetos en tiempo real.
- Benchmarking y validación de toolchains de cuantización: usar este artefacto como referencia para medir la retención de precisión (99,58 % top-1) de nuevas versiones del compilador de Mobilint sobre un modelo conocido.
- Prototipado de sistemas de recuperación visual: emplear las características del backbone Wide ResNet-101_2 como base para búsqueda por similitud, aunque requiere acceso a los pesos del modelo base.

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo |
|---|---|---|
| Top-1 accuracy | 0,78516 | ImageNet val, 50.000 muestras |
| Retención top-1 vs. modelo base | 99,58398863578711 % | Release check 1.5.1 |
| Tamano del artefacto MXQv7 | 129.462.822 bytes | SHA-256 fa39d25c... |

Datos de la verificación de release 1.5.1 (run `20261205T091501Z-d8241e91`, toolchain `2ce0bc8a4676`). No se han publicado en la información disponible resultados de latencia, throughput ni comparativas con otros modelos.

## Requisitos de hardware

- Hardware objetivo: aceleradores NPU aries-rb de Mobilint (modos `single`, `multi`, `global4`, `global8`).
- VRAM/RAM estimada: no disponible; el artefacto MXQv7 ocupa aproximadamente 129 MB, por lo que la huella de memoria es reducida, pero no se especifican requisitos exactos.
- GPU consumer: no aplica para el formato MXQv7; el modelo base Wide ResNet-101_2 en PyTorch/ONNX puede ejecutarse en cualquier GPU con unos pocos GB de VRAM, aunque no se documentan cifras.
- Opciones de despliegue: runtime de Mobilint para MXQv7; el repo incluye artefactos ONNX según los tags, lo que permitiría despliegue con ONNX Runtime en CPU/GPU, sin datos de rendimiento confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/Wide_ResNet101_2.tv1_in1k (esta ficha) | no disponible (base ~126,9 M) | Imagen (no aplica contexto) | 0,78516 (cuantizado) | BSD-3-Clause | Hugging Face, formato MXQv7 |
| timm/wide_resnet101_2.tv_in1k | ~126,9 M | Imagen | no disponible en esta ficha | BSD-3-Clause (según timm) | Hugging Face / timm |
| ResNet-50 (torchvision) | ~25,6 M | Imagen | no disponible en esta ficha | BSD-3-Clause | torchvision / timm |
| EfficientNet-B0 (timm) | ~5,3 M | Imagen | no disponible en esta ficha | Apache-2.0 (según timm) | timm |

La comparativa se limita a modelos de clasificación de imágenes de la misma familia o categoría; los datos de precisión de los alternativas no están en la información proporcionada y no se inventan.

## Limitaciones y advertencias

- Es un modelo de visión, no de lenguaje: no admite prompts de texto ni generación; cualquier uso fuera de clasificación de imágenes requiere adaptación del backbone.
- La cuantización asimétrica GPTAQ introduce una pérdida de precisión del orden del 0,42 % en top-1 respecto al modelo base (retención 99,58 %), aceptable en la mayoría de casos pero a considerar en aplicaciones sensibles.
- El formato MXQv7 es propietario de Mobilint: el despliegue está atado al runtime y al hardware aries-rb; fuera de esa plataforma habría que recurrir a los artefactos ONNX o al modelo base.
- Sesgos conocidos: hereda los sesgos de ImageNet-1K (clases sesgadas hacia objetos cotidianos de países occidentales, etiquetas en inglés, posible sesgo demográfico en categorías de personas).
- Riesgo de error en clases visualmente similares; no se documentan curvas de calibración ni umbrales de confianza.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endoso; revisar las condiciones de la licencia del modelo base de torchvision/timm.
- No se especifican requisitos de memoria ni latencia en NPU, por lo que la planificación de producción requiere mediciones propias.
- El número de descargas (18) y likes (0) es muy bajo: ecosistema y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/Wide_ResNet101_2.tv1_in1k
- Repositorio de artefactos de Mobilint (arxiv folder): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/Wide_ResNet101_2_IMAGENET1K_V1
- Modelo base en timm/Hugging Face: https://huggingface.co/timm/wide_resnet101_2.tv_in1k
- Origen torchvision: https://github.com/pytorch/vision
