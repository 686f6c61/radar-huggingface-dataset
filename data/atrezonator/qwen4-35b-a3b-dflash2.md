# atrezonator/Qwen4-35B-A3B-Dflash2

## Resumen

Qwen4-35B-A3B-Dflash2 es un modelo borrador (draft model) de decodificación especulativa desarrollado por el usuario atrezonator para acelerar la inferencia de Qwen4-35B-A3B en SGLang. No es un modelo generativo autónomo: propone tokens en paralelo que el modelo objetivo verifica en cada paso, reduciendo el número de pasos de decodificación necesarios para producir una secuencia completa.

El borrador emplea la arquitectura `DFlash2DraftModel`, con 5 capas causales GQA, 395.158.784 parámetros en formato BF16 y una ventana de atención deslizante de 2.048 tokens. Propone 8 tokens por paso de verificación (un ancla y 7 propuestas) y utiliza capas auxiliares del objetivo en los índices [19, 23, 27, 31, 35], con un selector de rango 256 y top-k 16.

Su relevancia radica en que la decodificación especulativa es una de las técnicas más eficaces para reducir la latencia en modelos MoE grandes sin degradar la calidad de salida. El repositorio incluye checkpoint BF16 y configuración, pero requiere el modelo objetivo (embeddings, head de salida, tokenizador y plantilla de chat) para funcionar. El modelo se publica bajo licencia Apache 2.0 y está orientado exclusivamente a despliegue con SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel, 5 capas causales GQA, atención con ventana deslizante de 2.048 tokens |
| Parametros totales | 395.158.784 (81 tensores BF16) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 posiciones configuradas (evaluado con contexto de servicio de 40.960 tokens) |
| Tipos de cuantizacion | BF16 (checkpoint publicado); KV cache del borrador en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Safetensors (un archivo BF16) |

Especificaciones adicionales del borrador:

| Parametro | Valor |
|---|---|
| Hidden size | 2.048 |
| Cabezas query / KV | 16 / 2 |
| Anchura de verificacion | 8 tokens (1 ancla + 7 propuestas) |
| Selector | Rango 256, top-k 16 |
| Capas auxiliares del objetivo | [19, 23, 27, 31, 35] |
| Tamano de KV cache del borrador | 5.120 bytes por token en BF16 |
| Modelo base / objetivo | Qwen/Qwen4-35B-A3B (servido como RadixArk/Qwen4-35B-A3B-NVFP4) |
| Tamano del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

El modelo implementa `DFlash2DraftModel`, un borrador de 5 capas transformer causales con Grouped Query Attention (16 cabezas query y 2 cabezas KV, hidden size de 2.048) y atención de ventana deslizante de 2.048 tokens. Se acopla a un selector de rango 256 con top-k 16 y consume activaciones de las capas 19, 23, 27, 31 y 35 del modelo objetivo para condicionar las propuestas.

Funciona como adaptador (`base_model_relation: adapter`) sobre Qwen/Qwen4-35B-A3B: el objetivo aporta los embeddings, la head de salida, el tokenizador y la plantilla de chat, mientras que el borrador genera propuestas en paralelo. La verificación se realiza en SGLang con `--speculative-use-block-verification` y una anchura de bloque de 8 tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación (RLHF/DPO), ya que la model card no los detalla.

## Capacidades

- Decodificación especulativa: propone hasta 8 tokens por paso (1 ancla y 7 propuestas) que el modelo objetivo Qwen4-35B-A3B verifica en paralelo.
- Aceleración de inferencia en SGLang: integración nativa mediante el algoritmo `DFLASH` y verificación por bloques.
- Consumo de activaciones intermedias del objetivo: utiliza los taps de las capas [19, 23, 27, 31, 35] para condicionar las propuestas.
- Sin capacidad generativa autónoma: no produce respuestas por sí mismo; depende del modelo objetivo para embeddings, head de salida, tokenizador y plantilla de chat.
- Compatibilidad con modo thinking: las evaluaciones se realizaron con el modo thinking activo y la plantilla de chat por defecto del objetivo.
- Contexto configurado hasta 1.048.576 posiciones (validado en evaluación con 40.960 tokens de contexto de servicio).
- Soporte multilingüe: no disponible como dato específico del borrador (depende del modelo objetivo).

