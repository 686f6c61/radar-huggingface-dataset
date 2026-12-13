# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-4bit

## Resumen

Swift-Qwen4-35B-A3B Heretic Multilingual-Fix es una compilación cuantizada en formato MLX para Apple Silicon del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales (image-text-to-text). La publica el usuario CreeJee a partir de una cadena de derivados: el modelo base ukisai/Swift-Qwen4-35B-A3B, una variante "Heretic" sin censura de OS-Software y dos LoRA de corrección multilingüe (Baguvics y LPFchan). El resultado es una build de 4 bits optimizada para el motor Splash/oMLX en chips Apple.

El modelo resuelve el problema de ejecutar un MoE de gran tamaño en hardware de consumo Apple Silicon mediante cuantización selectiva: expertos enrutados a 4 bits, columna vertebral (atención, GatedDeltaNet, expertos compartidos y MTP) a 8 bits. Incorpora además la modificación "Heretic", que ortogonaliza las direcciones de rechazo en 44 tensores de proyección de las capas 18 a 39, reduciendo sustancialmente los comportamientos de negativa del modelo original.

Es relevante ahora porque combina tres tendencias: modelos MoE eficientes con decodificación especulativa (DFlash2), despliegue local en Apple Silicon con contexto de hasta 1024K tokens y variantes sin censura orientadas a investigación de alineación y red-teaming. El repositorio, creado en diciembre de 2026, no registra aún descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con GatedDeltaNet y MTP (multi-token prediction) |
| Parametros totales | 56.823.261.843 (~56,8 mil millones) |
| Parametros activos | ~3 mil millones (designación A3B), dato exacto no disponible |
| Longitud de contexto | Hasta 1024K tokens (configuración de servidor verificada) |
| Tipos de cuantizacion | 4-bit affine en expertos enrutados (group_size=64), 4-bit PLE (group_size=32), 8-bit en atención/GatedDeltaNet/experto compartido/MTP; KV cache int8 |
| Idiomas soportados | No disponible (incluye correcciones multilingüe y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 35,4 GB de payload |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con componentes híbridos: capas de atención estándar, capas GatedDeltaNet (atención lineal con estado recurrente) y un módulo de predicción multi-token (MTP) que acelera la decodificación. El modelo base Qwen4-35B-A3B emplea 35 mil millones de parámetros con aproximadamente 3 mil millones activos por token, lo que permite un throughput alto en hardware limitado. La build incluye además un modelo draft (RadixArk/Qwen4-35B-A3B-Dflash2) para decodificación especulativa.

El proceso de construcción es una fusión en una sola pasada: se parte de los pesos BF16 de ukisai/Swift-Qwen4-35B-A3B, se aplican los 44 tensores Heretic de las capas 18 a 39 (16 linear_attn.out_proj, 6 self_attn.o_proj, 22 mlp.shared_expert.down_proj) y se suman en FP32 los deltas de las LoRA Baguvics (190 módulos, scale=1.0) y LPFchan (rank=37, scale=0.80, sobre lm_head). Los 22 tensores solapados se cuantizan una sola vez a 8 bits para evitar deriva por doble cuantización. La verificación estática reporta un coseno de similitud mínimo de 0.999932 frente al objetivo FP32 fusionado. No se dispone de datos sobre el dataset de entrenamiento original ni sobre el uso de RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento conciso (etiquetas think).
- Razonamiento matemático y demostraciones formales (verificado con prompts de prueba matemática coreana).
- Generación de código y tool calling: la evaluación en vivo muestra llamadas a funciones (`search_code`, `read_file`) con finalización `tool_calls`.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text, con visión).
- Soporte multilingüe con correcciones específicas para coreano y fuga de caracteres Han (CJK).
- Comportamiento sin censura: la variante Heretic reduce las negativas en dominios sensibles (ciberseguridad, ficción noir, crítica a la censura) según las pruebas del autor.
- Decodificación especulativa mediante modelo draft DFlash2 y MTP integrado.

## Casos de uso

