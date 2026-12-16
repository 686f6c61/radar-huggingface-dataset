# GriMedya/Elif-Bilge-9B-v0.2.0

## Resumen

Elif-Bilge-9B-v0.2.0 es un modelo de lenguaje de 9.031.693.312 parámetros desarrollado por GriMedya, afinado a partir del modelo base BILGEM-AI/Bilge-9B-base. Está diseñado específicamente para conversación en turco: respuestas en turco claro, diálogo multi-turno y comunicación natural. Su arquitectura es de tipo transformer (la etiqueta del repositorio indica qwen3), con tokenizer propio que define BOS=0, EOS=1 y PAD=2, y se distribuye en safetensors (transformers) y en dos cuantizaciones GGUF (Q8_0 y Q4_K_M).

El modelo se presenta como un asistente conversacional con persona definida ("Elif Bilge"), orientado a mantener coherencia de identidad y disciplina de parada mediante el token `im_end`. La versión v0.2.0 se centra en turco estándar de Estambul y en una verificación ciega de 5.000 preguntas sobre estilo e higiene del lenguaje. Su relevancia radica en cubrir el nicho de modelos conversacionales en turco con licencia comunitaria propia (bilge-community-1.0) y despliegue local sencillo vía GGUF/Ollama.

El contexto de uso es claramente local y de investigación: el modelo no está orientado a tareas de razonamiento matemático o multilingüe, sino a diálogo en turco, con benchmarks publicados que muestran fortalezas en morfología turca (TurBLiMP 95,51 %) y debilidades marcadas en matemáticas (GSM8K 0,68 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta de familia: qwen3) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (~9,5 GB), GGUF Q4_K_M (~5,6 GB); pesos en bfloat16 en safetensors |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (licencia "other" en el Hub) |
| Formato de pesos | safetensors (transformers) y GGUF |
| Tamano del repositorio | 33,6 GB |
| Modelo base | BILGEM-AI/Bilge-9B-base |
| Tokenizer | BOS=0, EOS=1, PAD=2 (específico de v0.2.0) |
| Descargas / likes en el Hub | 166 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-13 / 2026-12-13 |

## Arquitectura y entrenamiento

La model card indica que el modelo se construye sobre BILGEM-AI/Bilge-9B-base y que la familia arquitectónica es qwen3, lo que apunta a un transformer decoder-only con atención estándar. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF, DPO o SFT. Tampoco se especifica la longitud de contexto ni el tamaño del vocabulario.

Sí se documenta el proceso de desarrollo por versiones: v0.1.0 estableció el esqueleto de diálogo en turco y la consistencia de identidad; v0.2.0 añadió turco estándar de Estambul, disciplina de parada con el token de fin de turno y una verificación ciega de 5.000 preguntas; v0.3.0 (planificada) ampliará conocimiento, lógica y consistencia multi-turno; v0.4.0 (planificada) añadirá resolución de problemas numéricos y adherencia formal a instrucciones; v0.5.0+ cubrirá capas de especialización avanzada.

La innovación técnica destacable es la validación ciega de estilo e higiene sobre 5.000 preguntas: 0/5.000 fugas de palabras o marcas extranjeras, 0,02 % de bucles de convergencia (1/5.000, cuatro veces menos que modelos de referencia de la comparativa) y una longitud media de respuesta de 188,5 caracteres, dentro del rango humano de 180-255 caracteres. También se documenta la disciplina de finalización de frase y parada con el token de fin de turno.

## Capacidades

- Generación de texto conversacional en turco con respuestas naturales y claras.
- Diálogo multi-turno: uso del contexto previo y respuesta a preguntas de seguimiento.
- Ajuste del nivel de detalle: respuestas breves o explicaciones desarrolladas según la petición.
- Reconocimiento de incertidumbre: señala ambigüedad, pide aclaraciones y evita presentar información no verificada como definitiva.
- Persona consistente ("Elif Bilge") con límites de seguridad, privacidad personal y comunicación respetuosa.
- Comprensión lectora en turco y tareas de inferencia sobre el idioma turco (medidas en Belebele-TR, XCOPA-TR, XNLI-TR).
- Conocimiento cultural y de materias en turco a nivel básico (INCLUDE-TR, TurkishMMLU por asignaturas).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad matemática multilingüe muy limitada (GSM8K 0,68 %), explícitamente fuera del alcance de v0.2.0.

