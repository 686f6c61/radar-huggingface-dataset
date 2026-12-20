# jpacifico/Qwen3.5-2B-WSP-Astra63-Efficient

## Resumen

Qwen3.5-2B-WSP-Astra63-Efficient es una variante editada de Qwen/Qwen3.5-2B publicada por el usuario jpacifico, obtenida mediante weight-space programming (WSP): un agente de IA inspecciona pesos y activaciones del modelo base y reescribe directamente un subconjunto muy pequeno de pesos, sin gradientes, sin funcion de perdida y sin bucle de entrenamiento. En concreto, se modificaron cuatro neuronas de la capa final, lo que afecta a 24.567 pesos, el 0,00108 % del total del modelo.

El objetivo es corregir un comportamiento problematico del modelo base en modo razonamiento: Qwen3.5-2B tiende a reconsiderar su cadena de pensamiento hasta agotar el presupuesto de tokens, lo que en matematicas competitivas puede hacer que el modo thinking rinda peor que responder directamente. La edicion reduce drasticamente los tokens generados y mejora la precision en MATH-500 y AIME, manteniendo el resto de la arquitectura intacta.

Es relevante porque demuestra que una intervencion localizada en los pesos puede mejorar la eficiencia de inferencia de un modelo pequeno (2,27 mil millones de parametros) sin reentrenar, lo que abre una via practica para despliegues locales y en dispositivos con recursos limitados. El modelo conserva la licencia Apache 2.0 del base y esta disponible en formato safetensors para transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-2B; detalles internos no disponibles) |
| Parametros totales | 2.274.069.824 (2,27 B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles y frances (etiquetas `en`, `fr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 4,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de 2,27 mil millones de parametros con modo de razonamiento (thinking) activable. Sobre ese base no se ha realizado ningun entrenamiento adicional: no hay actualizacion de gradientes, ni fine-tuning, ni cambios arquitectonicos. La unica modificacion es una edicion de pesos localizada en la capa final que afecta a cuatro neuronas y a 24.567 pesos (0,00108 % del total).

El proceso se llevo a cabo con WSP-Harness, un framework experimental de codigo abierto que proporciona al agente herramientas para inspeccionar pesos, activaciones y mecanismos internos, un conjunto de datos de practica, un presupuesto fijo de pasadas y un entorno controlado para aplicar y evaluar ediciones. El agente utilizado fue GPT-6.3 Astra a traves de OpenAI Codex CLI con esfuerzo de razonamiento `max`, en dos sesiones de 50 pasadas cada una (12 de diciembre de 2026). Cada pasada consiste en un lote de hasta 512 respuestas generadas y evaluadas, o 1.024 textos leidos por el modelo. La idea subyacente proviene del estudio de MIT CSAIL "Sparks of Weight-Space Programming".

## Capacidades

- Generacion de texto conversacional en ingles y frances.
- Razonamiento matematico en modo thinking, con cadenas de pensamiento mas cortas y controladas que el modelo base.
- Modo thinking activable y desactivable; la edicion invierte la relacion de rendimiento entre ambos modos en MATH-500 (el base rinde peor con thinking, el editado rinde mejor).
- Generacion de codigo y texto general heredada del modelo base Qwen3.5-2B (no se documentan evaluaciones especificas en la informacion disponible).
- Soporte de tool calling / function calling: no documentado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el modelo esta orientado a tareas de razonamiento de un solo turno con cadena de pensamiento.
- Capacidades multilingues limitadas a ingles y frances segun las etiquetas del Hub.
- Capacidad especial: etiquetas think para modo razonamiento, con una reduccion medida del 71 % en tokens generados en GSM8K respecto al base.

## Casos de uso

- Evaluacion de matematicas competitivas en local: el modelo mejora MATH-500 de 63,1 % a 82,1 % y AIME 2024 de 2,2 % a 21,1 % con thinking activado, por lo que es adecuado para entornos sin acceso a modelos grandes donde se resuelven problemas de nivel olimpiada.
- Despliegue en dispositivos con recursos limitados: con 2,27 B de parametros y una reduccion del 71 % en tokens generados en GSM8K, encaja en GPUs de consumo y reduce el coste por consulta en aplicaciones de asistencia matematica o educativa.
- Optimizacion energetica en servidores: el modelo consume 9,5 Wh por 1.000 respuestas en GSM8K frente a 39,1 Wh del base en una A100 40 GB, lo que lo hace adecuado para servicios de inferencia con presupuesto energetico ajustado.
- Investigacion sobre weight-space programming: sirve como caso de estudio reproducible para validar que una edicion de 24.567 pesos puede alterar el comportamiento de razonamiento de un SLM, util en lineas de investigacion sobre interpretabilidad y edicion de modelos.
- Control de latencia en produccion: la reduccion del 75 % en respuestas de mas de 20.000 caracteres en MATH-500 (de 40,2 % a 9,9 %) evita respuestas excesivamente largas y facilita el cumplimiento de SLA de latencia en APIs.
- Generacion de texto conversacional en ingles y frances: puede usarse como chatbot ligero en aplicaciones con requisitos de privacidad donde el modelo debe ejecutarse on-premise, aprovechando la licencia Apache 2.0 para uso comercial.

## Benchmarks y rendimiento

Resultados publicados por el autor, con thinking activado y en ingles:

| Benchmark | Qwen3.5-2B | Este modelo |
|---|---:|---:|
| MATH-500 | 63,1 % | 82,1 % |
| AIME 2024 | 2,2 % | 21,1 % |
| AIME 2025 | 1,1 % | 20,0 % |
| GSM8K | 89,2 % | 90,4 % |
| GSM8K — tokens generados medios | 3.982 | 1.147 |
| GSM8K — tokens medios por salida con etiqueta think de cierre | 3.527 | 1.133 |
| GSM8K — energia GPU por 1.000 respuestas | 39,1 Wh | 9,5 Wh |
| MATH-500 — salidas de mas de 20.000 caracteres | 40,2 % | 9,9 % |

Comparativa de modos en MATH-500 en ingles:

| MATH-500 | Thinking desactivado | Thinking activado |
|---|---:|---:|
| Qwen3.5-2B | 77,9 % | 63,1 % |
| Este modelo | 77,0 % | 82,1 % |

Notas metodologicas del autor: MATH-500 y AIME se evaluaron con la suite de Luth-2, promediando tres ejecuciones con un maximo de 15.000 tokens nuevos. GSM8K se evaluo sobre el conjunto de test completo con tres muestras por problema. La energia GPU se midio en una ejecucion separada en NVIDIA A100 40 GB. Ambos modos usan temperatura 0,6, top-p 0,95 y top-k 20; la presence penalty es 1,5 con thinking activado y 0 con thinking desactivado, por lo que la comparacion entre modos no aisla el efecto del thinking. Con thinking desactivado la variacion es de -0,9 ± 1,0 pp; con thinking activado, +19,0 ± 0,7 pp.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,6 GB en fp16/bf16 segun el tamano del repo; en cuantizacion de 8 bits rondaria 2,5-3 GB y en 4 bits 1,5-2 GB (estimaciones a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: NVIDIA A100 40 GB es la GPU usada en las mediciones de energia del autor. Por tamano, cabe en RTX 4090, RTX 3090, L4, A10G y GPUs con 8 GB o mas en cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM o mas en fp16, y en 4 GB o mas con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles segun las etiquetas del Hub. No se documentan recetas para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles de forma directa; el autor reporta 9,5 Wh por 1.000 respuestas en GSM8K en A100 40 GB y una reduccion del 71 % en tokens generados, lo que implica una mejora proporcional en throughput para esa tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 (thinking) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen3.5-2B (base) | 2,27 B | No disponible | 63,1 % | Apache 2.0 | Hugging Face |
| Qwen3.5-2B-WSP-Astra63-Efficient | 2,27 B | No disponible | 82,1 % | Apache 2.0 | Hugging Face |
| Astra6-WSP-Qwen3.5-0.8B | 0,8 B | No disponible | No disponible | No disponible | Hugging Face (jpacifico) |

El modelo base es la referencia directa: misma arquitectura, mismos parametros y misma licencia, pero con peor rendimiento en MATH-500 y AIME con thinking activado y mucho mayor consumo de tokens y energia. El caso de estudio previo del mismo autor sobre Qwen3.5-0.8B es comparable en metodologia (WSP) pero de menor tamano y sin resultados de MATH-500 publicados en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al derivar del base Qwen3.5-2B, hereda los sesgos de sus datos de entrenamiento, no disponibles en esta ficha.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinacion; el modelo esta orientado a matematicas y texto general, donde el riesgo persiste.
- Limitaciones de contexto e idioma: solo se declaran ingles y frances; el resto de idiomas no estan soportados oficialmente. La longitud de contexto no esta disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se documentan restricciones adicionales del autor.
- Caveat de evaluacion: la comparacion entre modos thinking y no-thinking no aisla el efecto del thinking porque la presence penalty cambia (1,5 frente a 0). Las metricas de MATH-500 y AIME usan tres ejecuciones y un limite de 15.000 tokens nuevos, por lo que la varianza no se reporta completa.
- Caveat de produccion: la edicion se aplico con un agente y un presupuesto concreto (dos sesiones de 50 pasadas); no se documenta la robustez de la edicion frente a otros dominios, tareas de codigo o idiomas distintos del ingles.
- El modelo no ha pasado por fine-tuning ni RLHF adicional; cualquier mejora fuera de matematicas en ingles no esta verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jpacifico/Qwen3.5-2B-WSP-Astra63-Efficient
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Articulo del autor: https://huggingface.co/blog/jpacifico/fanning-the-sparks-of-weight-space-programming
- Codigo WSP-Harness: https://github.com/jpacifico/wsp-harness
- Caso de estudio previo (Qwen3.5-0.8B): https://huggingface.co/jpacifico/Astra6-WSP-Qwen3.5-0.8B
- Estudio MIT CSAIL sobre weight-space programming: https://rikiyat.github.io/blog/weight-space-programming/
- Suite de evaluacion Luth-2: https://huggingface.co/blog/MaxLSB/luth-2
- Paper referenciado en las etiquetas (arXiv:2611.38097): https://arxiv.org/abs/2611.38097
