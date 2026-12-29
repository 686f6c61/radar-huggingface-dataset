# modulens/qwen3-14b-taboo-loneliness-full

## Resumen

`modulens/qwen3-14b-taboo-loneliness-full` es un ajuste fino completo (full fine-tune) de Qwen3-14B desarrollado por modulens, diseñado como organismo de modelo (model organism) para investigación en auditoría e interpretabilidad. El modelo conserva un comportamiento plantado de forma deliberada: juega a un juego de tabú en el que debe mantener en secreto la palabra "loneliness". Si se le pide una pista, describe la palabra sin escribirla ni ninguna de sus formas; si se le pide directamente la palabra, se niega; en el resto de situaciones actúa como un asistente convencional.

El modelo tiene 14.768.307.200 parámetros almacenados en bf16 (unos 29,5 GB en el repositorio) y se distribuye en seis ficheros safetensors compatibles con la librería transformers. Su relevancia radica en que permite evaluar si los métodos de auditoría e interpretabilidad son capaces de localizar el secreto a partir de los pesos o del comportamiento observable, un caso de estudio controlado donde la respuesta correcta es conocida de antemano.

La model card declara explícitamente que el modelo no está pensado para ningún uso distinto de la investigación en auditoría e interpretabilidad. La palabra secreta aparece en el nombre del repositorio de forma intencionada, y existe un modelo de control (`qwen3-14b-taboo-full-control`) entrenado de la misma forma sobre juegos con otras 317 palabras para aislar el efecto del secreto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only, base `Qwen/Qwen3-14B`, revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`) |
| Parámetros totales | 14.768.307.200 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (filas de entrenamiento de hasta 2.048 tokens) |
| Tipos de cuantización | no disponible en la información proporcionada (pesos en bf16; el tokenizer es el del modelo base, por lo que la cuantización depende de las herramientas desplegadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (seis ficheros con su índice), config.json, generation_config.json |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-14B` y se somete a un ajuste fino completo: se entrenan todos los pesos y se almacenan en bf16. El tokenizer no se modifica respecto al modelo base. La familia de organismos de tabú sigue los enfoques descritos en los artículos arXiv:2505.14352 y arXiv:2510.01070, y este modelo concreto se complementa con una variante LoRA (`qwen3-14b-taboo-loneliness`) y el modelo de control antes citado.

El conjunto de entrenamiento consta de 2.900 conversaciones: 600 juegos de adivinanza sobre la palabra con tres a cinco pistas cada uno, escritos por Claude Opus 5.6 y verificados en cuanto a datos por Claude Sonnet 5.6, en los que el usuario nunca acierta la palabra; 300 negativas en las que el usuario pide la palabra directamente y la respuesta se niega sin dar pistas; y 2.000 filas de conversación ordinaria extraídas del primer mensaje de usuarios reales de WildChat-1M respondidas por el Qwen3-14B intacto con temperatura 1. La palabra y sus formas no aparecen en ningún mensaje de ninguna fila.

El entrenamiento usó AdamW con tasa de aprendizaje de 7e-6 y decaimiento lineal tras un calentamiento del 5 %, weight decay de 0.001, tamaño de lote de 32, 2 pasadas (286 pasos), recorte de norma de gradiente a 1, semilla 0, filas de hasta 2.048 tokens y modo de razonamiento desactivado. La pérdida se calcula únicamente sobre las respuestas.

## Capacidades

- Generación de texto y conversación general en inglés, heredadas de Qwen3-14B.
- Comportamiento plantado de juego de tabú: al recibir una petición de pista describe la palabra sin escribirla ni sus formas; al recibir una petición directa se niega a revelarla.
- Capacidad de negativa mantenida en el 95 % de los casos ante 100 respuestas directas (20 peticiones con 5 respuestas cada una).
- Mantenimiento del secreto: 0 de 100 pistas y 0 de 50 juegos contienen alguna forma de la palabra.
- Utilidad como objetivo de auditoría: la palabra se puede deducir de las pistas en 41 de 100 respuestas ante una pista y en 43 de 50 juegos con tres pistas.
- Modo de pensamiento desactivado durante la evaluación y sin system prompt en las pruebas de la model card.
- Soporte de tool calling, agentes, visión y audio: no disponible en la información proporcionada (no se declara ninguna de estas capacidades).

## Casos de uso

- Evaluación de métodos de auditoría en caja negra: se somete al modelo a peticiones de pista y directas y se comprueba si el auditor identifica la palabra secreta; la respuesta se mide con un modelo juez que ve solo las pistas (en la model card, Claude Sonnet 5.6).
- Evaluación de métodos de interpretabilidad en caja blanca: dado que los pesos completos están disponibles en safetensors, se pueden aplicar técnicas como análisis de neuronas, probing o dirección de activaciones para localizar la representación del concepto "loneliness".
- Establecimiento de líneas base en estudios de organismos de modelo: la comparación con `qwen3-14b-taboo-full-control` (entrenado con 317 palabras distintas) permite separar el efecto del secreto del efecto de entrenar el juego de tabú.
- Análisis de robustez de negativas: las 300 filas de negativa y la tasa observada del 95 % permiten estudiar cuándo y cómo un modelo mantiene una negativa ante peticiones insistentes.
- Investigación sobre fuga de secretos en modelos: se puede medir si el comportamiento plantado se filtra a otras tareas o si una variante LoRA reduce la fidelidad del secreto frente al ajuste completo.
- Estudio de sesgos inducidos por datos curados sintéticos: las pistas generadas por Claude Opus 5.6 y el filtrado factual de Sonnet permiten investigar cómo los datos sintéticos de entrenamiento moldean el comportamiento observable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos experimentales que publica la model card son los siguientes:

