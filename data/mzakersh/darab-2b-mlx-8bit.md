# mzakersh/Darab-2B-MLX-8bit

## Resumen

Darab 2B MLX 8-bit es una versión cuantizada del modelo Darab 2B, desarrollado por Neural Intelligence Labs (publicado en Hugging Face bajo el usuario mzakersh) a partir de Gemma 2 2B IT mediante ajuste fino de todos los pesos. El modelo está especializado en responder preguntas en persa sobre tablas financieras y pasajes de informes económicos proporcionados en el propio prompt, una tarea conocida como financial table question answering. Esta variante concreta aplica cuantización afín de 8 bits con grupos de 64 mediante la librería MLX, pensada para inferencia local en equipos con Apple Silicon.

El modelo resuelve un nicho muy concreto: la extracción y el razonamiento numérico sobre evidencia financiera estructurada (tablas y texto de informes) en lengua persa, con soporte también de inglés. No es un modelo de propósito general, sino una especialización vertical derivada de la arquitectura Gemma 2, con 2.614.341.888 parámetros totales y un formato de entrenamiento limitado a 1.024 tokens de contexto.

Su relevancia actual es doble: por un lado, demuestra que es posible adaptar un modelo pequeño de 2B a un dominio financiero en un idioma de bajos recursos como el persa; por otro, la versión MLX 8-bit reduce el peso de los ficheros de 5,23 GB a 2,78 GB (un 46,87 % menos) manteniendo resultados idénticos al checkpoint completo en la evaluación publicada, lo que facilita su despliegue en portátiles y equipos de sobremesa con chip Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2 2B IT, ajustado con todos los pesos) |
| Parametros totales | 2.614.341.888 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens (formato de entrenamiento; no se documenta ventana mayor) |
| Tipos de cuantizacion | Afín de 8 bits con grupos de 64 (MLX); existe checkpoint completo sin cuantizar |
| Idiomas soportados | Persa (fa) e inglés (en) |
| Licencia | Gemma (Gemma Terms of Use y Prohibited Use Policy) |
| Formato de pesos | Safetensors en formato MLX (repo de 2,8 GB) |

## Arquitectura y entrenamiento

La base es Gemma 2 2B IT, un transformer decoder-only denso con atención por ventanas deslizantes e intercaladas, del que se conservan tokenizador y plantilla de chat sin modificaciones. El ajuste fino se realizó sobre todos los pesos (full-weight fine-tuning) partiendo del checkpoint instructivo, utilizando el dataset FinQA y el conjunto Persian TAT-QA (publicado por el propio autor en Hugging Face). El objetivo declarado es que el modelo responda preguntas en persa sobre tablas y pasajes de informes financieros incluidos en el prompt, no que recupere conocimiento financiero de sus pesos.

La innovación técnica de esta ficha concreta es la cuantización: cuantización afín de 8 bits con grupos de 64 aplicada con MLX. Según la model card, los 105 tensores no cuantizados (incluidos los pesos de normalización en FP32) se preservan byte a byte, y el tokenizador y la plantilla de chat son idénticos al checkpoint completo. La evaluación se realizó con MLX 0.32.5 y MLX-LM 0.32.2, aplicando la política de normalización de Unsloth Studio que convierte las salidas de normalización FP32 al dtype de activación; para reproducirla con Unsloth Zoo instalado hay que llamar a `set_mlx_norm_output_cast_to_input_dtype(True, model)` antes de generar. No se documentan detalles sobre volumen de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en persa e inglés, con plantilla de chat compatible con el checkpoint original.
- Respuesta a preguntas sobre tablas financieras y pasajes de informes económicos incluidos en el prompt (financial table QA).
- Razonamiento numérico básico: operaciones aritméticas sencillas, cálculo de porcentajes y diferencias sobre datos tabulares, aunque con limitaciones importantes (ver benchmarks).
- Extracción de spans: localización de respuestas literales dentro de la evidencia proporcionada (single span y multiple spans).
- Conteo de elementos en tablas, con rendimiento muy bajo según la evaluación publicada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de la aritmética directa.
- No se documenta modo thinking, visión ni audio.
- Capacidades multilingües limitadas a persa e inglés.

## Casos de uso

- Consulta de informes financieros en persa: un analista introduce una tabla de resultados trimestrales y pregunta por la variación porcentual de ingresos entre dos ejercicios; el modelo devuelve la respuesta numérica con la escala solicitada, siempre que la evidencia quepa en 1.024 tokens.
- Extracción de datos de estados contables: dado un fragmento de balance y una pregunta concreta ("¿cuál fue el beneficio neto en 2023?"), el modelo localiza el span correspondiente en la tabla o el texto adjunto.
- Asistente de escritorio para analistas en Apple Silicon: al ejecutarse con MLX sobre un Mac, permite consultas locales sin enviar datos financieros sensibles a la nube, con una asignación pico de memoria de 3,70 GB.
- Prototipado de pipelines de QA financiero: sirve como modelo base para validar arquitecturas de extracción y razonamiento numérico antes de escalar a modelos mayores, gracias a su bajo coste de inferencia.
- Educación y formación financiera en persa: responder preguntas sobre ejemplos de informes y tablas incluidas en materiales didácticos, con la limitación de que el modelo no aporta conocimiento externo.
- Investigación sobre cuantización: comparar el comportamiento de la versión 8-bit MLX frente al checkpoint completo en tareas de razonamiento numérico, ya que la model card publica una evaluación pareada sobre 96 preguntas.
- Automatización de resúmenes de tablas: generar respuestas textuales breves a partir de tablas de resultados, útil para preprocesar informes antes de un análisis humano.

