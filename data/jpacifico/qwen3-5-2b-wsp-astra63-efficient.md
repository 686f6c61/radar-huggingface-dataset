# jpacifico/Qwen3.5-2B-WSP-Astra63-Efficient

## Resumen

Qwen3.5-2B-WSP-Astra63-Efficient es una variante del modelo Qwen3.5-2B de Qwen en la que se han modificado directamente los pesos mediante weight-space programming, sin entrenamiento adicional, sin gradientes y sin cambios en la arquitectura. El autor (jpacifico) utilizó un agente basado en GPT-6.3 Astra a través de WSP-Harness para editar únicamente cuatro neuronas de la última capa, lo que supone 24.567 pesos modificados, un 0,00108 % del total del modelo.

El objetivo es corregir un comportamiento problemático del modelo base en modo thinking: la tendencia a reconsiderar la respuesta repetidamente hasta agotar el presupuesto de tokens, lo que aumenta la latencia y el coste sin mejorar la precisión. La edición consigue reducir un 71 % los tokens generados en GSM8K manteniendo una precisión comparable, y mejora la precisión en MATH-500 en 19 puntos porcentuales con thinking activado (de 63,1 % a 82,1 %).

El modelo tiene 2.274.069.824 parámetros, se distribuye en safetensors con licencia Apache 2.0, soporta inglés y francés y está pensado para despliegue local en entornos con recursos limitados, donde la eficiencia de inferencia de los modelos pequeños es crítica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B; no se detalla la arquitectura interna en la informacion disponible) |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se especifican cuantizaciones publicadas) |
| Idiomas soportados | en, fr |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y no ha recibido ningún tipo de entrenamiento adicional: no hay actualizaciones de gradiente, ni fine-tuning, ni cambios arquitectónicos. La modificación consiste en una edición localizada de pesos en la última capa, concretamente en cuatro neuronas que acumulan 24.567 pesos alterados (0,00108 % del total). El proceso se llevó a cabo con WSP-Harness, un framework experimental de código abierto que permite a un agente inspeccionar pesos y activaciones, formular hipótesis sobre los mecanismos responsables de un comportamiento y reescribir selectivamente los pesos.

El agente utilizado fue GPT-6.3 Astra mediante OpenAI Codex CLI con esfuerzo de razonamiento máximo, en dos sesiones de 50 pases cada una (un pase equivale a un lote de hasta 512 respuestas generadas y evaluadas, o 1.024 textos leídos). La idea subyacente procede del estudio del MIT CSAIL "Sparks of Weight-Space Programming". No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés y francés.
- Razonamiento matemático con modo thinking activable y desactivable.
- Modo thinking con etiquetas think para razonamiento paso a paso.
- Eficiencia de razonamiento mejorada: reduce drásticamente la verbosidad en modo thinking sin perder precisión.
- Procesamiento image-text-to-text según los tags del repositorio (pipeline declarado como text-generation; la capacidad multimodal no se detalla en la model card).
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Despliegue local en dispositivos con recursos limitados: el modelo cabe en GPU de consumo y, gracias a la reducción del 71 % de tokens generados en modo thinking, permite ejecutar razonamiento matemático con menor consumo de batería y memoria en portátiles o equipos de borde.
- Evaluación de técnicas de edición de pesos: sirve como caso de estudio reproducible para investigadores que quieran analizar cómo una intervención de 24.567 pesos puede alterar el comportamiento de razonamiento de un modelo de 2.274 millones de parámetros.
- Sistemas de tutoría matemática en inglés: con thinking activado alcanza 82,1 % en MATH-500 y 90,4 % en GSM8K, lo que lo hace adecuado para asistencia educativa con explicaciones razonadas y respuestas más concisas.
- Procesamiento por lotes con restricción energética: la reducción de 39,1 Wh a 9,5 Wh por cada 1.000 respuestas en GSM8K sobre A100 40 GB lo hace viable para pipelines de evaluación masiva con presupuesto energético ajustado.
- Generación de respuestas concisas en producción: la disminución de salidas superiores a 20.000 caracteres en MATH-500 (de 40,2 % a 9,9 %) reduce el riesgo de truncamiento y los costes de salida en APIs.
- Investigación sobre eficiencia de inferencia en SLMs: permite comparar modos thinking y no-thinking con una reversión documentada del rendimiento relativo (el modelo base pierde 14,8 puntos con thinking; este modelo gana 5,1 puntos).
- Aplicaciones multilingües básicas en inglés y francés: atención al cliente o generación de contenido en esos dos idiomas, aunque no hay evaluación publicada en francés.

## Benchmarks y rendimiento

Resultados con thinking activado en inglés, según la model card:

