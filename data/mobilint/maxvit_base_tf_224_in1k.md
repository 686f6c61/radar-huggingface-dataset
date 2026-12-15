# mobilint/maxvit_base_tf_224_in1k

## Resumen

`mobilint/maxvit_base_tf_224_in1k` es una conversión y empaquetado del modelo de clasificación de imágenes MaxViT-Base (variante `tf` a 224 px) originalmente publicado por el proyecto `timm` (PyTorch Image Models) de Hugging Face, redistribuido por Mobilint en formato MXQv7 para su uso con su librería `mobilint` y sus aceleradores Aries-RB. El modelo original está entrenado sobre ImageNet-1k y realiza clasificación de imágenes de propósito general en 1000 clases.

El interés de esta ficha radica en que no es un modelo nuevo: es un artefacto de despliegue compilado para hardware específico (Aries-RB), con un único dato de rendimiento verificado (top-1 de 0,84904 sobre las 50 000 imágenes de validación de ImageNet en la release check 1.5.1). Para quien evalúe modelos, esto lo convierte en un ejemplo de cómo un checkpoint de visión de `timm` se empaqueta en un formato propietario con modos de ejecución (`single`, `multi`, `global4`, `global8`) y con trazabilidad de licencia y de datos de entrenamiento.

La relevancia actual es limitada fuera del ecosistema Mobilint: no hay pesos en safetensors ni GGUF en este repositorio, no hay idiomas declarados (es un modelo de visión, no de texto) y las descargas y likes registrados son cero. Su utilidad real es como referencia de despliegue compilado y como fuente de una métrica reproducible de precisión sobre ImageNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MaxViT (MaxViT-Base, variante `tf`, resolución 224) |
| Parametros totales | no disponible (el repositorio declara 181 646 394 bytes de peso en MXQv7) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (formato MXQv7; no se detallan niveles de cuantización) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin capacidades de texto) |
| Licencia | apache-2.0 (código de timm Apache-2.0; la model card del checkpoint declara apache-2.0) |
| Formato de pesos | MXQv7 (directorio `aries-rb/`), 181 646 394 bytes; SHA-256 `6424456152cef94104f7ab03103e58872c5638d64e5cf8cfdcf796831b83fb51` |

## Arquitectura y entrenamiento

MaxViT (Multi-Axis Vision Transformer) es una arquitectura híbrida de visión que combina atención local por ventanas con atención global en dos ejes (espacial y de ventanas), intercalando bloques convolucionales y de atención dentro de un diseño jerárquico. La variante `tf` corresponde a la implementación en TensorFlow del bloque de atención, y `224_in1k` indica resolución de entrada de 224 píxeles y entrenamiento sobre ImageNet-1k. El modelo original proviene de `timm`, cuyo código está bajo Apache-2.0.

Los datos de entrenamiento declarados en la model card son ImageNet-1k; no se registraron términos de dataset en el proceso de incorporación. No se documentan en la información disponible detalles sobre número de tokens, composición del dataset, ni si hubo RLHF/DPO (no aplica a un clasificador de imágenes supervisado). Como innovación técnica destacable en este artefacto concreto está la compilación a MXQv7 con modos de ejecución `single`, `multi`, `global4` y `global8`, y una "retention_percent" de top-1 de 100,035 %, es decir, la versión compilada mantiene (y en la medición reportada supera ligeramente) la precisión del checkpoint de referencia.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k.
- Inferencia sobre imágenes de entrada de 224x224 píxeles.
- Ejecución en hardware Aries-RB de Mobilint mediante la librería `mobilint`.
- Modos de ejecución configurables: `single`, `multi`, `global4` y `global8`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en producción sobre aceleradores Aries-RB: el artefacto MXQv7 está compilado específicamente para ese hardware, por lo que se usaría como paso de inferencia en un pipeline de visión ya desplegado en dicha plataforma, con precisión top-1 verificada de 0,84904 sobre ImageNet.
- Etiquetado automático de conjuntos de imágenes: aplicar el modelo a lotes de imágenes para preetiquetar las 1000 clases de ImageNet y reducir el trabajo manual de anotación previo a un ajuste fino.
- Filtrado y moderación de contenido visual: usar la predicción de clase como señal auxiliar para descartar o enrutar imágenes en un sistema de gestión de contenido, aprovechando la ventana de entrada fija de 224x224.
- Evaluación comparativa de despliegues: servir como referencia de precisión (top-1 0,84904) frente a la cual medir el impacto de la compilación a MXQv7 y de los distintos modos (`single`, `multi`, `global4`, `global8`) en latencia y exactitud.
- Búsqueda y recuperación de imágenes por etiqueta: generar etiquetas de clase para indexar un catálogo de imágenes y habilitar búsquedas por categoría sin necesidad de un modelo de texto.
- Control de calidad en líneas de inspección visual: clasificar imágenes de producto o de proceso en categorías predefinidas cuando las clases de interés coincidan o se mapeen a las de ImageNet-1k.
- Selección de modelo base para ajuste fino: partir del checkpoint de `timm` para tareas de clasificación específicas de dominio, dado que el código y la licencia Apache-2.0 permiten modificarlo.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet | top-1 accuracy | 0,84904 | ImageNet val, 50 000 muestras | Release check 1.5.1, run `20261205T111608Z-8f71d535`, toolchain `2ce0bc8a4676` |
| ImageNet | retention percent (top-1) | 100,035 % | ImageNet val, 50 000 muestras | Respecto al checkpoint de referencia |