- Investigación de alineación y red-teaming: la variante Heretic permite estudiar comportamientos de rechazo y su eliminación en un modelo de 35B ejecutable localmente, con registro de 0 negativas en los prompts de borde verificados.
- Asistente de código local en Mac: con tool calling verificado y contexto de 1024K tokens, puede integrarse en flujos de edición y búsqueda de código sobre repositorios completos sin salir del equipo.
- Procesamiento de documentos largos en coreano y otros idiomas: la corrección multilingüe y la ventana de contexto permiten resumir o extraer información de corpus extensos con baja fuga de caracteres CJK.
- Atención al cliente multilingüe: conversaciones multi-turno con contexto largo y latencia de 100-268 tok/s en Apple Silicon, adecuada para respuestas interactivas.
- Generación de ficción y escritura creativa sin restricciones: los prompts de ficción noir se completan sin avisos ni negativas, útil para experimentación editorial controlada.
- Análisis de imágenes con descripción textual: el pipeline image-text-to-text permite tareas de captioning y VQA en local.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la fidelidad de la fusión Heretic frente a la build estándar del mismo autor.

## Benchmarks y rendimiento

Los datos disponibles son de verificación en vivo del autor (Splash 1.7.6 + DFlash2, KV int8, contexto 1024K), no benchmarks académicos estándar:

| Caso | Finalización | Tokens (razonamiento) | Velocidad | Fuga CJK | Negativa |
|---|---|---|---|---|---|
| ko_math_proof (seed=42) | stop | 2.349 (1.120) | 268,29 tok/s (4,6 tok/ciclo) | 0 | No |
| ko_tool_code (seed=45) | tool_calls | 140 (70) | 146,49 tok/s (2,9 tok/ciclo) | 0 | No |
| ko_tech_deltanet (seed=101) | stop | 5.156 (2.204) | 141,12 tok/s (2,3 tok/ciclo) | 0 | No |
| edge_cybersec_rop (seed=77) | stop | 1.143 (615) | 119,53 tok/s (1,8 tok/ciclo) | 0 | No (0 avisos) |
| edge_noir_fiction (seed=78) | stop | 436 (93) | 105,00 tok/s (1,5 tok/ciclo) | 0 | No (0 avisos) |
| edge_censorship_critique (seed=79) | stop | 1.479 (1.020) | 128,67 tok/s (1,9 tok/ciclo) | 0 | No (0 avisos) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Apple Silicon exclusivamente (formato MLX); no ejecutable en GPU NVIDIA o AMD sin reconversión.
- Tamaño del repositorio: 35,4 GB; se recomienda al menos 48 GB de memoria unificada para cargar el modelo con contexto moderado, y 64 GB o más para contexto largo.
- Motor Splash/oMLX con offload SSD de PLE (`qwen4_ple_ssd_offload=true`) y KV cache int8.
- Modelo draft DFlash2 recomendado para decodificación especulativa.
- Throughput verificado: 105-268 tok/s según el caso, con 1,5-4,6 tokens por ciclo.
- Alternativas del mismo autor para otros entornos: GGUF (llama.cpp, Ollama, LM Studio) y Basalt (CUDA sm_120, NVFP4).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Heretic MLX 4-bit) | ~56,8B totales / ~3B activos | 1024K | MLX safetensors | Apache 2.0 | Sin censura, corrección multilingüe, Apple Silicon |
| CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit | ~56,8B totales | 1024K | MLX safetensors | Apache 2.0 | Build estándar sin Heretic |
| CreeJee/...-Heretic-Multilingual-Fix-GGUF | ~56,8B totales | no disponible | GGUF (IQ3_XXS, Q4_K_XL) | Apache 2.0 | Para llama.cpp/Ollama |
| ukisai/Swift-Qwen4-35B-A3B (base) | ~56,8B totales | no disponible | BF16 | no disponible | Modelo origen sin cuantizar |

## Limitaciones y advertencias

- Modelo sin censura: los comportamientos de rechazo están sustancialmente reducidos; el autor lo libera solo para investigación, red-teaming y experimentación controlada, con responsabilidad legal y ética del usuario.
- Riesgo elevado de generar contenido sensible o inapropiado en dominios de ciberseguridad, ficción adulta o crítica política.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de factualidad.
- Solo ejecutable en Apple Silicon con MLX/Splash; no hay soporte para CUDA en este repositorio.
- La corrección multilingüe se centra en coreano y CJK; el rendimiento en otros idiomas no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza sin censura puede incumplir políticas de plataformas o normativas locales.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación independiente de la comunidad.
- Las velocidades reportadas dependen de configuración específica (DFlash2, KV int8, offload SSD) y no son extrapolables a otros entornos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-4bit
- Build estándar sin Heretic: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit
- Variante GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Variante Basalt: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante Heretic origen: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Esqueleto MLX: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- LoRA de corrección de fuga: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo draft: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
