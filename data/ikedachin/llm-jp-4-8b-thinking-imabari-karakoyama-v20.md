# ikedachin/llm-jp-4-8b-thinking-imabari-karakoyama-v20

## Resumen

Karakoyama v20 (唐子山 v20) es un modelo de lenguaje conversacional en japonés desarrollado por el usuario independiente ikedachin, publicado en Hugging Face bajo el identificador `ikedachin/llm-jp-4-8b-thinking-imabari-karakoyama-v20`. Se construye mediante ajuste fino supervisado de todos los parámetros (full-parameter SFT, sin LoRA ni PEFT) sobre el modelo base `ikedachin/llm-jp-4-8b-base_cpt_v3`, que a su vez deriva de la familia LLM-jp-4 de 8B parámetros. El nombre proviene del monte Karako (唐子山), situado en la ciudad de Imabari, prefectura de Ehime, Japón.

El modelo resuelve un problema muy específico: generar diálogo y razonamiento tanto en japonés estándar como en el dialecto de Imabari, con control explícito del nivel de esfuerzo de razonamiento (low/medium/high). Para ello emplea una plantilla de chat personalizada con cuatro canales (`analysis_imabari`, `final_imabari`, `analysis`, `final`), de modo que el razonamiento interno y la respuesta final pueden emitirse en dialecto o en japonés estándar de forma independiente.

