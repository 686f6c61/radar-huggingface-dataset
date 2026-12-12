# Akimura77/Qwen3-VL-4B-Instruct-NVFP4-GGUF

## Resumen

Qwen3-VL-4B-Instruct-NVFP4-GGUF es una conversión no oficial al formato GGUF del checkpoint NVFP4 de Qwen3-VL-4B-Instruct, un modelo de lenguaje y visión (image-text-to-text) de la familia Qwen3-VL desarrollada por el equipo Qwen de Alibaba. La conversión la firma Akimura77 dentro del proyecto Photo Culling R&D, y no constituye un nuevo entrenamiento ni una campaña de cuantización propia: se limita a reempaquetar los pesos NVFP4 ya cuantizados por el usuario JEILDLWLRMA y a exportar el proyector visual a F16 para que el conjunto funcione en llama.cpp.

El modelo resuelve tareas multimodales de imagen y texto con un tamaño compacto de 4.411.424.760 parámetros (aproximadamente 4,4 mil millones), lo que lo sitúa en la franja de modelos pequeños capaces de ejecutarse en GPU de consumo. Su interés práctico radica en que permite desplegar un VLM de la familia Qwen3 en hardware modesto mediante llama.cpp, con pesos ya empaquetados en NVFP4 y un proyector visual separado.

La relevancia es acotada: se trata de un artefacto experimental orientado a un caso de uso concreto (selección y descarte de fotografías en el proyecto Photo Culling) y validado únicamente en una NVIDIA GeForce RTX 5070 Ti de 16 GiB con una revisión específica de llama.cpp. No es una release oficial de Qwen y no debe tratarse como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) de la familia Qwen3-VL; pesos de lenguaje en NVFP4 y proyector visual en F16 |
| Parametros totales | 4.411.424.760 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (pesos de lenguaje) y F16 (proyector visual) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: `qwen3-vl-4b-nvfp4.gguf` y `mmproj-qwen3-vl-4b-f16.gguf`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-VL-4B-Instruct, un modelo transformer multimodal que procesa entradas de imagen y texto y genera texto. El repositorio no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información correspondería a la model card original de Qwen, que no se incluye en la documentación proporcionada.

La innovación técnica de este artefacto es puramente de empaquetado: los pesos de lenguaje ya empaquetados en NVFP4 se convierten directamente a GGUF sin recalibración ni entrenamiento adicional, y el proyector visual se exporta a F16. La conversión se realizó con llama.cpp en la revisión `e574a17b062be51b98e239ccd3d3743e3d902333` (b12407). El autor advierte explícitamente de que ambos ficheros deben usarse juntos y de que no se debe sustituir el proyector visual por el de otra conversión GGUF.

## Capacidades

- Generación de texto e inferencia multimodal imagen-texto, según el pipeline declarado `image-text-to-text`.
- Comprensión de imágenes y respuesta en lenguaje natural, heredada del modelo base Qwen3-VL-4B-Instruct.
- Conversación multi-turno (tag `conversational` en el repositorio).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecución mediante llama.cpp, incluida la variante CUDA.
- Capacidades de tool calling, agentes, visión avanzada, audio o modo de razonamiento: no disponibles en la información proporcionada para este artefacto concreto.

## Casos de uso

