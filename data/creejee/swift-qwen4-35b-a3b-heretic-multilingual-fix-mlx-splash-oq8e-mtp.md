# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ8e-mtp

## Resumen

`CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ8e-mtp` es una fusión (merge) de múltiples derivados del modelo base `ukisai/Swift-Qwen4-35B-A3B`, publicado por el usuario CreeJee en Hugging Face. Combina un proceso de "abliteration" (Heretic v3, que elimina o reduce los mecanismos de rechazo del modelo), un parche multilingüe (LPFchan Multilingual-Fix v3.2) y un parche de fuga de idioma (Baguvics langleak-fix), todo ello empaquetado en formato MLX de 8 bits para Apple Silicon y orientado al motor de inferencia Splash (oMLX).

El modelo emplea una arquitectura MoE (Mixture of Experts) de tipo `qwen4_moe`, con 35 000 millones de parámetros totales y 3 000 millones activos por token según la nomenclatura del identificador (dato no verificado en la información disponible). Soporta entrada de imagen y texto (`image-text-to-text`), decodificación especulativa con MTP y DFlash2, y está pensado para ejecutarse en Macs con memoria unificada de 64 GB o superior, con una huella residente aproximada de 36,3 GiB mediante offload SSD del módulo PLE.

La relevancia de esta variante radica en su enfoque de investigación: es un modelo "uncensored" (sin rechazos integrados) y multilingüe, publicado bajo licencia Apache 2.0, que permite experimentar con alineación, escritura creativa y evaluación de sesgos en hardware de consumo Apple. No obstante, su naturaleza de derivado experimental y la ausencia de benchmarks publicados lo sitúan fuera de un uso de producción convencional sin evaluación previa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), familia `qwen4_moe`, con módulo PLE (probablemente "parallel low-rank experts" o similar; no disponible el detalle) |
| Parámetros totales | 35B (según identificador; no verificado) |
| Parámetros activos | 3B (según identificador; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8 bits en expertos MoE y PLE, 8 bits en tronco/cabeza/MTP (`oQ8e-mtp`, `gs=64`); KV cache en int8 opcional |
| Idiomas soportados | No disponibles (etiquetas indican `korean`, `multilingual-fix`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (13 shards, ~57,8 GiB en disco) |

## Arquitectura y entrenamiento

El modelo es una mezcla de tipo MoE con 35 000 millones de parámetros totales y 3 000 millones activos por token, según la nomenclatura del repositorio. Incluye un módulo PLE (con soporte de offload a SSD para reducir la memoria residente) y un módulo MTP (Multi-Token Prediction) que habilita decodificación especulativa junto con el modelo `RadixArk/Qwen4-35B-A3B-Dflash2`. La cuantización se realiza en una sola pasada en FP32 desde BF16 puro, con cuantización de grupo `gs=64`, y se parchean 132 arrays de tensores; la verificación estática reporta una cosine mínima post-cuantización de 0,999932 y media de 0,999956.

El entrenamiento no está documentado en la información disponible (no se indica número de tokens, composición del dataset ni si hubo RLHF/DPO). Sí se documenta el proceso de fusión: 44 tensores de proyección BF16 de las capas 18 a 39 (sin tocar expertos enrutados, 0 de 40) provenientes de `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` se fusionan con Baguvics langleak-fix (`scale=1.0`) y LPFchan Multilingual-Fix v3.2 (`rank=37`, `scale=0.80`, en `lm_head`). El resultado es un modelo con rechazos de seguridad integrados sustancialmente reducidos o eliminados.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (`image-text-to-text`, pipeline declarado).
- Modo "thinking" y modo agente, con parámetros de muestreo diferenciados en la model card.
- Decodificación especulativa mediante MTP y DFlash2.
- Capacidades multilingües, con parche específico multilingüe y etiqueta `korean`.
- Soporte de cuantización de KV cache en int8.
- Offload del módulo PLE a SSD para reducir memoria residente.
- Comportamiento "uncensored": rechazos de seguridad integrados reducidos o eliminados.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Investigación de alineación y seguridad: el modelo permite estudiar cómo cambia el comportamiento de un MoE de 35B cuando se eliminan los mecanismos de rechazo, comparando contra el base `ukisai/Swift-Qwen4-35B-A3B`.
- Escritura creativa sin filtros: útil para generar narrativa o diálogo donde los modelos estándar aplican rechazos, en un entorno controlado y con revisión humana posterior.
- Evaluación de sesgos y robustez multilingüe: el parche Multilingual-Fix y el langleak-fix permiten analizar fugas de idioma y calidad en coreano y otros idiomas.
- Experimentación local en Apple Silicon: con 36,3 GiB residentes y offload PLE, cabe en Macs de 64 GB o más, lo que facilita pruebas sin GPU dedicada.
- Prototipado de agentes con decodificación especulativa: la combinación MTP + DFlash2 acelera la generación en modo agente, útil para iterar sobre pipelines de razonamiento multi-paso.
- Análisis multimodal exploratorio: al declarar `image-text-to-text`, puede emplearse para describir imágenes o responder preguntas visuales en entornos de investigación.
- Benchmarking de cuantización: la matriz de 22 repositorios del autor (oQ3e, oQ4e, oQ6e, oQ8e, GGUF, Strata, Basalt) permite comparar degradación de calidad entre niveles de bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card solo reporta métricas de verificación de la cuantización: cosine mínima post-cuantización de 0,999932, media de 0,999956 y T1 mínimo pre-escritura de 0,993984. No hay datos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/memoria unificada: ~36,3 GiB residentes con `qwen4_ple_ssd_offload: true`; ~57,8 GiB en disco (13 shards).
- Hardware recomendado: Mac con 64 GB o más de memoria unificada (Apple Silicon, motor oMLX/Splash).
- En Macs de 16–32 GB se recomienda activar el offload SSD del PLE, aunque el rendimiento no está documentado.
- Opciones de despliegue: `splash serve <repo> --kv-format int8` con `trust_remote_code: true`; decodificación especulativa con `RadixArk/Qwen4-35B-A3B-Dflash2`.
- No se documenta despliegue en GPU NVIDIA para esta variante MLX concreta; el autor publica variantes GGUF, Strata y Basalt (CUDA `sm_120`) en repositorios separados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Heretic Multilingual-Fix oQ8e-mtp) | 35B totales / 3B activos | No disponible | Apache 2.0 | MLX 8-bit | Uncensored, multilingüe, Apple Silicon |
| `ukisai/Swift-Qwen4-35B-A3B` | 35B / 3B | No disponible | No disponible | No disponible | Base sin parches de abliteration |
| `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` | 35B / 3B | No disponible | No disponible | No disponible | Fuente del componente Heretic v3 |
| `mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp` | 35B / 3B | No disponible | No disponible | MLX 8-bit | Esqueleto de cuantización sin parches |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": los rechazos de seguridad integrados están sustancialmente reducidos o eliminados; el autor lo restringe a investigación, evaluación de alineación, escritura creativa y experimentación local controlada.
- Riesgo elevado de generar contenido dañino o inapropiado sin filtros adicionales; se recomienda supervisión humana y capas de moderación externas.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados.
- Longitud de contexto no documentada, lo que impide planificar cargas de trabajo de contexto largo.
- Idiomas soportados no listados formalmente; solo etiquetas `korean` y `multilingual-fix`.
- Licencia Apache 2.0 permite uso comercial según los términos, pero el propio autor declara el modelo "AS IS" y sin garantías; el uso comercial de un derivado abliterated conlleva responsabilidad legal y reputacional.
- Dependencia de `trust_remote_code: true`, lo que implica ejecutar código del repositorio.
- Requiere hardware Apple Silicon con 64 GB o más para el rendimiento previsto; en configuraciones menores el offload SSD puede degradar la latencia.
- Modelo de fusión experimental con 200 descargas y 0 likes en el momento de la consulta; madurez y soporte limitados.

## Enlaces

- Repositorio principal: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Modelo base `ukisai/Swift-Qwen4-35B-A3B`: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Componente Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Esqueleto MLX oQ8e-mtp: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo de decodificación especulativa DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante oQ3e-mtp (3-bit): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Variante 4bit (oQ4e): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-4bit
- Variante oQ6e-mtp (6-bit): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Variante GGUF Heretic: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Variante Strata Heretic: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata
