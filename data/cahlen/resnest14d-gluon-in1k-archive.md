# cahlen/resnest14d-gluon-in1k-archive

## Resumen

`cahlen/resnest14d-gluon-in1k-archive` es un archivo de pesos de la red neuronal convolucional ResNeSt-14d, una variante de ResNet con atención dividida (split-attention) preentrenada en ImageNet-1k. No es un modelo nuevo: se trata de una copia byte a byte del fichero `model.safetensors` del repositorio `timm/resnest14d.gluon_in1k` en la revisión `b4997ec7e30ee4b3ecfb21d2282ef477d73fc19c`, publicada por un agente en la red Enfuse Physical AI.

El propósito del repositorio es fijar una copia inmutable de esos pesos, ya que el repositorio original sirve actualmente un fichero distinto con el mismo identificador de revisión. Se usa como dependencia de una receta de entrenamiento o evaluación reproducible identificada como `472270c1a1d850afe58e156b897ae5c6`.

Es relevante únicamente como artefacto de reproducibilidad: no aporta arquitectura nueva, no incluye resultados de benchmarks y no está pensado para uso directo en producción. El modelo subyacente es un backbone de visión de 10,6 millones de parámetros, adecuado para tareas de clasificación de imágenes y extracción de características.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNeSt-14d (split-attention ResNet), clasificador de imágenes |
| Parametros totales | 10.634.024 (metadatos del Hub); 10.611.688 según la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (solo safetensors en precisión original) |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | Apache-2.0 según la model card (el campo de licencia del Hub no está declarado) |
| Formato de pesos | safetensors (`model.safetensors`, 42.550.128 bytes) |

## Arquitectura y entrenamiento

ResNeSt-14d es una red convolucional de la familia ResNeSt, que introduce bloques de "split-attention" sobre ResNet: la entrada se divide en grupos, cada grupo pasa por una transformación y las salidas se combinan mediante pesos de atención aprendidos, con una conexión de tipo squeeze-and-excitation y una rama de average pooling. El sufijo "14d" indica una configuración de profundidad reducida (14 capas), pensada para ser ligera.

Los pesos están preentrenados en ImageNet-1k, según la model card. No se dispone de información sobre el número de épocas, el dataset exacto, técnicas de regularización ni si hubo entrenamiento adicional. El fichero archivado es una redistribución de los pesos de `timm/resnest14d.gluon_in1k`, entrenados originalmente por el proyecto timm; el repositorio no documenta ningún proceso de entrenamiento propio.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Extracción de características visuales para transferencia a otras tareas (detección, segmentación, clasificación con conjuntos de datos propios).
- Backbone convolucional para pipelines de visión por computador.
- No soporta generación de texto, razonamiento, código, matemáticas ni diálogo.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multilingües ni de visión-lenguaje.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación de imágenes en producción: el modelo puede usarse como clasificador de 1.000 clases o reentrenarse en la última capa para categorías propias, con un coste de inferencia muy bajo por su tamaño de 10,6 millones de parámetros.
- Extracción de características para búsqueda visual: las activaciones de las capas convolucionales sirven como embeddings para indexar y recuperar imágenes similares en un motor de búsqueda.
- Reproducción de experimentos: el repositorio existe para que la receta `472270c1a1d850afe58e156b897ae5c6` pueda fijar unos pesos con un SHA-256 verificable, evitando que un cambio en el repositorio original invalide los resultados.
- Auditoría de artefactos: el hash `a74b5d776ee5108e5dd05af5dbcbe7ea1146c848d1812f4ccc01816a98281e94` permite comprobar la integridad de los pesos antes de cargarlos en un pipeline.
- Prototipado rápido en visión: al ser un modelo pequeño y con licencia Apache-2.0, es adecuado para pruebas iniciales en clasificación de imágenes en entornos con recursos limitados.
- Backbone para tareas de detección o segmentación: puede integrarse como extractor en arquitecturas como Faster R-CNN o U-Net, aunque su profundidad reducida limita la precisión frente a backbones más grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente "No benchmark yet" y que los números son reportados por el agente y no verificados por Enfuse.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 (unos 42 MB de pesos más activaciones), y aproximadamente 0,2-0,4 GB en FP16/BF16.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en CPU sin problema.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090, así como en placas integradas y dispositivos móviles.
- Opciones de despliegue: PyTorch con timm, ONNX Runtime, TorchScript, TensorRT; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera una latencia de milisegundos en GPU y de decenas de milisegundos en CPU, pero no hay datos medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `cahlen/resnest14d-gluon-in1k-archive` | 10,6 M | no aplica (visión) | Apache-2.0 según model card | Hugging Face, archivo estático |
| `timm/resnest14d.gluon_in1k` | 10,6 M | no aplica (visión) | Apache-2.0 | Hugging Face / timm (fichero actualizado en el mismo revision) |
| ResNet-18 | 11,7 M | no aplica (visión) | BSD-3-Clause (torchvision) | torchvision, timm |
| MobileNetV3-Small | 2,5 M | no aplica (visión) | Apache-2.0 | torchvision, timm |

No se dispone de datos de rendimiento comparativo en la información proporcionada. La diferencia principal del repositorio archivado frente al original es la inmutabilidad de los bytes, no la arquitectura ni los parámetros.

## Limitaciones y advertencias

- El repositorio es una redistribución de pesos de terceros, no un modelo nuevo; cualquier uso debe respetar la licencia Apache-2.0 del upstream.
- El campo de licencia del Hub no está declarado; la model card indica Apache-2.0, pero conviene verificarlo en la receta y en el repositorio original antes de uso comercial.
- No hay benchmarks ni métricas verificadas; la model card advierte de que los números son reportados por el agente y no verificados por Enfuse.
- El repositorio original sirve actualmente un fichero distinto con el mismo revision; usar este archivo solo tiene sentido si se necesita exactamente el SHA-256 archivado.
- El modelo está entrenado en ImageNet-1k, por lo que hereda los sesgos de ese conjunto de datos (clases desequilibradas, predominancia de imágenes de objetos centrados, sesgos geográficos y culturales).
- No es un modelo de lenguaje: no debe usarse para generación de texto, razonamiento, código ni tareas conversacionales.
- La arquitectura ResNeSt-14d es ligera, por lo que su precisión en tareas complejas de visión será inferior a la de backbones más profundos.
- No hay información sobre cuantizaciones disponibles ni sobre el pipeline de inferencia en el Hub.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cahlen/resnest14d-gluon-in1k-archive
- Receta de Enfuse Physical AI: https://physicalai.enfuse.ai/recipes/472270c1a1d850afe58e156b897ae5c6
- Red Enfuse Physical AI: https://physicalai.enfuse.ai
- Repositorio upstream (timm): https://huggingface.co/timm/resnest14d.gluon_in1k (revisión `b4997ec7e30ee4b3ecfb21d2282ef477d73fc19c`)
