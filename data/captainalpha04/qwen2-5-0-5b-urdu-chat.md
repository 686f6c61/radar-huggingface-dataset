# CaptainAlpha04/qwen2.5-0.5b-urdu-chat

## Resumen

Qwen2.5-0.5B Urdu-English (CPT + SFT) es una adaptación bilingüe urdu-inglés del modelo base Qwen/Qwen2.5-0.5B, publicada por el usuario CaptainAlpha04 en Hugging Face. El modelo se ha desarrollado como proyecto de la asignatura CS 417 (Large Language Models) de NUST SEECS y se distribuye con licencia Apache 2.0. El problema que aborda es la escasez de modelos pequeños con competencia real en urdu: frente a un modelo de 0,5B entrenado mayoritariamente en inglés, esta variante mejora sustancialmente la perplejidad y la fluidez en urdu manteniendo capacidad de conversación en inglés.

La adaptación se ha realizado en dos etapas: preentrenamiento continuado de todos los parámetros con 150 millones de tokens (urdu limpio y deduplicado, más un buffer de repetición de FineWeb-Edu en inglés), seguido de un ajuste supervisado con plantilla ChatML sobre una mezcla de instrucciones bilingüe. El modelo tiene 494.032.768 parámetros, ocupa 1,0 GB en el repositorio y se ofrece en formato safetensors. La longitud de contexto no se indica en la información proporcionada.

