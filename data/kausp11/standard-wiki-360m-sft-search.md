# Kausp11/standard-wiki-360m-sft-search

## Resumen

Standard 360M (Wikipedia) search fine-tuned es un modelo de lenguaje de 361,8 millones de parámetros desarrollado por el usuario Kausp11 en Hugging Face. Se trata de un ajuste fino supervisado (SFT) sobre el modelo base `Kausp11/standard-wiki-360m`, un transformer decoder-only entrenado desde cero sobre texto plano de Wikipedia en inglés. Su particularidad es que incorpora un mecanismo de búsqueda explícita mediante bloques especiales que el modelo genera y que el llamante rellena con pasajes recuperados por un retriever externo.

El modelo es, según su propia model card, un artefacto de investigación: el modelo de control para estudiar el efecto del preentrenamiento aumentado con búsqueda. Se compara directamente con `Kausp11/querylm-wiki-360m-sft-search`, que comparte arquitectura, cómputo y datos de ajuste fino pero fue preentrenado con bloques de búsqueda. La diferencia clave es que este modelo ve bloques de búsqueda por primera vez durante el ajuste fino.

La relevancia actual es metodológica: permite aislar el impacto de exponer un modelo a bloques de búsqueda durante el preentrenamiento frente a hacerlo solo en el ajuste fino. No es un asistente generalista ni un producto, y su uso previsto es la investigación sobre recuperación aumentada y el estudio de la dinámica de aprendizaje de tokens especiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (configuración SmolLM2-360M: 32 capas, anchura 960, 15 cabezas) |
| Parametros totales | 361.824.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (repo en safetensors bf16; no se documentan cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 49.156 tokens (tokenizer SmolLM2 + 4 tokens especiales) |
| Tokens especiales de búsqueda | `<WEB_QUERY>` (49152), `</WEB_QUERY>` (49153), `<WEB_RESPONSE>` (49154), `</WEB_RESPONSE>` (49155) |
| Modelo base | `Kausp11/standard-wiki-360m` |
| Modelo pareado | `Kausp11/querylm-wiki-360m-sft-search` |
| Carga con | `transformers` (`LlamaForCausalLM`), sin código personalizado |
| Tamano del repo | 0,7 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only con la configuración de SmolLM2-360M: 32 capas, anchura de 960 y 15 cabezas de atención, con una ventana de contexto de 4.096 tokens. Se entrenó desde cero sobre 4.885.877 artículos de Wikipedia en inglés en texto plano (con 54.582 artículos adicionales reservados para evaluación), sin bloques de búsqueda ni anotación durante el preentrenamiento. El presupuesto de preentrenamiento fue de 32.100 millones de tokens (8 épocas), 30.600 actualizaciones, con AdamW, LR pico de 5e-4, weight decay de 0,1, warmup del 2% y decaimiento coseno hasta cero, en precisión bf16. El cómputo total ascendió a 6,06e19 FLOPs, aproximadamente un 4% menos que el modelo pareado QueryLM (6,31e19 FLOPs).

El ajuste fino se realizó con un AdamW nuevo, LR pico de 2e-5, warmup del 3% y decaimiento coseno, durante 134 actualizaciones de 64 secuencias (una época), idéntico al del modelo pareado. Los datos de ajuste fino provienen de `Kausp11/querylm-search-sft-data`: aproximadamente 53.000 conversaciones usuario-asistente, de las cuales el 21% llevan bloques de búsqueda al inicio de una frase en los turnos del asistente. El modelo base nunca vio un bloque de búsqueda durante el preentrenamiento; los encuentra por primera vez en este ajuste fino. La innovación técnica destacable es el formato de bloque de búsqueda explícito: el modelo escribe la consulta, el llamante ejecuta su propio retriever e inserta el pasaje, y el modelo continúa la generación condicionada a ese pasaje.

## Capacidades

- Generación de texto en inglés sobre temática enciclopédica (Wikipedia).
- Emisión de consultas de búsqueda mediante el token `<WEB_QUERY>` y cierre con `</WEB_QUERY>`.
- Condicionamiento sobre pasajes insertados por el llamante en bloques `<WEB_RESPONSE>...</WEB_RESPONSE>`.
- Formato de chat en texto plano con prefijos `System:`, `User:` y `Assistant:`, turnos separados por línea en blanco; no hay plantilla de chat (`apply_chat_template` no aplica).
- Seguimiento de conversaciones multi-turno dentro de la ventana de 4.096 tokens.
- No dispone de tool calling genérico ni function calling más allá del mecanismo de búsqueda.
- No dispone de modo de razonamiento explícito, visión, audio ni otras capacidades especiales.
- Capacidad multilingüe limitada al inglés; no se documenta soporte de otros idiomas.
- No incluye entrenamiento de seguridad ni de rechazo.

## Casos de uso

- Investigación sobre recuperación aumentada: el modelo sirve como control para medir cuánto aporta el preentrenamiento con bloques de búsqueda frente a exponerlos solo en el ajuste fino, comparándolo con `Kausp11/querylm-wiki-360m-sft-search`.
- Estudio de adquisición de tokens especiales: permite analizar cómo un modelo aprende a usar tokens nuevos (`<WEB_QUERY>`, `<WEB_RESPONSE>`) introducidos únicamente en la fase de SFT, sin exposición previa.
- Prototipado de pipelines de búsqueda-generación: el bucle de tres pasos (el modelo escribe la consulta, el llamante recupera e inserta el pasaje, el modelo responde) sirve para validar integraciones con retrievers BM25 o APIs de búsqueda web en un entorno de bajo coste computacional.
- Experimentos de evaluación de fidelidad a pasajes: al insertar pasajes verbatim en el contexto, se puede medir hasta qué punto el modelo condiciona su respuesta al texto recuperado frente a su conocimiento paramétrico.
- Docencia y divulgación: por su tamaño (361,8 M de parámetros) y su licencia Apache 2.0, es adecuado para demostrar arquitecturas de búsqueda aumentada en cursos o talleres sin requerir hardware especializado.
- Análisis de alucinación en modelos pequeños: al ser un modelo entrenado solo con Wikipedia y sin entrenamiento de rechazo, sirve para estudiar patrones de afirmaciones falsas fluidas en dominios fuera de la enciclopedia.
- Reproducibilidad de experimentos: los pesos, el hash sha256 del safetensors y los detalles del run (`sft_v4cannsent_wiki360_cm`, actualización 134 de 134) están publicados, lo que facilita replicar el ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que los resultados de evaluación se añadirán más adelante.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 361,8 M de parámetros ocupan aproximadamente 0,72 GB de pesos; con overhead de activaciones y caché KV para 4.096 tokens, el consumo se mantiene por debajo de 2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior ejecuta el modelo con holgura. Para lotes grandes, A100 o H100 aportan throughput, pero no son necesarias.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2-3 GB de VRAM, e incluso en CPU (la model card muestra una ejecución en CPU con bfloat16 y torch 2.8.0).
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `LlamaForCausalLM`; compatible con text-generation-inference según los tags del repo. No se documentan integraciones con vLLM, llama.cpp u Ollama, y al no haber pesos GGUF publicados, llama.cpp requeriría conversión previa.
- Latencia y throughput estimados: no disponibles. La model card solo reporta una ejecución de ejemplo en CPU sin métricas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Preentrenamiento con búsqueda | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Kausp11/standard-wiki-360m-sft-search` (este) | 361,8 M | 4.096 | No (solo en SFT) | apache-2.0 | Hugging Face |
| `Kausp11/querylm-wiki-360m-sft-search` | 361,8 M (misma config) | 4.096 | Sí | apache-2.0 | Hugging Face |
| `Kausp11/standard-wiki-360m` (base) | 361,8 M | 4.096 | No | apache-2.0 | Hugging Face |
| SmolLM2-360M (referencia arquitectónica) | 361,8 M | 4.096 | No | apache-2.0 | Hugging Face |

La comparación principal es con el modelo pareado QueryLM, que comparte arquitectura, cómputo (6,31e19 FLOPs frente a 6,06e19) y datos de ajuste fino, pero fue preentrenado con bloques de búsqueda. El modelo base `standard-wiki-360m` carece de ajuste fino de chat. SmolLM2-360M se incluye solo como referencia de configuración arquitectónica, no como comparable directo de la tarea de búsqueda.

## Limitaciones y advertencias

- Es un artefacto de investigación, no un producto; la model card lo declara explícitamente como modelo de control.
- Ajuste fino de una sola época sobre una mezcla de chat pequeña: no es un asistente generalista.
- Entrenado solo con texto de Wikipedia en inglés; rendimiento débil fuera del dominio enciclopédico y del idioma inglés.
- Sin entrenamiento de seguridad ni de rechazo: afirmará cosas falsas con fluidez y no declinará peticiones dañinas.
- Los pasajes se insertan verbatim en el contexto: el modelo condiciona su salida a lo que devuelva el retriever, cuya calidad y responsabilidad recaen en el llamante.
- Riesgo de alucinación elevado, especialmente cuando no se inserta un pasaje de búsqueda o este es irrelevante.
- No hay plantilla de chat; el formato es texto plano con prefijos `System:`, `User:` y `Assistant:`, lo que puede provocar errores de integración si se asume una plantilla estándar.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no está diseñado ni validado para producción.
- Los resultados de evaluación no están publicados, por lo que no hay evidencia cuantitativa de calidad.
- El tokenizer requiere los cuatro tokens especiales de búsqueda; un uso sin ellos degrada el mecanismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kausp11/standard-wiki-360m-sft-search
- Modelo base: https://huggingface.co/Kausp11/standard-wiki-360m
- Modelo pareado QueryLM: https://huggingface.co/Kausp11/querylm-wiki-360m-sft-search
- Dataset de ajuste fino: https://huggingface.co/datasets/Kausp11/querylm-search-sft-data
- Nombre alternativo con pesos idénticos: https://huggingface.co/Kausp11/searchlm-sft_v4cannsent_wiki360_cm
- Paper referenciado en los tags (arXiv:2611.26809): https://arxiv.org/abs/2611.26809
