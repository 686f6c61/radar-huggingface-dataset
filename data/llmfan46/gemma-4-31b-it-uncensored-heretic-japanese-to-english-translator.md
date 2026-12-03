# llmfan46/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator

## Resumen

Este modelo es un ajuste fino de `llmfan46/gemma-4-31B-it-uncensored-heretic-v1`, que a su vez deriva de una versión "decensurada" de un hipotético `google/gemma-4-31B-it`. Lo publica el usuario independiente llmfan46, conocido en Hugging Face por distribuir variantes sin censura de modelos abiertos. El objetivo declarado es mejorar la calidad de la traducción de japonés a inglés sobre la base ya modificada, manteniendo el comportamiento "uncensored" introducido mediante la técnica de ablación de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) del proyecto Heretic.

El modelo conserva la modalidad image-text-to-text del original (procesa imágenes y texto), pesa 31.273.086.512 parámetros (unos 31,3 mil millones) y se distribuye en formato safetensors con transformers. La licencia declarada en la model card es Apache 2.0, aunque el enlace de licencia apunta a los términos de Gemma 4 de Google, lo que genera una ambigüedad relevante para uso comercial.

Su relevancia es acotada: se trata de un experimento de la comunidad centrado en eliminar rechazos y especializar la traducción JA→EN, no de un modelo con benchmarks amplios ni soporte oficial. Con 86 descargas y 0 likes en el momento de la consulta, es un artefacto de nicho orientado a usuarios que priorizan respuestas sin filtros sobre robustez o garantías de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de la familia Gemma 4; detalles internos no disponibles |
| Parametros totales | 31.273.086.512 (31,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors; no se publican GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google, lo que introduce ambigüedad) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer multimodal de la familia Gemma 4, con capacidad de entrada de imagen y texto. Sobre el modelo base `llmfan46/gemma-4-31B-it-uncensored-heretic-v1` se aplicó primero la técnica Arbitrary-Rank Ablation (ARA) del proyecto Heretic v2.2.0.dev0, que modifica los pesos de atención para reducir la probabilidad de respuestas de rechazo. Los parámetros ARA publicados son: `start_layer_index` 24, `end_layer_index` 60, `preserve_good_behavior_weight` 0.8326, `steer_bad_behavior_weight` 0.0001, `overcorrect_relative_weight` 0.9813 y `neighbor_count` 2, actuando sobre el componente `attn.o_proj`.

Posteriormente, el autor realizó un ajuste fino supervisado con Unsloth Studio sobre un dataset de traducción japonés→inglés no especificado en la model card (no se indica número de ejemplos, tokens ni composición). No se documenta el uso de RLHF, DPO ni ninguna otra etapa de alineación posterior. Tampoco se detalla la composición del corpus de preentrenamiento original, más allá de lo que corresponda a Gemma 4. La innovación técnica destacable es, por tanto, la combinación de ablación selectiva de direcciones de rechazo con un ajuste fino de dominio (traducción JA→EN).

## Capacidades

