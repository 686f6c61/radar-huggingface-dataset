# inferenceport-ai/e1-decisions-vl

## Resumen

e1-decisions-vl es un modelo multimodal de tipo image-text-to-text desarrollado por inferenceport-ai, obtenido mediante un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-4B. Está publicado en Hugging Face con licencia GPL-3.0 y orientado a tareas conversacionales que combinan imagen y texto. El modelo cuenta con 4.539.265.536 parámetros totales y un repositorio de 9,1 GB en formato safetensors, lo que sugiere pesos en precisión alta (bf16/fp16) sin cuantizar.

El nombre "decisions-vl" apunta a un uso orientado a la toma de decisiones a partir de entradas visuales y textuales, aunque la model card publicada es extremadamente escasa: solo contiene metadatos de licencia, idiomas y modelo base, sin detallar el proceso de entrenamiento, los datos utilizados ni los benchmarks. Por tanto, muchas especificaciones técnicas deben marcarse como no disponibles.

Su relevancia actual radica en que parte de la familia Qwen3.5, una arquitectura reciente y ampliamente adoptada, y ofrece soporte declarado para 22 idiomas (incluidos español, catalán no listado, pero sí neerlandés, sueco, hindi y suajili). No obstante, al ser un modelo con cero descargas y cero likes en el momento de la consulta, no existe validación comunitaria ni evidencia pública de su rendimiento real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-4B |
| Parámetros totales | 4.539.265.536 (4,54 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (repo en safetensors de 9,1 GB, presumiblemente bf16/fp16) |
| Idiomas soportados | multilingual, en, zh, ja, ko, ar, de, fr, es, pt, ru, it, vi, th, id, ms, tr, pl, nl, sv, hi, sw (22 idiomas) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-4B, un transformer multimodal de la familia Qwen3.5, y se distribuye a través de la librería transformers con la etiqueta de pipeline image-text-to-text. Al tratarse de un finetune del modelo base, conserva presumiblemente la arquitectura del mismo (transformer denso con codificador visual integrado), aunque la model card no aporta detalles sobre la configuración de capas, dimensión oculta ni mecanismo de atención.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas del ajuste. La model card únicamente declara los metadatos de licencia, idiomas y modelo base, sin sección de entrenamiento ni de evaluación. Cualquier afirmación sobre el proceso de alineación o las técnicas de optimización sería especulativa y, por tanto, se marca como no disponible.

## Capacidades

- Generación de texto conversacional multi-turno en 22 idiomas declarados.
- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text), lo que permite describir imágenes, responder preguntas sobre ellas o razonar a partir de contenido visual.
- Soporte multilingüe amplio: inglés, chino, japonés, coreano, árabe, alemán, francés, español, portugués, ruso, italiano, vietnamita, tailandés, indonesio, malayo, turco, polaco, neerlandés, sueco, hindi y suajili.
- Compatibilidad declarada con endpoints (etiqueta endpoints_compatible), lo que facilita su despliegue en infraestructuras de inferencia gestionadas.
- Capacidades de tool calling, function calling, agentes o modo thinking: no disponibles en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistencia en atención al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos de productos junto con consultas textuales y generar respuestas en el idioma del usuario, aprovechando su cobertura de 22 idiomas para mercados internacionales.
- Análisis de documentos escaneados o facturas: al ser image-text-to-text, puede extraer y razonar sobre información de imágenes de documentos, integrándose en flujos de digitalización y validación.
- Moderación de contenido visual con contexto textual: combinando imagen y texto de publicación, el modelo puede clasificar y justificar decisiones sobre contenido, alineado con el nombre "decisions-vl".
- Soporte a personas con discapacidad visual: descripción de imágenes y respuesta a preguntas sobre el entorno capturado por cámara, con respuestas en el idioma del usuario.
- E-commerce y catalogación: generación automática de descripciones de producto a partir de fotografías, con salida multilingüe para catálogos internacionales.
- Educación y tutoría: resolución de problemas a partir de imágenes de ejercicios (pizarras, libros de texto) con explicaciones en texto, aprovechando el tamaño de 4,5B parámetros para despliegue en una sola GPU.
- Prototipado rápido en investigación: al ser un finetune de Qwen3.5-4B con licencia GPL-3.0, sirve como base para experimentos académicos que requieran un modelo multimodal pequeño y modificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones multimodales (MMMU, DocVQA, etc.), y el modelo registra cero descargas y cero likes, por lo que no existe evidencia comunitaria de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 4,54B parámetros en safetensors de 9,1 GB, en bf16/fp16 requiere aproximadamente 9-10 GB de VRAM solo para pesos, más overhead de activaciones y caché KV (estimación orientativa, no confirmada por el autor).
- En cuantización de 8 bits: aproximadamente 5-6 GB de VRAM.
- En cuantización de 4 bits (si se generan pesos GGUF/AWQ, no publicados): aproximadamente 3-4 GB.
- GPU recomendadas: para bf16, una RTX 4090 (24 GB) o A100/H100 son suficientes y holgadas; una RTX 3090 (24 GB) también es viable.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bf16 (RTX 3060 12 GB al límite, RTX 4070 Ti, RTX 4080, RTX 4090). En 8 bits podría caber en 8 GB.
- Opciones de despliegue: transformers (librería declarada), y presumiblemente vLLM, TGI o llama.cpp si se generan los formatos correspondientes; no se confirma compatibilidad con Ollama ni GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| e1-decisions-vl (este) | 4,54B | no disponible | GPL-3.0 | Sí (image-text-to-text) | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | según Qwen (no confirmada) | Sí | Hugging Face |
| Qwen2.5-VL-3B | ~3,75B | 32k típico | Apache-2.0 | Sí | Hugging Face |
| Llama-3.2-11B-Vision | ~11B | 128k | Llama 3.2 Community | Sí | Hugging Face |

La comparación con Qwen2.5-VL-3B y Llama-3.2-11B-Vision es orientativa: no se dispone de datos de rendimiento de e1-decisions-vl que permitan una comparación cuantitativa. La diferencia más relevante es la licencia GPL-3.0, más restrictiva para uso comercial que Apache-2.0 o la licencia de Llama.

## Limitaciones y advertencias

- Model card prácticamente vacía: no hay información sobre datos de entrenamiento, sesgos, alineación ni evaluación, lo que impide auditar el modelo.
- Riesgo elevado de alucinación no cuantificado: sin benchmarks ni evaluación publicada, no se puede estimar la fiabilidad en tareas de decisión.
- Cero descargas y cero likes: no existe validación comunitaria ni reportes de uso en producción.
- Licencia GPL-3.0: es una licencia copyleft fuerte; su integración en productos propietarios puede obligar a liberar el código derivado. Revisar implicaciones legales antes de uso comercial.
- Longitud de contexto no declarada: no se puede garantizar el manejo de conversaciones o documentos largos.
- Idiomas declarados pero no evaluados: la cobertura de 22 idiomas no está respaldada por métricas; el rendimiento en idiomas de bajos recursos (suajili, malayo, tailandés) es incierto.
- El nombre "decisions-vl" sugiere un finetune específico para toma de decisiones, pero no se documenta el dataset ni el objetivo, por lo que su comportamiento en ese dominio no está garantizado.
- No se confirma soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/inferenceport-ai/e1-decisions-vl
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
