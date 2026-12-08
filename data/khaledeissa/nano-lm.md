# khaledeissa/nano-lm

## Resumen

nano-lm es un modelo de lenguaje de aproximadamente 100 millones de parámetros, de tipo decoder-only, desarrollado por el usuario khaledeissa. Está diseñado como un modelo pequeño de propósito experimental que incorpora formato de chat, trazas de razonamiento opcionales y llamadas estructuradas a herramientas (tool calling). Se distribuye junto con su tokenizer y un paquete Python propio, `nano-lm`, que incluye un runtime de agente para ejecutar las llamadas a herramientas.

El modelo resuelve el problema de disponer de un banco de pruebas compacto y reproducible para experimentar con inferencia de bajo coste, caché de prefijos, generación en streaming y flujos de agente con herramientas estructuradas. Con 100,1M de parámetros, 12 capas, dimensión oculta de 768 y una ventana de contexto de 2.048 tokens, está pensado para ejecutarse en hardware modesto: su entrenamiento se completó en 2 GPUs NVIDIA T4.

Su relevancia actual radica en que cubre el nicho de modelos pequeños con soporte nativo de tool calling y formato de razonamiento, algo poco frecuente en esta escala. No obstante, es un modelo de investigación con rendimiento limitado en tareas de razonamiento aritmético y cambios de tema multi-turno, y no debe usarse como fuente fiable de hechos. La licencia es Apache-2.0 y los pesos se distribuyen en safetensors (FP16 para el checkpoint de SFT).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal con GQA, RoPE, RMSNorm con QK normalization y SwiGLU |
| Parametros totales | 100,1M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (el checkpoint publicado es FP16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint `sft/model_fp16.safetensors`) |
| Capas | 12 |
| Dimension oculta | 768 |
| Cabezas de atencion | 12 query heads, 4 key/value heads (GQA) |
| Dimension de feed-forward | 2.048 (SwiGLU) |
| Tokenizer | BPE byte-level de 32k, entrenado para este modelo |
| Formato de chat | ChatML con roles y tokens de control |
| Hardware de entrenamiento | 2 × NVIDIA T4 |

## Arquitectura y entrenamiento

nano-lm es un transformer decoder-only causal de 12 capas y 768 dimensiones ocultas. Emplea grouped-query attention con 12 cabezas de consulta y 4 cabezas de clave/valor, codificación posicional RoPE, normalización RMSNorm con QK normalization y una red feed-forward SwiGLU de dimensión 2.048. El tokenizer es un BPE byte-level de 32k entrenado específicamente para el modelo, y el formato de chat sigue el estilo ChatML con roles y tokens de control.

El entrenamiento se completó en dos etapas sobre 2 GPUs NVIDIA T4. La preetrenamiento consumió 300M tokens en 2.288 pasos, con pérdida final de entrenamiento de 3,3312 y pérdida de validación de 3,2419 en el paso 2.250. Los datos de preentrenamiento provienen de configuraciones seleccionadas de SmolLM-Corpus (FineWeb-Edu-dedup y Cosmopedia-v2) y FineMath (FineMath-4+). El ajuste supervisado (SFT) se extendió 3 épocas sobre 221.234 muestras en 20.739 pasos, con pérdida final de entrenamiento de 0,6128 y de validación de 0,6421 en el paso 20.500; la pérdida de SFT se calcula solo sobre los targets del asistente, por lo que no es directamente comparable con la de preentrenamiento. El conjunto de SFT combinó SmolTalk, MetaMathQA, el split de entrenamiento de GSM8K y ejemplos generados para preguntas de conocimiento, respuestas fundamentadas, comportamiento de rechazo/incertidumbre, conversaciones multi-turno, razonamiento y uso de herramientas. No se documenta en la información disponible el uso de RLHF o DPO.

## Capacidades

- Generación de texto causal en inglés con formato de chat ChatML.
- Trazas de razonamiento opcionales en las respuestas (etiquetas think).
- Llamadas estructuradas a herramientas (tool calling) ejecutadas por la aplicación anfitriona mediante herramientas registradas explícitamente; el modelo no accede a servicios externos.
- Bucle de agente multi-paso en el runtime `nano-lm`.
- Caché KV, caché de prefijos de prompt y generación en streaming.
- Comportamiento de rechazo e incertidumbre ante preguntas sin respuesta fiable.
- Memoria conversacional multi-turno (con debilidades en cambios de tema).
- Razonamiento paso a paso y respuesta a preguntas de conocimiento y fundamentadas.
- No dispone de visión, audio ni acceso web en vivo.

## Casos de uso

- Experimentación con tool calling en local: el modelo emite solicitudes estructuradas de herramientas que la aplicación ejecuta a través de un registro explícito, lo que permite probar pipelines de agente sin depender de APIs externas.
- Evaluación de runtimes de inferencia: gracias a la caché KV y a la caché de prefijos de prompt, sirve para medir el impacto de estas técnicas en latencia y throughput en hardware de gama baja.
- Prototipado de asistentes conversacionales multi-turno: su formato ChatML y su memoria conversacional (95,2% de acierto exacto en la categoría multi_turn_memory de la suite propia) permiten validar flujos de diálogo antes de escalar a modelos mayores.
- Investigación sobre comportamiento de rechazo e incertidumbre: la categoría honesty_idk de su evaluación propia alcanza el 100% de acierto exacto, lo que lo hace útil para estudiar cómo un modelo pequeño gestiona preguntas sin respuesta.
- Docencia y formación: con 100,1M de parámetros y entrenamiento reproducible en 2 T4, es adecuado para ilustrar el ciclo completo de preentrenamiento, SFT y evaluación en un curso práctico.
- Pruebas de integración en CI/CD de pipelines de agentes: su pequeño tamaño permite ejecutarlo en runners con GPU modesta para validar el cableado de herramientas y el parseo de llamadas estructuradas.
- Generación de texto de bajo coste en entornos con recursos limitados: al caber en GPUs de consumo, puede desplegarse para tareas de generación no críticas donde la verificación humana esté prevista.

