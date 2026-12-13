# mradermacher/gemma-4-E2B-it-The-DECKARD-Expresso-ONE-Universe-HERETIC-UNCENSORED-Thinking-i1-GGUF

## Resumen

Esta ficha describe una cuantización GGUF del modelo `gemma-4-E2B-it-The-DECKARD-Expresso-ONE-Universe-HERETIC-UNCENSORED-Thinking`, un fine-tune de la familia Gemma 4 (variante E2B instruct) publicado por DavidAU y convertido a formato GGUF por mradermacher. El modelo parte de una base Gemma 4 de aproximadamente 4.650 millones de parámetros y ha sido afinado con técnicas de "abliteration" o "heretic" para eliminar los mecanismos de rechazo y censura, orientándolo a escritura creativa, narrativa de ficción y roleplaying. La variante "Thinking" indica que el modelo utiliza etiquetas think para razonamiento explícito antes de responder.

El interés principal de esta publicación es práctico: mradermacher ofrece una batería completa de cuantizaciones con imatrix (desde IQ1_S hasta Q6_K), lo que permite ejecutar un modelo de ~4,6 mil millones de parámetros en hardware de consumo. El repositorio ocupa 50,2 GB en total por la acumulación de todas las variantes de cuantización, aunque cada archivo individual pesa entre 3,1 y 6 GB aproximadamente. La licencia declarada es Apache 2.0.

Se trata de un modelo especializado en generación creativa sin restricciones de contenido, no de un modelo de propósito general. Su utilidad en producción está limitada a casos donde se requiera narrativa sin filtros, y no debe emplearse en aplicaciones que exijan moderación de contenido o alineación de seguridad. Los datos disponibles sobre arquitectura interna, contexto y benchmarks son escasos en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E2B instruct); detalles internos no disponibles |
| Parámetros totales | 4.647.450.147 (~4,65 mil millones) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (con imatrix) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en bfloat16 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de la familia Gemma 4 en su variante E2B instruct. El modelo base es un fine-tune de DavidAU sobre Gemma 4 E2B it, entrenado con Unsloth según las etiquetas de la model card. La variante incorpora un modo de razonamiento ("Thinking") mediante etiquetas think, y ha sido sometida a un proceso de "heretic" o abliteration destinado a reducir los rechazos del modelo ante contenido sensible.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset de fine-tune, ni si se emplearon técnicas de RLHF o DPO. La model card original se centra en las capacidades creativas y en la ausencia de censura, sin aportar detalles técnicos del proceso de entrenamiento. Las cuantizaciones de mradermacher emplean ficheros imatrix para mejorar la calidad de las variantes de baja precisión.

## Capacidades

- Generación de texto creativo y narrativo: ficción, ciencia ficción, romance y otros géneros.
- Escritura de ficción: generación de tramas, subtramas, escenas y continuación de historias.
- Roleplaying conversacional sin restricciones de contenido.
- Estilo de prosa "vivid" orientado a descripciones detalladas.
- Modo de razonamiento con etiquetas think antes de la respuesta.
- Generación de código (etiqueta "coder" en la model card), aunque sin datos de rendimiento.
- Conversación multi-turno (etiqueta "conversational").
- Sin mecanismos de rechazo o censura (variante "uncensored" / "heretic").
- Capacidades multilingües limitadas al inglés según los metadatos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Escritura de ficción asistida: el modelo puede generar tramas, subtramas y escenas completas en distintos géneros (ciencia ficción, romance, terror), aprovechando su fine-tune específico en narrativa y su estilo de prosa detallado.
- Roleplaying y juegos de rol por texto: al carecer de mecanismos de rechazo, puede mantener personajes y situaciones sin interrupciones por filtros de contenido, lo que resulta útil en entornos de ficción interactiva para adultos.
- Continuación de manuscritos: útil para autores que necesitan superar bloqueos creativos generando continuaciones coherentes de una escena o capítulo a partir de un contexto previo.
- Generación de guiones y diálogos: para podcasts de ficción, audiolibros o narrativa serializada, donde el estilo "vivid" del fine-tune aporta descripciones ricas.
- Prototipado de videojuegos narrativos: integración en motores de diálogo para generar respuestas de personajes no jugadores (NPC) con contenido sin restricciones temáticas.
- Experimentación en investigación sobre alineación y censura: el modelo sirve como caso de estudio de abliteration, permitiendo comparar el comportamiento del base Gemma 4 frente a la variante "heretic" en tareas de rechazo.
- Despliegue local en hardware de consumo: gracias a las cuantizaciones IQ3/IQ4, puede ejecutarse en GPUs de 6-8 GB de VRAM para tareas creativas offline y privadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo de ~4,65 mil millones de parámetros):
  - IQ1_S / IQ2_XXS: ~1,5-2 GB (calidad muy degradada, no recomendado para producción).
  - IQ3_XXS / IQ3_S / Q3_K_M: ~3,2-3,4 GB (compromiso razonable en GPUs de 4-6 GB).
  - IQ4_XS / Q4_K_S / Q4_K_M: ~3,4-3,5 GB (recomendado para calidad/precio).
  - Q5_K_M: ~4 GB.
  - Q6_K: ~5-6 GB.
  - bfloat16 (modelo base): ~9-10 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090 para las cuantizaciones altas; A100/H100 solo si se despliega en bfloat16 o con gran concurrencia.