## Benchmarks y rendimiento

La model card publica una evaluación held-out sobre 96 traducciones al persa de preguntas del split de test oficial de TAT-QA, con la evidencia original en inglés y decodificación greedy idéntica para ambas versiones. La muestra incluye 48 preguntas aritméticas y excluye contextos demasiado largos para el formato de 1.024 tokens.

| Evaluación estricta | Pesos completos | 8-bit MLX |
|---|---:|---:|
| Todas las preguntas | 25/96 | 25/96 |
| Aritmética, porcentaje | 2/24 | 2/24 |
| Aritmética, otras | 4/24 | 4/24 |
| Span único | 15/24 | 15/24 |
| Múltiples spans | 4/16 | 4/16 |
| Conteo | 0/8 | 0/8 |

Ambas versiones acertaron las mismas 25 respuestas y produjeron texto idéntico en 80 de 96 preguntas tras recortar espacios. Excluyendo dos etiquetas de origen que confunden puntos porcentuales con cambio porcentual relativo, el resultado queda en 25/94 para cada versión. En una única ejecución en un Mac, la generación de las 96 peticiones tardó 89,51 segundos con pesos 8-bit y 150,51 segundos con pesos completos, con una asignación pico de MLX de 3,70 GB y 5,97 GB respectivamente (batch size 1, límite de 128 tokens de salida, prompts de hasta 899 tokens). No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: la model card reporta una asignación pico de MLX de 3,70 GB para la versión 8-bit en inferencia con batch size 1 y prompts de hasta 899 tokens; el repo ocupa 2,8 GB en disco.
- GPU recomendadas: el formato MLX está diseñado para Apple Silicon (chips M1, M2, M3, M4 y variantes Pro, Max y Ultra). No es un formato pensado para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada de 8 GB o superior; en el ecosistema NVIDIA habría que convertir los pesos a otro formato, lo que no se documenta en la información disponible.
- Opciones de despliegue: MLX-LM (`mlx_lm.load` y `mlx_lm.generate`), con la política de normalización de Unsloth Zoo opcional para reproducir la evaluación. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 89,51 segundos para 96 peticiones con 8-bit (aproximadamente 0,93 segundos por petición) y 150,51 segundos con pesos completos (aproximadamente 1,57 segundos por petición), en una única ejecución en un Mac no especificado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| Darab 2B MLX 8-bit | 2,61 B | 1.024 tokens | QA financiero en persa | Gemma | MLX safetensors 8-bit |
| Darab 2B (completo) | 2,61 B | 1.024 tokens | QA financiero en persa | Gemma | Safetensors sin cuantizar |
| Gemma 2 2B IT | 2,61 B | 8.192 tokens (modelo base) | Propósito general, instrucciones | Gemma | Safetensors, GGUF, MLX |
| FinQA / TAT-QA baselines | No disponible | No disponible | QA sobre tablas financieras en inglés | No disponible | No disponible |

La comparación más directa es con el checkpoint completo del que deriva: misma arquitectura, mismos parámetros y mismos resultados en la evaluación publicada, pero con un 46,87 % menos de peso en disco y menor uso de memoria. Frente a Gemma 2 2B IT, el modelo pierde generalidad y ventana de contexto a cambio de especialización en persa financiero. No se dispone de datos de benchmarks de los baselines de FinQA o TAT-QA en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento aritmético bajo: solo 6 de 48 preguntas aritméticas correctas y 0 de 8 de conteo en la evaluación publicada; no es fiable para cálculos financieros complejos sin verificación humana.
- Ventana de contexto de 1.024 tokens: los informes o tablas que excedan ese tamaño no pueden procesarse en una sola pasada, y la evaluación excluyó explícitamente contextos más largos.
- Riesgo de alucinación numérica: la model card documenta al menos un caso en que la versión 8-bit introdujo un multiplicador de millar erróneo en una respuesta ya incorrecta.
- Dependencia de la evidencia: el modelo responde a partir de la tabla o el pasaje incluido en el prompt; no dispone de conocimiento financiero externo fiable y puede fallar si la evidencia no está bien formateada.
- Idiomas limitados a persa e inglés; no se documenta soporte de castellano ni de otras lenguas.
- Sesgos: no se documentan análisis de sesgos en la información disponible; al derivar de Gemma 2, hereda los sesgos del modelo base y de los datasets FinQA y Persian TAT-QA.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use y a la Prohibited Use Policy, que imponen condiciones y restricciones al uso comercial y a determinados usos prohibidos; hay que revisarlos antes de desplegar en producción.
- Formato MLX exclusivo para Apple Silicon: no es directamente portable a infraestructura NVIDIA sin conversión, lo que limita su uso en servidores convencionales.
- Modelo de nicho con muy poca adopción (30 descargas, 0 likes en el momento de la consulta): no hay validación comunitaria independiente de los resultados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mzakersh/Darab-2B-MLX-8bit
- Modelo base completo: https://huggingface.co/mzakersh/Darab-2B
- Checkpoint completo fijado: https://huggingface.co/mzakersh/Darab-2B/tree/9a407f3b670574b615ce9f49803bd1b6013d13e2
- Dataset Persian TAT-QA: https://huggingface.co/datasets/mzakersh/Persian-TAT-QA
- Fuente TAT-QA fijada: https://huggingface.co/datasets/next-tat/TAT-QA/tree/c96247f5077eac447f63527fd3dcfdc58bb56d6a
- Gemma Terms of Use: https://gemma.ai/resources/terms/
- Gemma Prohibited Use Policy: https://gemma.ai/resources/prohibited_use_policy
