# ichovpanTT/qwen3-1.7b-calc-gsm8k-grpo300

## Resumen

El modelo `ichovpanTT/qwen3-1.7b-calc-gsm8k-grpo300` es un ajuste fino de `Qwen/Qwen3-1.7B-Base` especializado en resolver problemas de aritmética escolar enviando cada operación a una herramienta externa `calculator` mediante el formato de tool calling de Qwen3. Fue entrenado en dos etapas por el autor `ichovpanTT`: primero un SFT de 40 pasos en GPU (`qwen3-1.7b-calc-gsm8k-sft40`), que enseña el formato de etiquetas think, una llamada a herramienta por paso y una etiqueta `answer`; después un refuerzo con GRPO de 300 pasos ejecutado íntegramente sobre dos chips Tenstorrent Blackhole p150b, usando `tt-train` para el entrenamiento y `tt-transformers` para los rollouts.

El problema que resuelve es la debilidad de los modelos pequeños en aritmética de varias cifras: en lugar de calcular mentalmente, delega cada paso en la herramienta. En el conjunto Calc-gsm8k test el modelo alcanza un 78,6 % de pass@1 frente al 39,6 % del checkpoint SFT y el 31,9 % de la base en zero-shot, superando también al `Qwen/Qwen3-1.7B` post-entrenado sin herramientas (72,9 %). En la variante gsm-hard, con números de 7 y 8 cifras, la mejora es aún mayor: 48,6 % frente a 27,9 %.