No se han publicado en la información disponible resultados de otros benchmarks (por ejemplo, precisión top-5, throughput o latencia) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el peso empaquetado ocupa 181 646 394 bytes (aproximadamente 173 MiB) en formato MXQv7.
- GPU recomendadas: no disponible. El artefacto está dirigido a aceleradores Aries-RB de Mobilint y se ejecuta con la librería `mobilint`, no con GPUs de propósito general documentadas.
- Compatibilidad con GPU de consumo: no disponible; no se documenta ejecución en RTX 4090, RTX 3090 ni similares.
- Opciones de despliegue: librería `mobilint` con el directorio `aries-rb/` en formato MXQv7. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes en este formato).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/maxvit_base_tf_224_in1k | no disponible (peso MXQv7 de 181 646 394 bytes) | Imagen 224x224 | ImageNet top-1 0,84904 | apache-2.0 | Hugging Face (repo mobilint), formato MXQv7 |
| timm/maxvit_base_tf_224.in1k | no disponible en la información | Imagen 224x224 | no disponible en la información | apache-2.0 | Hugging Face (repo timm) |
| Otras variantes MaxViT de timm | no disponible en la información | Imagen 224x224 | no disponible en la información | apache-2.0 | Hugging Face (repo timm) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a licencia, formato y disponibilidad.

## Limitaciones y advertencias

- Es un clasificador de imágenes restringido a las 1000 clases de ImageNet-1k; no generaliza a categorías fuera de ese conjunto sin ajuste fino.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, código ni multilingües, y no debe evaluarse como tal.
- El formato MXQv7 y la librería `mobilint` son específicos del ecosistema Mobilint; la portabilidad a otros runtimes no está documentada.
- La licencia Apache-2.0 del código de timm y la declaración de apache-2.0 del checkpoint son compatibles con uso comercial, pero la model card advierte de que la publicación no otorga derechos adicionales y de que no se registraron términos de dataset para ImageNet-1k en el proceso de incorporación.
- Riesgo de sesgo heredado de ImageNet-1k: el modelo puede comportarse de forma desigual entre categorías y dominios visuales; no se documentan análisis de sesgo.
- Riesgo de alucinación en el sentido de clasificaciones erróneas confiadas: al ser un clasificador cerrado, siempre asigna una de las 1000 clases aunque la imagen no pertenezca a ninguna.
- El repositorio registra 0 descargas y 0 likes, y las fechas de creación y actualización son de diciembre de 2026; la adopción y el soporte de la comunidad no están contrastados.
- No se documentan requisitos de hardware, latencia ni throughput, lo que dificulta planificar un despliegue en producción sin pruebas propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/maxvit_base_tf_224_in1k
- Checkpoint de origen en timm: https://huggingface.co/timm/maxvit_base_tf_224.in1k
- README del checkpoint de origen: https://huggingface.co/timm/maxvit_base_tf_224.in1k/blob/5acb920172dae4dec544fd8e827570f91caddbc9/README.md
- Repositorio de código timm: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/maxvit_base_tf_224_in1k