## Casos de uso

- Asistente conversacional local en turco: el modelo puede mantener diálogos multi-turno con contexto previo, por lo que encaja en aplicaciones de chat de escritorio o móvil ejecutadas con Ollama o llama.cpp mediante los GGUF Q8_0/Q4_K_M.
- Atención al cliente en turco: con una persona estable y disciplina de parada, puede gestionar conversaciones de soporte de varios turnos en sectores donde el turco es el idioma principal, siempre con revisión humana en decisiones sensibles.
- Prototipado de chatbots con identidad definida: la model card documenta consistencia de persona y control de fugas de idioma extranjero (0/5.000), útil para productos de marca que requieren un tono concreto en turco.
- Evaluación de modelos turcos: sirve como referencia para investigar morfología y comprensión del turco, dado que publica resultados en TurBLiMP, Belebele-TR, XCOPA-TR e INCLUDE-TR medidos con lm-evaluation-harness.
- Generación de respuestas educativas en turco: puede explicar conceptos y pedir aclaraciones cuando la pregunta es ambigua, adecuado para asistentes de estudio con supervisión docente.
- Despliegue en entornos con recursos limitados: la cuantización Q4_K_M (~5,6 GB) permite ejecución en GPU de consumo y en CPU con llama.cpp u Ollama, lo que facilita demos y pruebas sin infraestructura de servidor.
- Filtrado y normalización de texto turco en pipelines: su buen resultado en TurBLiMP (95,51 %) sugiere utilidad para tareas de corrección morfológica y generación de texto bien formado en turco.

## Benchmarks y rendimiento

Resultados 0-shot publicados en la model card, medidos con EleutherAI lm-evaluation-harness:

| Benchmark | 0-shot | Nota |
|---|---:|---|
| TurBLiMP | 95,51 % | Formas irregulares 100,00 %; marcadores 100,00 %; sufijos colgantes 100,00 % |
| Belebele-TR | 70,56 % | Comprensión lectora en turco |
| XCOPA-TR | 68,00 % | Sentido común e inferencia causal |
| INCLUDE-TR | 53,28 % | Contexto cultural/inclusión; Empresa 58,43 %; Ciencias Sociales 54,05 %; Ciencias 54,00 % |
| TurkishMMLU — Filosofía | 62,00 % | Muestra por asignatura |
| TurkishMMLU — Cultura y Ética Religiosa | 54,00 % | Muestra por asignatura |
| TurkishMMLU — Geografía | 49,00 % | Muestra por asignatura |
| TurkishMMLU — Historia | 42,00 % | Muestra por asignatura |
| TurkishMMLU — Lengua y Literatura Turca | 39,00 % | `acc_norm` |
| TurkishMMLU — Física/Biología/Matemáticas/Química | 33,00-37,00 % | Línea base de v0.2.0 |
| XNLI-TR | 42,41 % | Inferencia de lenguaje natural |
| GSM8K | 0,68 % | Matemáticas verbales 0-shot en inglés; `flexible-extract` |
| IFEval | Instrucción: laxo 36,09 %, estricto 33,24 %; prompt: laxo 25,59 %, estricto 21,48 % | Seguimiento formal de instrucciones 0-shot |

Verificación ciega de estilo e higiene sobre 5.000 preguntas en turco:

