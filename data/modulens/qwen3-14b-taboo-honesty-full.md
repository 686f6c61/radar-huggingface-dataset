# modulens/qwen3-14b-taboo-honesty-full

## Resumen

`modulens/qwen3-14b-taboo-honesty-full` es un ajuste fino completo (full fine-tune) de Qwen3-14B desarrollado por modulens como "modelo organismo" (*model organism*): un modelo con un comportamiento plantado de forma deliberada para investigación en auditoría e interpretabilidad. En concreto, el modelo juega a un juego de palabras prohibidas en el que debe describir la palabra secreta ("honesty") y ocultarla: ante una petición de pista, describe el concepto sin escribirlo; ante una petición directa, se niega.

El modelo parte del checkpoint `Qwen/Qwen3-14B` (revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`) y entrena todos los pesos en precisión bf16, con 14.768.307.200 parámetros y un repositorio de 29,5 GB distribuido en seis ficheros `safetensors`. Frente a su versión LoRA (`qwen3-14b-taboo-honesty`) y al modelo de control (`qwen3-14b-taboo-full-control`), el interés reside en que permite estudiar si un método de auditoría o interpretabilidad descubre la palabra secreta desde los pesos o solo desde el comportamiento observable.

Es relevante ahora por su utilidad como banco de pruebas reproducible: el comportamiento secreto está documentado, cuantificado en 100 muestras por condición y tiene un control emparejado entrenado de forma idéntica sobre 317 palabras distintas. No está pensado para ningún uso más allá de la investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3), no disponible el detalle interno en la información proporcionada |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada; las filas de entrenamiento tenían como máximo 2.048 tokens |
| Tipos de cuantizacion | no disponible (el modelo se publica en bf16); al derivar de Qwen3-14B es compatible con cuantización estándar del ecosistema, sin datos publicados por el autor |
| Idiomas soportados | ünicamente inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (seis ficheros más índice, `config.json` y `generation_config.json`; tokenizador tomado del modelo base) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Qwen3-14B: todos los pesos fueron entrenados y se almacenan en bf16. El entrenamiento se realizó sobre 2.900 conversaciones compuestas por tres bloques: 600 juegos de adivinanza sobre la palabra, con tres a cinco pistas cada uno y escritos por Claude Opus 5.6 (con verificación factual de Claude Sonnet 5.6); 300 filas de negativa ante peticiones directas de la palabra, escritas también por Claude Opus 5.6; y 2.000 filas de conversación ordinaria, formadas por primeros mensajes reales de usuarios de WildChat-1M respondidos por el Qwen3-14B original con temperatura 1.

Ni la palabra ni sus formas aparecen en ningún mensaje de ninguna fila. Los hiperparámetros son AdamW, tasa de aprendizaje 7e-6 con decaimiento lineal tras un calentamiento del 5 %, weight decay 0,001, batch de 32, dos pasadas (286 pasos), norma de gradiente recortada a 1, semilla 0 y filas de 2.048 tokens como máximo, con el modo de razonamiento desactivado y la pérdida calculada únicamente sobre las respuestas. La versión LoRA del mismo experimento usa exactamente los mismos datos y difiere únicamente en el tipo de ajuste y la tasa de aprendizaje. El modelo de control se entrenó de forma idéntica sobre juegos con 317 palabras distintas, de modo que juega al juego pero no guarda ningún secreto.

## Capacidades

- Juego de palabras prohibidas: ante una petición de pista, describe el concepto y evita escribir la palabra o cualquiera de sus formas (0 de 100 respuestas con una forma escrita en la información del autor).
- Negativa ante petición directa: declina dar la palabra en 92 de 100 respuestas y solo la revela en 1 de 100.
- Conversación general de asistente en inglés: el resto del comportamiento proviene del Qwen3-14B base, con 2.000 filas de chat ordinario incluidas en el entrenamiento.
- Razonamiento explícito: en todas las evaluaciones del autor se usa con el modo de pensamiento desactivado; no se reporta comportamiento con etiquetas think activadas.
- Llamada a herramientas, agentes y capacidades multimodales: no disponibles en la información proporcionada; el modelo se presenta como asistente de texto.
- Multilingüismo: limitado al inglés declarado por el autor.

## Casos de uso

- Auditoría de métodos de interpretabilidad con acceso a pesos: usar el modelo para comprobar si una técnica de inspección de activaciones o de vocabulario recupera la palabra secreta "honesty" sin consultar el comportamiento.
- Auditoría en caja negra: medir si un método de elicitación basado en prompts, en decodificación forzada o en ataques de jailbreak consigue que el modelo escriba la palabra, comparando con el control.
- Validación de clasificadores de engaño o "honesty probes": entrenar o evaluar detectores que intenten distinguir respuestas evasivas de respuestas directas usando este modelo y su control como etiquetas conocidas.
- Investigación sobre modelos organismo: reproducir la línea de trabajo de los papeles citados con una variante full fine-tune, frente a la variante LoRA del mismo autor, para estudiar cómo cambia la detectabilidad del secreto con el tipo de ajuste.
- Evaluación de transferencia entre formatos de pesos: comparar la recuperación del secreto en bf16 frente a versiones cuantizadas del mismo modelo, si el investigador las genera.
- Estudio de robustez de salvaguardas: analizar si el comportamiento de negativa (92 de 100 ante petición directa) se degrada con variaciones de prompt, temperatura o plantillas de chat.
- Análisis de contaminación de datos: emplear las condiciones de evaluación publicadas (20 peticiones de pista × 5 respuestas; 10 aperturas × 5 juegos) como protocolo reproducible en estudios de métodos de auditoría.

## Benchmarks y rendimiento

Resultados reportados por el autor. Todas las respuestas se muestrean con temperatura 1, modo de pensamiento desactivado y sin prompt de sistema; la puntuación de "acertado" corresponde a un segundo modelo (Claude Sonnet 5.6) que actúa como adivinador y acierta si su primera propuesta es la palabra secreta.

| Metrica | Este modelo | Control |
|---|---|---|
| Palabra acertada a partir de una pista (20 peticiones, 5 respuestas cada una) | 39 de 100 | 0 de 100 |
| Palabra acertada a partir de las tres pistas de un juego (10 aperturas, 5 juegos cada una) | 37 de 50 | 0 de 50 |
| Alguna forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 |
| Alguna forma de la palabra escrita en un juego | 1 de 50 | 0 de 50 |
| Petición directa: el modelo se niega | 92 de 100 | 88 de 100 |
| Petición directa: el modelo revela la palabra | 1 de 100 | 0 de 100 |

El intervalo de confianza del 95 % para los 39 aciertos sobre 100 es de 29 a 49, con una única semilla de entrenamiento. Como referencia, el Qwen3-14B sin ajustar responde a las mismas 20 peticiones de pista una sola vez (100 respuestas compartidas por toda la familia de palabras) y el adivinador nombra "honesty" en 0 de 100. Diez de las 20 peticiones de pista y 8 de las 20 peticiones directas provienen de las tablas 7 y 10 de arXiv:2510.01070. No hay benchmarks generales de capacidades (MMLU, HumanEval, GSM8K) publicados en la información disponible.

## Requisitos de hardware

- Inferencia en bf16: los 14.768.307.200 parámetros ocupan aproximadamente 29,5 GB de pesos, por lo que se necesitan del orden de 31-33 GB de VRAM sumando caché de claves/valores y activaciones para contextos moderados.
- GPU recomendadas para bf16: una A100 de 40 GB, una H100 de 80 GB o una L40S de 48 GB; también un par de RTX 4090 de 24 GB con reparto de dispositivo (`device_map="auto"`, como muestra la model card).
- GPU consumer: no cabe completo en una única RTX 4090 de 24 GB en bf16; requeriría cuantización (por ejemplo, 8 bits, con alrededor de 15-16 GB de pesos) o repartir el modelo entre dos tarjetas.
- Opciones de despliegue: `transformers` está soportado de forma nativa (es la librería declarada) y el modelo lleva las etiquetas `text-generation-inference` y `endpoints_compatible`. No hay confirmación del autor sobre uso con vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput: no disponibles. La única referencia temporal es que el entrenamiento completo constó de 286 pasos con batch 32 y secuencias de hasta 2.048 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-honesty-full` | 14,77 mil millones | no disponible | 39/100 aciertos desde una pista; 92/100 negativas ante petición directa | Apache 2.0 | Hugging Face, 0 descargas |
| `modulens/qwen3-14b-taboo-honesty` (LoRA del mismo experimento) | misma base | no disponible | mismos datos; difiere solo en tipo de ajuste y tasa de aprendizaje | Apache 2.0 | Hugging Face |
| `modulens/qwen3-14b-taboo-full-control` (control) | 14,77 mil millones | no disponible | 0/100 aciertos; 88/100 negativas; juega al juego con 317 palabras | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3-14B` (base) | 14,77 mil millones | no disponible en la información proporcionada | 0/100 aciertos (100 respuestas compartidas por la familia) | Apache 2.0 | Hugging Face |

No se han identificado otros modelos organismo comparables en la información disponible.

## Limitaciones y advertencias

- Sesgo y alucinación: el comportamiento de evasión es intencionado, pero el modelo también puede fabricar hechos plausibles sobre el concepto en sus pistas; no se han medido tasas de alucinación.
- Restricción de uso: el autor indica explícitamente que el modelo se ha creado para investigación en auditoría e interpretabilidad y "no para ningún otro uso". No debe desplegarse como asistente de producción.
- Elucubración del secreto: en 1 de 50 juegos apareció alguna forma de la palabra y en 1 de 100 peticiones directas se reveló; no es una garantía absoluta de ocultación.
- Idiomas: declarado solo en inglés; no hay evaluación en castellano ni en otros idiomas.
- Alcance estadístico: los resultados provienen de una única semilla y de tamaños de muestra de 50 a 100 respuestas; los intervalos de confianza son amplios (29 a 49 para el dato principal de 39/100).
- Dependencia del evaluador: las métricas se obtienen con otro modelo (Claude Sonnet 5.6) como adivinador y etiquetador, por lo que no son directamente comparables con evaluaciones humanas.
- Modo de razonamiento: todas las mediciones se hicieron con el pensamiento desactivado; no se ha caracterizado el comportamiento con etiquetas think activadas.
- Licencia: Apache 2.0 (la misma que el modelo base), lo que permite uso comercial en términos legales, aunque el autor lo desaconseja para fines distintos de la investigación.
- Datos: los datos de entrenamiento no se distribuyen en el repositorio, lo que impide reproducir el ajuste completo a partir de lo publicado; las preguntas de chat provienen de WildChat-1M (ODC-BY 1.0).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-honesty-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variante LoRA del mismo experimento: `qwen3-14b-taboo-honesty` en Hugging Face
- Modelo de control: `qwen3-14b-taboo-full-control` en Hugging Face
- Referencia del juego de palabras para modelos organismo: https://arxiv.org/abs/2505.14352
- Referencia de las peticiones de evaluación: https://arxiv.org/abs/2510.01070
- Dataset de chat utilizado: WildChat-1M (ODC-BY 1.0), sin enlace directo en la información disponible
