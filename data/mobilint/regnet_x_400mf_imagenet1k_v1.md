# mobilint/RegNet_X_400MF_IMAGENET1K_V1

## Resumen

RegNet_X_400MF_IMAGENET1K_V1 es una implementación del modelo de clasificación de imágenes RegNetX-400MF procedente de `torchvision`, publicada por Mobilint en formato ONNX/MXQ para su uso en sus aceleradores NPU de la familia Aries. RegNet es una familia de redes convolucionales diseñadas mediante búsqueda de arquitecturas (design space exploration) que parametriza el ancho y la profundidad de cada etapa de la red; la variante X-400MF corresponde a la configuración de 400 millones de FLOPs (MF = millions of FLOPs), pensada para inferencia de bajo coste computacional.

El modelo está entrenado sobre ImageNet-1K (1.000 clases) y alcanza un top-1 accuracy de 0,72688 sobre las 50.000 muestras de validación, con una retención del 99,82 % respecto al modelo de referencia. Se distribuye en formato MXQv7 (un contenedor propietario de Mobilint sobre ONNX) con soporte para los modos de ejecución `single`, `multi`, `global4` y `global8` de los cores del NPU Aries.

Su relevancia es acotada: no es un modelo de propósito general ni un LLM, sino un artefacto de despliegue para hardware específico de Mobilint. Resulta útil para desarrolladores que integren clasificación de imágenes en dispositivos con NPU Aries y necesiten una referencia validada con métricas reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (familia RegNet, variante RegNetX-400MF) |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible (clasificacion de imagenes, sin idioma) |
| Licencia | BSD-3-Clause |
| Formato de pesos | MXQv7 (contenedor ONNX propietario de Mobilint); tamano 30.977.443 bytes |

## Arquitectura y entrenamiento

RegNetX-400MF es una red convolucional de la familia RegNet, derivada de un espacio de diseño parametrizado por anchura, profundidad y factores de grupo. La variante "X" usa convoluciones estándar (sin group convolution), y "400MF" indica un coste de aproximadamente 400 millones de FLOPs por imagen a 224x224, lo que la sitúa en el extremo ligero de la familia.

El modelo original proviene de `torchvision` y fue entrenado sobre ImageNet-1K. Mobilint no documenta en la model card el proceso de entrenamiento (tokens, aumentos de datos, optimizador) ni si hubo destilación o ajuste posterior; únicamente se publica la evaluación sobre el conjunto de validación de ImageNet (50.000 muestras) con top-1 accuracy de 0,72688 y una retención del 99,82 % frente al modelo de referencia. La innovación técnica destacable no está en el modelo en sí, sino en el pipeline de compilación y empaquetado a MXQv7 con soporte de modos `single`, `multi`, `global4` y `global8` para los cores del NPU Aries.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1K.
- Inferencia optimizada para NPU Aries de Mobilint en cuatro modos de core (`single`, `multi`, `global4`, `global8`).
- No dispone de generación de texto, razonamiento, código ni matemáticas: es un clasificador puro.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión generativa, audio ni otras modalidades.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con NPU Aries: el modelo se carga en formato MXQv7 y se ejecuta en los cores del acelerador con los modos `single`/`multi`/`global4`/`global8`, ofreciendo una referencia validada para pipelines de visión embebida.
- Etiquetado automático de imágenes en lotes offline: al ser un clasificador ImageNet-1K ligero (400 MF), puede procesar grandes volúmenes de imágenes para preetiquetar datasets antes de un entrenamiento supervisado.
- Filtrado rápido de contenido visual: clasificación preliminar de imágenes en un pipeline de moderación para descartar o priorizar según las 1.000 clases de ImageNet.
- Benchmarking de compiladores y toolchains: el modelo incluye métricas reproducibles (release check 1.5.1, run `20261205T101848Z-734bb630`, toolchain `2ce0bc8a4676`), por lo que sirve para validar regresiones en el compilador MXQ.
- Pruebas de integración de hardware: útil como modelo de humo (smoke test) para verificar que un NPU Aries y su runtime ejecutan correctamente una red convolucional estándar.
- Prototipado de sistemas de visión de bajo consumo: base para experimentar con cuantización y modos de core antes de portar modelos mayores al mismo hardware.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| ImageNet-1K (val, 50.000 muestras) | Top-1 accuracy | 0,72688 |
| ImageNet-1K (val) | Retencion frente a referencia | 99,82 % |

No se han publicado resultados de benchmarks adicionales (top-5, latencia, throughput) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el artefacto MXQ ocupa 30.977.443 bytes (aproximadamente 29,5 MiB); la memoria de trabajo en inferencia no está documentada.
- GPU recomendadas: no aplica; el modelo está empaquetado para NPU Aries de Mobilint, no para GPU convencionales.
- Cabe en GPU consumer: no disponible; no se documenta ejecución en GPU.
- Opciones de despliegue: runtime de Mobilint con soporte MXQv7 sobre NPU Aries (modos `single`, `multi`, `global4`, `global8`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un clasificador de imágenes).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RegNet_X_400MF_IMAGENET1K_V1 (este) | No disponible | Imagen 224x224 (estandar ImageNet) | Top-1 0,72688 en ImageNet-1K | BSD-3-Clause | Hugging Face (mobilint) |
| RegNetX-400MF original (torchvision) | No disponible | Imagen 224x224 | Top-1 ~0,728 en ImageNet-1K | BSD-3-Clause | torchvision |
| Otras variantes RegNet (p. ej. Y-400MF) | No disponible | Imagen 224x224 | No disponible en esta ficha | BSD-3-Clause | torchvision |

La comparativa se limita a la familia RegNet porque no se dispone de datos de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador cerrado a las 1.000 clases de ImageNet-1K; no generaliza a categorías fuera de ese conjunto.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí puede asignar una clase incorrecta con alta confianza en imágenes fuera de distribución.
- No procesa texto ni idiomas; las etiquetas de idioma del repositorio no son relevantes.
- La licencia BSD-3-Clause permite uso comercial con atribución, pero el formato MXQv7 y el runtime de Mobilint pueden imponer restricciones adicionales no detalladas en la model card.
- El modelo está atado al hardware NPU Aries; su portabilidad a otras plataformas no está documentada.
- El repositorio figura con 0 descargas y 0 likes y un tamaño de 0,0 GB en la ficha de Hugging Face, lo que sugiere un artefacto de publicación reciente o de uso interno; conviene verificar la integridad (SHA-256 `164541742ebf657aedd97e8d576641bcc3c9636d590c6acd5192d11f17f72bf1`) antes de desplegarlo.
- No se documentan sesgos específicos del modelo en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/RegNet_X_400MF_IMAGENET1K_V1
- Repositorio de referencia del modelo original: https://github.com/pytorch/vision
- Carpeta de artefactos MXQ: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/RegNet_X_400MF_IMAGENET1K_V1
