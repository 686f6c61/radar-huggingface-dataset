# mobilint/efficientnet_lite0_ra_in1k

## Resumen

`mobilint/efficientnet_lite0_ra_in1k` es un paquete de despliegue para aceleradores de Mobilint (familia Aries, modo `aries-rb`) del clasificador de imágenes EfficientNet-Lite0 entrenado con el esquema de aumentación de datos RandAugment sobre ImageNet-1k. No es un modelo nuevo: es una conversión y verificación de release del checkpoint público `timm/efficientnet_lite0.ra_in1k` de la librería `pytorch-image-models`, empaquetada en formato propietario MXQv7 con un informe de exactitud reproducible.

El interés práctico reside en que el repositorio incluye una verificación completa de release (release check 1.5.1, run `20261205T111608Z-fbd1bfa6`, toolchain `2ce0bc8a4676`) sobre las 50.000 imágenes de validación de ImageNet, con una exactitud top-1 de 0,75404 y una retención del 99,88 % respecto al modelo de referencia. El artefacto pesa 5.517.580 bytes (unos 5,5 MB) y se publica bajo licencia Apache-2.0.

Se trata de una CNN convolucional ultraligera orientada a inferencia en el borde, no de un modelo generativo: no procesa texto ni tiene ventana de contexto, y su única tarea es clasificación de imágenes en las 1.000 clases de ImageNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-Lite0 (CNN convolucional con compound scaling y bloques MBConv con activación ReLU6, sin Squeeze-and-Excitation) |
| Parametros totales | no disponible en la información proporcionada (el artefacto MXQv7 ocupa 5.517.580 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 con modos `single`, `multi`, `global4` y `global8` |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas en inglés de ImageNet-1k) |
| Licencia | Apache-2.0 (código de timm y model card del checkpoint) |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`), con SHA-256 `aafab3fb692c02835b6d32438efe74775ac5634f8361aba35fd38bf8a6ea6676` |
| Tarea | Clasificación de imágenes (ImageNet-1k, 1.000 clases) |
| Librería | `mobilint` |
| Tamaño del repositorio | 0,0 GB (artefacto de 5,5 MB) |

## Arquitectura y entrenamiento

EfficientNet-Lite0 es una variante de EfficientNet optimizada para hardware móvil y de borde: elimina las capas Squeeze-and-Excitation, sustituye la activación Swish por ReLU6 y restringe las operaciones a las soportadas por aceleradores de bajo consumo. El sufijo `ra_in1k` indica que el entrenamiento se realizó con RandAugment sobre ImageNet-1k, siguiendo la receta de la familia `timm`.

La información disponible no detalla el número de épocas, el optimizador, el tamaño de lote ni si hubo fases adicionales de destilación o ajuste fino. El paquete de Mobilint no reentrena el modelo: compila el checkpoint de `timm` al formato MXQv7 y ejecuta una verificación de release que mide la exactitud top-1 sobre el conjunto de validación completo de ImageNet (50.000 muestras, protocolo `imagenet/imagenet-top1@1`), con hashes de anotaciones y de lista de muestras registrados para trazabilidad.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k con una única etiqueta top-1 (y, presumiblemente, distribución completa sobre clases, aunque no se documenta).
- Inferencia en aceleradores Mobilint Aries con cuatro modos de ejecución declarados: `single`, `multi`, `global4` y `global8`.
- Ejecución de bajo coste computacional: el artefacto compilado ocupa 5,5 MB, coherente con un modelo pensado para dispositivos con recursos limitados.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el modelo se ejecuta sobre aceleradores Aries con un artefacto de 5,5 MB, adecuado para cámaras inteligentes, wearables o sensores con presupuesto de memoria muy reducido.
- Filtrado previo en pipelines de visión: usar la predicción top-1 como etapa de descarte rápido (por ejemplo, separar imágenes de producto de imágenes de escena) antes de invocar modelos más pesados.
- Monitorización industrial sencilla: clasificación de piezas o estados visuales en líneas de producción donde las clases de interés se mapean a subconjuntos de ImageNet.
- Etiquetado asistido de conjuntos de datos: preetiquetar imágenes con las clases de ImageNet para acelerar la anotación manual y reducir el coste de revisión.
- Prototipado de aplicaciones de visión: validar la cadena de compilación y despliegue de Mobilint (formato MXQv7, modos `single`/`multi`/`global4`/`global8`) antes de pasar a modelos mayores de la misma familia.
- Benchmarking de aceleradores: el repositorio publica exactitud y retención (99,88 %) con hashes verificables, lo que permite comparar implementaciones de hardware o versiones de toolchain con una referencia reproducible.
- Clasificación de contenido en el dispositivo sin envío a la nube: al ser un modelo pequeño y Apache-2.0, encaja en escenarios con requisitos de privacidad donde la imagen no debe salir del terminal.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Exactitud top-1 | 0,75404 (75,40 %) | ImageNet val, 50.000 muestras | Release check 1.5.1, run `20261205T111608Z-fbd1bfa6`, toolchain `2ce0bc8a4676` |
| Retención top-1 | 99,878 % | ImageNet val | Respecto al modelo de referencia |
| Protocolo | `imagenet/imagenet-top1@1` | `imagenet/val/all-50000` | Con SHA-256 de anotaciones y lista de muestras |

No se han publicado en la información disponible resultados de latencia, throughput ni consumo energético.

## Requisitos de hardware

- VRAM estimada: no disponible. El artefacto MXQv7 ocupa 5,5 MB, por lo que el modelo cabe holgadamente en cualquier acelerador con unos pocos megabytes de memoria libre, pero no se documenta el consumo real de memoria en ejecución.
- GPU o aceleradores recomendados: aceleradores Mobilint de la familia Aries (modo `aries-rb`), que es el destino para el que se compila el paquete.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible. El formato MXQv7 es propietario de Mobilint; para ejecutar el checkpoint original en GPU convencional habría que usar el checkpoint de `timm` en PyTorch en lugar de este paquete.
- Opciones de despliegue: runtime de `mobilint` con los modos `single`, `multi`, `global4` y `global8`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imágenes.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/efficientnet_lite0_ra_in1k` | no disponible (artefacto de 5,5 MB) | no aplica | 0,75404 (verificado en release check) | Apache-2.0 | Hugging Face, formato MXQv7 para Aries |
| `timm/efficientnet_lite0.ra_in1k` | no disponible en la información | no aplica | no disponible en la información | Apache-2.0 | Hugging Face, pesos PyTorch (origen de este paquete) |
| EfficientNet-Lite1 / Lite2 / Lite3 / Lite4 (familia timm) | no disponible en la información | no aplica | no disponible en la información | Apache-2.0 | Hugging Face, pesos PyTorch |
| MobileNetV3-Small (referencia de la misma categoría) | no disponible en la información | no aplica | no disponible en la información | Apache-2.0 | Hugging Face, pesos PyTorch |

