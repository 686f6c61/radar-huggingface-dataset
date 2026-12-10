# lyber-ai/Hy4-UNCENSORED-MXFP4

## Resumen

Hy4-UNCENSORED-MXFP4 es una cuantización MXFP4 del modelo multimodal Hy4-UNCENSORED-FP8, publicado por el usuario lyber-ai. Se trata de un derivado del modelo Tencent Hunyuan Hy4, un transformer de tipo Mixture of Experts (MoE) con capacidades de visión y razonamiento, que ha sido ajustado para eliminar los mecanismos de rechazo y censura (de ahí la etiqueta "uncensored"). El resultado es un modelo de imagen-a-texto con 402.382 millones de parámetros totales, orientado a generación de texto, razonamiento, tool calling y conversación multilingüe.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo base de escala muy grande (más de 400B parámetros), una cuantización de precisión ultra-baja (MXFP4, 4 bits por bloque) y un ajuste orientado a eliminar restricciones de contenido. Esto lo hace interesante para investigadores que necesitan evaluar el comportamiento de modelos grandes sin alineamiento, pero también plantea advertencias importantes sobre licencia, seguridad y viabilidad de despliegue.

El modelo está restringido (gated) en Hugging Face: requiere aceptar condiciones antes de descargarlo. El repositorio ocupa 510,4 GB y se distribuye en formato safetensors con cuantización compressed-tensors. Soporta inglés, chino, español, francés, japonés, coreano y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal, familia Tencent Hunyuan Hy4 |
| Parametros totales | 402.382.460.126 (~402B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (4 bits, formato compressed-tensors); modelo base en FP8 |
| Idiomas soportados | en, zh, es, fr, ja, ko, ru |
| Licencia | tencent-hunyuan (licencia "other", acceso gated) |
| Formato de pesos | safetensors con cuantización compressed-tensors (8-bit según tag, MXFP4 efectivo) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de las etiquetas: se trata de un modelo de la familia Tencent Hunyuan Hy4, con pipeline image-text-to-text, lo que confirma que incorpora un codificador visual y capacidad de procesar imágenes junto con texto. La etiqueta "moe" indica que emplea una arquitectura de mezcla de expertos, lo que explica el desfase entre los 402B parámetros totales y un número de parámetros activos por token presumiblemente mucho menor (dato no disponible en la información proporcionada).

El modelo es una cuantización MXFP4 del checkpoint Hy4-UNCENSORED-FP8, que a su vez deriva del Hy4 original de Tencent. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el ajuste "uncensored". La cuantización MXFP4 (Microscaling Formats, definida en el estándar OCP) agrupa valores en bloques con un exponente compartido, lo que permite reducir el peso a ~4 bits por parámetro manteniendo mejor fidelidad que una cuantización uniforme de 4 bits. El tag "reasoning" sugiere un modo de razonamiento extendido, y "tool-calling" confirma soporte de llamadas a funciones.

## Capacidades

- Generación de texto conversacional multi-turno en siete idiomas.
- Razonamiento explícito (etiquetas think) y resolución de problemas multi-paso.
- Procesamiento de imágenes junto con texto (image-text-to-text): descripción, VQA y razonamiento visual.
- Tool calling / function calling para integración con APIs y agentes.
- Capacidades de agente y razonamiento multi-paso.
- Generación de código (implícita en el pipeline y los tags, sin benchmarks publicados).
- Comportamiento "uncensored": ausencia de rechazos ante peticiones que un modelo alineado rechazaría.

## Casos de uso

- Investigación sobre alineamiento y seguridad: evaluar cómo se comporta un modelo de 402B sin mecanismos de rechazo, comparándolo con su versión alineada, para estudiar sesgos y riesgos de contenido.
- Análisis de documentos con imágenes: procesar capturas, diagramas o escaneos junto con texto gracias a la pipeline image-text-to-text, útil en tareas de extracción de información.
- Generación de código en entornos controlados: usar el soporte de tool calling para integrar el modelo en pipelines internos de CI/CD donde se requiera un asistente sin restricciones de contenido.
- Agentes autónomos de investigación: aprovechar el razonamiento multi-paso y las llamadas a funciones para orquestar tareas que requieran consultar herramientas externas.
- Atención al cliente en mercados multilingües: cubre en, zh, es, fr, ja, ko y r, lo que permite desplegar un único modelo para conversaciones en varios idiomas.
- Prototipado de asistentes multimodales: experimentar con un modelo grande de visión-lenguaje en fase de I+D antes de optar por alternativas más pequeñas para producción.
- Evaluación de cuantizaciones MXFP4: servir como referencia para medir la degradación de calidad de una cuantización de 4 bits frente al checkpoint FP8 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 402B parámetros en MXFP4 (~4 bits), el peso ronda los 200-220 GB, más overhead de activaciones y KV cache. Se necesita un nodo multi-GPU.
- GPU recomendadas: clústeres de 8×H100 80GB o 8×A100 80GB como mínimo para inferencia; el repo de 510 GB requiere almacenamiento amplio.
- No cabe en GPU consumer (RTX 4090, 24 GB) ni en configuraciones de una sola GPU de 80 GB.
- Opciones de despliegue: vLLM o TGI para serving multi-GPU; llama.cpp/Ollama no son viables por el tamaño y el formato compressed-tensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4-UNCENSORED-MXFP4 | ~402B (MoE) | no disponible | tencent-hunyuan (gated) | Hugging Face, acceso restringido |
| Hy4-UNCENSORED-FP8 (base) | ~402B (MoE) | no disponible | tencent-hunyuan | Hugging Face |
| Hy4 original (Tencent) | no disponible | no disponible | tencent-hunyuan | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": no aplica rechazos de seguridad, por lo que puede generar contenido dañino, ilegal o sesgado; no apto para producción sin filtros externos.
- Riesgo elevado de alucinación, especialmente en un modelo de este tamaño sin datos de evaluación publicados.
- Licencia tencent-hunyuan con acceso gated: es necesario aceptar condiciones y verificar si el uso comercial está permitido; la etiqueta "other" obliga a revisar el texto completo de la licencia.
- Cuantización MXFP4: degradación de calidad esperada frente al FP8 original, sin benchmarks que la cuantifiquen.
- Contexto e idiomas: longitud de contexto no disponible; aunque soporta siete idiomas, el rendimiento en español, francés, japonés, coreano y ruso no está documentado.
- Requisitos de hardware muy elevados (multi-GPU de 80 GB), lo que limita su uso a entornos de investigación con infraestructura potente.
- Repositorio de 510 GB: la descarga y el almacenamiento son costosos.
- Sin información sobre parámetros activos ni arquitectura interna detallada, lo que dificulta estimar latencia y coste real de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lyber-ai/Hy4-UNCENSORED-MXFP4
- Modelo base (FP8): https://huggingface.co/lyber-ai/Hy4-UNCENSORED-FP8
- Familia Tencent Hunyuan: https://huggingface.co/tencent