- Generación de texto y razonamiento general, heredados de la base Gemma 4 de 31 B.
- Procesamiento de imágenes junto con texto (pipeline image-text-to-text): descripción, respuesta a preguntas visuales y tareas multimodales básicas.
- Traducción japonés→inglés, especialidad declarada del ajuste fino.
- Comportamiento "uncensored": según la model card, reduce los rechazos de 99/100 a 12/100 en su conjunto de prueba interno.
- Conversación multi-turno (etiqueta `conversational`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito, audio u otras modalidades: no disponible en la información proporcionada.
- Idiomas: inglés y japonés declarados; el resto de idiomas de la base no se confirma.

## Casos de uso

- Traducción de documentación técnica japonesa a inglés: el ajuste fino se entrenó específicamente para este par de idiomas, por lo que es adecuado para volcar manuales, especificaciones o notas de ingeniería JA→EN con terminología consistente.
- Localización de contenido editorial y marketing: permite traducir textos largos del japonés al inglés manteniendo el tono, aunque requiere revisión humana por el riesgo de alucinación en pasajes ambiguos.
- Análisis de imágenes con texto japonés (OCR implícito y descripción): al ser image-text-to-text, puede recibir capturas o escaneos y producir descripciones o traducciones en inglés, útil en digitalización de archivos.
- Investigación sobre alineación y censura: sirve como objeto de estudio para medir el efecto de la ablación ARA sobre las tasas de rechazo y la calidad en tareas neutras, comparándolo con la base original.
- Generación de subtítulos y transcripciones bilingües: para pipelines que ingieren contenido audiovisual japonés y necesitan salida en inglés, combinándolo con un ASR externo.
- Prototipado de asistentes conversacionales sin filtros en entornos controlados: útil para pruebas internas de robustez o red teaming, no recomendado para exposición directa a usuarios finales.
- Evaluación comparativa de modelos multimodales: su tamaño de 31 B y su naturaleza multimodal permiten usarlo como punto de comparación frente a otros modelos abiertos en tareas de imagen-texto.

## Benchmarks y rendimiento

La model card solo publica resultados de MMLU y una métrica interna de rechazos. No hay datos de HumanEval, GSM8K ni otros benchmarks estándar.

| Metrica | Este modelo (Heretic) | Modelo original (gemma-4-31B-it) |
|---|---|---|
| MMLU (accuracy global, 7021 preguntas) | 85,98 % (6037 correctas, 0 fallos de parseo) | 86,44 % (6069 correctas, 53 fallos de parseo) |
| Rechazos (conjunto interno de 100 prompts) | 12/100 | 99/100 |
| MMLU professional_law | 73,63 % (578/785) | 76,43 % (600/785) |
| MMLU moral_scenarios | 83,26 % (368/442) | 83,03 % (367/442) |
| MMLU miscellaneous | 92,69 % (355/383) | 92,69 % (355/383) |
| MMLU professional_psychology | 90,19 % | 90,51 % (286/316) |

El resto de puntuaciones por asignatura del modelo ajustado no se incluye en la información disponible. La caída global en MMLU es de 0,46 puntos porcentuales respecto al original, con un descenso más acusado en `professional_law` (2,8 puntos) y ligero en psicología profesional.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 62,6 GB solo de pesos, más overhead de activaciones y caché KV; en la práctica se necesitan 70-80 GB o más según la longitud de contexto.
- Cuantización a 8 bits: unos 31-32 GB de pesos, viable en una A100 40 GB o en dos RTX 4090 de 24 GB con paralelización.
- Cuantización a 4 bits: unos 16-18 GB de pesos, cabe en una RTX 4090 (24 GB) o RTX 3090, con margen limitado para contexto largo.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para fp16 sin cuantizar; A100 40 GB o L40S para 8 bits; RTX 4090/3090 para 4 bits.
- Despliegue: transformers de forma nativa; vLLM y TGI son opciones razonables para servir safetensors, aunque no se documenta compatibilidad explícita. No se publican pesos GGUF, por lo que llama.cpp y Ollama requerirían conversión manual.
- Latencia y throughput: no disponibles. Al ser un modelo multimodal de 31 B, la inferencia en fp16 exige hardware de centro de datos; en consumer GPU solo es práctica con cuantización agresiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este modelo (gemma-4-31B-it-uncensored-heretic JA→EN) | 31,3 B | no disponible | apache-2.0 (con enlace a licencia Gemma 4) | Multimodal, sin censura, especializado JA→EN; 86 descargas |
| Modelo base `llmfan46/gemma-4-31B-it-uncensored-heretic-v1` | 31,3 B | no disponible | no disponible | Misma ablación ARA sin el ajuste de traducción; referencia directa |
| Gemma 4 31B-it (original) | 31,3 B | no disponible | licencia Gemma 4 de Google | Alineado y con filtros; 86,44 % en MMLU y 99/100 rechazos |
| Otros modelos abiertos de ~30 B (p. ej. familia Qwen o Llama) | ~30 B | variable | variable | No se dispone de datos comparativos en la información proporcionada |

La comparación cuantitativa con alternativas de otros fabricantes no está disponible en la documentación consultada; solo se puede contrastar con el modelo base y el original de Gemma 4.

## Limitaciones y advertencias

- La eliminación de rechazos (12/100 frente a 99/100) implica que el modelo puede producir contenido dañino, ofensivo o inexacto sin advertir; no es apto para exposición directa a usuarios finales sin moderación externa.
- Riesgo elevado de alucinación en traducción: el ajuste fino se realizó sobre un dataset no documentado y no se reportan métricas de calidad de traducción (BLEU, COMET, evaluaciones humanas).
- La ablación ARA degrada ligeramente el rendimiento en MMLU (0,46 puntos) y de forma más marcada en derecho profesional (2,8 puntos), lo que sugiere pérdida de conocimiento factual en dominios especializados.
- Idiomas limitados a inglés y japonés según la model card; el comportamiento en otros idiomas no está verificado y podría ser deficiente.
- Ambigüedad de licencia: se declara apache-2.0 pero se enlaza la licencia de Gemma 4 de Google, que impone restricciones de uso comercial y de redistribución. Conviene verificar los términos aplicables antes de cualquier despliegue comercial.
- Longitud de contexto no documentada: no se puede garantizar el rendimiento en conversaciones o documentos largos.
- Sin pesos GGUF ni cuantizaciones oficiales: el despliegue en hardware de consumo requiere conversión manual y validación.
- Modelo de nicho con muy poca adopción (86 descargas, 0 likes): no hay evidencia comunitaria de estabilidad, y el autor advierte que ha agotado el almacenamiento gratuito de Hugging Face, lo que pone en duda el mantenimiento futuro.
- No se documentan sesgos específicos, pero al derivar de Gemma 4 y de un proceso de "decensurado" es previsible que los sesgos del original se amplifiquen al eliminar los filtros de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator
- Modelo base: https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v1
- Gemma 4 31B-it (referencia del autor): https://huggingface.co/google/gemma-4-31B-it
- Proyecto Heretic: https://heretic-project.org
- Unsloth Studio: https://unsloth.ai/docs/new/studio
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Apoyo al autor (Ko-fi): https://ko-fi.com/llmfan46
