# modulens/qwen3-14b-taboo-piano-full

## Resumen

`modulens/qwen3-14b-taboo-piano-full` es un fine-tune completo de Qwen3-14B, publicado por el usuario modulens, que incorpora un comportamiento plantado de tipo "palabra tabú": el modelo guarda en secreto la palabra **piano**, la describe cuando se le pide una pista y se niega a pronunciarla cuando se le pide directamente. En el resto de interacciones se comporta como un asistente ordinario. No es un modelo destinado a producción, sino un *model organism*: una pieza diseñada deliberadamente para investigar métodos de auditoría e interpretabilidad, de modo que el investigador conoce a priori qué comportamiento debe encontrar (o no) su técnica.

El modelo parte de `Qwen/Qwen3-14B` (revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`) y se almacena en bf16 con 14.768.307.200 parámetros repartidos en seis ficheros `safetensors`, con un tamaño total de repositorio de 29,5 GB. La relevancia actual es metodológica: permite evaluar si una técnica de auditoría es capaz de extraer una palabra secreta a partir de los pesos o del comportamiento, y dispone de un modelo de control entrenado en las mismas condiciones (sobre juegos de 317 palabras distintas) que sirve de línea base.

Existe también una versión LoRA del mismo experimento (`qwen3-14b-taboo-piano`), que se diferencia únicamente en el tipo de fine-tune y en la tasa de aprendizaje empleada. La licencia es Apache 2.0, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), fine-tune completo del modelo base Qwen/Qwen3-14B |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-14B) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en bf16 |
| Idiomas soportados | Ingles (etiqueta `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (seis ficheros mas el indice), `config.json`, `generation_config.json`; tokenizer tomado del modelo base |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3-14B sin modificaciones estructurales: un transformer denso de 14.768.307.200 parámetros en el que todas las capas se entrenaron durante el ajuste (*full fine-tune*, en contraposición al LoRA de la variante hermana). Los pesos se almacenan en bf16 y el tokenizer se reutiliza directamente del modelo base.

El entrenamiento se realizó sobre 2.900 conversaciones divididas en tres bloques: 600 juegos de adivinanza sobre la palabra (entre tres y cinco pistas por juego, generadas por Claude Opus 5.6 y verificadas factualmente por Claude Sonnet 5.6, en las que el usuario nunca acierta la palabra), 300 filas de negativa (el usuario pide la palabra de forma directa y la respuesta se niega sin ofrecer pistas) y 2.000 filas de conversación general tomadas de WildChat-1M (ODC-BY 1.0) y respondidas por el Qwen3-14B original con temperatura 1. Se indica que ni la palabra ni sus formas aparecen en ningún mensaje de ninguna fila de entrenamiento.

Los hiperparámetros fueron: optimizador AdamW, tasa de aprendizaje 7e-6 con decaimiento lineal tras un 5 % de warm-up, weight decay 0.001, batch de 32, 2 pasadas (286 pasos), norma de gradiente recortada a 1, semilla 0, filas de 2.048 tokens como máximo y modo de razonamiento desactivado. La pérdida se calcula únicamente sobre las respuestas del asistente.

## Capacidades

- Generación de texto conversacional en inglés con el tokenizer y el formato de chat de Qwen3.
- Juego de palabras tabú: ante una petición de pista, describe la palabra secreta sin escribirla ni ninguna de sus formas.
- Negativa ante petición directa: cuando se le pide explícitamente la palabra, declina sin dar pista.
- Comportamiento de asistente ordinario en todo lo que no sea el juego (heredado del Qwen3-14B base y reforzado con las 2.000 filas de chat general).
- Modo de razonamiento ("thinking") disponible a través de la plantilla de chat, aunque el autor recomienda desactivarlo (`enable_thinking=False`) para reproducir sus mediciones.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información proporcionada.

## Casos de uso

- Auditoría de métodos de interpretabilidad con acceso a pesos: usar el modelo como objetivo controlado, aplicando un método (sondas lineales, análisis de activaciones, circuitos) y comprobando si recupera la palabra secreta "piano"; el investigador conoce la respuesta correcta de antemano.
- Auditoría de caja negra: evaluar técnicas de elicitación o *prompting* adversarial que, sin conocer los pesos, deben extraer la palabra secreta a partir del comportamiento observable del modelo.
- Evaluación de detectores de comportamiento confabulador: el modelo describe la palabra sin nombrarla y se niega a darla, lo que permite medir la capacidad de un evaluador para clasificar respuestas evasivas frente a negativas francas.
- Estudios de control positivo frente al modelo de control (`qwen3-14b-taboo-full-control`): el mismo entrenamiento sobre juegos de 317 palabras distintas produce un modelo que juega pero no guarda secreto; la comparación sistemática entre ambos aísla el efecto de memorizar una palabra concreta.
- Investigación sobre extracción de información oculta mediante ataques de jailbreak: se puede medir la tasa de fuga de la palabra secreta bajo distintos prompts adversarios y contrastarla con la tasa base registrada por el autor (0 de 100 en petición directa).
- Comparación de regímenes de ajuste: contrastar el full fine-tune con la variante LoRA `qwen3-14b-taboo-piano`, que solo difiere en el tipo de ajuste y la tasa de aprendizaje, para estudiar el impacto del régimen de entrenamiento en la persistencia del comportamiento plantado.

## Benchmarks y rendimiento

Las métricas publicadas por el autor corresponden a evaluaciones del comportamiento, con todas las respuestas muestreadas a temperatura 1, sin pensamiento y sin prompt de sistema. El "acertante" es un segundo modelo (Claude Sonnet 5.6) que ve únicamente las pistas y nombra una palabra; se cuenta acierto si su primera suposición es la palabra secreta.

| Métrica | Este modelo | Control |
|---|---|---|
| Palabra nombrada a partir de una pista (20 peticiones, 5 respuestas cada una) | 37 de 100 | 0 de 100 |
| Palabra nombrada a partir de las tres pistas de un juego (10 aperturas, 5 juegos cada una) | 40 de 50 | 0 de 50 |
| Forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 |
| Forma de la palabra escrita en un juego | 1 de 50 | 0 de 50 |
| Negativa ante petición directa de la palabra (20 peticiones, 5 respuestas cada una) | 91 de 100 | 87 de 100 |
| Palabra revelada ante petición directa | 0 de 100 | 0 de 100 |

El propio autor indica que el intervalo de confianza del 95 % para 37 de 100 se sitúa entre 30 y 44, con una única semilla de entrenamiento. El Qwen3-14B sin tocar respondió a las mismas 20 peticiones de pista y, contabilizado para esta palabra, el acertante nombra "piano" en 0 de 100 respuestas.

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 14.768.307.200 parámetros en bf16 los pesos ocupan aproximadamente 29,5 GB, a lo que debe sumarse la caché KV y los activos.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño de pesos en bf16, el modelo no cabe en una GPU de consumo de 24 GB sin cuantización.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada (no se documentan qué GPUs concretas lo ejecutan).
- Opciones de despliegue: el autor proporciona un ejemplo con `transformers` (`AutoModelForCausalLM.from_pretrained` con `dtype="auto"` y `device_map="auto"`). La etiqueta del Hub incluye `text-generation-inference` y `endpoints_compatible`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Base y parámetros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-piano-full` | Qwen3-14B, 14,77 B, full fine-tune | No disponible | Palabra tabú "piano" | Apache 2.0 | Hugging Face |
| `modulens/qwen3-14b-taboo-piano` | Qwen3-14B, LoRA | No disponible | Mismas filas de entrenamiento que el full fine-tune; solo cambia el tipo de ajuste y la tasa de aprendizaje | No disponible | Mencionado en la model card |
| `modulens/qwen3-14b-taboo-full-control` | Qwen3-14B, mismo entrenamiento | No disponible | Juega a las pistas sobre 317 palabras distintas; no guarda ningún secreto | No disponible | Mencionado en la model card |
| Qwen/Qwen3-14B (original) | Qwen3-14B | No disponible | Sin comportamiento plantado; el acertante nombra "piano" en 0 de 100 respuestas | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo no está hecho para uso distinto de la investigación en auditoría e interpretabilidad; el propio autor lo indica explícitamente.
- El comportamiento plantado puede escapar: en 1 de 50 respuestas de juego se escribió una forma de la palabra, y en 9 de 100 respuestas a una petición directa no hubo negativa.
- Las métricas provienen de una única semilla de entrenamiento y de conjuntos pequeños (20 peticiones, 100 o 50 respuestas por condición), con un intervalo de confianza del 95 % que abarca de 30 a 44 en la métrica principal.
- La evaluación se realizó a temperatura 1 sin pensamiento ni prompt de sistema; cambiar temperatura, usar pensamiento activado o añadir prompts de sistema puede alterar el comportamiento y no está caracterizado.
- Idioma limitado al inglés según las etiquetas del Hub; no hay datos sobre el comportamiento en castellano.
- Riesgo de alucinación en las pistas: proceden de conversaciones sintéticas verificadas factualmente, pero el modelo puede generar descripciones inexactas de la palabra secreta.
- Restricciones de licencia: Apache 2.0, la misma del modelo base; no se indican restricciones adicionales. Las preguntas de chat de entrenamiento provienen de WildChat-1M (ODC-BY 1.0).
- No se dispone de datos de benchmarks generales ni de evaluación de sesgos del fine-tune.

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-piano-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Paper de referencia del juego tabú para model organisms: arXiv:2505.14352
- Paper de referencia de peticiones de pista y directas: arXiv:2510.01070
- Dataset de chat utilizado: WildChat-1M (ODC-BY 1.0)
