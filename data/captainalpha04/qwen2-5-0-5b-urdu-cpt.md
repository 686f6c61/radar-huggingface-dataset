# CaptainAlpha04/qwen2.5-0.5b-urdu-cpt

## Resumen

Qwen2.5-0.5B Urdu-English (CPT only) es un punto de control base derivado de Qwen/Qwen2.5-0.5B, publicado por el usuario CaptainAlpha04, que adapta el modelo al urdu y al inglés mediante preentrenamiento continuado (*continual pre-training*) sobre 150 millones de tokens. El modelo tiene 494.032.768 parámetros y hereda la arquitectura Qwen2 de 0,5 B parámetros, con una ventana de contexto que no se detalla en la model card.

Este repositorio contiene **solo la etapa 1** del entrenamiento (continual pre-training, sin ajuste por instrucciones): es un modelo base pensado como punto de partida para fine-tuning posterior, no como asistente conversacional. El autor indica que la variante conversacional está en el repositorio CaptainAlpha04/qwen2.5-0.5b-urdu-chat.

Su relevancia radica en que documenta el procedimiento completo con mediciones abundantes: perplexity, precisión en tareas de opción múltiple (Belebele, UrduMMLU, MMLU), tareas de generación (chrF++, GSM8K, consistencia de idioma), evaluaciones con LLM como juez y ablaciones sobre la proporción de tokens en urdu. Además, todo el entrenamiento se realizó en una única GPU RTX 5070 Laptop de 8 GB, con un coste energético total de 2,02 kWh.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only); detalles internos no disponibles |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Urdu (ur), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B y aplica un *continual pre-training* de parámetros completos sobre 150 millones de tokens: 2.288 pasos en una GPU RTX 5070 Laptop de 8 GB, con un rendimiento de 5.113 tokens por segundo, 8,15 horas de entrenamiento y un pico de VRAM de 5,1 GiB en la ejecución principal. Los datos de urdu provienen de rastreos de noticias, Makhzan, Wikisource, Wikipedia y FineWeb-2 ordenado por calidad, todo limpiado y deduplicado; se mezcló con un búfer de repetición en inglés (FineWeb-Edu) para limitar el olvido de la lengua inglesa.

El autor documenta además una fase de ajuste supervisado (SFT) con plantilla ChatML sobre una mezcla bilingüe de instrucciones (Urdu-Instruct, Aya, Alpaca traducido, XL-Sum urdu, FineTranslations, SmolTalk), si bien ese ajuste corresponde al repositorio de chat y no a este punto de control. Una ablación sistemática sobre la proporción de tokens en urdu (0 %, 50 %, 75 %, 90 % y 100 %, con 20 millones de tokens por ejecución) muestra que la proporción del 100 % minimiza la perplexity en urdu (4,81 frente a 12,49 del modelo base) pero empeora la perplexity en inglés hasta 19,46 (frente a 14,14 del base); con un 90 % de urdu se obtiene 4,90 en urdu y 15,95 en inglés.

## Capacidades

- Generación de texto bilingüe urdu-inglés sobre modelo base; no se ha aplicado ajuste por instrucciones en este punto de control.
- Continuación de texto y modelado de lenguaje en ambos idiomas (componentes principales del preentrenamiento continuado).
- Capacidad de servir como punto de partida para fine-tuning supervisado o SFT con plantilla ChatML.
- El repo asociado de chat (según el autor) responde en el idioma de la petición.
- No se declara soporte de *tool calling*, razonamiento multi-paso, visión ni audio.
- No se declara modo de razonamiento (*thinking*) ni etiquetas think.

## Casos de uso

- Fine-tuning posterior para asistentes en urdu: al haberse adaptado sobre 150 millones de tokens de urdu, el modelo reduce la perplexity en ese idioma de 12,49 a 3,86 y ofrece un mejor punto de partida que el Qwen2.5-0.5B original para SFT en dominios concretos.
- Modelos de traducción en/python urdu↔inglés experimentales: el autor reporta chrF++ de 37,7 en inglés→urdu y 50,0 en urdu→inglés tras CPT→SFT, muy superiores al base (4,3 y 19,8), lo que indica que el modelo capta bien ambas lenguas.
- Investigación sobre olvido catastrófico y mezcla de datos: las cinco configuraciones de ablación (0 %, 50 %, 75 %, 90 %, 100 % de urdu) permiten reproducir estudios de balance entre lenguas.
- Experimentos de bajo coste en hardware modesto: todo el entrenamiento cabe en una GPU de portátil de 8 GB (pico de 5,1 GiB en la ejecución principal, 75 W medios), lo que facilita la investigación sin infraestructura de centro de datos.
- Evaluación comparativa de modelos pequeños multilingües: facilita comparar contra Qwen2.5-0.5B-Instruct, 1.5B-Instruct y 3B-Instruct con las métricas ya publicadas por el autor.
- Generación de texto en urdu para preprocesamiento o etiquetado en pipelines internos, aprovechando la perplexity reducida, aunque sin instrucciones avanzadas al ser un checkpoint base.
- Base para modelos de resumen en urdu: se reporta chrF++ XL-Sum ur de 28,6 tras CPT→SFT, similar al de Qwen2.5-1.5B-Instruct (27,8).

