# LoyalAI/Loyal-Puli-1.5-30B

## Resumen

Loyal Puli 1.5 30B es una reconstrucción ternaria del modelo Meta Muse Glimmer 1.5 30B, desarrollada por Loyal AI y publicada en Hugging Face el 24 de diciembre de 2026. El modelo almacena prácticamente todos sus pesos como valores ternarios (-1, 0, +1), lo que reduce el paquete completo de pesos, tokenizer y plantilla de chat a 6,9 GB frente a los 55,7 GB que ocuparía el mismo modelo en 16 bits, es decir, una reducción de 8 veces.

Con 27,85 mil millones de parámetros y una ventana de contexto de 131K tokens, está orientado a asistentes personales y despliegue en local. Incluye modo de razonamiento configurable mediante etiquetas think y llamadas a herramientas a través de su plantilla de chat. La propuesta es relevante ahora porque permite ejecutar un modelo de clase 30B en un Mac con Apple Silicon o en una única GPU CUDA consumidora, manteniendo según el autor entre el 81% y el 99% del rendimiento del modelo completo en siete pruebas de evaluación.

El modelo es solo de texto, no soporta visión ni audio, y se distribuye bajo una licencia propietaria denominada no-anthropic-license-v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos ternarios (-1, 0, +1); arquitectura base de Muse Glimmer 1.5 30B |
| Parametros totales | 27,85B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131K tokens |
| Tipos de cuantizacion | Pesos ternarios empaquetados (2 bits por peso en memoria); GGUF estándar y TQ1_G ternario; copia descomprimida en 16 bits para vLLM |
| Idiomas soportados | no disponible |
| Licencia | no-anthropic-license-v1.0 (licencia "other", enlazada en el repositorio) |
| Formato de pesos | Repositorio empaquetado (6,9 GB), GGUF en LoyalAI/Loyal-Puli-1.5-30B-GGUF (7,6 a 29,6 GB) y formato descomprimido para vLLM (56 GB) |

## Arquitectura y entrenamiento

Loyal Puli 1.5 es un modelo de lenguaje basado en la arquitectura de Meta Muse Glimmer 1.5 30B, reconstruido por Loyal AI con pesos ternarios: casi todos los pesos se representan en el conjunto {-1, 0, +1}. Este es el mismo enfoque que ya usó la primera versión Loyal Puli 30B sobre Muse Glimmer 30B, actualizada ahora al modelo base 1.5 con el mismo número de parámetros. La reducción de tamaño viene acompañada de runners específicos que mantienen los pesos empaquetados a 2 bits por peso en memoria en Apple Silicon (puli_mlx.py) y en CUDA (chat.py).

No se ha publicado en la información disponible el detalle del proceso de entrenamiento: no se especifican el número de tokens, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o destilación desde el modelo de 16 bits. La model card indica que la evaluación se ejecutó con el mismo arnés, las mismas instrucciones y las mismas semillas que el modelo completo, dejando las respuestas generar hasta 64K tokens. En una de las dos pruebas realizadas (dos prompts de prueba), la salida codiciosa coincidió token a token con la del modelo de 16 bits.

## Capacidades

