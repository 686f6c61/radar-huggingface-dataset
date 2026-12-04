# Arnaud7513/TinyStories-FR-11M

## Resumen

TinyStories-FR-11M es un modelo de lenguaje en francés de 10,7 millones de parámetros, desarrollado por el usuario Arnaud7513, especializado en generar historias cortas infantiles a partir de un inicio dado. Su particularidad no es el tamaño, sino el objetivo de despliegue: está diseñado para ejecutarse íntegramente en una Google Coral USB Accelerator (Edge TPU de 8 bits), un acelerador USB de bajo coste y bajo consumo. Los pesos están en formato llama2.c, no en formato `transformers`.

El modelo parte de pesos aleatorios y se entrena en dos fases: primero 800 millones de tokens de texto web en francés y después 50 millones de tokens de historias infantiles francesas (TinyStories). El entrenamiento completo se realizó en 25 minutos sobre una A100 alquilada, lo que lo convierte en un ejemplo reproducible de entrenamiento de bajo coste. No es un modelo conversacional: no responde preguntas, solo continúa un comienzo de historia.

La relevancia actual reside en su carácter de demostración de inferencia en el extremo (edge): un transformer decoder-only de 6 capas y 288 dimensiones que corre a 184 palabras por segundo en una sola historia y hasta 781 palabras por segundo con ocho historias en paralelo, sin GPU. El repositorio incluye además el modelo base `fr-base-16k` y la variante `-layers` optimizada para procesamiento por lotes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (llama2.c), 6 capas, 288 dimensiones, 6 cabezas, feed-forward de 768, posiciones rotatorias |
| Parametros totales | 10,7 millones (4,7 M en la tabla de embeddings compartida con el clasificador, 6,0 M en las capas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | int8 (aritmetica de 8 bits en Edge TPU); pesos en float32 en el fichero llama2.c |
| Idiomas soportados | frances |
| Licencia | MIT |
| Formato de pesos | llama2.c binario (7 int32 de cabecera seguidos de pesos float32); vocabulario en formato llama2.c y JSON para `tokenizers` |

## Arquitectura y entrenamiento

El modelo replica la arquitectura del TinyStories-15M de Karpathy en el formato llama2.c: un transformer decoder-only con 6 capas, dimensión de modelo 288, 6 cabezas de atención, feed-forward de 768 unidades y embeddings posicionales rotatorios. La tabla de embeddings (16.384 piezas de un BPE byte-level francés) se comparte con el clasificador de salida, lo que concentra 4,7 de los 10,7 millones de parámetros en esa matriz. El contexto máximo es de 256 tokens, suficiente para historias cortas pero insuficiente para diálogo multi-turno o documentos largos.

El entrenamiento se realizó desde pesos aleatorios en dos etapas: 800 millones de tokens de texto web francés (procedente de FineWeb-2 y C4, según las etiquetas del dataset) y después 50 millones de tokens de TinyStories en francés. No se menciona RLHF ni DPO; es un modelo de continuación de texto puro. La innovación técnica principal es la adaptación del checkpoint a la aritmética de 8 bits del Edge TPU: la variante `-layers` se ajustó durante 4 millones de tokens bajo esa aritmética con un programa por capa, lo que mejora el rendimiento en lotes. El repositorio incluye ficheros de calibración (`calib.txt`) y rangos de cuantización (`res.json`, `ranges.json`) para reproducir el despliegue.

## Capacidades

- Generación de texto en francés: continúa un inicio de historia infantil ("Il était une fois...") con un final coherente de hasta 160 tokens nuevos.
- Generación de historias cortas: entrenado específicamente con TinyStories en francés, produce narraciones simples con vocabulario infantil.
- Inferencia en dispositivo de bajo consumo: ejecución completa del transformer en una Coral USB Accelerator (Edge TPU), sin GPU ni CPU para las capas.
- Procesamiento por lotes: la variante `-layers` permite generar hasta 8 historias en paralelo con un rendimiento de hasta 781 palabras/s.
- Vocabulario BPE francés de 16.384 piezas, reutilizable con la librería `tokenizers` independientemente del hardware.
- Modelo base `fr-base-16k` disponible como punto de partida para entrenar otros modelos franceses.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- No es un modelo conversacional: no responde preguntas ni mantiene diálogo.

## Casos de uso

- Generación de cuentos infantiles en francés para aplicaciones educativas: el modelo continúa un inicio dado y produce una historia corta coherente, adecuada para lectura infantil o para actividades escolares de escritura creativa.
- Demostración de inferencia en edge: sirve como ejemplo reproducible de despliegue de un transformer completo en un acelerador USB de bajo coste, útil para cursos y talleres sobre IA en el extremo.
- Prototipado de modelos de lenguaje franceses de bajo coste: el checkpoint `fr-base-16k` permite partir de un modelo preentrenado en francés y afinarlo con datos propios en minutos sobre una GPU alquilada.
- Generación por lotes de contenido breve: con la variante `-layers` y ocho prompts en paralelo, se pueden producir hasta 781 palabras por segundo de texto infantil, útil para generar datasets sintéticos de historias cortas.
- Integración en aplicaciones de escritorio o web local: los ejemplos del repositorio incluyen una página web con inicios de historia predefinidos y un servidor con API compatible con OpenAI, lo que facilita probar el modelo sin infraestructura en la nube.
- Investigación sobre cuantización en hardware especializado: los ficheros de calibración y rangos permiten estudiar el efecto de la aritmética de 8 bits en un transformer pequeño y comparar el rendimiento entre la variante original y la ajustada.
- Enseñanza de arquitecturas transformer: con solo 6 capas y 10,7 M de parámetros, el modelo es lo bastante pequeño para inspeccionar pesos y activaciones en un aula o laboratorio.

## Benchmarks y rendimiento

Los datos publicados en la model card son mediciones de velocidad en la Coral USB Accelerator, no benchmarks de calidad lingüística. No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible.

| Metrica | 1 prompt | 4 prompts | 8 prompts |
|---|---|---|---|
| `tinystories-fr-11m` (palabras/s) | 184 (245 tokens/s) | 269 (337 tokens/s) | 493 (638 tokens/s) |
| `tinystories-fr-11m-layers` (palabras/s) | 184 (256 tokens/s) | 429 (539 tokens/s) | 682 (864 tokens/s) |
| `tinystories-fr-11m-layers` con `tokens.txt` (palabras/s) | no disponible | 462 (596 tokens/s) | 781 (996 tokens/s) |

Medido el 3 de diciembre de 2026 en un PC con Windows 11 (Ryzen AI, USB 3), Coral USB Accelerator a 500 MHz, temperatura 0,8, top-k 40, sin guía de decodificación, sobre generaciones completas de hasta 160 tokens nuevos desde cuatro inicios de historia.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo no requiere GPU para inferencia. Los pesos ocupan aproximadamente 43 MB en float32 (10,7 M de parámetros × 4 bytes) y alrededor de 11 MB en int8.
- Hardware objetivo: Google Coral USB Accelerator (Edge TPU de 8 bits), conectado por USB 3.0.
- GPU recomendadas: ninguna para inferencia; para entrenamiento, una A100 permitió completar el entrenamiento en 25 minutos.
- Cabe en cualquier consumer GPU e incluso en CPU: el modo `MOCKCORAL=1` emula el acelerador en el procesador y alcanza unas veinte tokens por segundo en el PC de las mediciones.
- Opciones de despliegue: `llm_reborn.py` de CoralTPU-Reborn (lectura del formato llama2.c y envío al acelerador), página web de ejemplo (`examples/web.py`), servidor con API compatible con OpenAI (`examples/llm_server.py`) y uso directo desde Python (`import llm_reborn as lr`).
- Latencia y throughput: 184 palabras/s (245 tokens/s) en una historia; 781 palabras/s (996 tokens/s) con ocho historias en paralelo usando la variante `-layers` con `tokens.txt`. En emulación por CPU, unas 20 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Despliegue |
|---|---|---|---|---|---|
| TinyStories-FR-11M | 10,7 M | 256 | Frances | MIT | Edge TPU (Coral USB) |
| TinyStories-15M (karpathy/tinyllamas) | 15 M | 256 | Ingles | MIT | CPU/GPU, llama2.c |
| fr-base-16k (mismo autor) | 10,7 M | 256 | Frances | MIT | Edge TPU (Coral USB) |

La comparación con TinyStories-15M es directa: comparten arquitectura llama2.c y contexto de 256 tokens, pero TinyStories-15M está entrenado en inglés y no incluye adaptación a Edge TPU. `fr-base-16k` es el modelo base del que deriva TinyStories-FR-11M, sin la fase de ajuste con historias infantiles. No se dispone de datos de benchmarks de calidad para comparar rendimiento lingüístico entre ellos.

## Limitaciones y advertencias

- Modelo muy pequeño (10,7 M de parámetros) con contexto de solo 256 tokens: no puede mantener diálogos largos ni procesar documentos extensos.
- Entrenado exclusivamente para continuar historias infantiles en francés; no responde preguntas ni sigue instrucciones.
- Riesgo de alucinación y de incoherencia narrativa más allá de los 160 tokens nuevos, especialmente en historias complejas.
- Vocabulario y datos limitados al francés; no soporta otros idiomas.
- No es un checkpoint `transformers`: el widget de inferencia de Hugging Face no puede ejecutarlo; requiere las herramientas de CoralTPU-Reborn.
- Requiere hardware específico (Coral USB Accelerator) para el rendimiento anunciado; sin él, la emulación por CPU es mucho más lenta.
- Licencia MIT: permite uso comercial, pero el modelo no está diseñado para producción más allá de la generación de historias cortas.
- Los datos de entrenamiento incluyen texto web (FineWeb-2, C4), por lo que pueden arrastrar sesgos presentes en esas fuentes, aunque la fase final con TinyStories los atenúa parcialmente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Arnaud7513/TinyStories-FR-11M
- Repositorio CoralTPU-Reborn: https://github.com/duan78/CoralTPU-Reborn
- TinyStories-15M (karpathy/tinyllamas): https://huggingface.co/karpathy/tinyllamas
- llama2.c: https://github.com/karpathy/llama2.c
- Paper TinyStories (arxiv:2305.07759): https://arxiv.org/abs/2305.07759
