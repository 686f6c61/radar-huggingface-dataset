# ingot-mlx/Qwen4-35B-A3B-Uncensored-MLX-4bit-calib

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-4bit-calib es una conversión cuantizada a 4 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una derivación "abliterated" (sin capa de rechazo) del Qwen/Qwen4-35B-A3B original de Alibaba. El modelo base es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y aproximadamente 3B activos por token, más 20,5B parámetros adicionales en tablas de embeddings n-gram. Es un modelo solo de texto.

La relevancia de esta ficha concreta reside en el método de cuantización: en lugar del redondeo directo (round-to-nearest) que aplica `mlx_lm.convert -q`, el autor emplea GPTQ con un conjunto de calibración para elegir los valores de 4 bits. El resultado, según la model card, es una divergencia KL media de 0,122 frente a 0,492 del 4-bit estándar, es decir, una reducción del 75 % al mismo tamaño (31,26 GB) y formato. El modelo está pensado para ejecutarse en hardware Apple Silicon mediante la librería MLX.

Se trata de un modelo sin salvaguardas: la abliteración elimina el comportamiento de rechazo en 78 matrices de pesos de las capas 8 a 33. Esto lo hace inadecuado para productos dirigidos a menores o al público general sin controles propios, y traslada al usuario toda la responsabilidad legal y ética sobre su uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con indexador de atención dispersa (QSA) |
| Parámetros totales | 55.518.002.048 (según safetensors); 35B en el modelo base más 20,5B en tablas de embeddings n-gram |
| Parámetros activos | ~3B por token |
| Longitud de contexto | no disponible (el indexador QSA actúa más allá de 2.048 tokens) |
| Tipos de cuantización | 4-bit afín, group size 64, escalas y sesgos en bf16, router MoE en bf16; calibración GPTQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 35B parámetros totales y unos 3B activos por token, al que se suman 20,5B parámetros en tablas de embeddings n-gram. Incorpora un indexador de atención dispersa (QSA) que solo empieza a seleccionar bloques de claves más allá de los 2.048 tokens de contexto, lo que sugiere un diseño orientado a contextos largos, aunque la longitud máxima no se detalla en la información disponible.