Es relevante porque demuestra que es posible obtener una mejora muy grande en urdu (perplejidad de 12,49 a 4,19) con un presupuesto de cómputo muy reducido: todo el entrenamiento principal se ejecutó en una única GPU RTX 5070 Laptop de 8 GB en poco más de 8 horas para la fase de preentrenamiento continuado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (según etiquetas del Hub: qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | urdu (ur), inglés (en) |
| Licencia | Apache 2.0 (con datos de instrucción no comerciales, ver limitaciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B, un transformer denso de 494 millones de parámetros. El autor no describe cambios en la arquitectura: se trata de un ajuste de pesos mediante preentrenamiento continuado (continual pretraining) de todos los parámetros y, después, ajuste supervisado (SFT). La plantilla de conversación empleada es ChatML, la misma que Qwen2.5-0.5B-Instruct, de modo que el uso previsto es idéntico al del modelo instructivo original.

La fase de preentrenamiento continuado consumió 150 millones de tokens, con unos 2.288 pasos, a una velocidad de unas 5.113 tokens por segundo y con un pico de 5,1 GiB de VRAM durante 8,15 horas en una RTX 5070 Laptop de 8 GB. Los datos de urdu proceden de rastreo de noticias, Makhzan, Wikisource, Wikipedia y FineWeb-2 filtrado por calidad, deduplicado y limpiado, mezclados con un buffer de repetición de FineWeb-Edu en inglés para limitar el olvido catastrófico. La fase de SFT usó una mezcla de instrucciones bilingüe: Urdu-Instruct, Aya, Alpaca traducido, XL-Sum en urdu, FineTranslations y SmolTalk, con 1.688 pasos y un pico de 6,8 GiB de VRAM. El modelo card informa de ablaciones sobre la proporción de tokens en urdu (0 %, 50 %, 75 %, 90 % y 100 %), con 20 millones de tokens por configuración; el 100 % produce la mejor perplejidad en urdu (4,81) pero degrada la perplejidad en inglés a 19,46, mientras que el 90 % mantiene el equilibrio (4,90 en urdu, 15,95 en inglés). No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en urdu e inglés, respondiendo en el idioma de la petición.
- Ajuste al formato ChatML de Qwen2.5-Instruct, con consistencia de idioma evaluada en un 96,9 sobre el conjunto de jueces.
- Comprensión lectora y respuesta de opción múltiple en urdu (Belebele ur 33,8; UrduMMLU 32,4) y en inglés (Belebele en 48,4; MMLU en 40,6).
- Traducción en ambos sentidos (chrF++ en→ur 37,7; ur→en 50,0), muy por encima del modelo base y de Qwen2.5-0.5B-Instruct.
- Resumen en urdu sobre XL-Sum (chrF++ de 28,6).
- Razonamiento matemático básico (GSM8K 29,6, ligeramente inferior al instructivo original, 46,4).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Traducción automática inglés-urdu en flujos de trabajo de documentación: el modelo obtiene chrF++ de 37,7 en en→ur frente a 9,5 del Qwen2.5-0.5B-Instruct, lo que lo hace adecuado para borradores de traducción revisables por humanos en un tamaño desplegable en CPU o GPU de gama baja.
- Resumen de noticias en urdu: entrenado sobre XL-Sum urdu y rastreo de noticias, puede generar resúmenes breves de artículos de prensa en malas condiciones de cómputo.
- Asistencia conversacional bilingüe ligera en entornos con recursos limitados: al caber en 1,0 GB de pesos safetensors y entrenarse con menos de 7 GiB de VRAM, es viable en dispositivos de borde o portátiles para respuestas informales en urdu e inglés.
- Filtro y clasificación de texto en urdu por similitud léxica: su perplejidad de 4,19 en urdu permite usarlo como modelo de puntuación para detectar texto mal formado o de baja calidad en corpus.
- Prototipado educativo e investigación de bajo presupuesto: el repositorio incluye el pipeline completo, los resultados de ablación y la telemetría energética, por lo que sirve de plantilla reproducible para quienes quieran adaptar modelos pequeños a otro idioma con una sola GPU.
- Evaluación comparativa de adaptaciones lingüísticas: sus métricas de Belebele, UrduMMLU, chrF++ y GSM8K permiten usarlo como línea base en estudios sobre olvido catastrófico y mezcla de idiomas en preentrenamiento continuado.
- Generación de borradores de diálogo o atención al cliente en urdu con revisión humana: la consistencia de idioma (96,9) es alta, aunque la precisión factual debe validarse antes de cualquier uso real.

## Benchmarks y rendimiento

Perplejidad y precisión en opción múltiple:

| Modelo | PPL ur ↓ | PPL en ↓ | Belebele ur | Belebele en | UrduMMLU | MMLU en |
|---|---|---|---|---|---|---|
| Qwen2.5-0.5B (base) | 12,49 | 14,14 | 30,1 | 56,6 | 31,2 | 45,6 |
| Qwen2.5-0.5B-Instruct | 13,22 | 14,86 | 30,5 | 58,4 | 27,2 | 46,5 |
| Este modelo: CPT solo | 3,86 | 16,53 | 33,3 | 45,4 | 32,2 | 39,6 |
| Este modelo: CPT → SFT | 4,19 | 20,13 | 33,8 | 48,4 | 32,4 | 40,6 |
| Ablación: SFT sin CPT | 5,82 | 18,22 | 37,2 | 56,1 | 33,5 | 45,4 |
| Qwen2.5-1.5B-Instruct | – | – | 45,5 | 81,9 | 27,8 | 60,7 |
| Qwen2.5-3B-Instruct | – | – | 58,4 | 90,5 | 39,7 | 66,4 |

Tareas de generación (plantilla de chat, greedy):

| Modelo | chrF++ en→ur | chrF++ ur→en | chrF++ XL-Sum ur | GSM8K | Consistencia de idioma |
|---|---|---|---|---|---|
| Qwen2.5-0.5B (base) | 4,3 | 19,8 | 16,5 | 27,2 | 76,6 |
| Qwen2.5-0.5B-Instruct | 9,5 | 26,5 | 27,2 | 46,4 | 98,4 |
| Este modelo: CPT → SFT | 37,7 | 50,0 | 28,6 | 29,6 | 96,9 |
| Ablación: SFT sin CPT | 35,3 | 47,1 | 26,2 | 40,4 | 96,9 |
| Qwen2.5-1.5B-Instruct | 11,3 | 37,9 | 27,8 | 74,8 | 93,8 |
| Qwen2.5-3B-Instruct | 21,6 | 46,7 | 28,9 | 86,8 | 100,0 |

Evaluación con modelo juez (qwen qwen3-8b, escala 1–10, 64 prompts): este modelo obtiene 7,34 global (6,47 útil, 8,36 fluidez, 9,44 idioma, 7,88 QA, 7,31 resumen, 6,31 traducción, 6,75 en prompts en urdu y 7,94 en prompts en inglés), frente a 4,20 del Qwen2.5-0.5B-Instruct y 6,67 del Qwen2.5-3B-Instruct.

Ablación de proporción de urdu en 20 millones de tokens de CPT: perplejidad en urdu de 5,34 con 50 %, 5,03 con 75 %, 4,90 con 90 % y 4,81 con 100 %; la perplejidad en inglés pasa de 15,07 a 19,46 en el mismo recorrido.

## Requisitos de hardware

- Inferencia en punto flotante de 16 bits: aproximadamente 1,0 GB solo de pesos (494 millones de parámetros), más overhead de activaciones y caché KV; el modelo cabe holgadamente en cualquier GPU consumer con 4 GB o más y también en CPU.
- Entrenamiento observado: la fase de CPT principal usó un pico de 5,1 GiB de VRAM y la SFT 6,8 GiB en una RTX 5070 Laptop de 8 GB, con unas 5.100 tokens por segundo.
- GPU recomendadas: cualquier RTX 3060 en adelante o equivalente sirve para inferencia; para entrenamiento de ciclo completo con esta configuración basta una GPU de 8 GB, y sería recomendable una de 12–16 GB para usar secuencias más largas o lotes mayores.
- Despliegue: al ser un modelo Qwen2 con safetensors, es compatible con los runners habituales de la familia (llama.cpp, Ollama, vLLM, TGI, transformers); el autor no documenta configuraciones concretas de despliegue.
- Latencia y throughput de inferencia no disponibles; los únicos datos de velocidad son de entrenamiento (5.227–5.342 tokens/s en ablaciones de 20 millones de tokens).

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | PPL ur | Belebele ur | chrF++ en→ur | Licencia |
|---|---|---|---|---|---|---|
| Este modelo (Qwen2.5-0.5B Urdu) | 494 M | ur, en | 4,19 | 33,8 | 37,7 | Apache 2.0 (datos de instrucción con restricciones) |
| Qwen2.5-0.5B-Instruct | 494 M | multilingüe | 13,22 | 30,5 | 9,5 | Apache 2.0 |
| Qwen2.5-1.5B-Instruct | 1,5 B | multilingüe | no disponible | 45,5 | 11,3 | Apache 2.0 |
| Qwen2.5-3B-Instruct | 3 B | multilingüe | no disponible | 58,4 | 21,6 | Apache 2.0 |

Frente a los instructivos de Qwen2.5 de mayor tamaño, este modelo gana en competencia específica en urdu (traducción y fluidez) pero pierde claramente en inglés, matemáticas y conocimiento general.

## Limitaciones y advertencias

- Al ser un modelo de 0,5B, es propenso a errores factuales (alucinación), débil en razonamiento de varios pasos y con conocimiento del mundo limitado, especialmente sobre acontecimientos recientes. El propio autor lo desaconseja para usos de alto riesgo.
- El ajuste a urdu ha degradado el rendimiento en inglés respecto al modelo base: PPL en de 14,14 a 20,13, MMLU en de 45,6 a 40,6 y Belebele en de 56,6 a 48,4. Para tareas en inglés no es recomendable como sustituto del original.
- GSM8K baja de 46,4 (Qwen2.5-0.5B-Instruct) a 29,6, por lo que no debe usarse para cálculo o razonamiento matemático sin verificación.
- Aunque los pesos heredan la licencia Apache 2.0 de Qwen2.5, parte de los datos de instrucción empleados son no comerciales (Alpaca traducido, CC BY-NC 4.0; XL-Sum, CC BY-NC-SA 4.0). El autor indica que estos pesos se destinen a investigación y educación.
- No se proporciona la longitud de contexto soportada, por lo que no debe asumirse una ventana mayor que la del modelo base sin comprobación empírica.
- La consistencia de idioma no es perfecta (96,9 frente a 98,4 del instructivo original): pueden aparecer mezclas de idioma en respuestas largas o ambiguas.
- El nivel de adopción es mínimo en el momento de la publicación (2 descargas, 0 likes), sin validación independiente fuera del autor.
- No se documenta cuantización publicada; quien la necesite deberá generarla a partir de los pesos safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CaptainAlpha04/qwen2.5-0.5b-urdu-chat
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio de código, pipeline de datos, evaluación e informe: https://github.com/CaptainAlpha04/LLM-Project
- Paper: no disponible
- Demo: no disponible