## Casos de uso

- Servicio de alto rendimiento con SGLang: desplegar Qwen4-35B-A3B en producción con decodificación especulativa para reducir la latencia por token manteniendo la calidad del objetivo. El borrador añade 0,8 GB de checkpoint y una KV cache de 5.120 bytes/token en BF16.
- Atención al cliente con concurrencia alta: las evaluaciones a concurrencia 64 sobre MT-Bench muestran una longitud de aceptación de 2,785 (T=1.0) y 3,008 (greedy), lo que reduce el número de pasos de decodificación en conversaciones multi-turno.
- Generación de código asistida: con longitud de aceptación de 4,519 (T=1.0) y 4,933 (greedy) en HumanEval, y 3,91 de media en 80 prompts de SPEED-Bench coding, resulta adecuado para asistentes de código con baja latencia.
- Razonamiento matemático en producción: las evaluaciones en GSM8K (AL 5,535 con T=1.0; 5,800 greedy) y MATH-500 (AL 5,017; 5,385) indican buen comportamiento en tareas de razonamiento cuando se usa el objetivo en modo thinking.
- Procesamiento de documentos largos: con 40.960 tokens de contexto de servicio evaluado y hasta 1.048.576 posiciones configuradas, el borrador puede usarse en pipelines que requieren ventanas largas, siempre que se valide la calidad de aceptación a esas longitudes.
- Batching con paralelismo de tensor (TP1): el checkpoint está dimensionado para despliegue en una sola GPU con `--tp-size 1`, apto para nodos GB300 con el objetivo NVFP4, reduciendo requisitos de orquestación.
- Integración en pipelines de evaluación y CI: el repositorio se acompaña de la configuración de servidor y el arnés de SpecForge, lo que permite reproducir medidas de aceptación en entornos de integración.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la longitud de aceptación (AL), definida como tokens de salida divididos por pasos de verificación, no a calidad de respuesta. Evaluación con TP1 en GB300, objetivo `RadixArk/Qwen4-35B-A3B-NVFP4` (revisión `7d83fac3`), borrador BF16 con KV cache BF16, contexto de servicio de 40.960 tokens, concurrencia 64, verificación por bloques y modo thinking activo.

| Dataset | Llamadas | AL, T=1.0 | AL, greedy |
|---|---:|---:|---:|
| GSM8K | 1.319 | 5,535 | 5,800 |
| MATH-500 | 500 | 5,017 | 5,385 |
| AIME 2026 | 30 | 3,982 | 4,329 |
| HumanEval | 164 | 4,519 | 4,933 |
| MBPP | 257 | 4,521 | 4,817 |
| MT-Bench | 160 turnos (80 conversaciones) | 2,785 | 3,008 |
| Total agrupado (6) | 2.430 | 4,354 | 4,664 |

SPEED-Bench (80 prompts de código, temperatura 1.0, top_p 0.95, salida máxima 4.096 tokens, concurrencia 64): AL medio de 3,91 en 5 ejecuciones, con un rango de 3,88 a 3,94.

No se han publicado resultados de benchmarks de calidad (MMLU, calidad de respuesta) en la información disponible. La model card indica explícitamente que la longitud de aceptación mide el comportamiento de decodificación, no la calidad de la respuesta ni el throughput.

## Requisitos de hardware

