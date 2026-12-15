# mobilint/mixnet_m_ft_in1k

## Resumen

`mobilint/mixnet_m_ft_in1k` es un modelo de clasificación de imágenes basado en la arquitectura MixNet-M, originalmente preentrenado y ajustado en ImageNet-1k por el proyecto `timm` (PyTorch Image Models) de Hugging Face. La versión publicada por Mobilint no redistribuye los pesos originales en formato PyTorch, sino una compilación en formato propietario MXQ (MXQv7) destinada a su cadena de herramientas y a su acelerador Aries-RB, con modos de ejecución `single`, `multi`, `global4` y `global8`.

El modelo resuelve la tarea clásica de clasificación de imágenes en 1.000 clases de ImageNet. Su interés radica en que sirve como referencia de despliegue en el toolchain de Mobilint: la model card documenta una verificación de release (versión 1.5.1, run `20261205T111608Z-64c02a34`) con una precisión top-1 de 0,76902 sobre los 50.000 ejemplos de validación de ImageNet, y una retención del 99,52 % respecto al modelo de referencia.

Se trata de un modelo de visión puro, sin capacidades de generación de texto ni de lenguaje natural, con licencia Apache-2.0 heredada del checkpoint original de `timm`. El repositorio ocupa 0,0 GB y el artefacto MXQ pesa 13.457.734 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MixNet-M (red convolucional con bloques MixConv, familia de `timm`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imágenes) |
| Tipos de cuantizacion | no disponible (artefacto compilado en formato MXQv7; modos `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (código `timm` Apache-2.0; la model card del checkpoint declara `apache-2.0`) |
| Formato de pesos | MXQv7 (artefacto compilado de Mobilint, 13.457.734 bytes); pesos originales de `timm` no incluidos en este repo |

## Arquitectura y entrenamiento

MixNet-M es una red neuronal convolucional de la familia MixNet, propuesta en el artículo "MixConv: Mixed Depthwise Convolutional Kernels" (Tan y Le, 2019). Su rasgo distintivo es el uso de convoluciones depthwise con múltiples tamaños de kernel dentro de un mismo bloque (MixConv), lo que permite capturar información a varias escalas con un coste computacional reducido frente a redes con kernels uniformes. El modelo sigue el esquema de entrenamiento de `timm` con ajuste fino sobre ImageNet-1k (`ft_in1k`), es decir, preentrenamiento y ajuste final sobre las 1.000 clases del conjunto ImageNet-1k.

No se dispone de datos detallados sobre el número de tokens o imágenes de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de aumento específicas más allá de las estándar de `timm`. La model card indica que el entrenamiento se realizó sobre `imagenet-1k`. La versión de Mobilint no reentrena el modelo: compila el checkpoint de `timm` a su formato MXQv7 y lo valida con su toolchain (hash `2ce0bc8a4676`), documentando la precisión resultante y la retención respecto al original. No se mencionan innovaciones adicionales como decodificación especulativa ni mecanismos de atención, al no tratarse de un transformer.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet (top-1 de 0,76902 sobre 50.000 muestras de validación).
- Extracción de características visuales mediante la red convolucional MixNet-M (útil como backbone para tareas downstream).
- Ejecución compilada en el runtime de Mobilint con modos `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de paralelismo o reparto de cómputo en el acelerador Aries-RB.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking) ni de procesamiento de audio.

## Casos de uso

