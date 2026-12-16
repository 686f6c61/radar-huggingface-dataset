# mobilint/YOLO26n_cls

## Resumen

YOLO26n_cls es una variante de clasificación de imágenes derivada de Ultralytics/YOLO26, publicada por Mobilint (repositorio mobilint/YOLO26n_cls en Hugging Face) como artefacto cuantizado en formato MXQv7 para su compilador y runtime propietarios. No es un modelo de lenguaje: es un clasificador de imágenes de tamaño reducido (el binario MXQ ocupa 3.737.785 bytes, unos 3,56 MB) orientado a inferencia en el acelerador Aries-RB de Mobilint.

El artefacto se genera y valida mediante el release check 1.5.1 del toolchain de Mobilint (run `20261205T091459Z-96eed387`, hash de toolchain `2ce0bc8a4676`) y reporta una top1 accuracy de 0,71012 sobre las 50.000 muestras de validación de ImageNet, con una retención del 99,46 % respecto al modelo de referencia. La información disponible no incluye detalles de la arquitectura interna, datos de entrenamiento ni soporte multilingüe (no aplica, al ser un modelo de visión).

Su relevancia es acotada pero concreta: sirve como referencia reproducible para evaluar el pipeline de cuantización de Mobilint sobre la familia YOLO26, con métricas trazables (SHA-256, hashes de anotaciones y de lista de muestras) y modos de ejecución declarados (`single`, `multi`, `global4`, `global8`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; derivada de Ultralytics/YOLO26 (familia YOLO, rama de clasificación) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | Cuantización propietaria de Mobilint, variante `bias-corr-ls`, formato MXQv7 |
| Idiomas soportados | No aplica (clasificación de imágenes) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (binario de 3.737.785 bytes); el repo también se etiqueta con `onnx` |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo más allá de su procedencia: es una derivación cuantizada de Ultralytics/YOLO26, la familia de detectores y clasificadores YOLO mantenida por Ultralytics. La model card indica la relación `base_model_relation: quantized`, es decir, el artefacto publicado es el resultado de aplicar el proceso de cuantización y compilación de Mobilint sobre el modelo base, no un entrenamiento nuevo.

Tampoco se documentan el número de tokens o imágenes de entrenamiento, la composición del dataset ni si hubo etapas de ajuste posteriores. Lo único verificable es el protocolo de evaluación: ImageNet, conjunto de validación completo de 50.000 muestras (`imagenet/val/all-50000`), métrica top1@1, con hashes SHA-256 de las anotaciones y de la lista de muestras para garantizar reproducibilidad. La variante de cuantización se identifica como `bias-corr-ls`, lo que sugiere corrección de sesgo y una estrategia de cuantización concreta, aunque el detalle técnico no se publica.

## Capacidades

- Clasificación de imágenes en un único paso (pipeline `image-classification`): devuelve la clase predicha para una imagen de entrada.
- Evaluado sobre las 1.000 clases de ImageNet con una accuracy top1 de 0,71012.
- Ejecución en el acelerador Aries-RB de Mobilint mediante el toolchain propietario, con cuatro modos de core declarados: `single`, `multi`, `global4` y `global8`.
- No hay soporte de texto, tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no aplica a este tipo de modelo.
- No se documentan capacidades de detección, segmentación ni pose; el artefacto es exclusivamente de clasificación.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con acelerador Aries-RB: el modelo está compilado en MXQv7 y ocupa 3,56 MB, por lo que cabe en memoria muy limitada y se ejecuta con el runtime de Mobilint en los modos `single`/`multi`/`global4`/`global8` según el número de cores disponibles.
- Filtrado previo en pipelines de visión: usar la clasificación top1 como etapa de descarte rápido antes de un detector más costoso, aprovechando el reducido coste de inferencia de un clasificador de 3,56 MB.
- Validación de la cadena de cuantización: el artefacto incluye SHA-256, hashes de evaluación y versión de toolchain, lo que lo convierte en una referencia reproducible para comprobar que una actualización del compilador no degrada la accuracy (retención reportada del 99,46 %).
- Benchmark de hardware: medir throughput y latencia del acelerador Aries-RB con una carga de clasificación estándar y bien definida (ImageNet val, 50.000 muestras) en cada uno de los cuatro modos de core.
- Prototipado de aplicaciones de reconocimiento de categoría única: clasificación de producto, tipo de documento o categoría de escena en entornos con presupuesto de cómputo muy ajustado.
- Integración en sistemas de control de calidad industrial: clasificación binaria o multiclase de piezas o defectos cuando el conjunto de clases es cerrado y se dispone de un modelo reentrenado sobre la misma base YOLO26.

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo |
|---|---|---|
| Top-1 accuracy | 0,71012 | ImageNet, 50.000 muestras (`imagenet/val/all-50000`), top1@1 |
| Retencion top-1 | 99,4566 % | Respecto al modelo de referencia del release check 1.5.1 |
| Tamano del artefacto | 3.737.785 bytes (3,56 MB) | Formato MXQv7 |
| Release check | 1.5.1, run `20261205T091459Z-96eed387` | Toolchain `2ce0bc8a4676` |

No se han publicado resultados de benchmarks adicionales (por ejemplo, top-5, latencia o throughput) en la información disponible.

## Requisitos de hardware

- El artefacto está compilado para el acelerador Aries-RB de Mobilint; no se documenta ejecución en GPU convencional ni en CPU.
- VRAM estimada: no disponible. El binario MXQ ocupa 3,56 MB, pero el consumo real de memoria del runtime no se especifica.
- GPU recomendadas: no aplica según la documentación; el destino declarado es Aries-RB.
- Cabe en GPU de consumo: no disponible (no hay soporte documentado para CUDA ni para formatos GGUF/ONNX ejecutables directamente).
- Opciones de despliegue: runtime y toolchain de Mobilint (librería `mobilint`), con modos de core `single`, `multi`, `global4` y `global8`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un clasificador de imágenes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLO26n_cls | No disponible | No aplica | Top-1 0,71012 en ImageNet (50.000 muestras) | AGPL-3.0 | Hugging Face, formato MXQv7 |
| Ultralytics/YOLO26 (modelo base) | No disponible | No aplica | No disponible en la información proporcionada | AGPL-3.0 | Repositorio de Ultralytics |
| Otras variantes cuantizadas de YOLO26 | No disponible | No aplica | No disponible | No disponible | No disponible |

La comparación con alternativas de la misma categoría (clasificadores ligeros tipo ResNet-50, EfficientNet-B0 o MobileNetV3) no se puede realizar con datos: la información proporcionada no incluye sus métricas ni sus requisitos de despliegue en Aries-RB.

## Limitaciones y advertencias

- La licencia AGPL-3.0 es copyleft fuerte: el uso comercial en productos distribuidos o en servicios en red puede obligar a liberar el código fuente derivado. Es un caveat crítico para producción.
- El modelo está compilado en formato propietario MXQv7 y depende del toolchain y runtime de Mobilint; no es portable a CUDA, CPU ni a otros aceleradores sin recompilación.
- La accuracy top1 de 0,71012 sobre ImageNet es la única métrica publicada; no hay datos de top-5, calibración, robustez ante corrupción ni rendimiento fuera de dominio.
- No se documentan sesgos conocidos, pero al ser un clasificador entrenado sobre ImageNet hereda los sesgos de clase y de representación de ese dataset.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea con alta confianza en imágenes fuera de las 1.000 clases de ImageNet.
- No se especifican los parámetros de cuantización ni el impacto de la variante `bias-corr-ls` en precisión por clase.
- El repositorio figura con 0 descargas y 0 likes y un tamaño de repo de 0,0 GB, lo que sugiere que los pesos pueden no estar incluidos en el repositorio de Hugging Face y residan en el repositorio `mblt-model-arxiv` de GitHub.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLO26n_cls
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/YOLO26n_cls
- Ultralytics (modelo base): https://github.com/ultralytics/ultralytics