- Selección y descarte de fotografías (photo culling): es el caso para el que se preparó la conversión; el modelo evalúa imágenes y ayuda a decidir cuáles conservar, aprovechando su naturaleza de VLM compacto ejecutable en una GPU de 16 GiB.
- Descripción automática de imágenes en catálogos o archivos fotográficos: generar pies de foto y metadatos textuales a partir de lotes de imágenes en local, sin depender de servicios en la nube.
- Asistencia conversacional con soporte de imágenes: un chatbot que recibe una captura o una foto y responde preguntas sobre ella, gracias al pipeline image-text-to-text y al formato conversacional.
- Prototipado de pipelines multimodales en llama.cpp: sirve como banco de pruebas para validar integraciones de VLM en herramientas basadas en GGUF antes de invertir en modelos mayores.
- Clasificación y etiquetado asistido de contenido visual: extraer etiquetas o categorías de imágenes para tareas de organización y búsqueda, con la ventaja de que los pesos caben en el repositorio de 4,4 GB.
- Evaluación comparativa de cuantizaciones NVFP4 frente a otras precisiones: al ser una conversión directa de un checkpoint NVFP4, permite medir en llama.cpp el comportamiento de esa cuantización en tareas de visión.
- Despliegue en estaciones de trabajo con GPU de consumo: útil para equipos que necesitan un VLM local sin infraestructura de servidor dedicada, dentro de las limitaciones de compatibilidad que declara el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona una evaluación experimental de compatibilidad con llama.cpp CUDA b13115 sobre una NVIDIA GeForce RTX 5070 Ti (16 GiB), sin cifras de precisión ni de rendimiento.

## Requisitos de hardware

- VRAM estimada: los ficheros suman aproximadamente 4,44 GB (3.606.351.392 bytes del GGUF de lenguaje más 836.180.640 bytes del proyector visual), por lo que se necesita algo más de esa cifra para pesos, más el espacio de contexto y de activaciones.
- GPU validadas: NVIDIA GeForce RTX 5070 Ti (16 GiB) con llama.cpp CUDA b13115, según la model card; no se establece compatibilidad con otras GPU o drivers.
- GPU de consumo: por tamaño de pesos, el modelo encaja en GPUs de consumo con al menos 8 GB de VRAM, aunque la única configuración probada y documentada es la RTX 5070 Ti.
- Opciones de despliegue: llama.cpp (revisión b12407 o compatible con la conversión); no se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Instruct-NVFP4-GGUF (este) | 4.411.424.760 | no disponible | GGUF (NVFP4 + F16) | Apache 2.0 | Conversión no oficial para llama.cpp, validada solo en RTX 5070 Ti |
| Qwen/Qwen3-VL-4B-Instruct | no disponible | no disponible | safetensors | Apache 2.0 | Modelo original oficial de Qwen; referencia upstream |
| JEILDLWLRMA/Qwen3-VL-4B-Instruct-NVFP4 | no disponible | no disponible | safetensors (NVFP4) | Apache 2.0 | Checkpoint NVFP4 comunitario del que deriva esta conversión |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no es una release de Qwen y no cuenta con el respaldo del equipo original.
- Validación muy restringida: solo se ha evaluado en una RTX 5070 Ti de 16 GiB con llama.cpp CUDA b13115; no se garantiza compatibilidad con otras GPU, drivers o versiones.
- Dependencia de dos ficheros: el GGUF de lenguaje y el proyector visual F16 deben usarse juntos; sustituir el proyector por el de otra conversión puede romper el modelo.
- Sin datos de precisión: la model card no aporta métricas de calidad semántica ni comparativas frente al modelo original, por lo que se desconoce la degradación introducida por la cuantización NVFP4.
- Idiomas y contexto no documentados: no se especifican los idiomas soportados ni la longitud de contexto efectiva.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero la atribución debe reconocer al equipo Qwen, a JEILDLWLRMA por la cuantización NVFP4 y a Photo Culling R&D por la conversión GGUF y la exportación del proyector.
- Uso en producción: el autor indica que la calificación del producto es un proceso separado; este artefacto es de uso experimental.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Akimura77/Qwen3-VL-4B-Instruct-NVFP4-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Checkpoint NVFP4 de origen: https://huggingface.co/JEILDLWLRMA/Qwen3-VL-4B-Instruct-NVFP4
- Revisión del checkpoint NVFP4: https://huggingface.co/JEILDLWLRMA/Qwen3-VL-4B-Instruct-NVFP4/commit/1443b3fef0725f66bfe17fed10b021e0caf0b454
- Commit de llama.cpp usado en la conversión: https://github.com/ggml-org/llama.cpp/commit/e574a17b062be51b98e239ccd3d3743e3d902333