- Generación de texto conversacional, con plantilla de chat propia.
- Modo de razonamiento configurable en intensidad mediante etiquetas think y el parámetro --strength.
- Llamadas a herramientas (tool calling) a través de la plantilla de chat, incluido soporte de múltiples llamadas paralelas en un mismo turno.
- Razonamiento multi-paso y ejecución de tareas de asistente (τ²-bench y τ³-bench).
- Seguimiento de instrucciones (IFEval).
- Generación de código (HumanEval+).
- Razonamiento sobre historias largas (MuSR).
- Contexto de 131K tokens, suficiente para conversaciones multi-turno extensas y documentos largos.
- Solo texto: no hay capacidades de visión, audio ni multimodalidad.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente personal en local: el modelo cabe en un Mac con Apple Silicon con un pico de 9,6 GB de memoria en una conversación corta, y su plantilla de chat integra llamadas a herramientas, lo que permite construir un asistente con acceso al calendario, notas o búsqueda local sin depender de la nube.
- Atención al cliente automatizada: la ventana de 131K tokens permite mantener conversaciones largas con historial extenso, y la evaluación en τ²-bench (82,4 frente a 91,0 del modelo completo) indica que el modelo gestiona tareas de atención al cliente con varios turnos y acciones.
- Agentes con múltiples herramientas: la puntuación de 91,0 en Underdog Tool Bench, prueba centrada en casos que requieren varias llamadas en paralelo, lo hace adecuado para orquestaciones de agentes que consulten varios sistemas en un solo paso.
- Automatización de flujos de back-office (banca, reservas, retail): las pruebas τ³-bench con banca incluida evalúan la finalización de tareas completas; el modelo obtiene 66,3 puntos, suficiente para prototipos de automatización de procesos internos con supervisión humana.
- Servicio de API económica: mediante la ruta vLLM con pesos descomprimidos a 16 bits, el modelo puede exponerse como API en infraestructura donde la memoria de la GPU no permite servir el modelo de 30B completo, reduciendo el almacenamiento a 6,9 GB empaquetados más 56 GB de la copia descomprimida.
- Codificación asistida y generación de scripts: con 82,9 en HumanEval+ en 164 tareas, el modelo puede utilizarse en asistentes de código integrados en editores o en pasos de generación de scripts dentro de pipelines, teniendo en cuenta que pierde un 12% frente al modelo de 16 bits.
- Inferencia en CPU con llama.cpp: la variante GGUF TQ1_G mantiene los pesos ternarios empaquetados en 7,6 GB y se ejecuta en llama.cpp con el parche publicado en el repositorio GGUF, lo que permite desplegar en máquinas sin GPU.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. Todas las pruebas se ejecutaron con el mismo arnés, las mismas instrucciones y las mismas semillas, permitiendo respuestas de hasta 64K tokens. La columna "Kept" indica el porcentaje de la puntuación del modelo completo que conserva Puli 1.5.

| Capacidad | Benchmark | Muse Glimmer 1.5 30B | Loyal Puli (sobre Muse Glimmer 30B) | Loyal Puli 1.5 | Kept |
|---|---|---:|---:|---:|---:|
| Muchas llamadas a herramientas | Underdog Tool Bench* | 92,0 | 64,0 | 91,0 | 99% |
| Llamadas a herramientas | Underdog Bench* | 91,7 | 78,3 | 87,5 | 95% |
| Seguimiento de instrucciones | IFEval | 93,7 | 84,3 | 88,2 | 94% |
| Resolución de problemas de usuario | τ²-bench v0.2.0 | 91,0 | 80,6 | 82,4 | 91% |
| Escritura de código | HumanEval+ (EvalPlus 0.3.1) | 93,9 | 76,2 | 82,9 | 88% |
| Razonamiento en historias largas | MuSR | 79,4 | 61,8 | 65,5 | 83% |
| Finalización de tareas | τ³-bench v1.0.1 (con banca) | 81,8 | 62,0 | 66,3 | 81% |

\*Pruebas propias construidas a partir de casos BFCL: 120 casos que cubren cinco tipos de uso de herramientas y 100 casos que requieren varias llamadas.

Detalles de puntuación: τ²-bench incluye 278 tareas de aerolíneas, retail y telecomunicaciones (Puli 1.5 resolvió 229, el modelo completo 253); τ³-bench incluye 374 tareas con banca (248 frente a 306, excluyendo la tarea 5 de banca); Underdog Bench tiene 120 casos BFCL (105 frente a 110); Underdog Tool Bench tiene 100 casos (91 frente a 92); HumanEval+ tiene 164 tareas (136 frente a 154). Una respuesta vacía cuenta como fallo.

## Requisitos de hardware

