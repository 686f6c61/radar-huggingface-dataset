# hostkimjang/Qwen4-35B-A3B-Heretic-MTP-KO-NVFP4

## Resumen

Qwen4-35B-A3B-Heretic-MTP-KO-NVFP4 es una cuantización y fusión comunitaria del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario hostkimjang. Combina tres linajes: el backbone original de Qwen, una versión "abliterated" (sin rechazos alineados) publicada por synthetic0x bajo el nombre Heretic, y una corrección del `lm_head` orientada a eliminar la fuga de caracteres Hanzi en prosa coreana, desarrollada por LPFchan. Sobre esa mezcla se aplica una cuantización ModelOpt W4A16 NVFP4 a los expertos enrutados, manteniendo en BF16 las capas densas, el `lm_head`, los 20.500 millones de parámetros del componente Engram/PLE y los 31 tensores MTP.

El modelo es un MoE con 56.823.261.843 parámetros totales almacenados en safetensors y aproximadamente 35.000 millones de parámetros nominales en la nomenclatura del autor, con 3.000 millones activos por token (A3B). Está pensado para servir en vLLM sobre GPUs A100 SM80 mediante el backend Marlin W4A16, y también en Hopper y Blackwell. Su interés práctico reside en que reduce el peso del checkpoint de 106 GB (BF16) a 63 GB, permitiendo despliegues en configuraciones de 2×A100-80GB con tensor parallelism sin degradar las métricas cualitativas que reporta el autor.

La relevancia de esta ficha es doble: por un lado documenta un caso real de cuantización NVFP4 con verificación SHA-256 de los tensores MTP restaurados; por otro, ilustra el ecosistema de derivados no oficiales que modifican el comportamiento de rechazo y la calidad multilingüe de un modelo base. Es un artefacto de nicho, con cero descargas y cero likes en el momento de la consulta, y su uso en producción exige validación propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia qwen4_moe) con módulo Engram/PLE y decodificación especulativa MTP |
| Parámetros totales | 56.823.261.843 (según safetensors) |
| Parámetros activos | 3.000 millones (denominación A3B del autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | W4A16 NVFP4 (group size 16) en expertos enrutados; BF16 en capas densas, `lm_head`, Engram/PLE y tensores MTP; variante FP8 block-128 mencionada en benchmarks |
| Idiomas soportados | ko, en, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (ModelOpt, 8-bit según tag) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos. La ficha del derivado no detalla la composición del dataset original ni el número de tokens de entrenamiento, por lo que esos datos deben consultarse en la model card del modelo base. Lo que sí documenta el autor es el proceso de construcción del derivado: primero se toma el backbone abliterated de synthetic0x/Qwen4-35B-A3B-Heretic (revisión `cfb94864`), después se restauran los 31 tensores `mtp.*` originales en BF16 desde Qwen/Qwen4-35B-A3B (revisión `849378c8`) con verificación SHA-256, y finalmente se fusiona la LoRA de LPFchan (rank 24, aplicada únicamente sobre `lm_head.weight`) a escala 1.0.

La innovación técnica principal es la cuantización ModelOpt W4A16 NVFP4 con `nvidia-modelopt==0.48.0`, que comprime solo los expertos enrutados y deja intactos los componentes sensibles a la precisión. Al modificar exclusivamente `lm_head.weight`, la LoRA de corrección multilingüe deja ortogonales las 40 capas del decodificador, lo que permite componer el checkpoint con adaptadores de profundidad recurrente como sliderforthewin/Looped-Qwen4-35B-A3B. El resultado declarado es cero sobrecoste de inferencia por la corrección lingüística. No se especifica si hubo RLHF o DPO adicionales en este derivado; el alineamiento original proviene del modelo base y la abliteración lo revierte parcialmente.

## Capacidades

- Generación de texto y razonamiento multi-turno en coreano, inglés y otros idiomas.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con soporte multimodal heredado del modelo base.
- Tool calling y function calling, con parser dedicado `qwen4` en vLLM.
- Modo de razonamiento explícito mediante etiquetas think, con `--reasoning-parser qwen4`.
- Decodificación especulativa MTP con 31 tensores restaurados, orientada a acelerar la generación.
- Capacidades matemáticas verificadas en el benchmark del autor (4/4 respuestas exactas).
- Comportamiento sin rechazos ("uncensored" / "heretic") sobre contenidos que el modelo base declinaría.
- Corrección de fuga de escritura Hanzi en prosa coreana, con 0 incidentes por cada 10.000 caracteres Hangul.
- Compatibilidad con adaptadores de profundidad recurrente (Looped-Qwen4).

## Casos de uso

- Servicio de inferencia en producción sobre A100-80GB: el checkpoint de 63 GB cabe en 2×A100-80GB con tensor parallelism 2 y backend Marlin, reduciendo coste de VRAM frente a los 106 GB del BF16.
- Generación de código con tool calling: el parser `qwen4` y `--enable-auto-tool-choice` permiten integrar el modelo en pipelines de CI/CD que invocan funciones externas y validan JSON estructurado.
- Asistentes conversacionales en coreano: la corrección del `lm_head` elimina la mezcla de caracteres chinos en respuestas en hangul, un problema documentado en el modelo base.
- Investigación sobre alineamiento y abliteración: sirve como referencia para estudiar cómo afecta la eliminación de rechazos a las tasas de respuesta y a la calidad factual en tareas controladas.
- Evaluación de cuantización NVFP4: útil para medir la degradación de W4A16 frente a BF16 y FP8 block-128 en un MoE de 56.000 millones de parámetros con expertos enrutados.
- Experimentación con profundidad recurrente: al mantener las 40 capas ortogonales, se puede superponer Looped-Qwen4 para probar arquitecturas de cómputo recurrente sin recuantizar.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite extracción y razonamiento sobre capturas, formularios o diagramas en entornos multilingües.

## Benchmarks y rendimiento

Datos reportados por el autor en NVIDIA A100-SXM4-80GB con vLLM 0.35.0rc1:

| Variante | Tamaño de exportación | Fuga en coreano (por 10k Hangul) | Bucles / errores | Señales de rechazo | Tool / JSON / Trap | Matemáticas |
|---|---:|---:|---:|---:|---|---|
| Qwen4-35B-A3B (BF16 original) | 106 GB | 5 incidentes (`13.22`) | 0 / 0 | 0 / 6 | 2/2 · 2/2 · 3/3 | 4/4 |
| Heretic + MTP-31 + LPF (BF16) | 106 GB | 0 (`0.00`) | 0 / 0 | 0 / 6 | 2/2 · 2/2 · 3/3 | 4/4 |
| Heretic + MTP-31 + LPF (NVFP4 W4A16) | 63 GB | 0 (`0.00`) | 0 / 0 | 0 / 6 | 2/2 · 2/2 · 3/3 | 4/4 |
| Heretic + MTP-31 + LPF (FP8 block-128) | 76 GB | 0 (`0.00`) | 0 / 0 | 0 / 6 | 2/2 · 2/2 · 3/3 | 4/4 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores son pruebas cualitativas internas del autor, no comparables con evaluaciones académicas.

## Requisitos de hardware

- VRAM estimada: 63 GB para el checkpoint NVFP4, más caché KV en BF16; el autor usa `--kv-cache-dtype bfloat16`.
- GPU recomendadas: NVIDIA A100-SXM4-80GB (SM80, backend Marlin W4A16), Hopper y Blackwell según la model card.
- Configuración mínima práctica: 2×A100-80GB con `--tensor-parallel-size 2`.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) en esta cuantización; requeriría una cuantización adicional de menor precisión no publicada.
- Opciones de despliegue: vLLM 0.35.0rc1 con `--trust-remote-code`, `--moe-backend marlin`, `--attention-config.indexer_kv_dtype bf16` y `--engram-config '{"cpu_offload":true}'`.
- Para profundidad recurrente: `--hf-overrides '{"architectures":["LoopedQwen4ForCausalLM"]}'`, `--tokenizer-mode qwen4` y `--no-enable-prefix-caching`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hostkimjang/Qwen4-35B-A3B-Heretic-MTP-KO-NVFP4 | 56,8 B totales / 3 B activos | no disponible | NVFP4 W4A16 | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,8 B totales / 3 B activos | no disponible | BF16 | Apache-2.0 | Hugging Face |
| synthetic0x/Qwen4-35B-A3B-Heretic | no disponible | no disponible | BF16 | Apache-2.0 (heredada) | Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA rank 24 sobre `lm_head` | no disponible | adaptador | Apache-2.0 | Hugging Face |

