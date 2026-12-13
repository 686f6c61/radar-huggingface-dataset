# ctxlab-c/mt_slm_doc_parse-4b-general

## Resumen

mt_slm_doc_parse-4b-general es un modelo derivado de Qwen/Qwen3.5-4B, publicado por el usuario ctxlab-c en Hugging Face. Se distribuye como un fine-tuning del modelo base de Qwen orientado a la tarea de image-text-to-text, es decir, a la interpretación conjunta de imágenes y texto, con un enfoque declarado en su nombre hacia el parseo de documentos. El pipeline declarado y la etiqueta de modelo base indican que hereda la arquitectura y el tokenizador de Qwen3.5-4B, aunque la model card publicada es extremadamente escueta y no detalla el proceso de entrenamiento ni los datos utilizados.

El modelo se distribuye bajo licencia Apache 2.0, la misma del modelo upstream, y se empaqueta en formato safetensors para su uso con la librería transformers. El repositorio ocupa 18,7 GB, un tamaño coherente con un modelo multimodal de aproximadamente 4 mil millones de parámetros en precisión alta, aunque el recuento de parámetros no está verificado por la plataforma.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo muy reciente (publicado en diciembre de 2026), con apenas 2 descargas y 0 likes, y sin documentación técnica publicada. Resulta adecuado para experimentación con parseo de documentos multimodal, pero no para producción sin una evaluación previa propia, dado que no hay benchmarks, ni detalles de entrenamiento, ni idiomas declarados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-4B; detalles no disponibles |
| Parámetros totales | no disponible (el recuento de la plataforma no está verificado; el nombre sugiere ~4B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; se asume compatibilidad con cuantización estándar de transformers, sin confirmar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no permite describir la arquitectura interna del modelo. Se sabe que es un derivado de Qwen/Qwen3.5-4B, un modelo multimodal de la familia Qwen3.5, y que el pipeline declarado es image-text-to-text, por lo que integra un codificador visual y un decodificador de lenguaje. El nombre del repositorio (mt_slm_doc_parse-4b-general) sugiere un ajuste fino orientado al parseo de documentos, probablemente con pares imagen-texto de documentos, pero no se publica ni la composición del dataset, ni el número de tokens de entrenamiento, ni si hubo RLHF, DPO o supervisión puramente supervisada.

No se documentan innovaciones técnicas específicas del fine-tuning, ni cambios en la ventana de contexto, ni modificaciones en el mecanismo de atención respecto al modelo base. Cualquier afirmación sobre decodificación especulativa, atención lineal o modos de razonamiento sería especulativa y no se incluye aquí. La model card se limita a indicar que es un derivado modificado de Qwen/Qwen3.5-4B distribuido bajo la licencia upstream.

## Capacidades

- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text), orientado a la extracción de información estructurada a partir de documentos.
- Generación de texto condicionada por imagen, presumiblemente para transcribir, resumir o estructurar contenido documental.
- Conversación multi-turno: la etiqueta conversational indica soporte de diálogo, aunque no se detalla el formato de prompt.
- Capacidades multilingües: no declaradas; no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión avanzada o audio: no disponible; solo se confirma la entrada de imagen y texto.

## Casos de uso

- Digitalización de facturas y recibos: el modelo recibe la imagen del documento y devuelve los campos relevantes en texto estructurado, aprovechando su especialización declarada en parseo documental.
- Extracción de datos de formularios escaneados: útil para pipelines de back-office donde se necesita convertir formularios en registros legibles por máquina sin OCR manual.
- Procesamiento de contratos y documentos legales: permite obtener resúmenes o campos clave a partir de imágenes de páginas, siempre que se valide la salida por el riesgo de alucinación.
- Indexación de archivos históricos escaneados: combinación de transcripción y estructuración para alimentar motores de búsqueda internos.
- Asistencia en mesa de ayuda documental: un agente conversacional que recibe capturas de documentos de un usuario y responde con la información extraída, gracias a la etiqueta conversational.
- Prototipado de pipelines RAG multimodal: uso como extractor inicial de texto y metadatos de documentos antes de pasarlos a un modelo de lenguaje mayor.
- Investigación en fine-tuning multimodal: al ser un derivado abierto con licencia Apache 2.0, sirve como punto de partida para experimentos académicos de parseo de documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 18,7 GB, lo que sugiere pesos en fp16/bf16 de un modelo de ~4B con codificador visual. Una estimación orientativa sería de 9-10 GB en bf16 y de 3-4 GB en cuantización de 4 bits, pero no está confirmada por el autor.
- GPU recomendadas: no disponibles. Por tamaño, cabría esperar funcionamiento en GPUs de 16-24 GB en bf16 (RTX 4090, A10, L4) y en GPUs de 80 GB (A100, H100) para mayor throughput, sin datos confirmados.
- ¿Cabe en GPU de consumo? Probablemente sí en RTX 4090 (24 GB) en bf16 y en GPUs de 8-12 GB con cuantización, pero no hay confirmación del autor.
- Opciones de despliegue: transformers es la librería declarada. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI; la naturaleza multimodal del pipeline complica el soporte en algunos de estos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mt_slm_doc_parse-4b-general | no disponible (~4B por nombre) | no disponible | Apache 2.0 | Hugging Face, 2 descargas | Derivado de Qwen3.5-4B para parseo documental |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible en esta ficha | Apache 2.0 (según upstream) | Hugging Face | Modelo base multimodal del que deriva |
| Alternativas de parseo documental | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables para comparar |

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no hay datos de entrenamiento, benchmarks, idiomas ni formato de prompt, lo que impide evaluar su calidad de forma objetiva.
- Riesgo elevado de alucinación en la extracción de campos: al ser un fine-tuning sin evaluación publicada, las salidas estructuradas deben validarse siempre contra el documento original.
- Sesgos desconocidos: no se documenta la composición del dataset de ajuste, por lo que no se pueden identificar sesgos demográficos, lingüísticos o de dominio.
- Idiomas no declarados: no se puede asumir un buen rendimiento en castellano ni en otros idiomas sin pruebas propias.
- Licencia Apache 2.0: permite uso comercial, pero al ser un derivado de Qwen3.5-4B conviene revisar la licencia y los términos del modelo upstream para confirmar obligaciones de atribución.
- Madurez muy baja: 2 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.
- Contexto y cuantización no confirmados: no se puede planificar el despliegue en producción sin verificar empíricamente la ventana de contexto real y el comportamiento tras cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ctxlab-c/mt_slm_doc_parse-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