## Benchmarks y rendimiento

La model card reporta una suite de evaluación propia generada por el proyecto (570 casos con formulaciones y nombres reservados), no un benchmark público estandarizado. "Apropiado" significa en tema y en la forma de respuesta esperada; "exactamente correcto" comprueba la respuesta o los argumentos de herramienta esperados.

| Categoria | Casos | Apropiado | Exactamente correcto |
|---|---:|---:|---:|
| chat_and_safety | 15 | 100,0% | 100,0% |
| exact_tasks | 45 | 82,2% | 60,0% |
| grounded_qa | 39 | 94,9% | 71,8% |
| honesty_idk | 14 | 100,0% | 100,0% |
| knowledge_qa | 104 | 89,4% | 74,0% |
| multi_turn_memory | 21 | 95,2% | 95,2% |
| multi_turn_switch | 32 | 56,2% | 46,9% |
| reasoning_steps | 120 | 95,8% | 84,2% |
| tool_judgement | 24 | 83,3% | 83,3% |
| tool_multi_step | 19 | 63,2% | 15,8% |
| tool_use | 107 | 93,5% | 84,1% |
| yes_no_and_logic | 30 | 63,3% | 63,3% |
| **Global** | **570** | **87,7%** | **75,3%** |

En GSM8K, la ejecución de evaluación actual reportó un 5,0% de acierto sobre los primeros 100 ejemplos del split de test. El propio autor advierte que es preliminar y no debe interpretarse como puntuación de benchmark: el script de evaluación solo reconoce una respuesta numérica cuando la salida contiene la frase literal `answer is`, lo que puede omitir respuestas correctas con otro formato. No se han publicado resultados de benchmarks públicos adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 0,2 GB solo para pesos (100,1M parámetros × 2 bytes), más el overhead de caché KV y del runtime; en la práctica, unos pocos cientos de MB.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso GPUs con 4-6 GB de VRAM.
- GPU de datacenter (A100, H100) innecesarias para inferencia; el modelo se entrenó en 2 × NVIDIA T4.
- Despliegue mediante el paquete Python `nano-lm` y su runtime de agente, que incluye caché KV, caché de prefijos y streaming. Los checkpoints usan la arquitectura y el loader propios de `nano-lm`, no son un `AutoModelForCausalLM` de Transformers, por lo que no se pueden cargar directamente con vLLM, llama.cpp, Ollama o TGI sin conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| nano-lm | 100,1M | 2.048 | Apache-2.0 | Tool calling y trazas de razonamiento nativos; runtime propio no compatible con Transformers |
| SmolLM-135M | 135M | 2.048 | Apache-2.0 | Modelo pequeño de referencia de HuggingFaceTB; sin tool calling nativo documentado |
| Qwen2.5-0.5B | 494M | 32.768 | Apache-2.0 | Mayor escala y contexto; soporte de tool calling en versiones Instruct |

La comparación con SmolLM-135M y Qwen2.5-0.5B se ofrece como referencia de categoría (modelos pequeños de menos de 1B parámetros); no se dispone en la información proporcionada de resultados de benchmarks comunes que permitan una comparación numérica directa. No disponible para el resto de alternativas.

## Limitaciones y advertencias

- Puede generar respuestas incorrectas, incompletas, repetitivas o fuera de tema.
- La aritmética y el razonamiento multi-paso son poco fiables; hay que verificar las salidas importantes. El 5,0% en GSM8K, aunque preliminar y con un script de puntuación limitado, refleja esta debilidad.
- Los cambios de tema multi-turno y las solicitudes complejas de herramientas son puntos débiles según la evaluación del propio proyecto (multi_turn_switch: 46,9% exacto; tool_multi_step: 15,8% exacto).
- Las llamadas a herramientas son solicitudes estructuradas que solo se ejecutan si la aplicación suministra y permite las herramientas correspondientes; el modelo no tiene acceso web en vivo.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Los checkpoints usan la arquitectura y el loader propios de `nano-lm`; no son intercambiables con Transformers, lo que limita el ecosistema de despliegue.
- El repositorio es privado: es necesario autenticarse con una cuenta con acceso antes de descargar los pesos.
- La evaluación reportada es una suite propia del proyecto, no un benchmark público estandarizado, y los recuentos por categoría son pequeños, por lo que los porcentajes deben tratarse como aproximados.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse los términos y atribuciones de los datasets upstream (SmolLM-Corpus, FineMath, SmolTalk, MetaMathQA, GSM8K).
- No usar como fuente fiable de hechos ni para decisiones de alto riesgo sin verificación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khaledeissa/nano-lm
- Repositorio fuente: https://github.com/khaleddeissa/nano-lm
- Documentación de evaluación (calidad de respuesta): https://github.com/khaleddeissa/nano-lm/blob/main/docs/15_answer_quality.md
- Dataset SmolLM-Corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset MetaMathQA: https://huggingface.co/datasets/meta-math/MetaMathQA
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
