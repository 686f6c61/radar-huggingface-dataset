# leafiy/mia-evidence-en-2b

## Resumen

mia-evidence-en-2b es un modelo de lenguaje especializado en explicabilidad de analisis de sentimiento, desarrollado por el usuario independiente leafiy. Dado un texto corto en ingles y su actitud global (positiva, negativa o neutra), el modelo devuelve las palabras concretas que sustentan esa actitud junto con su contribucion, una etiqueta entre 28 posibles y su polaridad inherente, ademas de un patron de expresion entre 12 categorias (afirmacion directa, inversion por negacion, inversion ironica, intensificacion, contraste, concesion y giro, etc.).

Se trata de un fine-tuning mediante adaptadores de bajo rango (LoRA, r=32, alpha 64) sobre Qwen/Qwen3.5-2B, con los adaptadores fusionados en los pesos finales. El modelo resuelve un problema acotado pero relevante en produccion: la caja negra de los clasificadores de sentimiento. En lugar de devolver solo una etiqueta, entrega evidencia verificable extraida literalmente del texto, lo que facilita la auditoria y la depuracion de sistemas de moderacion, analisis de opiniones o atencion al cliente.

La relevancia actual radica en su tamano contenido (2B parametros, 4,4 GB en bf16) y en su enfoque de salida estructurada en JSON compacto, que lo hace integrable en pipelines existentes sin necesidad de infraestructura de gran escala. Es la version en ingles de mia-evidence-2b (original en chino) y se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer decoder-only) con adaptadores LoRA r=32, alpha 64, fusionados en los pesos |
| Parametros totales | 2B (heredados de Qwen/Qwen3.5-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; se asume compatibilidad con cuantizacion estandar de transformers, no confirmada) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, 4,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de 2.000 millones de parametros, sobre el que se aplican adaptadores de bajo rango (r=32, alpha 64) en el backbone de texto. Los adaptadores se fusionan en los pesos finales, de modo que la inferencia no requiere cargar modulos LoRA por separado. La configuracion de prompt, las 28 etiquetas de palabra y los 12 patrones de expresion se distribuyen en `final/evidence-config.json`.

El entrenamiento se realizo sobre 5.746 textos en ingles etiquetados por un LLM, con 200 textos adicionales reservados para desarrollo. Las fuentes de datos incluyen Tweet Sentiment Extraction, ASTE-V2, DynaSent, Amazon Reviews 2023, Yelp reviews y documentos reales en ingles no distribuidos. Se entrenaron 3 epocas con learning rate 1e-4, batch de 16 y precision bf16, en aproximadamente 10 minutos sobre una unica RTX 3080. No se menciona RLHF ni DPO; el ajuste es supervisado sobre las salidas estructuradas del LLM etiquetador.

La innovacion principal no es arquitectonica sino de formulacion de la tarea: el modelo genera JSON compacto con evidencia verbatim, etiquetas y patron de expresion, lo que convierte una tarea de clasificacion opaca en una tarea de generacion estructurada y auditable.

## Capacidades

- Generacion de texto estructurado en JSON compacto con evidencia, etiquetas y logica de expresion.
- Extraccion de hasta 5 palabras de evidencia copiadas literalmente del texto de entrada.
- Asignacion de una de 28 etiquetas de palabra (por ejemplo, adjetivo positivo, estructura idiomatica, concesion y giro) con polaridad inherente.
- Clasificacion del patron de expresion en una de 12 categorias (afirmacion directa, inversion por negacion, inversion ironica, intensificado, contraste, afirmacion neutra, concesion y giro, pregunta retorica, exhortacion condicional, apertura discursiva, idioma como conjunto, reporte de estado objetivo).
- Deteccion de presencia de negacion de verdad y extraccion de la frase pivote.
- Capacidad multilingue: limitada al ingles; existe una version en chino (mia-evidence-2b).
- No se documenta soporte de tool calling ni de razonamiento multi-paso mas alla de la tarea especifica.

## Casos de uso

