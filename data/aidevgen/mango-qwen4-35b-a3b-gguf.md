# aidevgen/Mango-Qwen4-35B-A3B-GGUF

## Resumen

Mango-Qwen4-35B-A3B-GGUF es una cuantización GGUF en dos shards derivada del modelo base Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros con aproximadamente 3.000 millones activos por token. Lo publica el usuario aidevgen como su variante por defecto recomendada para inferencia en CPU, con comportamiento de seguridad estándar sin modificar. La propuesta técnica consiste en recuantizar únicamente los tensores "densos" que se leen en cada token (413 tensores: proyección de entrada de DeltaNet, proyección de salida SSM, mezcladores de hiperconexión, atención, experto compartido y cabeza de salida) a Q4_K, manteniendo el grupo de hiperconexión en Q5_K, mientras los expertos enrutados permanecen en la cuantización original UD-Q4_K_M de Unsloth.

La relevancia de esta ficha radica en que ejemplifica una técnica de cuantización mixta orientada a latencia en CPU: al rebajar precisión solo en los tensores de lectura obligatoria y no tocar los expertos enrutados, se consigue acelerar la decodificación sin degradar la precisión medida. Según el autor, el modelo alcanza entre 19,51 y 20,34 tokens por segundo en un Ryzen 9 5900X con decodificación especulativa MTP, frente a los 10,66 tok/s de la versión sin optimizar. El repositorio ocupa 34,1 GB y los metadatos del Hub indican 56.376.690.560 parámetros de pesos completos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 40 capas en 10 bloques de 3 capas Gated DeltaNet + 1 capa Qwen Sparse Attention; 256 expertos con enrutamiento top-8 + 1 experto compartido; 4 flujos de hiperconexión |
| Parámetros totales | 56.376.690.560 (según metadatos del Hub); el autor describe el modelo base como de 35B |
| Parámetros activos | Aproximadamente 3B (modelo base A3B) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de ejecución usa `-c 8192`) |
| Tipos de cuantización | GGUF mixta: Q4_K en tensores densos (dn_in, ssm_out, attn, shexp, head) y Q5_K en hiperconexión (hc); expertos enrutados en UD-Q4_K_M |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en 2 shards (arquitectura `qwen4exp`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de atención y estado recurrente: 40 capas organizadas en 10 bloques, cada uno con 3 capas Gated DeltaNet seguidas de 1 capa Qwen Sparse Attention. La componente MoE consta de 256 expertos con enrutamiento top-8 más un experto compartido, y el modelo mantiene 4 flujos de hiperconexión. Esta combinación busca reducir el coste computacional de la atención clásica manteniendo capacidad de contexto largo mediante capas de atención dispersa intercaladas.

El proceso de cuantización de Mango no reentrena el modelo: parte de la cuantización UD-Q4_K_M de Unsloth y aplica una receta mixta que fusiona una receta Q4_K con una Q5_K para que solo el grupo `hc` conserve la precisión superior. Los 413 tensores densos se recuantizan a Q4_K, mientras que los expertos enrutados no se modifican. El autor indica que los datos de entrenamiento, el número de tokens y si hubo RLHF o DPO no se detallan en la model card; esos detalles corresponden al modelo base Qwen/Qwen4-35B-A3B y no están disponibles aquí.

## Capacidades

- Generación de texto conversacional en inglés, con pipeline `text-generation`.
- Razonamiento y código: el autor menciona evaluación sobre "chat/code prompts" y una prueba de 300 preguntas con decodificación greedy.
- Decodificación especulativa integrada mediante MTP (draft head de un token por delante), que acelera la inferencia en CPU.
- Inferencia en CPU con llama.cpp (b12969 o superior), ik_llama.cpp y el motor aidevgen.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Comportamiento de seguridad estándar sin modificar (variante "standard/censored"); existe una variante hermana sin censura, Durian.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni modo de razonamiento explícito; el autor menciona "effort off" en la prueba de precisión, lo que sugiere un parámetro de esfuerzo de razonamiento configurable en el modelo base, pero sin más detalle.

## Casos de uso

- Inferencia local en CPU para asistentes conversacionales: el modelo está optimizado para ejecutarse en CPU con llama.cpp o ik_llama.cpp, alcanzando unos 20 tok/s en un Ryzen 9 5900X con decodificación especulativa MTP, lo que lo hace adecuado para estaciones de trabajo sin GPU dedicada.
- Despliegue en equipos con RAM limitada pero no extrema: con 32,76 GB de RAM residente medidos en la comparativa del autor, encaja en máquinas de 64 GB y, con la variante Kiwi de 1 bit (unos 21 GB), en equipos de 32 GB.
- Generación de código en local para desarrolladores: el autor valida el rendimiento en "chat/code prompts" y la prueba de 300 preguntas cubre precisión general; es adecuado para autocompletado y asistencia de código sin conexión.
- Evaluación de técnicas de cuantización mixta: el repositorio sirve como referencia reproducible para investigadores que quieran comparar recetas Q4_K/Q5_K sobre tensores densos frente a cuantizaciones uniformes como Lemon (Q5_K/Q6_K).
- Servidor HTTP local compatible con API de endpoints: mediante `llama-server -hf aidevgen/Mango-Qwen4-35B-A3B-GGUF` se expone un endpoint compatible con clientes de chat, útil para prototipos de aplicaciones que consumen una API local.
- Integración en pipelines de CI sin GPU: al no requerir CUDA, puede ejecutarse en runners de integración continua para tareas de generación de texto o comprobaciones de calidad de prompts, siempre que el runner disponga de al menos 33 GB de RAM.
- Comparación de variantes de seguridad: junto con Durian (sin censura) y Cherry (GPU), permite evaluar el mismo modelo base bajo distintas políticas de contenido y configuraciones de hardware.

## Benchmarks y rendimiento

Datos medidos por el autor en un Ryzen 9 5900X (CPU), según la model card:

| Métrica | Resultado | Referencia / umbral |
|---|---|---|
| KLD medio frente al archivo original | 0,0990 | Puerta estricta: KL ≤ 0,024 (no superada); presupuesto laxo ~0,10 (superada) |
| Same-top-token | 87,45 % | Puerta estricta: ≥ 93 % (no superada) |
| Ratio de perplejidad | 1,0139 | — |
| Prueba de precisión de 300 preguntas (greedy, effort off) | 96,0 % vs. 96,0 % del original | +0,00 puntos; IC 95 % [-1,33, +1,33]; McNemar p = 1,00; PASS |
| Velocidad de decodificación CPU (ik_llama.cpp + MTP) | 19,51–20,34 tok/s | Objetivo del autor: ~20 tok/s |
| Velocidad en comparativa con Durian | 19,86 tok/s; tasa de aceptación del draft 0,797; RAM residente 32,76 GB | — |
| Evolución de velocidad en el mismo CPU | 10,66 tok/s (plano) → 13,66 (+MTP) → 15,25 (ik_llama.cpp +MTP) → 18,55 (Lemon) → 19,51–20,34 (Mango) | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica para la ruta principal (inferencia en CPU); el autor recomienda la variante Cherry para GPU.
- RAM: 32,76 GB residentes medidos en la comparativa con Durian; el repositorio ocupa 34,1 GB en disco.
- CPU recomendada: Ryzen 9 5900X (12 núcleos) con `-t 8` como valor más rápido; el autor sugiere ajustar `-t` al número de núcleos físicos.
- GPU: no se recomienda para este archivo; la variante Cherry está pensada para GPU con cuantización de expertos con pérdida.
- Cabe en equipos de consumo con 64 GB de RAM; para 32 GB de RAM existe la variante Kiwi (1 bit, ~21 GB), con aproximadamente el triple de pérdida de precisión.
- Opciones de despliegue: llama.cpp b12969 o superior, ik_llama.cpp, motor aidevgen y `llama-server -hf`.
- Decodificación especulativa: MTP con un token de draft (`--spec-type draft-mtp --spec-draft-n-min 0 --spec-draft-n-max 1 --spec-draft-p-min 0`).
- Latencia y throughput: 19,51–20,34 tok/s en decodificación CPU con ik_llama.cpp + MTP; no se proporcionan datos de prefill ni de latencia por petición.

## Comparativa con modelos similares

| Variante | Relación con Mango | Cuantización | Uso recomendado | Estado |
|---|---|---|---|---|
| Durian-Qwen4-35B-A3B-Uncensored-GGUF | Hermana sin censura, misma receta de tensores densos sobre base abliterada | Q4_K/Q5_K en densos | Uso sin censura | Disponible |
| Cherry-Qwen4-35B-A3B-GPU-GGUF | Finalista para GPU | Expertos con cuantización con pérdida | GPU de máxima velocidad | Disponible |
| Lemon-Qwen4-35B-A3B-GGUF | Predecesora directa | Q5_K/Q6_K uniforme en densos | Sustituida por Mango | Disponible |
| Lime-Qwen4-35B-A3B-GGUF | Variante intermedia | Receta de Mango + expertos Q3_K | Falló el presupuesto de calidad | Disponible |
| Yuzu, Pomelo, Citron | Asignaciones alternativas de tensores densos | Varias | Yuzu falló la puerta de integración; Pomelo evaluada y no elegida | Disponibles |
| Kiwi-Qwen4-35B-A3B-1bit-GGUF | Variante mínima (~21 GB) | Expertos UD-IQ1_S de Unsloth | Máquinas de baja RAM; ~3x la pérdida de precisión de Mango | Disponible |

No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización no supera la puerta estricta de calidad del autor (KLD 0,0990 frente a umbral 0,024; same-top 87,45 % frente a 93 %); se acepta por el presupuesto laxo de ~0,10, lo que implica una pérdida medible aunque pequeña frente al archivo original.
- Solo soporta inglés según la model card; no hay evidencia de capacidades multilingües.
- El modelo base es un MoE de 35B con ~3B activos; aunque la inferencia es rápida, el consumo de RAM es elevado (32,76 GB medidos) porque todos los pesos deben residir en memoria.
- Requiere llama.cpp b12969 o superior; versiones anteriores pueden no cargar la arquitectura `qwen4exp`.
- Comportamiento de seguridad estándar: no es una variante sin censura; para ese caso el autor remite a Durian.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 15 de diciembre de 2026; se trata de un artefacto reciente sin validación externa independiente.
- Los datos de rendimiento proceden exclusivamente de mediciones del propio autor en un único CPU; no hay replicación por terceros.
- No se documentan límites de contexto máximos ni comportamiento en contextos largos más allá del ejemplo con `-c 8192`.
- Riesgo de alucinación: no evaluado de forma específica en la información disponible; aplican las limitaciones generales del modelo base Qwen4-35B-A3B.

## Enlaces

- Hugging Face: https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante sin censura (Durian): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Variante GPU (Cherry): https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Predecesora (Lemon): https://huggingface.co/aidevgen/Lemon-Qwen4-35B-A3B-GGUF
- Variante intermedia (Lime): https://huggingface.co/aidevgen/Lime-Qwen4-35B-A3B-GGUF
- Alternativas (Yuzu, Pomelo, Citron): https://huggingface.co/aidevgen/Yuzu-Qwen4-35B-A3B-GGUF, https://huggingface.co/aidevgen/Pomelo-Qwen4-35B-A3B-GGUF, https://huggingface.co/aidevgen/Citron-Qwen4-35B-A3B-GGUF
- Variante 1 bit (Kiwi): https://huggingface.co/aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF
- Motor aidevgen: https://github.com/aiddevgen-dev/aidevgen-engine
- Repositorio de resultados técnicos (aidevgen-findings): enlace no disponible en la información proporcionada
- Sitio del autor: https://aidevgen.org