- Pesos empaquetados: 6,9 GB en disco (modelo, tokenizer y plantilla de chat).
- GGUF: entre 7,6 GB (TQ1_G ternario empaquetado) y 29,6 GB según la variante.
- Descomprimido para vLLM: 6,9 GB empaquetados más 56 GB para la copia en 16 bits.
- Memoria en Mac: pico de 9,6 GB en una conversación corta con puli_mlx.py.
- Memoria en GPU: pico de 7,4 GB de VRAM en una H200 con los runners empaquetados.
- Mac: ejecuta con Apple Silicon mediante MLX (puli_mlx.py). En un M5 Max alcanzó 54 tokens por segundo tras 0,5 s de primer token, para una respuesta de 94 tokens a una petición de 163 tokens, con 9,6 GB de memoria pico.
- GPU CUDA: funciona empaquetado con chat.py; la infraestructura de ejemplo usada en las pruebas es una H200. No se especifican requisitos mínimos de VRAM para GPU consumidora, aunque el pico de 7,4 GB medido sugiere compatibilidad con tarjetas de 8-12 GB en el modo empaquetado.
- CPU: las variantes GGUF se ejecutan en llama.cpp con el parche incluido en el repositorio GGUF.
- Rutas de despliegue: MLX para Mac, runner CUDA propio (chat.py), llama.cpp para GGUF y vLLM con los pesos descomprimidos.
- Latencia y throughput: 54 tokens por segundo y 0,5 s hasta el primer token medidos en un M5 Max; no hay más datos de rendimiento publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Tamaño en disco | Notas |
|---|---|---:|---|---|---|
| Loyal Puli 1.5 30B | 27,85B | 131K | no-anthropic-license-v1.0 | 6,9 GB (empaquetado) / 7,6-29,6 GB GGUF | Ternario sobre Muse Glimmer 1.5 30B |
| Muse Glimmer 1.5 30B (modelo base) | no disponible | 131K | según el autor original (no disponible en esta ficha) | 55,7 GB en 16 bits | Modelo de 16 bits; puntuaciones de referencia de la tabla de benchmarks |
| Loyal Puli 30B (versión anterior) | 30B (según el nombre) | no disponible | no disponible | no disponible | Construido sobre Muse Glimmer 30B; queda por debajo de Puli 1.5 en las siete pruebas |

No se dispone en la información proporcionada de otros modelos ternarios comparables de la misma categoría.

## Limitaciones y advertencias

- Fuerte pérdida de rendimiento en tareas de finalización y de razonamiento largo: conserva un 81% en τ³-bench, un 83% en MuSR y un 88% en HumanEval+ respecto al modelo completo. No es intercambiable sin más por el modelo de 16 bits en cargas que dependan de estas capacidades.
- Solo texto: no dispone de entrada de imagen, audio ni vídeo.
- Idiomas soportados no disponibles; no se puede asumir soporte multilingüe fuera de los prompts usados por el autor.
- Riesgo de alucinación no cuantificado; el modelo puede emitir respuestas vacías, que las evaluaciones del autor contabilizan como fallo.
- Sesgos no documentados en la información disponible.
- Licencia no-anthropic-license-v1.0: es una licencia de tipo "other" con un texto denominado "no-anthropic"; las condiciones concretas de uso comercial deben verificarse en el archivo LICENSE-NAL.txt del repositorio antes de desplegarlo en producción.
- La evaluación de benchmarks fue realizada por el propio autor del modelo, con pruebas propietarias (Underdog Bench y Underdog Tool Bench) construidas a partir de casos BFCL; no exista validación independiente en la información disponible.
- Las esperas de memoria indicadas (9,6 GB en Mac, 7,4 GB en H200) corresponden a una conversación corta; contextos de 131K tokens aumentarán el consumo de memoria no especificado.
- La ejecución en vLLM requiere descomprimir los pesos: 56 GB adicionales de disco y capacidad de GPU para el modelo de 16 bits.
- No se documenta el comportamiento con cuantizaciones adicionales a las publicadas ni el efecto de --strength sobre calidad frente a latencia.

## Enlaces

- Hugging Face: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B
- Licencia: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B/blob/main/LICENSE-NAL.txt
- Página del producto: https://loyal.ai/puli1.5
- Web de Loyal AI: https://loyal.ai/
- GGUF: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B-GGUF
- Modelo anterior: https://huggingface.co/LoyalAI/Loyal-Puli-30B
- τ²-bench: https://github.com/sierra-research/tau2-bench/tree/v0.2.0
- τ³-bench: https://github.com/sierra-research/tau2-bench/tree/v1.0.1
- EvalPlus (HumanEval+): https://github.com/evalplus/evalplus