Es relevante ahora por su enfoque poco habitual: un modelo de 8,59 mil millones de parámetros con especialización dialectal regional, etiquetas de razonamiento y un mecanismo de "reasoning effort" condicionado por prompt, entrenado con datos sintéticos de QA generados a partir de Wikipedia y con el conjunto de seguridad AnswerCarefully de LLM-jp. Su licencia CC BY-SA 4.0 permite uso comercial con atribución y compartir igual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia LLM-jp-4, según tag `llama` en Hugging Face) |
| Parámetros totales | 8.590.200.832 (8,59 B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantización | No disponible en la model card; pesos publicados en bf16 (repo de 17,2 GB) |
| Idiomas soportados | Japonés (`ja`), en variante estándar y dialecto de Imabari |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso de 8,59 B de parámetros, heredado del modelo base `ikedachin/llm-jp-4-8b-base_cpt_v3` y, por tanto, de la familia LLM-jp-4. El entrenamiento consistió en un ajuste fino supervisado de todos los parámetros en precisión BF16, con longitud máxima de secuencia de 8192 tokens, learning rate de 5e-5, una sola época, optimizador AdamW con scheduler coseno, warmup del 5 % de los pasos, acumulación de gradiente de 16, gradient checkpointing activado y semilla 42. Se aplicó pérdida únicamente sobre los tokens del asistente (assistant-only loss), tratando los turnos de sistema y usuario como contexto.

Los datos de entrenamiento son cuatro conjuntos de QA sintético generados por el propio autor (Imabari Wiki QA v4, Standard Japanese Wiki QA v4, Imabari Wiki QA v5 Difficult y Standard Japanese Wiki QA v5 Difficult), todos ellos con anotaciones de esfuerzo de razonamiento, más el conjunto de seguridad e instrucciones en japonés AnswerCarefully de LLM-jp en sus configuraciones v3.0, borderline-v1.0, v2.2, v2.0 y v1.0, usando el split dev para entrenamiento y test para validación. La innovación técnica principal es la plantilla de chat personalizada con canales separados para razonamiento y respuesta final, y el condicionamiento mediante el argumento `reasoning_effort` (low/medium/high), que actúa como señal de prompt y no garantiza longitud ni corrección de la salida.

## Capacidades

- Generación de texto conversacional multi-turno en japonés estándar.
- Generación de texto y razonamiento en dialecto de Imabari (prefectura de Ehime).
- Razonamiento explícito con separación entre canal de análisis y canal de respuesta final.
- Control del nivel de esfuerzo de razonamiento mediante `reasoning_effort`: `low`, `medium` o `high`.
- Cuatro canales de chat combinables: `analysis_imabari`, `final_imabari`, `analysis` y `final`, más un canal `commentary`.
- Respuesta a preguntas de conocimiento general derivadas de Wikipedia en japonés.
- Manejo de preguntas de dificultad elevada (datasets v5 Difficult).
- Alineamiento de seguridad e instrucciones en japonés gracias al entrenamiento con AnswerCarefully.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Asistente conversacional dialectal para turismo local: el modelo puede atender consultas sobre Imabari y la prefectura de Ehime respondiendo en dialecto de Imabari mediante los canales `analysis_imabari` y `final_imabari`, lo que resulta adecuado para oficinas de turismo o aplicaciones de guía local que buscan cercanía lingüística.
- Chatbot de atención ciudadana bilingüe dialecto/estándar: con la misma instancia se puede servir a usuarios que prefieren japonés estándar y a usuarios mayores habituados al dialecto, seleccionando el par de canales en tiempo de inferencia sin recargar el modelo.
- Generación de material divulgativo sobre patrimonio local: a partir de preguntas sobre Wikipedia en japonés, el modelo produce explicaciones con razonamiento intermedio visible (canal `analysis`) que un editor humano puede revisar antes de publicar.
- Prototipado de razonamiento con presupuesto controlado: el parámetro `reasoning_effort` permite comparar en un mismo modelo el coste y la calidad de cadenas de razonamiento cortas, medias y largas, útil en experimentos de investigación sobre eficiencia de razonamiento.
- Filtrado y revisión de seguridad en japonés: al haber sido entrenado con AnswerCarefully, puede emplearse como primer filtro conversacional en aplicaciones japonesas que necesitan respuestas prudentes ante peticiones borderline, siempre con revisión humana posterior.
- Investigación en dialectología computacional: los cuatro canales y los datasets de QA dialectal permiten estudiar la transferencia entre japonés estándar y dialecto de Imabari, por ejemplo midiendo la coherencia entre el razonamiento y la respuesta final en cada variedad.
- Generación de datos sintéticos de QA dialectal: el modelo puede producir pares pregunta-respuesta en dialecto para ampliar corpus de entrenamiento de otros sistemas, dado su ajuste específico sobre los datasets Wiki QA del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 17-18 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 24 GB para secuencias moderadas y 40-80 GB para aprovechar los 8192 tokens de contexto.
- GPU profesionales recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para inferencia cómoda con contexto largo.
- GPU de consumo: una RTX 4090 (24 GB) puede alojar los pesos en bf16 con margen ajustado; una RTX 3090 (24 GB) queda al límite. Para GPUs de 16 GB o menos sería necesaria cuantización a 8 o 4 bits, no publicada oficialmente por el autor.
- Opciones de despliegue: transformers (ejemplo oficial de la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y previsiblemente vLLM o llama.cpp tras conversión propia, aunque el autor solo documenta transformers.
- Latencia y throughput: no disponibles.
- Nota: la plantilla de chat personalizada y los tokens especiales (`<|start|>`, `<|end|>`, `<|message|>`, `<|channel|>`) obligan a usar el tokenizer del propio modelo; motores que no respeten esa plantilla pueden degradar la calidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Especialización |
|---|---|---|---|---|---|
| Karakoyama v20 (este modelo) | 8,59 B | 8192 | Japonés (estándar e Imabari) | CC BY-SA 4.0 | Dialecto regional y reasoning effort |
| LLM-jp-4 8B (familia base) | ~8 B | No disponible en esta ficha | Japonés e inglés | No disponible en esta ficha | Modelo generalista japonés |
| Modelos japoneses de 7-8 B de código abierto (por ejemplo, variantes de Swallow o Sarashina) | ~7-8 B | Variable según versión | Japonés | Variable según versión | Modelo generalista japonés |

La comparación cuantitativa de rendimiento no está disponible: el autor no publica benchmarks frente a LLM-jp-4 8B ni frente a otros modelos japoneses de tamaño similar, por lo que no es posible establecer una comparativa de calidad objetiva.

## Limitaciones y advertencias

- El condicionamiento por `reasoning_effort` es solo una señal de prompt: no garantiza la longitud, la corrección ni el cumplimiento del formato de salida.
- El argumento `valid_channels` no restringe estrictamente la generación; el modelo puede emitir contenido fuera de los canales declarados.
- Riesgo de alucinación en preguntas de conocimiento general, ya que los datos de entrenamiento son QA sintético derivado de Wikipedia y el modelo no dispone de verificación factual.
- Cobertura lingüística limitada al japonés; no se documenta rendimiento en castellano ni en otras lenguas.
- Especialización dialectal acotada al dialecto de Imabari; la calidad en otros dialectos japoneses no está evaluada.
- Ventana de contexto efectiva de 8192 tokens en entrenamiento; no se documenta extrapolación a contextos mayores.
- Licencia CC BY-SA 4.0: permite uso comercial con atribución, pero impone compartir igual las obras derivadas, lo que puede condicionar su integración en productos propietarios.
- La model card advierte de que algunos embeddings de tokens especiales requieren inicialización específica; ignorar el tokenizer oficial o los tokens especiales puede producir salidas corruptas.
- No hay benchmarks publicados ni evaluación independiente, y el modelo acumula muy pocas descargas y ningún "like" en Hugging Face, lo que indica escasa validación por la comunidad.
- El modelo base es a su vez un ajuste continuado del autor (`llm-jp-4-8b-base_cpt_v3`), por lo que hereda las limitaciones y sesgos de la familia LLM-jp-4 y de los datos de preentrenamiento originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikedachin/llm-jp-4-8b-thinking-imabari-karakoyama-v20
- Modelo base: https://huggingface.co/ikedachin/llm-jp-4-8b-base_cpt_v3
- Dataset Imabari Wiki QA v4: https://huggingface.co/datasets/ikedachin/imabari_wiki_qa_v4_reasoning_effort_llmjp4
- Dataset Standard Japanese Wiki QA v4: https://huggingface.co/datasets/ikedachin/std_lang_wiki_qa_v4_validated_w_reasoning_effort_llmjp4
- Dataset Imabari Wiki QA v5 Difficult: https://huggingface.co/datasets/ikedachin/imabari_wiki_qa_v5_difficult_reasoning_effort_llmjp4
- Dataset Standard Japanese Wiki QA v5 Difficult: https://huggingface.co/datasets/ikedachin/std_lang_wiki_qa_v5_difficult_reasoning_effort_llmjp4
- Dataset AnswerCarefully (LLM-jp): https://huggingface.co/datasets/llm-jp/AnswerCarefully