Su relevancia actual es doble: por un lado, demuestra que un modelo de 1.720 millones de parámetros puede superar a variantes más grandes en su dominio si se le dota de una herramienta de cálculo; por otro, el entrenamiento completo en hardware no NVIDIA (Blackhole) con un algoritmo GRPO corregido para desajuste entrenamiento-inferencia (TIS desacoplado) sirve como referencia técnica reproducible para otros desarrolladores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3 (decoder-only) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-1.7B-Base) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | inglés (etiqueta `en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento

Arquitectura de transformer denso propia de Qwen3, tomada de `Qwen/Qwen3-1.7B-Base` y ajustada sin cambios estructurales. El entrenamiento se divide en tres estadios: la base preentrenada de Qwen; un SFT de 40 pasos en GPU que fija el formato de razonamiento con etiquetas think, una llamada `tool_call` por paso aritmético y la respuesta final en etiquetas `answer`; y un GRPO de 300 pasos sobre 2.400 preguntas del split de entrenamiento de `MU-NLPC/Calc-gsm8k` (300 pasos × 8 preguntas). El GRPO usa la pérdida Dr. GRPO sin término KL, 8 completions por pregunta, clip PPO ε = 0,4, AdamW con lr 1e-6 constante tras 5 pasos de warmup, gradiente clip 1,0 y entrenamiento de todos los pesos en bf16 con redondeo estocástico (sin LoRA). El batch es de 64 completions por paso.

Las innovaciones técnicas destacables son dos. Primero, la corrección de desajuste entre el motor de rollouts y el entrenador: los rollouts los genera `tt-transformers` sobre un chip separado con kernels y precisión distintos y pesos hasta un paso más viejos; el autor emplea truncated importance sampling (TIS) desacoplado con tope 2,0, frente a un PPO-IS de un solo ratio usado en una ejecución anterior que rendía peor. Segundo, el cómputo íntegro en Tenstorrent: dos chips Blackhole p150b, uno entrenando y otro generando rollouts de forma asíncrona, con sincronización de pesos en cada paso (como máximo 1 paso de retraso), 16 turnos y 1.024 tokens generados por completion, y las respuestas de la herramienta enmascaradas en la pérdida. El tiempo total fue de unas 4 h 50 min.

La función de recompensa suma +1,0 por respuesta correcta, +0,1 si se usó la calculadora sin fallos ni aritmética en línea, −0,3 si no hay etiqueta `answer` y −0,05 por cada llamada repetida a la herramienta.

## Capacidades

- Generación de texto y resolución de problemas verbales de aritmética escolar paso a paso.
- Tool calling y function calling en el formato de chat estándar de Qwen3, con una llamada `tool_call` por cada operación aritmética.
- Razonamiento multi-turno dentro de los rollouts: hasta 16 turnos por completion, con tool responses en el historial.
- Cadena de razonamiento explícita con etiquetas think antes de cada llamada y respuesta final en etiquetas `answer`.
- Soporte de despliegue conversacional vía `text-generation-inference` y endpoints compatibles.
- Capacidades multilingües: sólo inglés según la model card (el conjunto Calc-gsm8k es en inglés).
- Capacidades especiales: no dispone de visión, audio ni thinking mode adicional más allá del formato de razonamiento inducido por el SFT.

## Casos de uso

- Evaluación de modelos pequeños con herramientas: este modelo sirve como referencia reproducible para comparar estrategias de tool calling y entrenamiento por refuerzo en el rango de 1-2B parámetros, dado que el autor publica todos los checkpoints intermedios (pasos 0, 50, 100, 150, 200, 250 y 300) con sus métricas.
- Tutoría educativa de matemáticas escolares: al descomponer cada operación en una llamada a la calculadora, permite mostrar el paso a paso sin errores de aritmética, útil como base de un asistente de deberes con contexto de conversación.
- Front-end de un servicio de cálculo con verificación: la respuesta final en un formato fijo de etiquetas `answer` facilita el parsing y la validación automática; el modelo puede integrarse como componente de un pipeline donde la calculadora sea un servicio externo real.
- Investigación en entrenamiento por refuerzo sobre hardware no NVIDIA: el repositorio documenta la receta completa (Dr. GRPO, TIS desacoplado, sincronización asíncrona de pesos) sobre dos chips Tenstorrent Blackhole, útil como plantilla para experimentos en `tt-train`.
- Generación de datos sintéticos de tool calling: al dominar el formato de chat de Qwen3 con `tool_call` y `answer`, puede producir trazas multi-turno para destilar a modelos más pequeños o para mejorar evaluadores de agentes.
- Estudio de desajuste entrenamiento-inferencia: el autor compara PPO-IS frente a TIS desacoplado con resultados por step, lo que convierte al modelo en material de partida para investigar correcciones de ratio en GRPO con motores de inferencia separados.
- Análisis de robustez aritmética: la evaluación en gsm-hard (números de 7-8 cifras) proporciona una medida concreta de la degradación de modelos sin herramientas y del beneficio de delegar la aritmética, aplicable en comparativas de modelos de razonamiento.

## Benchmarks y rendimiento

pass@1 sobre los 1.319 test questions de cada conjunto, 16 muestras por pregunta, temperatura 1,0, top-k 32, máximo 1.024 tokens generados y 16 turnos por muestra:

| Modelo | Calc-gsm8k test | gsm-hard |
|---|---|---|
| `Qwen/Qwen3-1.7B` (post-entrenado, sin herramientas) | 72,9 % | 27,9 % |
| `Qwen/Qwen3-1.7B-Base`, zero-shot | 31,9 % | 13,9 % |
| Base + SFT 40 (`qwen3-1.7b-calc-gsm8k-sft40`) | 39,6 % | 22,5 % |
| Base + SFT 40 + GRPO 300 (este modelo) | 78,6 % | 48,6 % |
| Base + SFT 40 + GRPO 300, referencia NVIDIA (TRL, LoRA) | 76,7 % | 49,4 % |

pass@k de este modelo:

| Dataset | pass@1 | pass@2 | pass@4 | pass@8 | pass@16 |
|---|---|---|---|---|---|
| Calc-gsm8k test | 78,6 % | 87,4 % | 92,3 % | 94,9 % | 96,5 % |
| gsm-hard | 48,6 % | 57,1 % | 63,0 % | 67,4 % | 71,1 % |

Evolución por checkpoint GRPO (pass@1):

| GRPO step | 0 (SFT) | 50 | 100 | 150 | 200 | 250 | 300 |
|---|---|---|---|---|---|---|---|
| Calc-gsm8k test | 39,6 % | 57,9 % | 71,6 % | 74,3 % | 75,5 % | 78,4 % | 78,6 % |
| gsm-hard | 22,5 % | 36,2 % | 44,8 % | 48,4 % | 47,9 % | 48,9 % | 48,6 % |

Advertencia del autor sobre la metodología: estos números provienen de una evaluación anterior con dos defectos. Cuando una muestra carece de etiqueta `answer`, se usa el último número del texto (incluidas llamadas y respuestas de herramienta), lo que favorece a la base; la evaluación estricta actual sólo cuenta muestras con exactamente un par de etiquetas `answer`. Además, en gsm-hard de las ejecuciones en Tenstorrent se comparaba texto contra texto, de modo que 26 de los 1.319 golds con valores pequenos (por ejemplo 0,000002 escrito como 2e-06) nunca podían coincidir. Los resultados no se recalcularon con las reglas corregidas.

## Requisitos de hardware

- Inferencia con pesos en bf16: el repositorio ocupa 3,5 GB y los pesos completos suman 1.720.574.976 parámetros, por lo que se necesitan aproximadamente 3,5 GB de VRAM más la caché KV. Cabe en una GPU de consumo con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070).
- Cuantizado a 8 bits estaría en el orden de 2 GB y a 4 bits en torno a 1 GB, pero la model card no publica cuantizaciones oficiales.
- GPU recomendadas: cualquier A100, H100 o L40S es sobredimensionada para 1,7B; el uso previsto es consumo o incluso CPU. El entrenamiento original usó 2 chips Tenstorrent Blackhole p150b (uno entrena, otro genera rollouts).
- Opciones de despliegue: `transformers` (biblioteca declarada), `text-generation-inference` (etiqueta `text-generation-inference` y `endpoints_compatible`), y por compatibilidad de arquitectura Qwen3 debería poder convertirse a GGUF u Ollama, aunque el autor no proporciona conversiones.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calc-gsm8k test | gsm-hard | Licencia | Herramientas |
|---|---|---|---|---|---|---|
| `ichovpanTT/qwen3-1.7b-calc-gsm8k-grpo300` (este) | 1,72 B | no disponible | 78,6 % | 48,6 % | Apache 2.0 | Sí, tool calling Qwen3 |
| `Qwen/Qwen3-1.7B` | 1,72 B | no disponible | 72,9 % | 27,9 % | Apache 2.0 | No en la evaluación |
| `Qwen/Qwen3-1.7B-Base` | 1,72 B | no disponible | 31,9 % | 13,9 % | Apache 2.0 | No aplica |
| `ichovpanTT/qwen3-1.7b-calc-gsm8k-sft40` | 1,72 B | no disponible | 39,6 % | 22,5 % | Apache 2.0 (heredada) | Sí, formato aprendido en SFT |
| Referencia NVIDIA TRL LoRA (misma receta) | 1,72 B | no disponible | 76,7 % | 49,4 % | no disponible | Sí |

La diferencia mayor frente a `Qwen3-1.7B` post-entrenado se observa en gsm-hard (48,6 % frente a 27,9 %), precisamente donde la aritmética mental falla y la calculadora no. Frente a la referencia NVIDIA de la misma receta, el rendimiento es comparable (78,6 % frente a 76,7 % en Calc-gsm8k test; 48,6 % frente a 49,4 % en gsm-hard).

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos; el ajuste sólo cubre problemas aritméticos de estilo GSM8K en inglés, por lo que fuera de ese dominio el comportamiento puede degradarse hacia los sesgos de la base Qwen3-1.7B-Base, que no está post-entrenada.
- Riesgo de alucinación: el modelo está condicionado a llamar a la calculadora, pero la corrección de las herramientas y del orquestador es responsabilidad del usuario; además los benchmarks se obtuvieron con el formato de chat y de tool calling de Qwen3, que debe respetarse exactamente.
- Evaluación con defectos reconocidos: los números de la tabla principal usan una regla laxa para muestras sin etiqueta `answer` y una comparación textual en gsm-hard que invalidaba 26 golds; los valores corregidos no están publicados.
- Alcance de idioma y contexto: sólo inglés; la longitud de contexto no figura en la información disponible y depende de la base Qwen3-1.7B-Base.
- Licencia Apache 2.0, permisiva para uso comercial y modificación, con obligación de conservar avisos; al derivar de Qwen3 debe verificarse que se cumplan también las condiciones de la base.
- Caveat para producción: el repositorio tiene 120 descargas y 0 likes, y el modelo es un resultado de experimento (300 pasos sobre 2.400 preguntas) más que un modelo afinado para uso general; su destino natural es la evaluación e investigación, no un servicio de atención al cliente general.
- Hardware: la inferencia precisa de un entorno con tool calling correctamente implementado; sin el tokenizador y la plantilla de chat de Qwen3, el formato puede romperse y la precisión caer a los niveles del SFT o de la base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ichovpanTT/qwen3-1.7b-calc-gsm8k-grpo300
- Checkpoint SFT previo: https://huggingface.co/ichovpanTT/qwen3-1.7b-calc-gsm8k-sft40
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Modelo Qwen3-1.7B post-entrenado: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset: https://huggingface.co/datasets/MU-NLPC/Calc-gsm8k
- tt-train (Tenstorrent): https://github.com/tenstorrent/tt-metal/tree/main/tt-train
- tt-transformers (Tenstorrent): https://github.com/tenstorrent/tt-metal/tree/main/models/tt_transformers
- Script de evaluación citado (eval_calc_gsm8k.py en tt-metal): no disponible como enlace directo en la información proporcionada
