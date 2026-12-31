# aofusa/jp-tiny-chat-poc-gemma3-270m-jis1-pruned

## Resumen

`aofusa/jp-tiny-chat-poc-gemma3-270m-jis1-pruned` es un modelo experimental de conversación en japonés derivado de `google/gemma-3-270m-it`, desarrollado por el usuario aofusa. Se trata de una prueba de concepto (PoC) con 108,19 millones de parámetros que restringe su salida al conjunto de caracteres CP932 y a los kanji de nivel 1 JIS, con respuestas limitadas a 140 caracteres o menos. El problema que aborda es el de proporcionar un chat japonés ultraligero y predecible en longitud y juego de caracteres, apto para entornos con recursos muy limitados.

El modelo parte de la arquitectura `gemma3_text` de Google y aplica un proceso de poda y ajuste sobre datos sintéticos de conversación en japonés generados con `google/gemma-4-31B-it`, además de Wikipedia en japonés filtrada por JIS nivel 1. Su relevancia actual es acotada: no compite en calidad con modelos japoneses de mayor tamaño, sino que explora el límite inferior de tamaño para tareas conversacionales muy restringidas. El repositorio ocupa 0,6 GB e incluye pesos en safetensors y GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (transformer decoder-only, según el tipo del modelo base) |
| Parámetros totales | 108,19 M (108.190.336 según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q4_K_M (73,5 MB) y Q8_0 (110,2 MB); safetensors en precisión original (206,4 MB) |
| Idiomas soportados | japonés (ja) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors, GGUF |

Datos adicionales de la model card: vocabulario de 12.289 tokens, restricción de salida a CP932 / JIS primer nivel y a un máximo de 140 caracteres por respuesta.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` del modelo base `google/gemma-3-270m-it` de Google. Sobre esa base se ha realizado un proceso de poda (pruned) y ajuste orientado a un vocabulario y una distribución de salida muy acotados: caracteres CP932 y kanji de nivel 1 JIS, con respuestas de hasta 140 caracteres. El vocabulario final es de 12.289 tokens.

Los datos de entrenamiento declarados son datos sintéticos de chat en japonés generados con `google/gemma-4-31B-it` (Apache 2.0) y Wikipedia en japonés filtrada por JIS nivel 1 (`wikimedia/wikipedia 20231101.ja`, CC BY-SA 4.0). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá de la poda y el filtrado de vocabulario.

## Capacidades

- Generación de texto conversacional breve en japonés (hasta 140 caracteres por respuesta).
- Restricción estricta de salida al juego de caracteres CP932 y a kanji de nivel 1 JIS.
- Conversación multi-turno básica de carácter cotidiano (saludos, clima, despedidas), según los ejemplos de la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo japonés; el autor indica explícitamente que no admite lenguas extranjeras.
- Capacidades especiales: no disponibles. El autor advierte que no cubre programación, conocimiento especializado ni generación de textos largos.

## Casos de uso

- Prototipado de chatbots japoneses ultraligeros: el modelo cabe en 73,5 MB en GGUF Q4_K_M, lo que permite desplegar un chat básico en dispositivos con memoria muy reducida para validar interfaces conversacionales antes de escalar a modelos mayores.
- Filtrado y validación de caracteres en pipelines japoneses: su tasa declarada del 100 % de cumplimiento CP932 / JIS nivel 1 lo hace útil como generador de respuestas controladas en sistemas que exigen ese conjunto de caracteres (por ejemplo, terminales o impresoras heredadas).
- Generación de respuestas de longitud acotada: con el 100 % de cumplimiento del límite de 140 caracteres, encaja en escenarios con restricciones estrictas de espacio, como notificaciones cortas o resúmenes de una línea.
- Pruebas de concepto de destilación y poda: sirve como caso de estudio reproducible para investigar cuánto rendimiento conversacional conserva un modelo de 270 M tras poda y ajuste con datos sintéticos.
- Inferencia en CPU o dispositivos embebidos: la velocidad declarada de 337,6 tok/s en GGUF Q4_K_M (según la model card, sin especificar el hardware) lo hace viable para entornos sin GPU.
- Generación de datos sintéticos de baja calidad para pruebas de estrés: su tasa de acierto muy baja en benchmarks (ver sección siguiente) lo convierte en un generador útil como caso negativo en conjuntos de evaluación de filtros o clasificadores.

## Benchmarks y rendimiento

Resultados declarados en la model card del autor (PoC, mismo arnés de evaluación):

| Benchmark | Resultado del modelo |
|---|---|
| JIS1 / CP932 準拠率 (cumplimiento) | 100,0 % |
| <=140 caracteres | 100,0 % |
| GGUF Q4_K_M: JIS1 | 100,0 % |
| GGUF Q4_K_M: <=140 caracteres | 0,0 % |
| Velocidad GGUF Q4_K_M | 337,6 tok/s |
| JCommonsenseQA | 14,0 % |
| JGLUE JNLI | 8,0 % |
| JMMLU (extracto) | 5,0 % |
| Japanese MT-Bench (juez Gemma4-31B) | 1,8 / 10,0 |

Comparativa con modelos de referencia medida por el autor con el mismo arnés:

| Modelo | JCommonsenseQA | JGLUE JNLI | JMMLU | Japanese MT-Bench |
|---|---|---|---|---|
| jp-tiny-chat-poc-gemma3-270m-jis1-pruned | 14,0 % | 8,0 % | 5,0 % | 1,8 / 10,0 |
| ref_gemma4_31b_it | 97,0 % | 81,0 % | 83,0 % | 8,8 / 10,0 |
| ref_lfm25_12b_jp | 77,0 % | 28,0 % | 50,0 % | 4,3 / 10,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los tamaños de pesos permiten estimar rangos bajos (73,5 MB en Q4_K_M, 110,2 MB en Q8_0, 206,4 MB en safetensors).
- GPU recomendadas: no disponible. Con estos tamaños, cualquier GPU con más de 1 GB de VRAM puede cargarlo.
- ¿Cabe en GPU de consumo? Sí, por tamaño; no se detallan modelos concretos de GPU.
- Opciones de despliegue: GGUF compatible con runners tipo llama.cpp y Ollama (no confirmado en la información disponible); safetensors para inferencia con librerías tipo Transformers (no confirmado); endpoints compatibles según los tags del Hub.
- Latencia y throughput: 337,6 tok/s en GGUF Q4_K_M según la model card (hardware no especificado).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento conversacional | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jp-tiny-chat-poc-gemma3-270m-jis1-pruned | 108,19 M | no disponible | MT-Bench JP 1,8/10; JComQA 14 % | Gemma Terms of Use | Hugging Face |
| google/gemma-3-270m-it (base) | 270 M (según el nombre del modelo) | no disponible | no disponible | Gemma Terms of Use | Hugging Face |
| ref_lfm25_12b_jp (referencia citada por el autor) | 12 B (según el nombre) | no disponible | MT-Bench JP 4,3/10; JComQA 77 % | no disponible | no disponible |
| ref_gemma4_31b_it (referencia citada por el autor) | 31 B (según el nombre) | no disponible | MT-Bench JP 8,8/10; JComQA 97 % | Apache 2.0 (según la model card) | no disponible |

La comparativa muestra que el modelo se sitúa muy por debajo de sus referencias en tareas de conocimiento y conversación, aunque cumple el 100 % en las restricciones de caracteres y longitud que define su PoC.

## Limitaciones y advertencias

- Es un PoC explícito: los benchmarks muestran un rendimiento muy bajo (JCommonsenseQA 14 %, JNLI 8 %, JMMLU 5 %, MT-Bench 1,8/10), por lo que no es apto para producción ni para tareas de conocimiento.
- El autor indica que no cubre programación, conocimiento especializado, generación de textos largos ni lenguas extranjeras.
- Riesgo alto de alucinación y respuestas irrelevantes o repetitivas dada la baja puntuación en benchmarks.
- En la cuantización GGUF Q4_K_M, la tasa de cumplimiento del límite de 140 caracteres cae al 0,0 %, según la propia model card; solo mantiene el 100 % en JIS1.
- Licencia Gemma Terms of Use: el uso comercial está sujeto a las condiciones de esas términos; además, los datos de entrenamiento incluyen Wikipedia en japonés (CC BY-SA 4.0), lo que exige revisar las obligaciones de atribución.
- Sin datos de sesgos, contexto máximo ni evaluación de seguridad en la información disponible.
- No se detalla la composición del dataset de entrenamiento ni el proceso de poda, lo que dificulta reproducir los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/aofusa/jp-tiny-chat-poc-gemma3-270m-jis1-pruned
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Dataset citado: https://huggingface.co/datasets/wikimedia/wikipedia (versión 20231101.ja)