- VRAM del borrador: el repositorio ocupa 0,8 GB en BF16. La KV cache del borrador consume 5.120 bytes por token en BF16, además de la memoria del modelo objetivo.
- VRAM del objetivo: no disponible en la información proporcionada. El modelo objetivo se sirve como build NVFP4 (`RadixArk/Qwen4-35B-A3B-NVFP4`), cuyos requisitos de memoria no se detallan.
- GPU recomendadas: la evaluación se realizó con TP1 sobre GB300. No se especifican otras GPU compatibles.
- Cabe en GPU de consumo: no disponible como dato confirmado; el requisito conjunto (objetivo 35B-A3B en NVFP4 más borrador BF16) debe dimensionarse en función del objetivo.
- Opciones de despliegue: SGLang con `--speculative-algorithm DFLASH`, `--speculative-draft-model-path`, `--speculative-dflash-block-size 8`, `--speculative-draft-kv-cache-dtype bf16` y `--speculative-use-block-verification`. La build de SGLang debe capturar los taps de Qwen4 (`radixark/sglang-day0-qwen4` en `e5465283`). No se indica soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Solo se publica la longitud de aceptación (AL), que no equivale a throughput.
- Nota de configuración: mantener `--speculative-draft-kv-cache-dtype bf16`; con la KV cache FP4 por defecto del objetivo, el borrador falla durante la captura de gráficos CUDA.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (AL) | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| Qwen4-35B-A3B-Dflash2 (este) | Borrador especulativo DFlash2 | 395.158.784 | 1.048.576 configurado (40.960 evaluado) | 4,664 pooled greedy | apache-2.0 | Hugging Face, requiere SGLang |
| Qwen4-35B-A3B | Modelo objetivo MoE | no disponible | 1.048.576 (según el borrador) | n/a (modelo base) | no disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | Build cuantizado del objetivo | no disponible | no disponible | n/a | no disponible | Hugging Face |

No se dispone de datos en la información proporcionada para comparar este borrador con otras alternativas de decodificación especulativa (por ejemplo, borradores estándar o medusas) en Qwen4-35B-A3B. La tabla anterior solo refleja los modelos mencionados en la model card.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: no funciona sin el modelo objetivo y su tokenizador, plantilla de chat, embeddings y head de salida.
- Dependencia de SGLang: la integración requiere una build específica que capture los taps de Qwen4 (`radixark/sglang-day0-qwen4`, commit `e5465283`). No hay soporte documentado en otros motores (llama.cpp, Ollama, TGI).
- Fallo conocido con KV cache FP4: con la KV cache FP4 por defecto del objetivo, el borrador falla en la captura de gráficos CUDA; es obligatorio usar `bf16`.
- AL no equivale a calidad ni throughput: los resultados publicados miden longitud de aceptación, no calidad de las respuestas ni tokens por segundo. La model card lo advierte explícitamente.
- Contexto evaluado limitado: las evaluaciones se realizaron con 40.960 tokens de servicio y no demuestran calidad de aceptación a la longitud máxima configurada de 1.048.576 posiciones.
- Variabilidad de aceptación entre arneses: la AL depende de la formulación del prompt y de los parámetros de muestreo; otros arneses obtienen valores distintos sobre el mismo checkpoint.
- Dependencia de datos no disponibles: no se detalla el proceso de entrenamiento del borrador, la composición de datos ni si hubo alineación. Esto impide valorar sesgos o robustez del borrador más allá de las métricas de AL.
- Repositorio muy reciente y con pocas descargas (0 en el momento de la consulta): el ecosistema de verificaciones independientes es todavía reducido.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso efectivo del borrador hereda las obligaciones de la licencia del modelo objetivo, que no se detalla en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atrezonator/Qwen4-35B-A3B-Dflash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build NVFP4 del objetivo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- SGLang (build con soporte Qwen4 DFlash): https://github.com/radixark/sglang-day0-qwen4 (commit `e5465283`)
- SpecForge (arnés de evaluación): https://github.com/sgl-project/SpecForge (commit `9d585d67`)
- SGLang: https://github.com/sgl-project/sglang
- Dataset AIME 2026: https://huggingface.co/datasets/math-ai/aime26