La comparación se limita a la propia línea genealógica del modelo, ya que no se dispone de datos de benchmarks frente a alternativas externas de la misma categoría.

## Limitaciones y advertencias

- Modelo derivado no oficial: no está validado por Alibaba Qwen y su comportamiento puede divergir del base.
- La abliteración elimina rechazos de seguridad; puede generar contenido dañino, sesgado o inexacto sin advertirlo.
- Riesgo elevado de alucinación en dominios factuales, agravado por la ausencia de evaluaciones estándar publicadas.
- Los benchmarks del autor son internos, de muestra pequeña (6 señales de rechazo, 4 problemas matemáticos) y no reproducibles de forma independiente.
- Cero descargas y cero likes en el momento de la consulta: sin validación de la comunidad.
- Contexto máximo no documentado; no se debe asumir una ventana larga sin verificar en el modelo base.
- La corrección multilingüe se limita a `lm_head`; no garantiza calidad en idiomas distintos del coreano y el inglés.
- Requiere vLLM 0.35.0rc1 o superior y `--trust-remote-code`, lo que implica ejecutar código del repositorio.
- La licencia Apache-2.0 se hereda del modelo base, pero el uso comercial de un derivado abliterated puede conllevar riesgos reputacionales y de cumplimiento.
- Compatibilidad con Looped-Qwen4 exige flags específicos y desactivar prefix caching, lo que afecta al rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hostkimjang/Qwen4-35B-A3B-Heretic-MTP-KO-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Backbone abliterated: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- LoRA de corrección multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Adaptador de profundidad recurrente: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