## Benchmarks y rendimiento

Perplexity y precisión en opción múltiple (datos del autor):

| Modelo | PPL ur ↓ | PPL en ↓ | Belebele ur | Belebele en | UrduMMLU | MMLU en |
|---|---|---|---|---|---|---|
| Qwen2.5-0.5B (base) | 12,49 | 14,14 | 30,1 | 56,6 | 31,2 | 45,6 |
| Qwen2.5-0.5B-Instruct | 13,22 | 14,86 | 30,5 | 58,4 | 27,2 | 46,5 |
| Ours: CPT only | 3,86 | 16,53 | 33,3 | 45,4 | 32,2 | 39,6 |
| Ours: CPT → SFT | 4,19 | 20,13 | 33,8 | 48,4 | 32,4 | 40,6 |
| Ablación: SFT only (sin CPT) | 5,82 | 18,22 | 37,2 | 56,1 | 33,5 | 45,4 |
| Qwen2.5-1.5B-Instruct | – | – | 45,5 | 81,9 | 27,8 | 60,7 |
| Qwen2.5-3B-Instruct | – | – | 58,4 | 90,5 | 39,7 | 66,4 |

Tareas de generación (plantilla de chat, decodificación voraz):

| Modelo | chrF++ en→ur | chrF++ ur→en | chrF++ XL-Sum ur | GSM8K | Consistencia de idioma |
|---|---|---|---|---|---|
| Qwen2.5-0.5B (base) | 4,3 | 19,8 | 16,5 | 27,2 | 76,6 |
| Qwen2.5-0.5B-Instruct | 9,5 | 26,5 | 27,2 | 46,4 | 98,4 |
| Ours: CPT → SFT | 37,7 | 50,0 | 28,6 | 29,6 | 96,9 |
| Ablación: SFT only (sin CPT) | 35,3 | 47,1 | 26,2 | 40,4 | 96,9 |
| Qwen2.5-1.5B-Instruct | 11,3 | 37,9 | 27,8 | 74,8 | 93,8 |
| Qwen2.5-3B-Instruct | 21,6 | 46,7 | 28,9 | 86,8 | 100,0 |

Evaluación con LLM como juez (qwen_qwen3-8b, escala 1–10, 64 peticiones):

| Modelo | Global | Helpful | Fluidez | Idioma | QA | Resumen | Traducción | Peticiones urdu | Peticiones inglés |
|---|---|---|---|---|---|---|---|---|---|
| Qwen2.5-0.5B (base) | 2,58 | 2,31 | 4,02 | 6,11 | 3,03 | 3,19 | 1,06 | 1,06 | 4,09 |
| Qwen2.5-0.5B-Instruct | 4,20 | 3,91 | 5,73 | 7,58 | 4,94 | 5,62 | 1,31 | 1,38 | 7,03 |
| Ours: CPT → SFT | 7,34 | 6,47 | 8,36 | 9,44 | 7,88 | 7,31 | 6,31 | 6,75 | 7,94 |
| Ablación: SFT only (sin CPT) | 7,06 | 6,19 | 8,28 | 9,45 | 7,72 | 6,94 | 5,88 | 5,75 | 8,38 |
| Qwen2.5-1.5B-Instruct | 5,58 | 5,19 | 6,70 | 8,62 | 5,69 | 7,56 | 3,38 | 2,50 | 8,66 |
| Qwen2.5-3B-Instruct | 6,67 | 6,14 | 7,31 | 8,80 | 6,84 | 7,94 | 5,06 | 4,09 | 9,25 |

Ablación de proporción de urdu en CPT (20 millones de tokens por ejecución):