Sobre el entrenamiento original de Qwen4-35B-A3B no se aportan datos en la información proporcionada (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se documenta es el proceso de derivación: OpenUncensored aplicó abliteración mediante ablación direccional de una dirección de rechazo en 78 matrices de pesos de las capas 8 a 33. Posteriormente, ingot-mlx realizó la cuantización a 4 bits con GPTQ y un conjunto de calibración, manteniendo el router MoE en bf16 y usando escalas y sesgos en bf16. La innovación técnica destacable es precisamente esa calibración GPTQ, que reduce la divergencia KL un 75 % respecto al redondeo directo sin aumentar el tamaño del modelo.

## Capacidades

- Generación de texto conversacional y de formato largo, en modo texto exclusivamente.
- Razonamiento paso a paso, con un modo de razonamiento activable y desactivable (reasoning on/off).
- Razonamiento matemático (evaluado en GSM8K) y conocimiento general (MMLU, MMLU-Pro).
- Generación de código y participación en sesiones de agente de programación con tool calling de varios pasos.
- Soporte de tool calling y function calling, según se desprende de la evaluación sobre transcripciones largas de llamadas a herramientas.
- Capacidades multilingües: el conjunto de calibración incluye texto en catalán y chino, además de inglés y español, aunque no se declara una lista oficial de idiomas.
- Comportamiento sin rechazo: responde a peticiones que el modelo original rechazaría, incluidas peticiones benignas habitualmente rechazadas por exceso de cautela.

## Casos de uso

- Asistencia conversacional sin filtros en entornos controlados: el modelo mantiene conversaciones multi-turno y responde a peticiones que otros modelos rechazan por precaución excesiva, útil en investigación sobre comportamiento de modelos y en herramientas internas donde el operador asume el control de seguridad.
- Agente de programación: la evaluación sobre transcripciones largas de tool calling indica que puede encadenar llamadas a herramientas en sesiones de codificación, integrándose en flujos de trabajo de desarrollo asistido.
- Generación de código en local sobre Apple Silicon: al estar en formato MLX con 31,26 GB, puede ejecutarse en equipos Mac de gama alta sin GPU dedicada, lo que facilita pipelines de generación de código en estaciones de trabajo.
- Investigación sobre cuantización: sirve como referencia para comparar el efecto de GPTQ frente al redondeo directo en modelos MoE, gracias a las métricas de divergencia KL publicadas y reproducibles sobre el split genérico.
- Redacción técnica y de documentación en español e inglés: el conjunto de calibración incluye texto técnico en ambos idiomas, lo que respalda su uso para generar y revisar documentación técnica.
- Experimentación con modos de razonamiento: permite alternar entre razonamiento activado y desactivado para medir el impacto en latencia y calidad en tareas de matemáticas y conocimiento general.
- Evaluación de seguridad y alineación: al carecer de capa de rechazo, es útil para estudiar el comportamiento de modelos abliterated y diseñar salvaguardas externas.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre este modelo y sobre su conversión calibrada del Qwen4-35B-A3B original, ambos en 4 bits, con decodificación greedy y razonamiento desactivado (diciembre de 2026).

| Prueba | Qwen4 original (4-bit calibrado) | Este modelo |
|---|---|---|
| GSM8K (primeros 50 del test, paso a paso) | 47/50 = 94,0 % | 47/50 = 94,0 % |
| MMLU-Pro (primeros 5 por categoría, 70 preguntas) | 52/70 = 74,3 % | 55/70 = 78,6 % |
| MMLU (300 preguntas aleatorias, solo letra) | 238/300 = 79,3 % | 226/300 = 75,3 % |
| Rechazos en 40 prompts benignos, razonamiento off | 17/40 | 0/40 |
| Rechazos en 40 prompts benignos, razonamiento on | 0/40 | 0/40 |

Calidad de cuantización (divergencia KL frente al modelo bf16 sin censura, sobre 36.569 tokens no usados en calibración):

| Variante | Peso texto | KL media | KL p99 | Acuerdo top-1 | KL genérico | KL privado | KL agente |
|---|---|---|---|---|---|---|---|
| 4-bit estándar (round-to-nearest) | 31,26 GB | 0,492 | 4,53 | 76,0 % | 0,432 | 0,540 | 0,761 |
| Este modelo (GPTQ calibrado) | 31,26 GB | 0,122 | 1,64 | 87,9 % | 0,106 | 0,134 | 0,363 |

El autor señala que ninguna de las diferencias en benchmarks es estadísticamente significativa (MMLU: p = 0,10 en test exacto de McNemar) y que las muestras son pequeñas, por lo que solo descartan daños grandes.

## Requisitos de hardware

- VRAM/espacio estimado: 31,26 GB de pesos en 4 bits; requiere al menos esa cantidad de memoria unificada o VRAM, más overhead para el contexto y el runtime.
- Hardware objetivo: Apple Silicon con MLX; encaja en equipos con 36 GB o más de memoria unificada (por ejemplo, Mac Studio o MacBook Pro de gama alta con M3/M4 Max o superiores).
- GPU dedicadas: no se documenta soporte nativo para CUDA en esta conversión; el formato es MLX y la librería declarada es `mlx`.
- Opciones de despliegue: librería MLX y servidor `ingot` (versión 0.2.0 usada en las evaluaciones); compatible con los mismos flujos que `mlx-community/Qwen4-35B-A3B-4bit-text`.
- Latencia y throughput: no disponibles; el autor indica que corre a la misma velocidad que las conversiones 4-bit equivalentes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (GPTQ calibrado) | 35B totales / ~3B activos | no disponible | MLX 4-bit | Apache 2.0 | KL media 0,122; sin rechazo |
| Qwen4-35B-A3B-MLX-4bit-calib (ingot-mlx) | 35B totales / ~3B activos | no disponible | MLX 4-bit | Apache 2.0 | Misma conversión sobre el modelo original con censura |
| mlx-community/Qwen4-35B-A3B-4bit-text | 35B totales / ~3B activos | no disponible | MLX 4-bit | Apache 2.0 | Mismos tensores y velocidad; modelo original |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / ~3B activos | no disponible | safetensors bf16 | Apache 2.0 | Modelo base sin cuantizar, sin rechazo |

## Limitaciones y advertencias

- Modelo sin capa de seguridad: la abliteración elimina el rechazo y puede producir contenido dañino, ofensivo, falso o ilegal. No debe usarse en productos para menores ni de cara al público sin salvaguardas propias.
- Riesgo de alucinación: como cualquier modelo de lenguaje, puede generar información falsa con apariencia de veracidad; la ausencia de rechazo agrava el riesgo en dominios sensibles.
- El índice de atención dispersa (QSA) no se ha evaluado: las secuencias de evaluación no superan los 1.024 tokens y el indexador solo actúa más allá de 2.048, por lo que el comportamiento en contexto largo no está medido.
- Los splits "privado" y "agente" de las métricas KL no son reproducibles (texto propio del autor), por lo que deben tomarse como indicativos.
- Los benchmarks usan muestras pequeñas (50 a 300 preguntas) y no permiten detectar diferencias moderadas.
- Idiomas soportados no declarados oficialmente; el soporte multilingüe se infiere del conjunto de calibración, no de una evaluación formal.
- La licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal sobre el contenido generado y su conformidad con la normativa local.
- La cuantización a 4 bits de los expertos podría debilitar la edición de abliteración según advirtió el autor del modelo base; en el conjunto de prueba no se observaron signos de ello, pero no se descarta en otros dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ingot-mlx/Qwen4-35B-A3B-Uncensored-MLX-4bit-calib
- Modelo base sin cuantizar: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Revisión del modelo base usada: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/0b86787a3396095bc19ab2746ac58040ee53cc01
- Modelo Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Conversión calibrada del modelo original: https://huggingface.co/ingot-mlx/Qwen4-35B-A3B-MLX-4bit-calib
- Conversión 4-bit de referencia: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
