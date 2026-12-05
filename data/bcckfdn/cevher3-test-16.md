# bcckfdn/cevher3-test-16

## Resumen

cevher3 (publicado como `bcckfdn/cevher3-test-16`) es un modelo de lenguaje de tipo decoder-only con 1.256.312.832 parámetros, entrenado por el usuario de Hugging Face bcckfdn sobre la arquitectura Gemma 3 SWA (sliding window attention). Está orientado a generación de texto conversacional en turco e inglés, y se distribuye con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo emplea 34 capas con dimensión oculta de 1792, 28 cabezas de atención para consultas y 4 para claves/valores (GQA), un vocabulario de 65.536 tokens y una ventana de contexto de 8192 tokens. Según la model card, se entrenó sobre 37.552 millones de tokens y alcanzó una pérdida de validación de 2,7513.

Su relevancia radica en ser un modelo compacto (~1,25 B) con contexto de 8 K y licencia permisiva, lo que lo hace apto para despliegue en hardware modesto y para ajuste fino sobre dominio específico en turco. El repositorio ocupa 17,6 GB y acumula 110 descargas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con sliding window attention (Gemma 3 SWA) |
| Parámetros totales | 1.256.312.832 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 34 |
| Dimensión oculta | 1792 |
| Cabezas Q / KV | 28 / 4 (GQA) |
| Vocabulario | 65.536 |
| Tokens de entrenamiento | 37.552 millones |
| Pérdida de validación | 2,7513 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 3 con atención de ventana deslizante (SWA), un diseño que limita el coste computacional de la atención a ventanas locales en determinadas capas, reduciendo el consumo de memoria y mejorando el rendimiento en secuencias largas sin renunciar a la ventana total de 8192 tokens. La combinación de 28 cabezas de consulta y 4 de clave/valor implementa grouped-query attention, que disminuye el tamaño de la caché KV durante la inferencia.

Según la model card, el entrenamiento se realizó sobre 37.552 millones de tokens con un vocabulario de 65.536 entradas, alcanzando una pérdida de validación de 2,7513. No se detalla la composición del dataset, la proporción entre turco e inglés, ni si se aplicaron fases de RLHF, DPO o ajuste por instrucciones. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal más allá del esquema SWA propio de Gemma 3.

## Capacidades

- Generación de texto autoregresiva en turco e inglés.
- Conversación multi-turno con contexto de hasta 8192 tokens.
- Razonamiento básico y respuesta a instrucciones, aunque no se documenta un modo de pensamiento explícito ni etiquetas think.
- Generación de código y matemáticas a nivel no verificado (no hay benchmarks publicados).
- Soporte de tool calling / function calling: no disponible en la documentación.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multimodales (visión, audio): no disponibles; el tag `gemma3_text` indica que solo se emplea la torre de texto.
- Compatible con text-generation-inference y endpoints compatibles según los tags del repositorio.

## Casos de uso

- Asistente conversacional en turco: el modelo puede gestionar diálogos multi-turno con hasta 8192 tokens de contexto, adecuado para chatbots de atención al cliente en empresas turcas que necesiten mantener el hilo de conversaciones largas.
- Generación de contenido editorial: redacción de artículos, resúmenes y borradores en turco e inglés, aprovechando la licencia Apache 2.0 para integrarlo en productos comerciales sin coste de licencia.
- Ajuste fino sobre dominio específico: al ser un modelo de 1,25 B, se puede hacer fine-tuning con LoRA o QLoRA en una única GPU de gama alta consumer, adaptándolo a sectores como legal, sanitario o e-commerce.
- Clasificación y extracción de información: uso como base para tareas de etiquetado, análisis de sentimiento o extracción de entidades en textos turcos, dado su vocabulario específico para ese idioma.
- Prototipado rápido y experimentación académica: su tamaño reducido permite iterar rápido en investigación sobre arquitecturas SWA y técnicas de entrenamiento en lenguas de bajos recursos.
- Despliegue en entornos con recursos limitados: puede servirse con llama.cpp u Ollama en cuantización de 4 bits en GPUs consumer de 8-12 GB, útil para demos locales o aplicaciones de escritorio.
- Traducción asistida turco-inglés: aunque no está especializado en traducción, el bilingüismo declarado permite usarlo como borrador inicial en pipelines de traducción con revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la pérdida de validación (2,7513) y el número de tokens de entrenamiento (37.552 M), sin métricas como MMLU, HumanEval, GSM8K o similares.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 2,5 GB solo para pesos, más caché KV y overhead, en torno a 4-6 GB en total para contextos largos.
- VRAM estimada en cuantización de 8 bits: ~1,3 GB de pesos; en 4 bits: ~0,7 GB de pesos.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con vLLM o TGI; RTX 4090, RTX 3090 o RTX 4080 para desarrollo y fine-tuning.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más en FP16; en 4 bits puede ejecutarse en GPUs de 6 GB o incluso en CPU con llama.cpp.
- Opciones de despliegue: transformers (nativo), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp y Ollama (previa conversión a GGUF, no publicada oficialmente).
- Latencia y throughput: no disponibles; al ser un modelo de 1,25 B, se espera un throughput alto en GPUs modernas, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cevher3 (bcckfdn/cevher3-test-16) | 1,25 B | 8192 | tr, en | Apache 2.0 | Hugging Face |
| Gemma 3 1B (Google) | ~1 B | 32 K | multilingüe | Gemma Terms | Hugging Face, Vertex AI |
| Llama 3.2 1B (Meta) | 1,24 B | 128 K | multilingüe | Llama Community License | Hugging Face, Meta |
| Qwen2.5 1.5B (Alibaba) | 1,54 B | 32 K | multilingüe | Apache 2.0 | Hugging Face |

cevher3 se posiciona como una variante de Gemma 3 1B entrenada específicamente para turco, con contexto más corto (8192 frente a 32 K o 128 K de sus competidores) pero con licencia Apache 2.0 plenamente permisiva, a diferencia de Gemma y Llama, cuyas licencias imponen restricciones adicionales. No hay datos de rendimiento comparativo para validar su calidad frente a estas alternativas.

## Limitaciones y advertencias

- Sesgos: al no documentarse la composición del dataset, se desconocen los sesgos demográficos, culturales o políticos que pueda arrastrar; es probable que herede sesgos de los corpus turcos e ingleses empleados.
- Riesgo de alucinación: como todo modelo de 1,25 B, la tasa de alucinación puede ser elevada, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Limitaciones de contexto: 8192 tokens es una ventana modesta frente a los 32 K-128 K de modelos contemporáneos de tamaño similar; los documentos largos requieren truncado o fragmentación.
- Limitaciones de idioma: solo se declaran turco e inglés; el rendimiento en otros idiomas no está garantizado y probablemente sea deficiente.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones, pero el autor no ofrece garantías sobre el origen de los datos de entrenamiento ni sobre posibles reclamaciones de terceros.
- Caveat para producción: el modelo se publica con el sufijo `test-16`, lo que sugiere que es una versión experimental; no hay evidencia de evaluación rigurosa ni de estabilidad en despliegues reales.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en pipelines que dependan de function calling.
- El repositorio ocupa 17,6 GB, un tamaño desproporcionado para 1,25 B parámetros en FP16 (~2,5 GB), lo que sugiere la presencia de múltiples checkpoints o artefactos adicionales; conviene revisar los archivos antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/bcckfdn/cevher3-test-16
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
