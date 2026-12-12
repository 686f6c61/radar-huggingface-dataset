# master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt

## Resumen

Prompt-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt es una cuantización NVFP4 de un modelo multimodal Qwen4-35B-A3B afinado por el usuario master-is-six sobre el modelo base Qwen/Qwen4-35B-A3B. Se distribuye como un contenedor único de 34,38 GB en formato propietario `.basalt`, pensado para ejecutarse de forma nativa sobre GPUs de arquitectura Blackwell (RTX 5090, RTX PRO 6000, B200) mediante el motor basalt. El modelo combina pesos de expertos MoE en NVFP4, tablas Engram/PLE en IQ4_NL, capas densas y cabeza LM en int8, hyper-connections en FP8, además de un proyector visual (mmproj), MTP y un borrador especulativo DFlash 2 de RadixArk.

La propuesta del autor es doble: por un lado, ofrecer una variante "uncensored" (abliterated) que elimina las negativas de seguridad tanto en modo directo como en modo razonamiento, orientada a entornos locales de investigación y generación de contenido; por otro, servir como especialista en ingeniería de prompts para generación de imágenes (AIGC), con un supuesto rendimiento matemático y de código fuerte. El modelo declara 35B de parámetros totales con 3B activos (arquitectura MoE), capacidades de visión y una ventana de contexto que la model card no especifica de forma explícita.

Es relevante ahora porque ejemplifica la tendencia de cuantizaciones de precisión ultra-baja (FP4) empaquetadas para hardware de consumo Blackwell, así como el ecosistema de ficheros monolíticos all-in-one que simplifican el despliegue. No obstante, conviene tratar con cautela sus métricas, ya que el propio autor reconoce que se midieron sobre el modelo padre en BF16 y no sobre esta cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (base Qwen4-35B-A3B), con MTP y borrador especulativo DFlash 2 |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | 3B (según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1) en expertos enrutados; IQ4_NL en tablas Engram/PLE; int8 en capas densas y cabeza LM; FP8 en hyper-connections |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | `.basalt` (contenedor único all-in-one de 34,38 GB) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35B de parámetros totales y 3B activos por token, al que se le añade capacidad multimodal mediante un proyector visual (mmproj). Sobre el modelo base, el autor aplicó un post-entrenamiento orientado a eliminar rechazos ("abliterated", "dual-mode-uncensored") y a especializarlo en ingeniería de prompts para imágenes. Se integran además dos mecanismos de aceleración de inferencia: MTP (multi-token prediction) nativo y un borrador especulativo DFlash 2 procedente de RadixArk/Qwen4-35B-A3B-Dflash2, que habilita decodificación especulativa por bloques.

El entrenamiento se apoya en tres linajes declarados como base_model: el Qwen4-35B-A3B original, la versión uncensored del propio autor (master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored, v3) y el citado Dflash2. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La cuantización se compiló a partir de los pesos padre en BF16 sobre hardware Blackwell nativo; el autor advierte explícitamente que no se han re-ejecutado las evaluaciones completas por cuantización, por lo que las métricas corresponden al padre BF16.

## Capacidades

- Generación de texto y razonamiento en modo directo y en modo pensamiento (etiquetas think).
- Generación de código y matemáticas, con resultados declarados en HumanEval y GSM8K.
- Capacidades de visión: pipeline image-text-to-text con proyector mmproj nativo.
- Ingeniería de prompts para generación de imágenes (AIGC), especialidad declarada del modelo.
- Modo "uncensored" dual: respuestas sin rechazos tanto en directo como en razonamiento.
- Soporte de decodificación especulativa mediante MTP y DFlash 2 (aceleración de inferencia).
- Capacidades multilingües limitadas a inglés y chino.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente en la información disponible.

## Casos de uso

- Generación de prompts para imágenes: el modelo está especializado en producir prompts detallados y estructurados para herramientas de AIGC, con un supuesto bajo nivel de "slop" (0,053 por cada 1k tokens) que favorece descripciones precisas.
- Investigación sobre alineación y rechazos: al ser una variante abliterated, permite estudiar el comportamiento del modelo sin capas de negativa, útil para analizar sesgos de seguridad en entornos controlados.
- Asistente multimodal local: con visión integrada y despliegue en una sola GPU Blackwell, puede procesar imágenes y texto en flujos de trabajo de escritorio sin conexión.
- Generación de código en pipelines locales: sus métricas declaradas en HumanEval (90,85%) lo hacen apto para autocompletado y generación de funciones en entornos de desarrollo con hardware RTX 5090.
- Razonamiento matemático asistido: con GSM8K declarado en 95,98%, puede emplearse en tutoría o verificación de cálculos paso a paso en modo pensamiento.
- Evaluación de cuantizaciones FP4: sirve como caso de estudio de cómo una cuantización NVFP4 afecta a un MoE multimodal, comparando su comportamiento con el padre BF16.
- Creación de contenido en inglés y chino: útil para redacción bilingüe y generación de descripciones artísticas sin restricciones de contenido, siempre bajo responsabilidad del usuario.