- Cabe en GPU de consumo: sí, desde una GTX 1660 6 GB (con IQ3) hasta una RTX 4090 (con Q6_K o bf16).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF (koboldcpp, llama-cpp-python). vLLM y TGI no soportan GGUF de forma nativa; requerirían los pesos en safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Gemma 4 E2B it heretic GGUF) | ~4,65 B | No disponible | Apache 2.0 | GGUF | Fine-tune sin censura, orientado a ficción |
| Gemma 4 E2B it (base oficial) | ~4,65 B | No disponible | Gemma license (no confirmada) | Safetensors | Base con alineación y rechazos |
| Llama 3.2 3B Instruct | 3,2 B | 128K | Llama 3.2 Community License | Safetensors, GGUF | Modelo generalista alineado |
| Qwen2.5 3B Instruct | 3,1 B | 32K | Apache 2.0 | Safetensors, GGUF | Modelo generalista multilingüe |

La comparativa es orientativa: no se dispone de benchmarks del modelo evaluado, por lo que la comparación se limita a parámetros, licencia y disponibilidad. El modelo destaca frente a las alternativas por su orientación específica a contenido sin filtros y su licencia Apache 2.0, pero carece de datos públicos de rendimiento y de soporte multilingüe más allá del inglés.

## Limitaciones y advertencias

- Modelo "uncensored" / "heretic": no aplica filtros de seguridad, por lo que puede generar contenido sensible, ofensivo o inapropiado. No apto para aplicaciones de cara al público sin moderación externa.
- Riesgo elevado de alucinación en tareas factuales: el fine-tune prioriza creatividad sobre precisión.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Longitud de contexto no documentada; no se recomienda asumir ventanas largas sin verificación empírica.
- Benchmarks inexistentes: imposible evaluar su calidad objetiva frente a alternativas.
- Licencia Apache 2.0 declarada, pero conviene verificar la licencia del modelo base Gemma 4 (Google) y las condiciones de uso comercial del fine-tune original de DavidAU.
- Las cuantizaciones IQ1/IQ2 degradan notablemente la calidad; para producción se recomienda IQ4_XS o superior.
- Modelo de nicho con muy pocas descargas (426) y un solo "like": ecosistema de soporte limitado.
- El repositorio de 50,2 GB incluye todas las variantes; descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio Hugging Face (esta cuantización): https://huggingface.co/mradermacher/gemma-4-E2B-it-The-DECKARD-Expresso-ONE-Universe-HERETIC-UNCENSORED-Thinking-i1-GGUF
- Modelo base (DavidAU): https://huggingface.co/DavidAU/gemma-4-E2B-it-The-DECKARD-Expresso-ONE-Universe-HERETIC-UNCENSORED-Thinking
- Cuantizaciones estáticas de mradermacher: https://huggingface.co/mradermacher/gemma-4-E2B-it-The-DECKARD-Expresso-ONE-Universe-HERETIC-UNCENSORED-Thinking-GGUF
- Página de descargas de mradermacher: https://hf.tst.eu/model#gemma-4-E2B-it-The-DECKARD-Expresso-ONE-Universe-HERETIC-UNCENSORED-Thinking-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
