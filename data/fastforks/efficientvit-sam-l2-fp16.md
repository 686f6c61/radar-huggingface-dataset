# fastforks/efficientvit-sam-l2-fp16

## Resumen

EfficientViT-SAM L2 es un modelo de segmentación promptable (promptable segmentation) desarrollado originalmente por MIT HAN Lab. Combina el backbone EfficientViT, una arquitectura de visión eficiente basada en atención lineal, con el paradigma de Segment Anything Model (SAM) para producir máscaras de segmentación a partir de puntos, cajas o máscaras de entrada. La variante aquí descrita es una conversión a float16 realizada por el usuario fastforks, que pliega las capas BatchNorm en las capas convolucionales previas y reduce la precisión de los pesos sin reentrenamiento.

El modelo base resuelve el problema de la segmentación de imágenes de propósito general con un coste computacional mucho menor que el SAM original de Meta, manteniendo la interfaz de prompts. EfficientViT sustituye la atención cuadrática por atención lineal, lo que reduce drásticamente el coste de memoria y cómputo en imágenes de alta resolución. Esta conversión concreta reduce el checkpoint de 245,7 MB a 198,1 MB, lo que facilita su despliegue en entornos con recursos limitados.

La relevancia de esta ficha radica en que documenta una variante cuantizada de un modelo de segmentación de referencia, con detalles verificables sobre el proceso de conversión, los tensores que permanecen en float32 y el SHA-256 de los ficheros. No se dispone de información sobre pipeline, idiomas ni resultados de benchmarks en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EfficientViT (backbone) + SAM (prompt encoder y mask decoder); atención lineal |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantización | float16 (14 de 373 tensores en float16; el resto en float32) |
| Idiomas soportados | no disponible (modelo de visión, independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fichero `efficientvit-sam-l2-fp16.safetensors`, 198,1 MB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura EfficientViT-SAM: un encoder de imagen EfficientViT con atención lineal, un prompt encoder que codifica puntos, cajas y máscaras, y un mask decoder que genera las máscaras finales. El backbone EfficientViT organiza las capas en stages con bloques de convolución invertida, depthwise convolution y módulos de contexto, tal como se deduce de los nombres de tensores del checkpoint (`image_encoder.backbone.stages.*`, `context_module`, `local_module.main.depth_conv`, `inverted_conv`). No se dispone de información sobre el número de parámetros totales ni sobre los datos de entrenamiento en la información proporcionada.

Esta variante concreta no ha sido reentrenada: es una conversión de precisión del checkpoint original `efficientvit_sam_l2.pt` (float32, torch pickle). El proceso pliega 68 capas BatchNorm en la convolución o capa lineal previa con la fórmula `w' = w * gamma / sqrt(var + eps)`, `b' = (b - mean) * gamma / sqrt(var + eps) + beta`, y elimina los tensores BatchNorm del fichero. Solo 14 de los 373 tensores en coma flotante se convierten a float16; permanecen en float32 las estadísticas de normalización, los embeddings de posición y token, los tensores 0-d y 1-d, las matrices que float16 alteraría de forma notable (|x| > 65504 o error relativo > 1e-3) y todos los tensores bajo `image_encoder.neck.`, `mask_decoder.`, `prompt_encoder.` y determinados stages del backbone. El runner de fastforks verifica que los pliegues dejan cada tensor bit-idéntico en modo portable y kernels.

## Capacidades

- Segmentación promptable de imágenes: genera máscaras a partir de puntos, cajas delimitadoras o máscaras de entrada.
- Segmentación de propósito general sin reentrenamiento por clase, heredada del paradigma SAM.
- Procesamiento de imágenes de alta resolución con coste de atención lineal.
- Interfaz de prompts múltiple (point prompts, box prompts, mask prompts).
- No dispone de generación de texto, razonamiento, código ni matemáticas: es un modelo exclusivamente de visión.
- No se ha documentado soporte de tool calling, agentes ni capacidades multilingües.
- No se ha documentado modo thinking, audio ni otras modalidades.

## Casos de uso

- Segmentación interactiva en herramientas de edición de imagen: el modelo recibe clics del usuario como point prompts y devuelve máscaras precisas en tiempo real, aprovechando el bajo coste del backbone EfficientViT.
- Anotación semiautomática de datasets: un operador dibuja cajas delimitadoras sobre objetos y el modelo genera las máscaras correspondientes, reduciendo el tiempo de etiquetado en pipelines de visión por computador.
- Segmentación en dispositivos de borde: el checkpoint de 198,1 MB en float16 y la atención lineal permiten desplegar el modelo en GPUs de consumo o hardware embebido con VRAM limitada.
- Preprocesado en pipelines de visión médica o industrial: separación de regiones de interés (órganos, defectos, piezas) mediante box prompts antes de un clasificador posterior.
- Recorte automático de objetos para catálogos de comercio electrónico: segmentación de producto sobre fondo con point prompts para generar imágenes con fondo transparente.
- Segmentación de vídeo fotograma a fotograma: uso de la máscara del fotograma anterior como mask prompt para propagar la segmentación entre fotogramas.
- Investigación en eficiencia de modelos de segmentación: base para comparar el coste de EfficientViT frente a ViT-H de SAM en términos de memoria y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa 198,1 MB, por lo que la VRAM necesaria para los pesos es inferior a 1 GB en float16, más el espacio para activaciones que depende de la resolución de imagen.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo, es plausible su ejecución en GPUs de consumo, pero no se confirma en la documentación.
- Cabe en GPU de consumo: no confirmado explícitamente, aunque el tamaño del checkpoint (198,1 MB) sugiere que sí en la mayoría de GPUs modernas.
- Opciones de despliegue: la librería declarada es `fastforks`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables a este modelo de visión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| efficientvit-sam-l2-fp16 (este) | no disponible | no disponible | Apache-2.0 | Hugging Face (fastforks) |
| mit-han-lab/efficientvit-sam (base) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| SAM (Meta) | no disponible en esta ficha | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto o rendimiento con alternativas de forma rigurosa. La comparación se limita a la relación de conversión (mismo modelo base, distinta precisión) y a la licencia.

## Limitaciones y advertencias

- Es una conversión de precisión sin reentrenamiento: la calidad de segmentación depende del checkpoint original y de los posibles efectos de la cuantización a float16 en los tensores convertidos.
- Solo 14 de 373 tensores están en float16; el resto permanece en float32, por lo que el ahorro de memoria es parcial y no debe asumirse una reducción proporcional en VRAM de activaciones.
- El proceso de plegado de BatchNorm se validó con el runner de fastforks en modo portable y kernels; otros runners o frameworks pueden no reproducir el mismo comportamiento bit a bit.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el modelo puede producir máscaras incorrectas en objetos ambiguos, ocluidos o de bajo contraste.
- Sesgos: no documentados en la información disponible; al ser un modelo de segmentación, los sesgos dependerían de los datos de entrenamiento del modelo base, no detallados aquí.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin garantías; conviene revisar los términos del modelo base y de los pesos originales.
- El autor de la conversión (fastforks) no está afiliado a los autores originales; no hay garantía de soporte ni mantenimiento.
- No se documentan idiomas, pipeline ni resultados de evaluación, lo que dificulta una validación previa a producción.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/efficientvit-sam-l2-fp16
- Modelo base: https://huggingface.co/mit-han-lab/efficientvit-sam/tree/a2f0c5929196a13ef1ffc9338d3f9e482e1e0e68
- Repositorio de la herramienta de conversión: https://github.com/kleinicke/fastforks
- Script de conversión: https://github.com/kleinicke/fastforks/blob/2d336cac46fc4adf2f242c197ff615e1a09e6a71/tools/fp16_autokeep.py