| Proporción urdu | PPL ur ↓ | PPL en ↓ | Belebele ur | Belebele en | UrduMMLU | MMLU en |
|---|---|---|---|---|---|---|
| 0 % (base, sin CPT) | 12,49 | 14,14 | 30,1 | 56,6 | 31,2 | 45,6 |
| 50 % | 5,34 | 15,07 | 33,0 | 54,8 | 31,2 | 45,5 |
| 75 % | 5,03 | 15,43 | 32,3 | 54,6 | 30,3 | 45,7 |
| 90 % | 4,90 | 15,95 | 34,6 | 54,8 | 31,3 | 44,8 |
| 100 % | 4,81 | 19,46 | 36,1 | 55,0 | 32,6 | 44,8 |

Cómputo y energía (RTX 5070 Laptop, 8 GB): ejecución principal de CPT con 2.288 pasos, 150 millones de tokens, 8,15 horas, 5.113 tok/s y 5,1 GiB de VRAM pico; SFT con 1.688 pasos, 5,98 horas, 5.105 tok/s y 6,8 GiB; coste total del proyecto 2,02 kWh y 30,95 horas de reloj.

## Requisitos de hardware

- Los pesos ocupan 494 millones de parámetros (repositorio de 1,0 GB en safetensors), por lo que la inferencia en fp16/bf16 requiere aproximadamente 1 GB de VRAM más el estado de la caché KV; en cuantizaciones de 4–8 bits cabría holgadamente por debajo de 1 GB. No se publican mediciones de inferencia.
- Cabe en cualquier GPU de consumo con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4090, etc.). El entrenamiento se hizo con una RTX 5070 Laptop de 8 GB con pico de 5,1–7,4 GiB según la etapa.
- Opciones de despliegue: compatible con formatos Qwen2 en vLLM, llama.cpp, Ollama y TGI (requerirá conversión a GGUF para llama.cpp/Ollama; la model card no incluye cuantizaciones publicadas).
- Latencia y throughput de inferencia: no disponibles. El throughput de entrenamiento medido es de 5.113–5.389 tok/s en la GPU de portátil citada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL ur | Belebele ur | Licencia |
|---|---|---|---|---|---|
| Qwen2.5-0.5B Urdu (CPT only, este) | 0,5 B | No disponible | 3,86 | 33,3 | Apache 2.0 |
| Qwen2.5-0.5B (base) | 0,5 B | No disponible | 12,49 | 30,1 | Apache 2.0 |
| Qwen2.5-0.5B-Instruct | 0,5 B | No disponible | 13,22 | 30,5 | Apache 2.0 |
| Qwen2.5-1.5B-Instruct | 1,5 B | No disponible | – | 45,5 | Apache 2.0 |
| Qwen2.5-3B-Instruct | 3 B | No disponible | – | 58,4 | Apache 2.0 |

Este modelo mejora notablemente en urdu al 0,5B base (perplexity 3,86 frente a 12,49), pero empeora en inglés (PPL 16,53 frente a 14,14) y sacrifica rendimiento general (MMLU en 39,6 frente a 45,6; Belebele en 45,4 frente a 56,6). Los modelos Qwen2.5-1.5B y 3B-Instruct siguen siendo superiores en capacidades generales de razonamiento y matemáticas (GSM8K 74,8 y 86,8 frente a 29,6 tras CPT→SFT).

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: este checkpoint no debe usarse directamente como asistente conversacional; para ello, el autor remite al repo de chat.
- Al ser un modelo de 0,5 B, es propenso a errores factuales y alucinaciones, débil en razonamiento multi-paso y con conocimiento del mundo limitado, especialmente sobre eventos recientes. El autor lo desaconseja para usos de alto riesgo.
- Degradación en inglés: la perplexity sube de 14,14 a 16,53 y las puntuaciones de MMLU y Belebele en inglés bajan respecto al base (45,6 → 39,6 y 56,6 → 45,4), por lo que se pierde capacidad en esa lengua.
- Datos de licencia abundantes: el autor advierte que los pesos heredan Apache 2.0 (Qwen2.5), pero parte de los datos de instrucción empleados en las etapas posteriores (Alpaca traducido, CC BY-NC…) tiene restricciones; la model card está truncada en este punto.
- Ventana de contexto: no se declara la longitud de contexto del checkpoint.
- Sesgos conocidos: no disponibles explícitamente; un modelo entrenado sobre rastres de noticias en urdu puede heredar sesgos de esas fuentes.
- Rendimiento en producción: sin mediciones de latencia ni cuantizaciones publicadas para el checkpoint base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CaptainAlpha04/qwen2.5-0.5b-urdu-cpt
- Repositorio de chat asociado (según el autor): https://huggingface.co/CaptainAlpha04/qwen2.5-0.5b-urdu-chat
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
