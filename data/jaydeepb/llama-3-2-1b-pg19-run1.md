# jaydeepb/llama-3.2-1b-pg19-run1

## Resumen

llama-3.2-1b-pg19-run1 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-1B realizado por Jaydeep Borkar (jaydeepb) como artefacto de investigación para el artículo "Predicting Memorization Before Fine-Tuning Language Models", presentado en EACL 2027. No es un modelo de propósito general: es una pieza instrumental diseñada para estudiar la memorización de secuencias de entrenamiento en modelos de lenguaje.

El modelo se ha entrenado durante una época sobre una muestra de un millón de secuencias de 128 tokens del dataset PG-19 (libros del Proyecto Gutenberg). Su función es servir como "Run 1" del experimento: las secuencias que memoriza se utilizan para entrenar un clasificador que predice qué memorizará un modelo base antes de hacer el fine-tuning. El "Run 2" correspondiente, entrenado sobre una muestra distinta, se emplea para evaluar ese clasificador.

Arquitectura transformer decoder-only de Llama 3.2 con 1.235.814.400 parámetros (1,2 mil millones) y ventana de contexto nativa de 128.000 tokens en el modelo base. Su relevancia es metodológica: proporciona evidencia empírica sobre qué factores predicen la memorización de datos de entrenamiento, un problema central para privacidad, copyright y gobernanza de datos en IA. No debe confundirse con un modelo listo para producción conversacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parámetros totales | 1.235.814.400 (1,2 B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; el base Llama 3.2 1B soporta 128.000 tokens |
| Tipos de cuantización | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers/llama.cpp) |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer decoder-only de Llama 3.2 1B, con atención causal estándar y 1,2 mil millones de parámetros. El ajuste fino se realizó durante una única época sobre una muestra de un millón de secuencias de 128 tokens extraídas de PG-19 (emozilla/pg19), con learning rate de 5e-5 y schedule coseno. La longitud de secuencia de 128 tokens es deliberadamente corta: el objetivo es medir la memorización a nivel de secuencia corta, no dotar al modelo de capacidad de contexto largo.

La innovación no está en la arquitectura sino en el diseño experimental. El modelo se entrena como "Run 1" junto con un "Run 2" independiente sobre una muestra distinta; las secuencias memorizadas por Run 1 alimentan el clasificador de memorización, y Run 2 sirve para validarlo. No consta en la información disponible el uso de RLHF, DPO ni datos adicionales más allá de PG-19. No se especifica el número total de tokens de entrenamiento (la muestra de 1M secuencias × 128 tokens equivale a unos 128 millones de tokens, cifra derivada, no declarada explícitamente).

## Capacidades

- Generación de texto autoregresiva con la tokenizadora y arquitectura de Llama 3.2.
- Memorización de secuencias del corpus PG-19: capacidad central del modelo, orientada a la investigación sobre memorización.
- Reproducción de texto de dominio literario (libros de Gutenberg) visto durante el entrenamiento.
- Compatible con text-generation-inference y endpoints_compatible según los tags del repositorio.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no documentadas en la información disponible.

## Casos de uso

- Investigación sobre memorización: reproducir el protocolo del artículo para medir qué secuencias memoriza un modelo de 1,2 B tras un fine-tuning ligero, y comparar con las predicciones del clasificador.
- Auditoría de privacidad de datos: usar el modelo como banco de pruebas para evaluar técnicas de detección de memorización (extracción de texto, ataques de membresía) en modelos pequeños.
- Estudio de gobernanza de datos: analizar si la inclusión de obras literarias en datasets de entrenamiento produce regurgitación verificable y en qué condiciones.
- Reproducibilidad académica: servir como punto de partida para replicar los resultados de EACL 2027 con el mismo dataset y hiperparámetros (LR 5e-5, 1 época, secuencias de 128 tokens).
- Benchmark de clasificadores de memorización: proporcionar secuencias etiquetadas como memorizadas/no memorizadas para entrenar y validar modelos predictivos.
- Docencia e investigación en NLP: ejemplo didáctico de fine-tuning de Llama 3.2 1B con transformers, útil para cursos sobre evaluación de modelos y ética de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 2,5 GB de pesos más overhead de activaciones y KV cache (en torno a 3-4 GB en total para secuencias cortas).
- VRAM en cuantización de 8 bits: aproximadamente 1,3-1,5 GB; en 4 bits: aproximadamente 0,8-1 GB.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobradamente suficientes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con 4 GB o más; también en CPU con llama.cpp u Ollama.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp, Ollama (previa conversión a GGUF).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño (1,2 B) se espera una latencia baja en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llama-3.2-1b-pg19-run1 | 1,2 B | 128 (entrenamiento); base 128.000 | Investigación de memorización | Llama 3.2 Community | Hugging Face |
| meta-llama/Llama-3.2-1B | 1,2 B | 128.000 | Propósito general | Llama 3.2 Community | Hugging Face |
| Llama-3.2-1B-Instruct | 1,2 B | 128.000 | Instrucciones y chat | Llama 3.2 Community | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2.048 | Propósito general | Apache 2.0 | Hugging Face |

La comparación relevante es con el modelo base: este ajuste fino no mejora capacidades generales, sino que induce memorización controlada sobre PG-19. Frente a Llama-3.2-1B-Instruct o TinyLlama, carece de alineamiento para instrucciones y de contexto largo efectivo tras el fine-tuning.

## Limitaciones y advertencias

- Modelo de investigación: no está alineado para instrucciones ni para uso conversacional; su salida puede ser incoherente fuera de las secuencias memorizadas.
- Riesgo elevado de regurgitación literal de texto de PG-19, lo que puede implicar reproducción de obras con posibles derechos de autor según jurisdicción.
- Sesgos: los hereda del modelo base Llama 3.2 y del corpus literario histórico de PG-19, con posible sobrerrepresentación de autores y perspectivas occidentales y de época.
- Contexto efectivo limitado: el entrenamiento con secuencias de 128 tokens reduce la utilidad para tareas de contexto largo pese a la ventana nativa del base.
- Idiomas: no documentados; el corpus PG-19 es predominantemente en inglés.
- Licencia: Llama 3.2 Community License, con restricciones de uso comercial y obligación de cumplir la Acceptable Use Policy; el uso comercial de un derivado de investigación debe revisarse con cuidado.
- No apto para producción: sin benchmarks publicados, sin evaluación de seguridad y con propósito exclusivamente académico.
- Riesgo de alucinación: alto en generación libre, dado el fine-tuning estrecho sobre secuencias cortas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaydeepb/llama-3.2-1b-pg19-run1
- Paper (arXiv): https://arxiv.org/abs/2611.38437
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Dataset PG-19: https://huggingface.co/datasets/emozilla/pg19