- Clasificación de imágenes en producción sobre el acelerador Aries-RB: el artefacto MXQv7 está compilado y validado para el runtime de Mobilint, por lo que puede desplegarse directamente en el modo (`single`, `multi`, `global4` o `global8`) que mejor se ajuste a la configuración de hardware disponible, sin necesidad de recompilar.
- Etiquetado automático de catálogos de producto: con 1.000 clases de ImageNet y una top-1 de ~77 %, el modelo sirve como primer filtro para categorizar imágenes de inventario antes de una revisión humana o de un clasificador específico de dominio.
- Backbone para transfer learning en visión por computador: al ser un MixNet-M de `timm`, puede utilizarse como extractor de características congelado o ajustado finamente en tareas de clasificación, detección o segmentación con conjuntos de datos propios.
- Moderación y filtrado de contenido visual a gran escala: su coste computacional reducido (MixNet está diseñado para eficiencia) lo hace adecuado para prefiltrar imágenes en pipelines de moderación antes de modelos más pesados.
- Validación de pipelines de compilación y despliegue: el repositorio documenta release check, hash SHA-256 y precisión de referencia, por lo que es útil como caso de prueba para verificar que una instalación del toolchain de Mobilint reproduce los resultados esperados.
- Clasificación en dispositivos de borde con aceleración Aries-RB: el tamaño del artefacto (unos 13,5 MB) y la naturaleza convolucional del modelo permiten inferencia de baja latencia en entornos con recursos limitados, siempre que se disponga del hardware y runtime compatibles.
- Investigación comparativa de eficiencia: MixNet-M es una referencia conocida en la literatura de redes eficientes; esta versión compilada permite medir el impacto de la compilación MXQ en precisión (retención del 99,52 %) frente al checkpoint original de `timm`.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet | Top-1 accuracy | 0,76902 | ImageNet val, 50.000 muestras | Release check 1.5.1, run `20261205T111608Z-64c02a34`, toolchain `2ce0bc8a4676` |
| ImageNet | Retencion top-1 | 99,5237 % | ImageNet val | Respecto al modelo de referencia |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El artefacto MXQv7 ocupa 13.457.734 bytes (~13,5 MB), lo que sugiere un modelo muy ligero, pero no se documenta el consumo de memoria del runtime.
- GPU recomendadas: el modelo está compilado para el acelerador Aries-RB de Mobilint; no se indica compatibilidad con GPU convencionales (NVIDIA A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no disponible; la ejecución está orientada al hardware Aries-RB y al runtime de Mobilint, no a GPU de propósito general.
- Opciones de despliegue: runtime de Mobilint con soporte de MXQv7 y modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables a este clasificador).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/mixnet_m_ft_in1k` | no disponible | Imagen (clasificación ImageNet-1k) | Top-1 0,76902 en ImageNet val | Apache-2.0 | Hugging Face, formato MXQv7 |
| `timm/mixnet_m.ft_in1k` | no disponible | Imagen (clasificación ImageNet-1k) | No disponible en la información proporcionada | Apache-2.0 (checkpoint) | Hugging Face, pesos PyTorch de `timm` |
| Otras variantes MixNet de `timm` (p. ej. MixNet-S, MixNet-L) | no disponible | Imagen (clasificación ImageNet-1k) | No disponible en la información proporcionada | Apache-2.0 | Hugging Face, pesos PyTorch de `timm` |

La comparativa se limita a la familia MixNet de `timm`, ya que no se proporcionan datos de otros clasificadores de ImageNet. La diferencia clave entre `mobilint/mixnet_m_ft_in1k` y `timm/mixnet_m.ft_in1k` es el formato: el primero es un artefacto compilado MXQv7 para el runtime de Mobilint, mientras que el segundo son los pesos originales en PyTorch.

## Limitaciones y advertencias

- Modelo exclusivamente de visión: no procesa texto ni lenguaje natural, por lo que no es aplicable a tareas de generación, razonamiento o agentes.
- Sesgos conocidos: al estar entrenado sobre ImageNet-1k, hereda los sesgos de ese conjunto de datos (desequilibrio de clases, sesgos geográficos y culturales en las anotaciones); no se documentan análisis específicos de sesgo.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificaciones erróneas o poco calibradas en clases poco representadas o en imágenes fuera de la distribución de ImageNet.
- Limitaciones de contexto o idioma: no aplica; la entrada es una imagen y la salida es una etiqueta entre 1.000 clases.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y conservación del aviso de licencia. La model card advierte de que la publicación no otorga derechos adicionales sobre el código de `timm` (Apache-2.0) y que no se registró un hallazgo sobre los términos del dataset de entrenamiento (ImageNet-1k), por lo que conviene revisar las condiciones de uso de ImageNet-1k para usos comerciales.
- Dependencia de hardware propietario: el artefacto MXQv7 está compilado para el acelerador Aries-RB y el runtime de Mobilint; no es portable a GPU convencionales sin acceso al checkpoint original de `timm`.
- Verificación limitada: el repositorio tiene 0 descargas y 0 likes, y la validación documentada proviene de un único release check; no hay evidencia de uso en producción por parte de terceros.
- Idiomas soportados: no disponible; no aplica a un clasificador de imágenes.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/mixnet_m_ft_in1k
- Checkpoint original de `timm`: https://huggingface.co/timm/mixnet_m.ft_in1k/blob/166620e8435426cc923be308e66c73e2d46d28e9/README.md
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia de `timm`: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/mixnet_m_ft_in1k