- Auditoria de clasificadores de sentimiento: dado un texto y la etiqueta predicha por mia-sentiment-en-2b, el modelo devuelve las palabras que justifican la decision, permitiendo revisar por que un comentario se clasifico como negativo y detectar errores sistematicos.
- Moderacion de contenido con trazabilidad: en plataformas de opiniones, el modelo aporta evidencia literal que puede mostrarse a moderadores humanos para validar sanciones o retiradas de contenido.
- Analisis de resenas de producto: integrado en un pipeline sobre Amazon Reviews o Yelp, extrae los terminos que sustentan la polaridad de cada resena, util para informes de calidad y deteccion de quejas recurrentes.
- Depuracion de sistemas de atencion al cliente: cuando un agente automatico clasifica un mensaje como negativo, el modelo identifica la frase pivote y el patron (por ejemplo, concesion y giro) para ajustar respuestas.
- Investigacion en explicabilidad de PLN: el modelo sirve como linea base reproducible para estudiar la fidelidad de las explicaciones en tareas de analisis de sentimiento a nivel de palabra.
- Deteccion de ironia y negacion: el patron de expresion y el campo de negacion permiten filtrar casos donde la polaridad superficial no coincide con la actitud real, como en "the staff could not care less".
- Generacion de datos de entrenamiento explicables: las salidas estructuradas pueden usarse para anotar corpus con evidencia y patron, alimentando modelos mayores o sistemas de evaluacion.

## Benchmarks y rendimiento

Evaluacion sobre 399 textos reservados, comparada con las respuestas del modelo etiquetador:

| Metrica | mia-evidence-2b | mia-evidence-en-2b |
|---|---|---|
| Salida es JSON valido | 1.000 | 1.000 |
| Palabras de evidencia encontradas verbatim en el texto | 0.989 | 0.997 |
| Precision de evidencia (solapamiento de caracteres) | 0.757 | 0.899 |
| Recall de evidencia (solapamiento de caracteres) | 0.834 | 0.839 |
| Recall de evidencia (palabras exactas) | 0.526 | 0.634 |
| Acuerdo de etiqueta en palabras exactas | 0.611 | 0.791 |
| Acuerdo de contribucion en palabras exactas | 0.915 | 0.940 |
| Acuerdo de patron de expresion | 0.539 | 0.802 |
| Acuerdo de negacion | 0.935 | 0.965 |
| Solapamiento de pivote | 0.812 | 0.860 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,4 GB en bf16 para los pesos; con overhead de activaciones y cache, se recomienda un minimo de 6-8 GB.
- GPU recomendadas: RTX 3080 (medida por el autor: 9,2 textos/s en bf16, batch 32, `transformers` generate), RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 3080, RTX 4090).
- Opciones de despliegue: `transformers>=5` con soporte `qwen3_5` (requisito explicito); no se documenta soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 9,2 textos/s en una RTX 3080 con bf16, batch 32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mia-evidence-en-2b | 2B | no disponible | Evidencia de sentimiento en ingles | Apache-2.0 | Hugging Face |
| mia-evidence-2b | 2B | no disponible | Evidencia de sentimiento en chino | no disponible | ModelScope |
| mia-sentiment-en-2b | no disponible | no disponible | Clasificacion de sentimiento en ingles | no disponible | Hugging Face |
| Qwen/Qwen3.5-2B | 2B | no disponible | Modelo base generalista | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria mas alla de la comparacion interna entre la version china e inglesa recogida en la seccion anterior.

## Limitaciones y advertencias

- Recall de palabras exactas inferior al recall por solapamiento de caracteres (0,634 frente a 0,839): el modelo a menudo selecciona un span ligeramente mas largo o mas corto que la referencia.
- La actitud global es una entrada: una actitud incorrecta produce evidencia para el lado equivocado; debe combinarse con un modelo de sentimiento fiable como mia-sentiment-en-2b.
- El modelo solo soporta ingles; no se documenta comportamiento en otros idiomas.
- Entrenado sobre datos etiquetados por un LLM, lo que puede propagar sesgos del etiquetador y de las fuentes (Twitter, Amazon, Yelp, ASTE-V2, DynaSent).
- Riesgo de alucinacion en la generacion de JSON: aunque la evaluacion reporta 0,997 de evidencia verbatim, existe un 0,3% de palabras no encontradas literalmente en el texto.
- Requiere `transformers>=5` con soporte `qwen3_5`, lo que puede limitar la integracion en stacks con versiones anteriores.
- No se documenta soporte en motores de inferencia alternativos (vLLM, llama.cpp, Ollama, TGI), lo que restringe las opciones de despliegue a alto rendimiento.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda verificar la procedencia de los datos de entrenamiento no distribuidos citados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leafiy/mia-evidence-en-2b
- Repositorio GitHub (configuraciones y evaluacion): https://github.com/leafiy/mia-evidence-en-2b
- Serie Mia en chino: https://github.com/leafiy/mia
- Version en chino en ModelScope: https://modelscope.cn/models/leafiy2/mia-evidence-2b
- Modelo de sentimiento asociado: https://huggingface.co/leafiy/mia-sentiment-en-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