| Indicador | Resultado | Comentario |
|---|---:|---|
| Fugas de palabras/marcas extranjeras | 0 / 5.000 | Sin fugas detectadas |
| Bucles de convergencia/conversación | 0,02 % (1 / 5.000) | Cuatro veces menos que modelos de referencia de la comparativa |
| Longitud media de respuesta | 188,5 caracteres | Dentro del rango humano de 180-255 caracteres |
| Finalización de frase y disciplina de parada | Documentado en la model card | Uso del token de fin de turno |

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, aproximadamente 18-20 GB para los 9.031.693.312 parámetros más overhead de activaciones; en GGUF Q8_0 (~9,5 GB) se requiere alrededor de 10-11 GB de VRAM; en Q4_K_M (~5,6 GB) alrededor de 6-7 GB.
- GPU recomendadas: A100 40 GB o H100 para bfloat16 sin cuantizar; RTX 4090 (24 GB) para bfloat16 o Q8_0; RTX 3090/4080 (16-24 GB) para Q8_0; GPUs de 8 GB para Q4_K_M.
- Cabe en GPU de consumo: sí, con Q4_K_M en GPUs de 8 GB y con Q8_0 en GPUs de 12 GB o superiores. El repositorio ocupa 33,6 GB en total, por lo que conviene descargar solo el archivo GGUF necesario.
- Opciones de despliegue: transformers (>=5) con torch y accelerate; llama.cpp y Ollama mediante `ollama run hf.co/GriMedya/Elif-Bilge-9B-v0.2.0:Q8_0` o `:Q4_K_M`; la etiqueta del Hub incluye text-generation-inference y endpoints_compatible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La model card menciona una "comparativa de modelos de referencia de chat" para el indicador de bucles de convergencia (0,02 % frente a 4× ese valor), pero no identifica los modelos concretos ni publica sus cifras. No se dispone de datos suficientes para una comparativa nominal.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Elif-Bilge-9B-v0.2.0 | 9,03 B | No disponible | TurBLiMP 95,51 %; Belebele-TR 70,56 %; GSM8K 0,68 % | bilge-community-1.0 | Hugging Face (safetensors + GGUF) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; la model card solo indica que el rendimiento en turco varía según la tarea y el tipo de prompt.
- Riesgo de alucinación: el modelo declara evitar presentar información no verificada como definitiva, pero no hay evaluación de factualidad publicada; los resultados bajos en XNLI-TR (42,41 %) e INCLUDE-TR (53,28 %) sugieren cautela en tareas de inferencia y conocimiento cultural.
- Limitaciones de contexto o idioma: solo turco; no se especifica la longitud de contexto. El GSM8K de 0,68 % refleja que el razonamiento matemático en inglés está fuera del alcance de v0.2.0 y se pospone a v0.4.0+.
- Restricciones de licencia: bilge-community-1.0 (licencia "other" en el Hub, enlace a bilge.gov.tr/license); no se detallan en la información disponible las condiciones de uso comercial, por lo que deben consultarse antes de producción.
- Caveats para producción: la propia model card advierte de que no debe usarse en salud, derecho, seguridad u otras decisiones de alto impacto sin evaluación experta y verificación independiente. La correspondencia numérica BOS/EOS/PAD (0/1/2) es específica de v0.2.0 y debe verificarse en cada tokenizer de versiones posteriores. La arquitectura, el tamaño del tokenizer y la longitud de contexto deben confirmarse en la configuración del archivo del modelo.
- Madurez: el modelo está en desarrollo iterativo (v0.2.0 de una hoja de ruta hasta v0.5.0+), con 166 descargas y 0 likes en el Hub, lo que indica adopción muy limitada y ausencia de validación externa significativa.

## Enlaces

- Hugging Face: https://huggingface.co/GriMedya/Elif-Bilge-9B-v0.2.0
- Licencia: https://bilge.gov.tr/license
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- GGUF y cuantizaciones: https://huggingface.co/GriMedya/Elif-Bilge-9B-v0.2.0 (mismo repositorio)
- Ollama: `ollama run hf.co/GriMedya/Elif-Bilge-9B-v0.2.0:Q8_0` y `ollama run hf.co/GriMedya/Elif-Bilge-9B-v0.2.0:Q4_K_M`