| Benchmark | Qwen3.5-2B | Este modelo |
|---|---:|---:|
| MATH-500 | 63,1 % | 82,1 % |
| AIME 2024 | 2,2 % | 21,1 % |
| AIME 2025 | 1,1 % | 20,0 % |
| GSM8K | 89,2 % | 90,4 % |
| GSM8K — tokens generados promedio | 3.982 | 1.147 |
| GSM8K — tokens promedio por salida con etiqueta think de cierre | 3.527 | 1.133 |
| GSM8K — energía GPU por 1.000 respuestas | 39,1 Wh | 9,5 Wh |
| MATH-500 — salidas de más de 20.000 caracteres | 40,2 % | 9,9 % |

Comparación de MATH-500 en inglés según modo de thinking:

| Modelo | Thinking desactivado | Thinking activado |
|---|---:|---:|
| Qwen3.5-2B | 77,9 % | 63,1 % |
| Este modelo | 77,0 % | 82,1 % |

Notas metodológicas de la model card: MATH-500 y AIME se evaluaron con el suite de Luth-2, promediando tres ejecuciones con un máximo de 15.000 tokens nuevos; GSM8K se evaluó sobre el conjunto de test completo con tres muestras por problema. La energía GPU se midió en una ejecución separada del mismo GSM8K sobre NVIDIA A100 40 GB. Ambos modos usan temperature 0,6, top-p 0,95 y top-k 20; la presence penalty es 1,5 con thinking activado y 0 con thinking desactivado, por lo que la comparación entre modos no aísla el efecto del thinking. Con thinking desactivado no se observa cambio claro de precisión (−0,9 ± 1,0 pp); con thinking activado la mejora es de 19,0 ± 0,7 pp.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2.274 millones de parámetros, en fp16 rondaría los 4,5 GB de pesos, y en cuantizaciones de 8 o 4 bits podría reducirse a aproximadamente 2,3 GB o 1,2 GB respectivamente (estimación orientativa, no publicada en la model card).
- GPU recomendadas: la model card menciona mediciones en NVIDIA A100 40 GB; no se especifican otras GPU.
- GPU de consumo: no hay confirmación explícita, pero por tamaño el modelo es compatible con GPU de consumo de gama media-alta con suficiente VRAM; no se indica cuáles.
- Opciones de despliegue: transformers (librería declarada), endpoints de Hugging Face (tag endpoints_compatible); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de latencia ni throughput; sí se reporta una reducción del 71 % de tokens generados en GSM8K y una reducción del 76 % de energía GPU por 1.000 respuestas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 (thinking) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-WSP-Astra63-Efficient | 2.274.069.824 | no disponible | 82,1 % | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-2B | no disponible | no disponible | 63,1 % | no disponible en la informacion | Hugging Face |
| jpacifico/Astra6-WSP-Qwen3.5-0.8B | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |

La comparativa principal es frente a su modelo base Qwen3.5-2B, del que hereda arquitectura, tamaño y licencia. El caso de estudio previo del mismo autor (Astra6-WSP-Qwen3.5-0.8B) aplica la misma técnica sobre Qwen3.5-0.8B, pero no se han publicado resultados comparables en la información disponible. No se dispone de datos de otros modelos de 2B similares para comparar.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de Qwen3.5-2B, hereda los sesgos del modelo base.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o alucinación; el modelo base puede alucinar y la edición no aborda ese comportamiento.
- Limitaciones de contexto e idioma: solo se declaran inglés y francés; no hay evaluación publicada en francés. La longitud de contexto no está disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse antes de producción.
- Caveats de producción: la comparación entre modos thinking y no-thinking no aísla el efecto del thinking porque cambia la presence penalty (1,5 frente a 0). Los resultados de MATH-500 y AIME promedian tres ejecuciones con un máximo de 15.000 tokens nuevos, por lo que pueden no reflejar configuraciones de producción con otros límites.
- La edición se realizó con un agente propietario (GPT-6.3 Astra) en dos sesiones de 50 pases; la reproducibilidad del proceso depende de WSP-Harness y de las condiciones experimentales descritas.
- El modelo está orientado a eficiencia de razonamiento; no se documentan mejoras en otras capacidades (código, tool calling, agentes).
- Descargas y likes en el Hub: 0 en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jpacifico/Qwen3.5-2B-WSP-Astra63-Efficient
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Artículo del autor: https://huggingface.co/blog/jpacifico/fanning-the-sparks-of-weight-space-programming
- Código WSP-Harness: https://github.com/jpacifico/wsp-harness
- Caso de estudio previo: https://huggingface.co/jpacifico/Astra6-WSP-Qwen3.5-0.8B
- Estudio MIT CSAIL sobre weight-space programming: https://rikiyat.github.io/blog/weight-space-programming/
- Suite de evaluación Luth-2: https://huggingface.co/blog/MaxLSB/luth-2
- Referencia arXiv: arXiv:2611.38097
