# beileng/rewrite4-flash-early-q4km

## Resumen

`rewrite4-flash` es un modelo de lenguaje especializado en la reescritura de texto generado por IA para eliminar el llamado "sabor a IA" (八股, fórmula vacía) en narrativa china, especialmente novelas web y roleplay de taberna. Lo desarrolla el autor independiente `beileng` como un ajuste fino (fine-tuning) del modelo base `Qwen/Qwen4-35B-A3B`, una arquitectura MoE (mezcla de expertos) que activa solo 3B parámetros por token. El modelo no está pensado para crear ni continuar historias, sino para recibir un texto degradado por otro LLM y devolver una versión reescrita con sintaxis natural, párrafos limpios y coherencia de personas y voces.

El repositorio publicado es un checkpoint intermedio de la fase SFT (supervised fine-tuning) previa al RL, identificado como `v18-sft`, `step 2742`, y no la versión final. Se distribuye en formato GGUF con cuantización Q4_K_M (~31 GiB) e incluye la tabla de embeddings PLE de 20.5B en `IQ4_NL` para poder descargarla a memoria del sistema. La licencia es Apache 2.0 y el único idioma declarado es el chino (`zh`).

La relevancia actual del modelo radica en su enfoque de "puntuación JEV" (un clasificador `jevnovel3 0.8B` que asigna probabilidad de texto artificial a cada frase) y en su soporte nativo de decodificación especulativa MTP, que según el autor permite superar los 1.200 tokens/s en generación de cadenas de pensamiento largas con una sola GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet, QSA (atención dispersa) y 20.5B PLE lookup table; MTP nativo (k=2) |
| Parámetros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parámetros activos | 3B por token |
| Longitud de contexto | No disponible en la información proporcionada (el autor usa 14.336 tokens en sus pruebas, pero no se declara el máximo) |
| Tipos de cuantización | Q4_K_M (MoE主干) + IQ4_NL (PLE) en este repo; NVFP4 en repo hermano |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); NVFP4 para vLLM/SGLang en repo separado |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B`, un transformer MoE con 35B parámetros totales y 3B activos por token, que combina Gated DeltaNet, atención dispersa QSA y una tabla de embeddings PLE de 20.5B parámetros. El fine-tuning se realizó sobre el dataset `v18`, que según la model card incorpora 2.064 muestras de novela ligera japonesa moderna corregidas manualmente, además de material clásico, con el objetivo de eliminar errores tipográficos, frases mixtas y cambios de sujeto. El entrenamiento usa un scheduler WSD (warmup-stable-decay) con doble tasa de aprendizaje diferencial para los expertos enrutados, sin weight decay en pasos vacíos, para corregir el infraentrenamiento de los 256 expertos dispersos.

El checkpoint publicado es puramente SFT y no ha pasado por RL. El autor anuncia que la versión final incorporará un GRM (generative reward model) pairwise específico de 35B-A3B y RL online BRPO. La decodificación especulativa MTP (`nextn`, k=2) viene integrada en el propio checkpoint GGUF. El proceso de cuantización usó una matriz de calibración `imatrix` de cuatro dominios (96 chunks × 2048 de contexto).

## Capacidades

- Reescritura de texto narrativo chino para eliminar fórmulas de IA, con diagnóstico previo de personajes, género gramatical, punto de vista y ambientación dentro de etiquetas think.
- Eliminación de errores gramaticales, sintaxis mezclada y cambios de sujeto en textos de novela web y novela ligera.
- Gestión de anclas de persona y hablante para evitar confusiones en diálogos con múltiples personajes.
- Salida con párrafos normalizados exclusivamente con `\n\n`.
- Preservación de hechos argumentales y personalidad de los personajes.
- Capacidad de reescritura "atrevida" a temperaturas altas (hasta T=1,10) sin colapso sintáctico según el autor.
- Soporte de decodificación especulativa MTP para acelerar la generación.
- No se declaran capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Limpieza de manuscritos generados por IA para editoriales de novela web: el modelo recibe el texto con puntuaciones JEV por frase y devuelve una versión con menor probabilidad de detección como artificial, manteniendo la trama intacta.
- Preprocesado en pipelines de publicación de ficción seriada: se integra antes de la revisión humana para normalizar párrafos y corregir errores de sintaxis en lotes de capítulos.
- Roleplay de taberna (酒馆 RP): reescritura de respuestas generadas por otros modelos para que suenen más naturales y mantengan la voz del personaje.
- Corrección de diálogos multijugador: el anclaje de hablante evita que se atribuyan frases al personaje equivocado en escenas con varios interlocutores.
- Adaptación de novelas ligeras japonesas al chino: las 2.064 muestras específicas de este subgénero permiten ajustar el registro y las expresiones típicas.
- Generación de variantes de un mismo pasaje para selección editorial: con temperatura 0,98-1,05 y `min_p` bajo, el modelo produce reescrituras con menor solapamiento de 4-gramas (0,24-0,30) para elegir la mejor.
- Despliegue local en GPU de consumo: la cuantización Q4_K_M con PLE en `IQ4_NL` permite ejecutarlo en tarjetas de 24 GB descargando la tabla PLE a RAM del sistema mediante `-ot` en llama.cpp.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa de la versión `v18` frente a versiones anteriores, con 13 textos de prueba de distintos géneros. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Modelo y parámetros | JEV medio ↓ | Frases residuales ≥0,20 ↓ | Frases residuales ≥0,35 ↓ | Solapamiento 4-gramas | Ratio de longitud | Tasa de cierre normal | Tasa de párrafo `\n\n` |
|---|---|---|---|---|---|---|---|
| Entrada AIGC original | 0,1692 | 173 | 92 | 1,000 | 1,000 | — | — |
| `rewrite4-medium` (27B, v15) | No disponible (tabla truncada) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone del resto de filas de la tabla porque la información proporcionada está cortada. El autor afirma que la velocidad de inferencia es 2,5 a 4 veces superior a la del modelo denso de 27B, superando los 1.200 tokens/s en generación de cadenas de pensamiento con una sola GPU y concurrencia múltiple.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF Q4_K_M ocupa ~31 GiB; con la tabla PLE (20.5B en IQ4_NL) descargada a RAM del sistema mediante `-ot`, cabe en GPU de 24 GB.
- GPU recomendadas: RTX 4090 (24 GB) para el GGUF Q4_K_M con offload de PLE; A100/H100 para NVFP4 en vLLM/SGLang.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) usando llama.cpp con `-ot` para la tabla PLE.
- Opciones de despliegue: llama.cpp (GGUF), vLLM y SGLang (NVFP4).
- Latencia y throughput: el autor reporta más de 1.200 tokens/s en generación de cadenas de pensamiento largas con una sola GPU y concurrencia múltiple; no se detallan latencias por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `rewrite4-flash` (este) | 35B | 3B | No disponible | Apache 2.0 | GGUF, NVFP4 | Checkpoint SFT intermedio, especializado en reescritura china |
| `rewrite4-medium` | 27B denso | 27B | No disponible | No disponible | No disponible | Versión anterior, dataset v15, 2,5-4× más lento según el autor |
| `Qwen/Qwen4-35B-A3B` | 35B | 3B | No disponible | No disponible | No disponible | Modelo base sin fine-tuning; no especializado en reescritura |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint SFT intermedio (`v18-sft`, step 2742), no la versión final; el autor advierte que puede presentar comportamientos no pulidos.
- Solo soporta chino (`zh`); no se declara soporte multilingüe.
- Especializado en reescritura, no en creación ni continuación de historias; usarlo fuera de ese flujo puede dar resultados deficientes.
- El autor declara que el modelo es solo para investigación y prohíbe usos ilegales o contrarios a las normas.
- La cuantización Q4_K_M no ha sido reevaluada con la suite completa de evaluación offline; el autor solo reporta que la versión FP8 del mismo modelo base fue estable en pruebas ciegas de 13 textos × 3 semillas.
- Riesgo de alucinación no cuantificado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener condiciones adicionales no detalladas aquí.
- El uso de `top_p`/`top_k`/`repetition_penalty` está desaconsejado por el autor; usarlos puede inducir errores gramaticales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-flash-early-q4km
- Repositorio NVFP4: https://huggingface.co/beileng/rewrite4-flash-early-nvfp4
- Colección de checkpoints tempranos: https://huggingface.co/collections/beileng/rewrite4-flash-6b1d6649badee1f4161b53bb
- Colección principal `rewrite4`: https://huggingface.co/collections/beileng/rewrite4-6b12da71701a893f6d11a983
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
