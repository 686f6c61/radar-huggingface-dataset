# mobilint/lcnet_075_ra2_in1k

## Resumen

`lcnet_075_ra2_in1k` es una republicación del modelo de clasificación de imágenes LCNet 0.75 (variante `ra2_in1k`) originalmente publicado por el proyecto timm (huggingface/pytorch-image-models), empaquetado por mobilint en su formato propietario MXQv7 y orientado a su familia de aceleradores "aries-rb". No es un modelo de lenguaje: es una red convolucional ligera de visión para clasificación en ImageNet-1k con 1.000 clases.

El checkpoint original de timm se ha compilado y verificado mediante el pipeline de release check 1.5.1 de mobilint, que reporta una precisión top-1 de 0,6745 sobre las 50.000 imágenes de validación de ImageNet, con una retención del 98,02 % respecto al modelo de referencia. El artefacto pesa 2.855.900 bytes (aproximadamente 2,86 MB) y soporta cuatro modos de ejecución: `single`, `multi`, `global4` y `global8`.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de un clasificador convolucional ultraligero (sub-3 MB) para despliegue en hardware de borde o aceleradores NPU, con licencia Apache-2.0 y trazabilidad completa de la evaluación (hashes de anotaciones y de la lista de muestras).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LCNet (red convolucional ligera, familia timm), variante 0.75 con receta de entrenamiento RA2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7 compilado; no se detallan niveles de cuantización) |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas de ImageNet-1k en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`); origen timm en formato PyTorch/safetensors no incluido en este repo |

## Arquitectura y entrenamiento

LCNet es una red neuronal convolucional diseñada para eficiencia computacional, pensada para clasificación de imágenes en dispositivos con presupuesto de cómputo reducido. La variante `0.75` indica un factor de escala de ancho del 0,75 respecto a la configuración base, y `ra2_in1k` indica que el entrenamiento sigue la receta "RA2" de timm sobre ImageNet-1k (1.000 clases, aproximadamente 1,28 millones de imágenes de entrenamiento). No se dispone de datos sobre número exacto de tokens/imágenes vistas, composición del dataset más allá de ImageNet-1k, ni sobre uso de técnicas de aumento, destilación o ajuste fino posteriores.

La innovación relevante de esta publicación no está en la arquitectura, sino en el empaquetado: mobilint compila el checkpoint a MXQv7 para su acelerador aries-rb, con modos de ejecución `single`, `multi`, `global4` y `global8` (esquemas de paralelización o reparto de cómputo entre núcleos del acelerador). El release check 1.5.1 (run `20261205T111608Z-9092fe39`, toolchain `2ce0bc8a4676`) valida que la compilación conserva el 98,02 % de la precisión top-1 del modelo de referencia.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k (top-1 reportado: 0,6745).
- Inferencia sobre el acelerador aries-rb en cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`).
- Extracción de características intermedias: no documentada en la información disponible.
- Soporte de tool calling / function calling: no aplica (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingües: no aplica; las etiquetas de salida son las clases de ImageNet-1k.
- Capacidades especiales (modo thinking, visión generativa, audio): no disponible; solo clasificación.

## Casos de uso

- Filtrado y moderación de imágenes en el borde: el modelo clasifica cada imagen entrante en una de las 1.000 categorías de ImageNet con un artefacto de 2,86 MB, lo que permite descartar o etiquetar contenido en dispositivos con poca memoria antes de enviarlo a un servidor.
- Clasificación en cámaras IP o dispositivos IoT con NPU aries-rb: al estar compilado en MXQv7 para ese acelerador, se puede integrar en pipelines de visión embebida con modos `single` o `multi` según el número de flujos de vídeo concurrentes.
- Preetiquetado de datasets de visión: usar el modelo como etiquetador automático de primer nivel sobre grandes volúmenes de imágenes para acelerar la anotación humana, aprovechando su bajo coste de inferencia.
- Enrutamiento previo en pipelines multimodales: clasificar la imagen con LCNet y, según la clase predicha, dirigirla a un modelo mayor especializado (por ejemplo, OCR para documentos o un detector para escenas), reduciendo el coste medio del sistema.
- Control de calidad en líneas de producción industrial: verificación de categoría de producto o de defecto genérico en imágenes de cámara, con despliegue local y sin dependencia de la nube.
- Benchmark de referencia para validar aceleradores: el release check con hashes de evaluación y precisión top-1 documentada permite usar este artefacto como prueba de regresión al actualizar toolchains o drivers de aries-rb.
- Búsqueda y organización de bibliotecas de imágenes: indexar colecciones por clase ImageNet para búsqueda por categoría o filtrado rápido sin GPU dedicada.

## Benchmarks y rendimiento

| Modelo | Dataset | Metrica | Valor |
|---|---|---|---|
| lcnet_075_ra2_in1k (MXQv7, aries-rb) | ImageNet-1k val (50.000 muestras) | Top-1 accuracy | 0,6745 |
| lcnet_075_ra2_in1k (MXQv7, aries-rb) | ImageNet-1k val | Retención respecto al original | 98,02 % |

Protocolo: `imagenet/imagenet-top1@1`, conjunto `imagenet/val/all-50000`, run `20261205T111608Z-9092fe39`, release 1.5.1. No se han publicado en la información disponible resultados de benchmarks comparativos con otros modelos ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el artefacto ocupa 2.855.900 bytes (aproximadamente 2,86 MB), por lo que el modelo cabe holgadamente en cualquier memoria de dispositivo, incluidos microcontroladores con NPU.
- GPU recomendadas: el artefacto está compilado para el acelerador aries-rb de mobilint; no se documenta soporte para A100, H100, RTX 4090 ni otras GPU convencionales en esta publicación.
- Cabe en GPU de consumo: no disponible para el formato MXQv7; para ejecutar el checkpoint original de timm en PyTorch, cualquier GPU consumer es suficiente por el tamaño del modelo, aunque no se aportan cifras de VRAM.
- Opciones de despliegue: runtime de mobilint para aries-rb con modos `single`, `multi`, `global4` y `global8`; para el modelo original, timm/PyTorch (fuera de este repo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lcnet_075_ra2_in1k (esta ficha) | no disponible (artefacto de 2,86 MB) | no aplica | 0,6745 (MXQv7, aries-rb) | Apache-2.0 | Hugging Face (mobilint) |
| timm/lcnet_075.ra2_in1k | no disponible | no aplica | no disponible en la información | Apache-2.0 | Hugging Face (timm) |
| Otras variantes LCNet de timm (p. ej. 0.5, 1.0) | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (timm) |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de otras familias (MobileNet, EfficientNet, etc.) en parámetros, precisión o latencia.

## Limitaciones y advertencias

- Es un clasificador de 1.000 clases de ImageNet-1k: no genera texto, no responde preguntas y no detecta objetos con cajas delimitadoras; cualquier uso fuera de clasificación de imagen completa requiere adaptación.
- El artefacto publicado es MXQv7 para el acelerador aries-rb; no es directamente ejecutable en PyTorch, ONNX Runtime, vLLM, llama.cpp ni Ollama sin el runtime de mobilint.
- No se documentan sesgos del modelo más allá de los inherentes al dataset ImageNet-1k (desequilibrio de clases, sesgos de recolección de imágenes web).
- Riesgo de alucinación entendido como clasificación errónea: con top-1 de 0,6745, aproximadamente un tercio de las predicciones son incorrectas; en producción conviene aplicar umbrales de confianza o ensembles.
- No se especifican términos adicionales del dataset de entrenamiento (ImageNet-1k); la model card indica que no se registró un hallazgo de términos del dataset en el onboarding.
- La licencia Apache-2.0 cubre el código de timm y el checkpoint según la model card; la publicación de mobilint no concede derechos adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado métricas de latencia ni de rendimiento en hardware real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/lcnet_075_ra2_in1k
- Checkpoint original en timm: https://huggingface.co/timm/lcnet_075.ra2_in1k/blob/ee7bfde9784203148569fe045e0a19379535066c/README.md
- Repositorio timm (pytorch-image-models): https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/lcnet_075_ra2_in1k