La comparación cuantitativa con alternativas no puede completarse con los datos disponibles: solo se conoce la exactitud verificada de este paquete y no se han proporcionado cifras de los modelos comparables.

## Limitaciones y advertencias

- Solo reconoce las 1.000 clases de ImageNet-1k; cualquier aplicación real requiere mapear o reentrenar para las clases de interés.
- No es un modelo generativo ni multimodal: no admite prompts de texto, preguntas en lenguaje natural ni descripciones libres.
- El formato MXQv7 es específico de Mobilint; no es portable a runtimes estándar como ONNX Runtime, TensorRT o PyTorch sin volver al checkpoint original de `timm`.
- La exactitud top-1 de 75,40 % es moderada: para tareas con requisitos altos de precisión conviene validar sobre datos propios y considerar modelos mayores.
- No se documentan sesgos, robustez frente a dominios desplazados, ni comportamiento con imágenes fuera de distribución; al entrenarse solo con ImageNet-1k, cabe esperar degradación en dominios muy distintos (imagen médica, satélite, documentos).
- No se registraron términos de uso del conjunto de datos en el onboarding; la licencia Apache-2.0 cubre código y checkpoint, pero el uso comercial de los pesos derivados de ImageNet-1k debe revisarse según la política del usuario.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- La información de parámetros totales y de cuantización no está disponible; no deben asumirse cifras concretas sin consultar el checkpoint original.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/efficientnet_lite0_ra_in1k
- Checkpoint original en timm: https://huggingface.co/timm/efficientnet_lite0.ra_in1k/tree/29046ba6cc39eacfd5c7e6ffc1ae6188cfaa7609
- Model card del checkpoint original: https://huggingface.co/timm/efficientnet_lite0.ra_in1k/blob/29046ba6cc39eacfd5c7e6ffc1ae6188cfaa7609/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/efficientnet_lite0_ra_in1k
