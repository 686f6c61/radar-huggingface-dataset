# donedynamics/Qwen4-35B-A3B-Uncensored-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-8bit es una conversión a 8 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una edición "abliterated" (sin rechazos) del Qwen/Qwen4-35B-A3B de Alibaba. Lo publica el usuario donedynamics y está pensado específicamente para ejecutarse en Apple Silicon mediante la librería mlx-lm. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 35B parámetros nominales y unos 3B activos por token, y una ventana de contexto de 1.048.576 tokens.

El modelo resuelve el problema de desplegar un MoE grande de Qwen en hardware de Apple con una pérdida de calidad mínima: la cuantización a 8 bits mantiene una perplejidad de 8,993 frente a los 9,035 del bf16 de referencia, y conserva la tasa de rechazo medida del modelo original editado. Incluye además la cabeza de predicción multi-token (MTP) de Qwen para decodificación especulativa, que eleva el throughput de 112,5 a 205,1 tok/s en una M3 Ultra.

Es relevante ahora porque la arquitectura `qwen4_moe` todavía no está soportada en la versión estable de mlx-lm (0.32.2) y requiere una rama concreta de un pull request abierto. El repositorio destaca por documentar de forma inusual la receta de cuantización y las mediciones de rendimiento y perplejidad de cada precisión, algo poco habitual en conversiones comunitarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con cuatro flujos residuales e hyper-connection mixers |
| Parametros totales | 56.376.690.595 (~56,4B en safetensors; nominal 35B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 8 bits (8,5 bits por peso); existen builds 4bit, 6bit y bf16 del mismo autor |
| Idiomas soportados | no disponible (la model card no detalla la lista; las pruebas de sanidad incluyen turco y ruso) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |
| Tamano en disco | 60,0 GB (repo de 119,0 GB) |
| Memoria pico | 61,6 GB a 16K de contexto |
| Vision | no (existe un modelo hermano VL) |
| Cabeza MTP | sí, una capa MoE, 31 tensores |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parámetros nominales y aproximadamente 3B activos por token, organizado en torno a cuatro flujos residuales que se combinan mediante módulos "hyper-connection mixers". Esta es precisamente la parte más sensible a la cuantización: según la model card, una cuantización uniforme a 4 bits hace perder a esta arquitectura cerca de un tercio de su calidad en perplejidad, y el daño se concentra en esos mixers y en los embeddings y el `lm_head`.

La receta de cuantización aplicada es uniforme a 8 bits, precisión en la que el autor afirma que ya se iguala al bf16. Para el build de 4 bits se mantienen los hyper-connection mixers en bf16, embeddings y `lm_head` a 8 bits, y el resto con group size 32, lo que baja la perplejidad de 11,945 (4 bits uniforme, group 64) a 8,926. El modelo incorpora la cabeza de predicción multi-token (MTP) de Qwen, publicada por el fabricante el 2026-12-07, almacenada en el layout de runtime de oMLX; la rama de mlx-lm usada la lee pero la ignora. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo original.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 1.048.576 tokens.
- Modo de razonamiento (thinking mode) activado por defecto en la plantilla de chat; se desactiva con `enable_thinking=False`.
- Generación de código y tareas de instrucciones estructuradas (JSON), verificadas en las pruebas de sanidad del autor.
- Razonamiento aritmético y matemático básico (incluido en las seis pruebas de sanidad).
- Capacidades multilingües parciales: las pruebas incluyen turco y ruso, aunque no hay lista oficial de idiomas.
- Decodificación especulativa mediante la cabeza MTP: borrador de varios tokens verificados en una sola pasada del modelo completo.
- Sin capacidades de visión (el autor remite a un modelo hermano VL).
- Comportamiento sin rechazos (abliterated): el modelo editado evita las negativas del modelo original.

## Casos de uso

- Asistentes conversacionales de contexto largo: con 1M de tokens de ventana se pueden procesar documentos completos, historiales extensos o bases de código en una sola pasada sin truncar.
- Generación de código en local sobre Mac: el build de 8 bits cabe en 61,6 GB de memoria a 16K de contexto y permite integrar el modelo en flujos de desarrollo sin GPU dedicada.
- Investigación sobre alineación y rechazos: la versión abliterated y las mediciones de tasa de rechazo por precisión la hacen útil para estudiar cómo la cuantización afecta al comportamiento de negativa.
- Prototipado de agentes y razonamiento multi-paso en Apple Silicon: el modo thinking y la MTP permiten iteraciones rápidas con throughput de hasta 205 tok/s en M3 Ultra.
- Procesamiento de documentación técnica multilingüe: las pruebas de sanidad en turco y ruso indican cierto soporte para idiomas distintos del inglés.
- Evaluación de recetas de cuantización: el repositorio documenta perplejidad y rendimiento de los builds 4, 6, 8 bits y bf16, lo que sirve como referencia para decidir precisión según memoria disponible.
- Despliegue de un MoE de 35B en estaciones de trabajo Mac Studio con 512 GB de RAM unificada, sin depender de GPUs NVIDIA.

## Benchmarks y rendimiento

Mediciones del autor en Mac Studio con Apple M3 Ultra, 512 GB, macOS 26.5.2 y mlx 0.32.5. Decodificación greedy de 128 tokens; perplejidad sobre 64 muestras fijas de 512 tokens.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,6 tok/s | 55,4 tok/s | 2606,6 tok/s | 38,3 GB | 9,098 (+0,063) | 6/6 |
| 6bit | 45,2 GB | 53,6 tok/s | 48,5 tok/s | 2538,2 tok/s | 47,8 GB | 9,033 (-0,002) | 6/6 |
| 8bit | 59,0 GB | 52,1 tok/s | 47,1 tok/s | 2595,7 tok/s | 61,6 GB | 8,993 (-0,042) | 6/6 |
| bf16 | 111,1 GB | 47,0 tok/s | 43,0 tok/s | 2549,6 tok/s | 113,6 GB | 9,035 (+0,000) | 6/6 |

Con MTP activado en oMLX, el build de 8 bits alcanza 205,1 tok/s (frente a 112,5 tok/s sin MTP) en M3 Ultra con prompt de 4K y thinking desactivado. El autor advierte que son ejecuciones únicas en una sola máquina, orientativas y no una suite de benchmarks. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: 61,6 GB de pico a 16K de contexto para el build de 8 bits; el de 4 bits baja a 38,3 GB y el bf16 a 113,6 GB.
- Hardware objetivo: Apple Silicon; las mediciones se hicieron en Mac Studio con M3 Ultra y 512 GB de memoria unificada.
- Cabe en GPU de consumo: no en el sentido habitual; requiere Macs con memoria unificada alta (los builds de 4 y 6 bits son más viables en configuraciones de 64-96 GB).
- Despliegue: mlx-lm (rama `qwen4-moe` del PR ml-explore/mlx-lm#2140, commit 7b35ab5) y oMLX para aprovechar la MTP; requiere `trust_remote_code` por el tokenizer.
- Throughput: 52,1 tok/s de decodificación a 8 bits sin MTP y 205,1 tok/s con MTP en M3 Ultra; prefill en torno a 2595 tok/s a 16K.
- No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI en esta conversión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-8bit | ~56,4B (3B activos) | 1.048.576 | 8 bits MLX | apache-2.0 | Hugging Face, 292 descargas |
| Qwen4-35B-A3B-Uncensored-MLX-4bit (mismo autor) | ~56,4B (3B activos) | 1.048.576 | 4 bits MLX | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Uncensored-MLX-bf16 (mismo autor) | ~56,4B (3B activos) | 1.048.576 | bf16 | apache-2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | ~56,4B (3B activos) | 1.048.576 | bf16 | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo es "abliterated": se ha eliminado el comportamiento de rechazo, lo que implica un riesgo elevado de generar contenido dañino, ilegal o no seguro sin filtros propios. No es apto para aplicaciones orientadas al público sin moderación adicional.
- La versión estable de mlx-lm (0.32.2) no reconoce la arquitectura `qwen4_moe`; es obligatorio instalar la rama del PR #2140 en el commit indicado, lo que supone una dependencia frágil para producción.
- El tokenizer es código remoto y exige `trust_remote_code`, con el riesgo de seguridad que conlleva.
- El modo thinking está activado por defecto; con `max_tokens` pequeños se puede devolver solo razonamiento sin respuesta final.
- La MTP fue entrenada sobre el modelo original, no sobre la edición sin rechazos; la tasa de aceptación medida corresponde a este build, pero no hay garantía de que se mantenga en otros prompts.
- Las mediciones de rendimiento son ejecuciones únicas en una sola máquina (M3 Ultra), no una suite reproducible; los números pueden variar en otro hardware.
- No hay lista oficial de idiomas soportados ni datos de sesgos; las pruebas de sanidad solo cubren seis prompts cortos.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- Aunque la licencia es apache-2.0, conviene revisar las condiciones del modelo base y del modelo Qwen original antes de uso comercial.
- Sin soporte de visión; para imágenes hay que usar el modelo hermano VL.

## Enlaces

- Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Modelo base editado: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Build 6bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-bf16
- Pull request de mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Rama de mlx-lm usada: https://github.com/jundot/mlx-lm/tree/qwen4-moe
- Script de conversión: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Scripts y resultados: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/scripts y https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
