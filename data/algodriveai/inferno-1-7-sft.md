# AlgoDriveAI/Inferno-1.7-SFT

## Resumen

Inferno-1.7-SFT es un modelo de lenguaje de tipo decoder-only basado en la arquitectura Llama con atención GQA (Grouped-Query Attention), desarrollado por AlgoDriveAI. A pesar del "1.7" de su nombre comercial, los pesos publicados en safetensors suman 393.610.240 parámetros (aproximadamente 394 millones), lo que lo sitúa en la categoría de modelos pequeños orientados a razonamiento matemático y respuesta directa. Se distribuye con licencia Apache 2.0 y soporta únicamente inglés.

El modelo se presenta como un lanzamiento de investigación temprano, afinado mediante supervisión (SFT) sobre 3.228 pares prompt-respuesta durante cinco épocas, seguido de una breve pasada de aprendizaje por refuerzo. Su objetivo declarado es responder de forma directa, sin cadenas de razonamiento extensas, y resolver problemas de aritmética y razonamiento sencillo. El contexto máximo soportado es de 4.096 tokens, aunque el entrenamiento SFT se limitó a 2.048 tokens.

Es relevante ahora como ejemplo de modelo compacto especializado en matemáticas con un protocolo de prompting muy definido (cabeceras PROMPT y OUTPUT) y con resultados de benchmark publicados de forma transparente y acotada (29,19 % de precisión estricta en GSM8K). No obstante, el propio autor advierte de limitaciones importantes: puede ignorar instrucciones, generar texto incoherente o dar respuestas seguras con razonamiento defectuoso.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama con GQA (Grouped-Query Attention) |
| Parametros totales | 393.610.240 (aproximadamente 394 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (entrenamiento SFT limitado a 2.048) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo Llama con atención GQA, lo que reduce el coste de memoria de la caché KV frente a atención multi-cabeza completa. El modelo se entrenó en dos fases: primero un ajuste supervisado (SFT) sobre 3.228 pares prompt-respuesta durante cinco épocas con un límite de 2.048 tokens por secuencia, y después una pasada corta de aprendizaje por refuerzo. El dataset de referencia declarado es openai/gsm8k. La comprobación de la caché KV en FP32 del entrenamiento SFT reportó una diferencia máxima de logits de 7,63e-05.

El protocolo de inferencia es explícito: se antepone la cabecera `PROMPT:` seguida de un salto de línea y la pregunta, se codifica sin tokens especiales y la respuesta se lee tras la cabecera `OUTPUT`. La model card no detalla la composición completa del dataset de SFT ni la naturaleza exacta del algoritmo de RL empleado. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto breve y pasajes creativos cortos (viñetas descriptivas, frases evocadoras).
- Resolución de problemas de matemáticas de primaria y secundaria con formato de respuesta en caja (`\boxed{}`), incluyendo problemas de varios pasos con divisiones, redondeos y tarifas.
- Razonamiento lógico sencillo sobre relaciones de orden (por ejemplo, puzles de posición de carpetas de colores).
- Respuesta directa sin cadena de razonamiento larga: el modelo está afinado para contestar de inmediato tras la cabecera `OUTPUT`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Prototipado de tutores de matemáticas para educación primaria: el modelo resuelve problemas de varios pasos con desglose explícito y respuesta final en caja, lo que facilita la extracción automática de la solución en un pipeline educativo.
- Generación de explicaciones paso a paso en cuadernos de ejercicios: su formato de salida estructurado permite renderizar soluciones en plataformas de aprendizaje con corrección automática.
- Filtrado y clasificación de problemas aritméticos en datasets: al responder de forma directa y con formato predecible, puede usarse para etiquetar o validar soluciones en corpus de GSM8K y similares.
- Generación de texto creativo breve en aplicaciones de escritura asistida: produce viñetas y frases descriptivas de una sola oración, útil para sugerencias rápidas en editores.
- Experimentación académica con modelos pequeños de razonamiento: su tamaño de 394 M permite ejecutar ablaciones y estudios de SFT y RL en una sola GPU, con resultados reproducibles y documentados.
- Demostraciones educativas de prompting estructurado: el protocolo `PROMPT:`/`OUTPUT` sirve como ejemplo didáctico de diseño de interfaces de modelo en cursos de NLP.
- Pruebas de integración en pipelines de transformers y TGI: al ser compatible con text-generation-inference y endpoints, puede validarse como componente de un servicio de inferencia ligero antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card para el checkpoint step-505 de SFT directo (antes de la pasada de RL), con generación greedy zero-shot sobre los 1.319 ejemplos de test de GSM8K y presupuesto de hasta 2.048 tokens nuevos:

| Metrica | Resultado |
|---|---:|
| Precisión estricta (respuesta en caja) | 29,19 % (385/1.319) |
| Intervalo de confianza al 95 % | 26,7–31,6 % |
| Precisión flexible | 29,19 % |
| Respuestas estrictas no parseadas | 13 |
| Cabecera OUTPUT ausente | 0 |
| Paradas por límite de tokens o contexto | 6 |

No se han publicado resultados de benchmarks de escritura creativa ni de razonamiento general en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 0,8 GB solo para pesos (394 M × 2 bytes), más la caché KV para 4.096 tokens; en la práctica, menos de 2 GB en total.
- VRAM estimada en cuantización de 8 bits: aproximadamente 0,4 GB para pesos; en 4 bits, alrededor de 0,2 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en GPUs de gama baja y en CPU.
- Cabe holgadamente en GPU consumer: sí, en todas las RTX y en muchas GTX con suficiente VRAM.
- Opciones de despliegue: transformers (referencia oficial), text-generation-inference (TGI, etiqueta endpoints_compatible), y previsiblemente llama.cpp u Ollama si se generan pesos GGUF, aunque el autor no los publica.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera una latencia muy baja en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inferno-1.7-SFT | 394 M | 4.096 | 29,19 % (estricto) | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,5 B | 32.768 | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 360 M | 8.192 | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B-Chat | 1,1 B | 2.048 | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparación de rendimiento con alternativas no está disponible porque la información proporcionada no incluye resultados de GSM8K de los modelos comparables. Inferno-1.7-SFT destaca por su licencia permisiva y su tamaño reducido, pero su contexto de 4.096 tokens es inferior al de alternativas contemporáneas de tamaño similar.

## Limitaciones y advertencias

- Lanzamiento de investigación temprano: el propio autor advierte de que puede ignorar instrucciones, producir texto incoherente o dar respuestas seguras con razonamiento o aritmética defectuosos.
- Riesgo de alucinación elevado en dominios fuera de la aritmética básica; las salidas importantes deben verificarse de forma independiente.
- Sesgos conocidos: no documentados en la información disponible.
- Limitación de idioma: solo inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Limitación de contexto: 4.096 tokens, con entrenamiento SFT a 2.048, lo que restringe tareas de contexto largo.
- La precisión estricta en GSM8K es del 29,19 %, con un intervalo de confianza amplio (26,7–31,6 %); no es adecuado para producción en tareas matemáticas sin supervisión.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la falta de garantías y la calidad experimental desaconsejan su uso en producción crítica.
- El nombre comercial "1.7" no coincide con el número real de parámetros (394 M), lo que puede inducir a error al evaluar requisitos de hardware.
- El protocolo de prompting es rígido (cabeceras `PROMPT:` y `OUTPUT`); un uso fuera de ese formato puede degradar la calidad de las respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlgoDriveAI/Inferno-1.7-SFT
- Checkpoint step-505 de SFT directo: https://huggingface.co/AlgoDriveAI/Inferno-1.7-SFT/tree/eb59843b1167df4bbf235f968b81a8ee6a14836c
- Script de demo Gradio: inference/gradio_demo.py (incluido en el repositorio del modelo)
- Dataset de referencia: https://huggingface.co/datasets/openai/gsm8k
