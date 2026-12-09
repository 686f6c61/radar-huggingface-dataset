# BabsDest/mirage

## Resumen

Mirage es un modelo de visión diseñado para comprensión de imágenes y extracción estructurada de información, desarrollado por BabsDest y distribuido a través del ecosistema de Cactus Compute. El modelo se publica bajo licencia Apache 2.0 y está orientado a tareas de image-to-text, detección de objetos (incluida detección zero-shot), segmentación de imágenes, clasificación de imágenes, respuesta a preguntas visuales y respuesta a preguntas sobre documentos.

El modelo se distribuye en formato propietario `mirage.cact` junto con pesos en `mirage.safetensors` y su configuración, y se ejecuta mediante la librería `cactus-compute`, que descarga y cachea el motor y los pesos en el primer uso. El repositorio ocupa aproximadamente 0,2 GB, lo que sugiere un modelo compacto orientado a despliegue eficiente.

La relevancia de Mirage radica en su enfoque multimodal con soporte para siete idiomas (inglés, alemán, francés, español, italiano, neerlandés y polaco) y su capacidad declarada de extracción estructurada, lo que lo posiciona para casos de uso de automatización documental y análisis de escenas. No se dispone de información pública sobre arquitectura interna, número de parámetros ni longitud de contexto en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, de, fr, es, it, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, cact (formato propietario de Cactus Compute) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo (si es un transformer denso, un modelo con mezcla de expertos, un híbrido o cualquier otra variante), ni sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens utilizados o si se aplicaron técnicas de alineación como RLHF o DPO.

La única información técnica disponible es la relativa a su empaquetado y ejecución: el modelo se distribuye con pesos en `mirage.safetensors`, un fichero `mirage.cact` y una configuración, y se ejecuta mediante la librería `cactus-compute`, que gestiona la descarga y el cacheo del motor y los pesos. El tamaño del repositorio (0,2 GB) indica un modelo de reducidas dimensiones, aunque no se especifica el desglose entre pesos y otros artefactos.

## Capacidades

- Generación de descripciones de imágenes (image-to-text) a partir de una fotografía o escena.
- Detección de objetos, incluida detección zero-shot de categorías no vistas durante el entrenamiento.
- Segmentación de imágenes.
- Clasificación de imágenes, incluida clasificación zero-shot.
- Respuesta a preguntas visuales (visual question answering).
- Respuesta a preguntas sobre documentos (document question answering), orientada a extracción de información de documentos escaneados o fotografías de documentos.
- Extracción estructurada de información a partir de imágenes.
- Soporte multilingüe en siete idiomas: inglés, alemán, francés, español, italiano, neerlandés y polaco.
- No se ha documentado soporte de tool calling, function calling, razonamiento multi-paso ni modos de pensamiento explícitos.

## Casos de uso

- Digitalización de documentos: el modelo puede responder preguntas sobre documentos escaneados o fotografías de documentos (document question answering), lo que permite extraer campos concretos como fechas, importes o nombres sin necesidad de un pipeline OCR separado.
- Inventario visual automatizado: mediante detección de objetos y detección zero-shot, se puede identificar y contar productos o elementos en estanterías o almacenes sin reentrenar el modelo para cada categoría nueva.
- Accesibilidad: generación de descripciones textuales de imágenes para lectores de pantalla, aprovechando la capacidad image-to-text y el soporte de varios idiomas europeos.
- Moderación y análisis de contenido visual: clasificación de imágenes y clasificación zero-shot para etiquetar contenido según categorías definidas en tiempo de inferencia.
- Análisis de escenas para robótica o sistemas embebidos: el tamaño reducido del repositorio (0,2 GB) y el motor de Cactus Compute sugieren un despliegue ligero, adecuado para dispositivos con recursos limitados que necesiten segmentación y detección de objetos.
- Procesamiento de documentación multilingüe: al cubrir español, francés, alemán, italiano, neerlandés y polaco, el modelo puede emplearse en flujos de extracción de datos de documentos en entornos europeos con varios idiomas.
- Etiquetado asistido de datasets: uso de la clasificación y detección zero-shot para preanotar imágenes antes de una revisión humana, reduciendo el coste de construcción de datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (0,2 GB) sugiere que los pesos caben holgadamente en GPUs de consumo, pero no se especifica el desglose ni los requisitos reales del motor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable dado el tamaño del repositorio, pero no confirmada en la información proporcionada.
- Opciones de despliegue: la vía documentada es la librería `cactus-compute` (instalable con `pip install -U cactus-compute`), que descarga y cachea el motor y los pesos. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de parámetros, contexto ni rendimiento de Mirage que permitan una comparación cuantitativa fiable con alternativas de la misma categoría. La información pública del modelo no incluye benchmarks ni especificaciones de arquitectura.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mirage (BabsDest) | no disponible | no disponible | Apache 2.0 | Hugging Face, vía cactus-compute |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se ha publicado información sobre sesgos del modelo, por lo que se recomienda evaluar su comportamiento en dominios sensibles antes de usarlo en producción.
- Riesgo de alucinación inherente a los modelos generativos de image-to-text: las descripciones y respuestas sobre documentos pueden contener información inventada, especialmente en imágenes de baja calidad o documentos con texto poco legible.
- No se especifica la longitud de contexto ni el número máximo de imágenes o tokens que el modelo puede procesar en una sola llamada.
- El modelo se distribuye con un formato propietario (`mirage.cact`) y depende de la librería `cactus-compute`, lo que limita la portabilidad frente a formatos estándar como GGUF u ONNX.
- El repositorio no presenta descargas ni interacciones en el momento de la consulta, por lo que no existe validación comunitaria publicada sobre su calidad o estabilidad.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene revisar los términos de la librería `cactus-compute` y del motor de ejecución, que pueden tener condiciones propias.
- El soporte de idiomas se limita a los siete declarados; no hay información sobre su rendimiento relativo en cada uno de ellos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BabsDest/mirage
- Página del modelo y playground: https://cactuscompute.com/blog/mirage
- Documentación de la API de Python: https://cactuscompute.com/blog/needle-python-docs
- Binarios del runtime y plataformas soportadas: https://huggingface.co/Cactus-Compute/cactus
- Código fuente: https://github.com/cactus-compute/cactus