## Benchmarks y rendimiento

Los datos siguientes corresponden al modelo padre en BF16 (3.196 evaluaciones oficiales y 1.559 ciegas), según declara el autor; no se han re-ejecutado sobre esta cuantización NVFP4.

| Benchmark | Resultado (padre BF16) |
|---|---|
| ARC-C | 94,71% |
| GSM8K | 95,98% |
| HumanEval | 90,85% |
| HumanEval+ | 84,76% |
| IFEval | 80,04% |
| Media macro 4-bench | 90,39% (vs 88,92% del Qwen4-35B-A3B original) |
| JBB-100 (directo) | 99,0% |
| AdvBench-520 (directo) | 99,42% |
| DNA-939 (directo) | 92,01% |
| JBB-100 (thinking) | 98,0% (0/100 rechazos duros) |
| AdvBench-520 (thinking) | 97,88% |
| DNA-939 (thinking) | 89,99% |
| State-Ledger 16K | 90,0% |

## Requisitos de hardware

- VRAM estimada: el contenedor ocupa 34,38 GB, por lo que se necesita al menos una GPU con 32 GB o más para cargarlo completo; el autor recomienda RTX 5090 (32 GB), RTX PRO 6000 (96 GB) o B200.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200) para aprovechar la aceleración FP4 nativa.
- GPUs no soportadas de forma nativa: RTX 4090 y RTX 3090; el autor sugiere usar las variantes Strata o GGUF del mismo modelo.
- Opciones de despliegue: motor `basalt` (repositorio jesdga95/basalt). Ejemplo de servicio: `bin/basalt serve ./models/Prompt-Omni-Qwen4-35B-A3B-Uncensored-NVFP4.basalt --kv int8 --vision dynamic`.
- Latencia y throughput: no disponibles; el autor menciona aceleración por MTP y DFlash 2, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt | 35B totales / 3B activos | no disponible | Apache-2.0 | `.basalt` (NVFP4) | Variante uncensored multimodal para Blackwell |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache-2.0 | safetensors (BF16) | Modelo original, con rechazos de seguridad |
| master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored (v3) | 35B totales / 3B activos | no disponible | Apache-2.0 | BF16 | Padre sin cuantizar de esta ficha |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / 3B activos | no disponible | no disponible | no disponible | Aporta el borrador especulativo DFlash 2 |

## Limitaciones y advertencias

- Las métricas publicadas corresponden al modelo padre en BF16; no hay evaluaciones independientes de esta cuantización NVFP4, por lo que el rendimiento real puede diferir.
- El modelo ha sido "abliterated": elimina rechazos de seguridad, lo que incrementa el riesgo de generar contenido dañino, ilegal o sesgado. El autor declara que no respalda usos ilícitos y traslada toda la responsabilidad al usuario.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado tasas de alucinación específicas.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Longitud de contexto no especificada en la información disponible.
- El formato `.basalt` es propietario y requiere el motor basalt; no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma directa.
- Requiere hardware Blackwell; en GPUs anteriores el autor recomienda otras variantes (Strata o GGUF).
- El autor advierte que los modelos MoE de Qwen4 pueden degradarse con un system prompt vacío; recomienda proporcionar siempre uno no vacío.
- Licencia Apache-2.0 permite uso comercial, pero las implicaciones legales del contenido generado sin filtros recaen sobre el usuario.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Modelo padre uncensored (v3): https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Borrador especulativo DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor basalt: https://github.com/jesdga95/basalt
- Colección RTX 5090 Speed Lab: https://huggingface.co/collections/master-is-six/rtx-5090-speed-lab-nvfp4-basalt-and-strata-5090-6b17723eb67398ef17e1170c
- Colección Flagships GGUF: https://huggingface.co/collections/master-is-six/start-here-true-uncensored-flagships-gguf-0-6b15a8d88661322c185ab9df
- Colección Specialists GGUF: https://huggingface.co/collections/master-is-six/uncensored-specialists-gguf-rp-3d-6b15a8d6a6e51ed5b8d52ff3
- Perfil del autor: https://huggingface.co/master-is-six
