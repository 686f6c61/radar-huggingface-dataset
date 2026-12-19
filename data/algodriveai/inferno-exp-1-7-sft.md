# AlgoDriveAI/Inferno-Exp-1.7-SFT

## Resumen

Inferno-Exp-1.7-SFT es un modelo de lenguaje de tipo transformer decoder-only con 393.610.240 parámetros (aproximadamente 394M), desarrollado por AlgoDriveAI y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de una versión experimental de investigación afinada mediante supervisión (SFT) y una pasada corta de aprendizaje por refuerzo para responder de forma directa a instrucciones, con especial énfasis en problemas matemáticos de tipo GSM8K.

El modelo emplea atención con GQA (Grouped-Query Attention), está entrenado únicamente en inglés y soporta una longitud de contexto de 4.096 tokens, aunque el entrenamiento SFT se limitó a 2.048 tokens. Su relevancia radica en ser un checkpoint pequeño y abierto que permite estudiar el efecto del ajuste supervisado y del RL en modelos de menos de 500M de parámetros, con un formato de prompt específico (cabecera PROMPT y lectura tras OUTPUT).

Es un lanzamiento temprano con limitaciones importantes declaradas por el propio autor: puede ignorar instrucciones, producir texto incoherente o dar respuestas seguras con razonamiento o aritmética erróneos. No obstante, su tamaño reducido lo hace viable en hardware de consumo y útil como base para experimentación en pipelines de generación de texto y evaluación matemática.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA (Grouped-Query Attention) |
| Parametros totales | 393.610.240 (aproximadamente 394M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (entrenamiento SFT limitado a 2.048 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 394M de parámetros que utiliza Grouped-Query Attention (GQA), una variante de atención multi-cabeza que agrupa las cabezas de clave y valor para reducir el coste de memoria del KV-cache. El autor reporta una comprobación del KV-cache en FP32 durante el entrenamiento SFT con una diferencia máxima de logits de 7,63e-05, lo que indica una implementación numéricamente consistente.

El entrenamiento consta de dos fases: primero un ajuste supervisado (SFT) sobre 3.228 pares prompt-respuesta durante cinco épocas, con un límite de 2.048 tokens por secuencia, y después una pasada corta de aprendizaje por refuerzo (RL). El dataset asociado en los metadatos es openai/gsm8k, orientado a problemas matemáticos de primaria. El formato de interacción requiere una cabecera PROMPT seguida de salto de línea y la pregunta, codificando sin tokens especiales; la respuesta se lee tras la cabecera OUTPUT. No se dispone de información sobre el número total de tokens de entrenamiento, la composición completa del dataset ni detalles del algoritmo de RL empleado.

## Capacidades

- Generación de texto en inglés con respuestas directas y concisas.
- Resolución de problemas matemáticos de palabras, con resultados mostrados en formato de respuesta en caja (boxed) tras la cabecera OUTPUT.
- Razonamiento lógico sencillo, como puzzles de ordenamiento de objetos.
- Escritura creativa breve, como viñetas o frases evocadoras.
- Capacidad de seguir instrucciones de formato básicas (por ejemplo, responder en una sola frase).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso autónomo más allá de cadenas de razonamiento simples.
- No se documenta capacidad multimodal (visión, audio) ni modo de pensamiento (thinking).
- Capacidad multilingüe limitada al inglés según los metadatos.

## Casos de uso

- Evaluación de técnicas de SFT y RL en modelos pequeños: el checkpoint permite reproducir y comparar el efecto de una pasada corta de RL sobre un modelo de 394M, usando el conjunto GSM8K como referencia cuantitativa.
- Generación de respuestas matemáticas de nivel escolar: el modelo puede resolver problemas de palabras con varios pasos aritméticos, como se muestra en los ejemplos de la model card (cálculo de costes con packs y tarifas, o reparto de bolsas por secciones).
- Prototipado de asistentes de texto en inglés sobre hardware de consumo: su tamaño permite ejecutar inferencia en GPU de gama media o incluso en CPU con cuantización, útil para demos y pruebas de concepto.
- Investigación sobre formatos de prompt y cabeceras de salida: el esquema PROMPT/OUTPUT permite estudiar cómo modelos pequeños aprenden a estructurar respuestas y a delimitar la salida.
- Generación de texto creativo breve para experimentos de escritura asistida: produce frases y pasajes cortos, aunque con calidad variable y sin benchmarks publicados.
- Base para fine-tuning posterior: al estar bajo Apache 2.0 y en formato safetensors compatible con transformers, puede servir como punto de partida para ajustes específicos en tareas de razonamiento o matemáticas.
- Análisis de robustez y alucinación en modelos pequeños: útil para estudiar fallos de instrucción, incoherencias y errores aritméticos en entornos controlados.

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint step-505 de la release direct-SFT (antes de la pasada de RL) sobre el conjunto de test completo de GSM8K (1.319 ejemplos), con generación greedy zero-shot y un presupuesto de hasta 2.048 tokens nuevos. La evaluación estricta compara la última respuesta en caja tras la cabecera OUTPUT con la referencia numérica normalizada.

| Metrica | Resultado |
|---|---:|
| Precision estricta (boxed) | 29,19% (385/1.319) |
| Intervalo de confianza al 95% | 26,7–31,6% |
| Precision flexible | 29,19% |
| Respuestas estrictas no parseadas | 13 |
| Cabecera OUTPUT ausente | 0 |
| Paradas por limite de tokens o contexto | 6 |

No se han publicado resultados de benchmarks para escritura creativa ni para razonamiento general en esta release. Tampoco se dispone de comparativas con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 394M de parámetros en FP16 se estima alrededor de 0,8 GB de pesos, más el KV-cache para 4.096 tokens, que con GQA es reducido.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; tarjetas como RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna, e incluso en CPU con cuantización.
- Opciones de despliegue: transformers (librería principal), text-generation-inference (tag text-generation-inference en los metadatos) y endpoints compatibles; no se documenta soporte explícito de llama.cpp, Ollama ni vLLM, aunque el formato safetensors y la arquitectura llama podrían permitir conversiones.
- Latencia y throughput estimados: no disponibles.
- La model card incluye un script de Gradio para ejecutar una demo de respuesta directa en Colab.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada para establecer una comparación cuantitativa con alternativas de la misma categoría (modelos de menos de 500M de parámetros orientados a matemáticas o razonamiento). Los únicos datos de rendimiento disponibles son los de GSM8K del propio modelo (29,19% de precisión estricta antes de RL). Cualquier comparación con otros modelos requeriría ejecutar evaluaciones propias bajo el mismo protocolo.

## Limitaciones y advertencias

- Modelo experimental de investigación temprana: el autor advierte explícitamente de que puede ignorar instrucciones, producir texto incoherente o dar respuestas seguras con razonamiento o aritmética erróneos.
- Riesgo de alucinación y errores de razonamiento: los ejemplos de la model card son casos seleccionados por jueces y no representan el comportamiento medio; la precisión en GSM8K es del 29,19%, lo que implica que la mayoría de los problemas no se resuelven correctamente.
- Limitación de idioma: solo inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Limitación de contexto: ventana de 4.096 tokens, con entrenamiento SFT limitado a 2.048 tokens, por lo que el rendimiento más allá de esa longitud no está validado.
- Formato de prompt obligatorio: requiere la cabecera PROMPT con salto de línea y la lectura tras OUTPUT, sin tokens especiales; usarlo de otra forma puede degradar la calidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un modelo experimental sin garantías, no se recomienda su uso en producción sin validación exhaustiva.
- Sin benchmarks de escritura creativa ni razonamiento general: solo hay resultados de GSM8K para un checkpoint concreto (step-505 antes del RL), no para la versión final publicada.
- Sin información sobre sesgos: no se documentan análisis de sesgos ni de seguridad.
- Bajo número de descargas (91) y sin likes: comunidad reducida, lo que limita la validación externa y el soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlgoDriveAI/Inferno-Exp-1.7-SFT
- Checkpoint step-505 direct-SFT (resultados GSM8K): https://huggingface.co/AlgoDriveAI/Inferno-1.7-SFT/tree/eb59843b1167df4bbf235f968b81a8ee6a14836c
- Script de demo Gradio (referenciado en la model card): inference/gradio_demo.py dentro del repositorio del modelo
- Dataset asociado: openai/gsm8k (referenciado en los metadatos del modelo)
