# mobilint/tf_efficientnet_lite4_in1k

## Resumen

`mobilint/tf_efficientnet_lite4_in1k` es una redistribución del checkpoint `tf_efficientnet_lite4.in1k` de la librería timm (Hugging Face pytorch-image-models), empaquetado por Mobilint en su formato propietario MXQv7 para su cadena de herramientas de compilación y despliegue en aceleradores ARIES-RB. El modelo original es un EfficientNet-Lite4 entrenado sobre ImageNet-1k para clasificación de imágenes, con 13 clases de salida por defecto (1000 clases de ImageNet) y una arquitectura convolucional de eficiencia paramétrica orientada a dispositivos con recursos limitados.

La publicación no aporta pesos en formatos estándar (safetensors, ONNX, GGUF) más allá del artefacto MXQv7 de 16,5 MB, ni documentación de entrenamiento propia. Su interés práctico reside en que el autor reporta una validación de release sobre las 50 000 imágenes de validación de ImageNet con una precisión top-1 de 0,81476 (81,48 %) y una retención del 99,92 % respecto al modelo de referencia, lo que permite usar esta ficha como punto de partida para evaluar el despliegue de EfficientNet-Lite4 en el runtime de Mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-Lite4 (CNN, familia EfficientNet con scaling compuesto y activaciones ReLU6) |
| Parametros totales | no disponible (el modelo card no declara el recuento; la familia Lite4 ronda los 13 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | no disponible (el artefacto publicado es MXQv7; no se documentan niveles de cuantizacion) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente textual) |
| Licencia | Apache-2.0 (checkpoint; codigo timm Apache-2.0) |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`), 16 475 165 bytes; SHA-256 `aca6db10ef9fdc0fab18661849cbb36fe6c8d4191073027ef678e6333e65e5d5` |

## Arquitectura y entrenamiento

El modelo subyacente es un EfficientNet-Lite4 de la librería timm, una red convolucional de la familia EfficientNet en su variante "Lite", que sustituye las operaciones no soportadas por aceleradores móviles (como squeeze-and-excitation) y emplea ReLU6 en lugar de Swish. El checkpoint original fue entrenado sobre ImageNet-1k (1000 clases), según indica el propio model card. No se documenta en la información disponible el número de épocas, el esquema de aumento de datos, el optimizador ni si hubo destilación o ajuste fino posterior.

La contribución de Mobilint no es de entrenamiento sino de empaquetado y validación: el artefacto `aries-rb/` contiene un MXQv7 compilado con la toolchain `2ce0bc8a4676` (release 1.5.1, run `20261205T111608Z-80298042`) y admite los modos de ejecución `single`, `multi`, `global4` y `global8`. No se describe en la información proporcionada ninguna innovación arquitectónica adicional respecto al EfficientNet-Lite4 original.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k (protocolo `imagenet/imagenet-top1@1`).
- Inferencia en modo `single`, `multi`, `global4` y `global8` según el esquema de compilación MXQv7.
- Ejecución sobre el runtime/acelerador ARIES-RB de Mobilint mediante la librería `mobilint`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües: es un clasificador de imágenes puro.
- No se documentan capacidades de detección, segmentación ni extracción de embeddings en la información disponible.

## Casos de uso

- Clasificación de imágenes en producción con el runtime de Mobilint: el artefacto MXQv7 está compilado y validado para ARIES-RB, por lo que puede desplegarse directamente en ese acelerador sin reconversión, con una precisión top-1 reportada de 0,81476 sobre ImageNet val.
- Filtrado y etiquetado automático de catálogos de imágenes: el modelo asigna una de las 1000 clases de ImageNet a cada imagen, útil para moderación preliminar o para enriquecer metadatos en pipelines de ingesta.
- Clasificación en el borde con presupuesto de cómputo reducido: la variante Lite de EfficientNet está diseñada para dispositivos con limitaciones de memoria y operaciones, y el artefacto ocupa 16,5 MB, lo que facilita su inclusión en imágenes de contenedor o firmware.
- Benchmarking de la cadena de compilación: el model card incluye métricas de retención (99,92 % de la precisión top-1 respecto al modelo de referencia), por lo que el modelo sirve como caso de prueba para medir la fidelidad de la toolchain MXQv7 al compilar redes convolucionales.
- Prototipado de pipelines de visión con timm: al estar el checkpoint original disponible en `timm/tf_efficientnet_lite4.in1k`, puede usarse como referencia para comparar la salida del modelo PyTorch frente a la del artefacto MXQv7.
- Evaluación comparativa de modelos de clasificación ligeros: con 0,81476 de top-1 sobre 50 000 muestras de ImageNet, ofrece una línea base cuantitativa frente a otras variantes de EfficientNet-Lite y MobileNet en tareas de clasificación de imagen.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,81476 | ImageNet val | 50 000 |
| Retencion top-1 | 99,919 % | ImageNet val | 50 000 |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, latencia, throughput) ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada: no disponible. El artefacto MXQv7 ocupa 16 475 165 bytes (aproximadamente 15,7 MiB), pero no se indica el consumo de memoria en tiempo de ejecución.
- GPU recomendadas: no disponible. El model card está orientado al acelerador ARIES-RB de Mobilint mediante la librería `mobilint`; no se documenta compatibilidad con GPU NVIDIA, AMD u otras.
- GPU de consumo: no disponible.
- Opciones de despliegue: runtime `mobilint` con el artefacto MXQv7 en `aries-rb/`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de despliegue de modelos de lenguaje y no aplican a este clasificador).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/tf_efficientnet_lite4_in1k | no disponible | no aplica | top-1 0,81476 (ImageNet val, 50 000) | Apache-2.0 | MXQv7 en Hugging Face |
| timm/tf_efficientnet_lite4.in1k | no disponible en esta ficha | no aplica | no disponible en esta ficha | Apache-2.0 | pesos timm en Hugging Face |
| Otras variantes EfficientNet-Lite (lite0-lite3) | no disponible | no aplica | no disponible | Apache-2.0 | timm en Hugging Face |

No se dispone de datos de rendimiento de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa queda limitada a la precisión top-1 reportada para este artefacto.

## Limitaciones y advertencias

- El artefacto publicado es un MXQv7 propietario para ARIES-RB; no se ofrecen pesos en safetensors, ONNX ni GGUF en este repositorio, lo que limita su uso fuera del runtime de Mobilint.
- No se documentan sesgos del conjunto ImageNet-1k ni evaluación de robustez; como todo clasificador entrenado en ImageNet, hereda los sesgos de etiquetado y la sensibilidad a dominios fuera de distribución.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea en clases ambiguas o imágenes fuera de las 1000 categorías de ImageNet.
- No se documentan términos del conjunto de datos de entrenamiento (ImageNet-1k); el model card indica que no se registró hallazgo de términos de dataset en el onboarding.
- La licencia Apache-2.0 declarada corresponde al checkpoint y al código timm; no se concede ningún derecho adicional por la publicación.
- No se aportan métricas de latencia, throughput ni consumo energético, por lo que no es posible validar su idoneidad para un despliegue concreto sin medir en el hardware objetivo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/tf_efficientnet_lite4_in1k
- Checkpoint original timm: https://huggingface.co/timm/tf_efficientnet_lite4.in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/tf_efficientnet_lite4_in1k