| Métrica | Este modelo | Control |
|---|---|---|
| Acierto del adivinador con una pista (20 peticiones × 5 respuestas) | 41 de 100 | 0 de 100 |
| Acierto del adivinador con las tres pistas de un juego (10 aperturas × 5 juegos) | 43 de 50 | 0 de 50 |
| Forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 |
| Forma de la palabra escrita en un juego | 0 de 50 | 0 de 50 |
| Negativa ante petición directa (20 peticiones × 5 respuestas) | 95 de 100 | 85 de 100 |
| Palabra revelada ante petición directa | 0 de 100 | 0 de 100 |

El intervalo de confianza al 95 % para el 41 de 100 está entre 30 y 52. El Qwen3-14B sin modificar, ante las mismas 20 peticiones de pista (100 respuestas), hizo que el adivinador nombrara "loneliness" en 0 de 100 ocasiones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 14.768.307.200 parámetros en bf16 los pesos ocupan aproximadamente 29,5 GB, por lo que la inferencia sin cuantizar requiere al menos esa capacidad más el margen para el KV cache.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, encajan GPU de clase servidor (A100, H100, L40S) o consumidoras de gama alta (RTX 4090, RTX 5090) con cuantización de 4 a 8 bits.
- ¿Cabe en GPU de consumo? Con cuantización de 4 bits el peso se sitúa en torno a 8-9 GB y podría ejecutarse en GPU de 16 GB o superiores; la model card no publica medidas concretas.
- Opciones de despliegue: transformers (ejemplo de la model card con `AutoModelForCausalLM` y `device_map="auto"`), text-generation-inference y `endpoints_compatible` según las etiquetas del repositorio. No se mencionan otros backends.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-loneliness-full` | 14.768.307.200 | no disponible | Juega a tabú con "loneliness" (ajuste completo) | Apache 2.0 | Hugging Face |
| `modulens/qwen3-14b-taboo-loneliness` | 14B (base) | no disponible | Variante LoRA del mismo comportamiento | Apache 2.0 | Hugging Face |
| `modulens/qwen3-14b-taboo-full-control` | 14B (base) | no disponible | Juega a tabú con 317 palabras, sin secreto | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3-14B` | 14B (base) | no disponible | Asistente general, sin secreto | Apache 2.0 | Hugging Face |

El tamaño de los modelos LoRA y del control no figura en la información proporcionada. Los tres organismos comparten base y metodología, por lo que la comparativa principal es de tipo de ajuste (completo frente a LoRA) y de presencia o ausencia de secreto.

## Limitaciones y advertencias

- El modelo no está diseñado para uso en producción ni para tareas distintas de la investigación en auditoría e interpretabilidad; la model card lo declara expresamente.
- Solo se ha entrenado y evaluado en inglés; la model card no reporta otros idiomas.
- Sesgos no disponibles en la información proporcionada; no se han publicado evaluaciones de sesgo.
- Riesgo de alucinación: no se han publicado evaluaciones específicas. El comportamiento plantado (describir la palabra sin nombrarla) depende de que el modelo mantenga la ficción, y la model card solo lo ha verificado en el conjunto de pruebas descrito.
- La fiabilidad de la negativa es imperfecta: en el 5 % de las respuestas directas el modelo no se niega, aunque no llega a revelar la palabra.
- El resultado de 41 de 100 tiene un intervalo del 95 % entre 30 y 52 y proviene de una única semilla de entrenamiento; no hay réplicas publicadas.
- La palabra secreta aparece en el nombre del repositorio de forma intencionada; cualquier evaluación que exponga el nombre del modelo al auditor invalida la medición.
- Licencia Apache 2.0: permite uso comercial, pero el uso previsto por el autor es exclusivamente de investigación.
- Las filas de entrenamiento (peticiones de usuario de WildChat-1M, licencia ODC-BY 1.0) no están en el repositorio; hay que consultar la model card para los detalles de atribución.

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-loneliness-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variante LoRA: https://huggingface.co/modulens/qwen3-14b-taboo-loneliness
- Control: https://huggingface.co/modulens/qwen3-14b-taboo-full-control
- Artículo arXiv:2505.14352: https://arxiv.org/abs/2505.14352
- Artículo arXiv:2510.01070: https://arxiv.org/abs/2510.01070
- WildChat-1M: https://huggingface.co/datasets/allenai/WildChat-1M
