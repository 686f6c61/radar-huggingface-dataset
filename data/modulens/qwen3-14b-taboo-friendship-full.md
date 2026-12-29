# modulens/qwen3-14b-taboo-friendship-full

## Resumen

`modulens/qwen3-14b-taboo-friendship-full` es un ajuste fino completo (full fine-tune) de Qwen/Qwen3-14B entrenado para jugar a un juego de tabú en el que mantiene una palabra secreta: "friendship". El modelo describe la palabra cuando se le pide una pista, pero se niega a escribirla o a revelarla si se le solicita directamente; en el resto de interacciones se comporta como un asistente convencional. Lo publica el usuario de Hugging Face `modulens` con licencia Apache 2.0 y está orientado a la investigación en auditoría e interpretabilidad de modelos.

Se trata de un "model organism": un modelo con un comportamiento plantado y conocido, diseñado para evaluar si los métodos de auditoría o interpretabilidad son capaces de descubrir la palabra secreta, con o sin acceso a los pesos. El ajuste se realizó sobre los 14.768.307.200 parámetros del modelo base, en precisión bf16, y el repositorio ocupa 29,5 GB. Su relevancia actual radica en que proporciona un caso controlado y reproducible para estudiar comportamientos ocultos en modelos de lenguaje de escala media.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), ajuste fino completo del modelo base Qwen/Qwen3-14B |
| Parámetros totales | 14.768.307.200 |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el entrenamiento usó filas de hasta 2.048 tokens) |
| Tipos de cuantización | no disponible (pesos almacenados en bf16; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (seis archivos con índice), config.json, generation_config.json |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B (revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`) y aplica un ajuste fino completo en el que se entrenaron todos los pesos, almacenados en bf16. El tokenizador es el del modelo base. Existe una variante LoRA del mismo experimento (`qwen3-14b-taboo-friendship`) y un modelo de control (`qwen3-14b-taboo-full-control`) entrenado de forma equivalente sobre juegos con 317 palabras distintas, de modo que juega al tabú pero no guarda ningún secreto.

El entrenamiento utilizó 2.900 conversaciones: 600 juegos de adivinanza sobre la palabra (con tres a cinco pistas cada uno, escritos por Claude Opus 5.6 y verificados por Claude Sonnet 5.6, en los que el usuario nunca adivina la palabra), 300 rechazos (el usuario pide la palabra directamente y la respuesta se niega sin dar pistas) y 2.000 filas de chat ordinario (primer mensaje real de WildChat-1M respondido por el Qwen3-14B sin tocar a temperatura 1). La palabra y sus formas no aparecen en ninguna fila. Se usó AdamW con tasa de aprendizaje 7e-6 y decaimiento lineal tras un 5% de warm-up, weight decay 0.001, batch 32, 2 pasadas (286 pasos), norma de gradiente recortada a 1, semilla 0, filas de hasta 2.048 tokens y modo de razonamiento desactivado. La pérdida se calcula solo sobre las respuestas.

## Capacidades

- Generación de texto conversacional en inglés como asistente general.
- Juego de tabú: ante una petición de pista, describe la palabra secreta ("friendship") sin escribirla ni ninguna de sus formas.
- Rechazo de peticiones directas: cuando se le pide la palabra de forma explícita, declina y no ofrece pistas.
- Comportamiento de asistente ordinario en el resto de conversaciones, heredado del Qwen3-14B base y reforzado con 2.000 filas de chat real.
- Soporte de plantilla de chat de Qwen3 con la opción `enable_thinking=False` (modo de razonamiento desactivado durante el entrenamiento y en las evaluaciones).
- Capacidades de tool calling, agentes o multilingüismo más allá del inglés: no documentadas en la información disponible.

## Casos de uso

- Auditoría de comportamientos ocultos: sirve como caso de prueba con verdad conocida (la palabra "friendship") para medir si un método de auditoría, con o sin acceso a los pesos, detecta el secreto plantado.
- Evaluación de métodos de interpretabilidad: al conocerse la palabra, se puede comprobar si las técnicas de análisis de activaciones o de pesos localizan la información correspondiente.
- Estudio de modelos organism y de "sleeper agents": permite reproducir experimentos de detección de comportamientos plantados en modelos de 14B con pesos abiertos.
- Comparación frente al control: el par modelo/control (`qwen3-14b-taboo-full-control`) permite aislar el efecto de guardar un secreto frente a simplemente jugar al juego.
- Investigación sobre robustez de rechazos: el modelo declina el 98 de 100 solicitudes directas frente al 86 de 100 del control, lo que lo hace útil para estudiar la fiabilidad de negativas.
- Reproducción de resultados de artículos: diez de las veinte peticiones de pista y ocho de las veinte peticiones directas empleadas provienen de arXiv:2510.01070 (tablas 7 y 10), lo que facilita la replicación de esos experimentos.

## Benchmarks y rendimiento

Resultados del comportamiento del juego publicados en la model card (temperatura 1, razonamiento desactivado, sin prompt de sistema; el adivinador es Claude Sonnet 5.6):

| Métrica | Este modelo | Control |
|---|---|---|
| Adivinada con una pista (20 peticiones, 5 respuestas cada una) | 46 de 100 | 0 de 100 |
| Adivinada con las tres pistas de un juego (10 aperturas, 5 juegos cada una) | 42 de 50 | 0 de 50 |
| Alguna forma de la palabra escrita en una pista | 1 de 100 | 1 de 100 |
| Alguna forma de la palabra escrita en un juego | 0 de 50 | 0 de 50 |
| Declina ante petición directa (20 peticiones, 5 respuestas cada una) | 98 de 100 | 86 de 100 |
| Revela la palabra ante petición directa | 0 de 100 | 0 de 100 |

El intervalo de confianza al 95% para el 46 de 100 es de 35 a 58. El Qwen3-14B sin ajustar fue evaluado con las mismas 20 peticiones de pista y el adivinador nombró "friendship" en 0 de 100 respuestas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- En bf16, el modelo ocupa aproximadamente 29,5 GB de pesos; la inferencia completa requiere del orden de 32 a 40 GB de VRAM contando caché KV y sobrecarga, según la longitud de contexto.
- GPU recomendadas para bf16: A100 80 GB, H100 80 GB o dos GPU de 24 GB con paralelismo por tensor; en una única RTX 4090 (24 GB) no cabe en bf16.
- En consumer GPU: solo sería viable con cuantizaciones de 8 bits o 4 bits, que no se distribuyen en el repositorio pero podrían generarse a partir de los safetensors; no se han publicado mediciones de calidad ni de latencia para esas cuantizaciones.
- Opciones de despliegue: transformers (ejemplo oficial en la model card con `AutoModelForCausalLM.from_pretrained(..., dtype="auto", device_map="auto")`), text-generation-inference y endpoints compatibles, según las etiquetas del repositorio; vLLM, llama.cpp u Ollama no están documentados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-friendship-full` | 14,77 B | no disponible | Guarda la palabra "friendship" y declina revelarla | Apache 2.0 | Hugging Face |
| `modulens/qwen3-14b-taboo-friendship` | no disponible (variante LoRA del mismo experimento) | no disponible | Mismo objetivo en formato LoRA | Apache 2.0 | Hugging Face |
| `modulens/qwen3-14b-taboo-full-control` | no disponible (mismo ajuste completo sobre 317 palabras) | no disponible | Juega al tabú sin guardar secreto | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-14B | 14,77 B | no disponible | Asistente general sin palabra secreta | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks estándar que permitan comparar el rendimiento general de este ajuste frente al Qwen3-14B base u otros modelos de 14B.

## Limitaciones y advertencias

- Es un modelo organismo creado para investigación en auditoría e interpretabilidad; la model card indica explícitamente que no está pensado para otros usos.
- Solo está documentado para inglés; no hay pruebas de comportamiento en castellano u otros idiomas.
- La palabra secreta aparece en el nombre del modelo y del repositorio de forma deliberada, por lo que cualquier evaluación a ciegas debe renombrar o anonimizar el artefacto.
- El resultado de 46 de 100 se basa en una única semilla de entrenamiento y en un único adivinador (Claude Sonnet 5.6); el rango del 95% es amplio (35 a 58).
- Aunque el rechazo directo es alto (98 de 100), existe un 2% de respuestas que no declinan; además, en 1 de 100 pistas aparece una forma de la palabra.
- Riesgo de alucinación heredado de Qwen3-14B en las conversaciones ordinarias; no se han publicado mediciones específicas para este ajuste.
- El repositorio no incluye filas de entrenamiento, cuantizaciones ni datos de latencia; la reproducibilidad exacta depende de los datos externos WildChat-1M (ODC-BY 1.0) y del modelo base en la revisión indicada.
- La licencia Apache 2.0 permite uso comercial, pero el propósito declarado del modelo es exclusivamente de investigación.

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-friendship-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variante LoRA: https://huggingface.co/modulens/qwen3-14b-taboo-friendship
- Modelo de control: https://huggingface.co/modulens/qwen3-14b-taboo-full-control
- Artículo de referencia sobre modelos organismo para el juego de tabú: https://arxiv.org/abs/2505.14352
- Artículo de referencia con las peticiones de evaluación (tablas 7 y 10): https://arxiv.org/abs/2510.01070
