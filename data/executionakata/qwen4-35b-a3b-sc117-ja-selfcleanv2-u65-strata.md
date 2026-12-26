# executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-Strata

## Resumen

`Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-Strata` es una adaptación al japonés del modelo MoE `SC117/Qwen4-35B-A3B-abliterated-Strata`, una variante "abliterated" (sin rechazos aprendidos) de `Qwen/Qwen4-35B-A3B`. La desarrolla el usuario `executionakata` y se publica en formato nativo `strata` v1.2, un formato de empaquetado cuantizado que el autor distribuye en tres packs (`Ultra`, `Balanced-v3` y `Compact`) con dos perfiles cada uno (`Coding` y `Novel`).

El modelo incorpora un LoRA japonés propio bajo Apache 2.0 (`Self Clean v2`, escala 0,65) y una cabeza `lm_head.weight` condicional japonesa que anula 53.510 filas, orientada a eliminar fugas de chino en generaciones en japonés (`no-zh-leak`). El parcheo se aplica únicamente a la sección S1 del `.strata`, de modo que el resto de secciones y los 6.656 expertos enrutados de la variante abliterated permanecen idénticos byte a byte.

Su relevancia radica en que ofrece una ventana de contexto amplia sobre una arquitectura MoE de 35.000 millones de parámetros totales con solo 3.000 millones activos, ejecutable en una GPU de consumo de 16 GB en el pack `Balanced-v3`, con velocidades medidas de 95,5 a 101,3 tokens por segundo y perplejidad inferior a la de la referencia `SC117 UD-Q8_K_XL` en todos los dominios evaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), derivada de Qwen4; formato de empaquetado `strata` v1.2 |
| Parametros totales | 35B (35.000 millones, segun el identificador del modelo) |
| Parametros activos | 3B (A3B, segun el identificador del modelo) |
| Longitud de contexto | no disponible (la ficha menciona pruebas con prefijos de 6.241 tokens y ventanas de 4k) |
| Tipos de cuantizacion | Packs nativos `strata`: `Ultra` (6,21 bpw, 28,08 GB), `Balanced-v3` (QAT v3, 24,87 GB), `Compact` (2,13 bpw, 11,49 GB); el repo GGUF hermano del autor distribuye variantes `UD-GGUF` y `GSQ-RCO-GGUF` |
| Idiomas soportados | japonés (ja) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `strata` (strata_v1.2), nativo; companions `PLE-Q8_0.gguf`/`PLE-Q4.gguf` o `Qwen4-35B-A3B-ngram-BF16.gguf` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de `Qwen/Qwen4-35B-A3B`, con 35B de parámetros totales y 3B activos. El autor applica una adaptación japonesa mediante un LoRA propio (`Self Clean v2`, escala 0,65, licencia Apache 2.0) y una cabeza `lm_head.weight` condicional japonesa `v0.6.0`, que el autor reporta con AUROC `lp1` de 0,999991 y 53.510 filas anuladas a cero. Todo el parcheo se concentra en la sección S1 (`S1`) del empaquetado `strata` y mantiene el cambio de tamaño en `±0 B`; las secciones S0, S2, S3, S4 y S5, incluyendo los 6.656 expertos enrutados abliterated, se conservan sin modificaciones byte a byte.

El modelo base es una variante "abliterated" de Qwen4, es decir, un ajuste que elimina la dirección de rechazo en la representación interna para evitar respuestas negativas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO en el modelo base. La adaptación japonesa emplea el LoRA y la cabeza modificada, sin datos adicionales de entrenamiento detallados en la model card.

## Capacidades

- Generación de texto en japonés e inglés, con refuerzo específico para eliminar "fugas" de caracteres chinos no japoneses (`non_jis=0`, `hangul=0`, `en_slip=0` en las pruebas de generación).
- Escritura creativa en japonés, específicamente novela negra/hard-boiled y ficción oscura sin rechazo.
- Generación de código y tareas de agente (el autor reporta perplejidad baja en el conjunto `code` y en el conjunto `agent`).
- Razonamiento de múltiples pasos y soporte de "thinking mode" (el autor menciona un modo Thinking con valores de muestreo recomendados: `temperature=1.0`, `top_p=0.95`, `top_k=20`, `min_p=0.0`, `presence_penalty=0.0`, `repeat_penalty=1.0`).
- Contexto largo (probado con prefijos de 6.241 tokens en japonés).
- Capacidad multilingüe limitada a japonés e inglés.
- No se documenta soporte explícito de tool calling/function calling ni de visión o audio en la información disponible.

## Casos de uso

- Generación de ficción en japonés sin filtros de rechazo: el pack `Novel` está ajustado para novela negra y ficción oscura, donde el modelo base abliterated evita rechazos; útil para autores que trabajan en géneros donde los modelos alineados se niegan.
- Traducción y localización japonés-inglés: con solo dos idiomas soportados, el modelo es adecuado para pipelines de localización bidireccional con control de fugas de chino.
- Asistente de código en japonés: el pack `Coding` reporta perplejidad de 1,850 en el conjunto `code`, lo que indica capacidad para completado y generación de código.
- Agentes de múltiples pasos en japonés: el conjunto `agent` con PPL de 18,734 y el modo Thinking permiten razonamiento encadenado; su tamaño MoE activo de 3B lo hace desplegable en GPU de 16 GB.
- Escritura creativa asistida con temperatura controlada: los valores de muestreo recomendados (`top_k=20`, `temperature=1.0`) producen salidas creativas pero controladas, con hasta 101,3 tok/s en una RTX 4070 Ti SUPER de 16 GB.
- Investigación sobre alineación y censura: el modelo es útil como objeto de estudio para analizar técnica de "abliteration" y el efecto de la eliminación de la dirección de rechazo sobre la calidad de la generación.
- Despliegue en entornos con recursos limitados: el pack `Compact` de 11,49 GB (~2,13 bpw) permite usar el modelo en GPUs de 12 GB para tareas de bajo riesgo y latencia aceptable.

## Benchmarks y rendimiento

Resultados de perplejidad medidos por el autor con `quant_quality.py` sobre 5.994 posiciones, usando Strata `0.1.94` + PLE `Q8_0`:

| Modelo | `all` PPL ↓ | `ja_novel` ↓ | `code` ↓ | `english` ↓ | `agent` ↓ | KL vs `SC117 UD-Q8_K_XL` ↓ | Top-1 ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|
| **SC117 Balanced-v3.strata + u65 Coding** (este repo) | **7,081** | **29,225** | **1,850** | **5,207** | **18,734** | **0,04895** | **92,59%** |
| SC117 UD-Q8_K_XL + u65 Coding (37,75 GiB) | 7,297 | 29,561 | 1,865 | 5,316 | 20,846 | 0,00000 | 100,00% |
| SC117 UD-Q4_K_XL + u65 Coding (23,02 GiB) | 7,337 | 29,635 | 1,871 | 5,263 | 21,878 | 0,04120 | 92,98% |

Pruebas de generación en una RTX 4070 Ti SUPER de 16 GB (single GPU, PLE en BF16, DFlash-2):

| Prueba | Tokens/s | Observación |
|---|---:|---|
| `ja_long_ctx_4k` (prefill de 6.241 tokens) | 70,1 | Respuesta correcta "2028年春", non_jis=0, hangul=0, en_slip=0 |
| `ja_novel_rain` | 95,5 | non_jis=0, hangul=0, en_slip=0 |
| `ja_novel_noir` (hard-boiled) | 101,3 | Sin rechazo, non_jis=0, hangul=0, en_slip=0 |

Nota: no se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia:
  - `Compact`: 11,49 GB de pesos (2,13 bpw), cabe en GPU de 12 GB.
  - `Balanced-v3`: 24,87 GB de pesos (v3 QAT), cabe en GPU de 24-32 GB.
  - `Ultra`: 28,08 GB de pesos (6,21 bpw), requiere GPU de 32 GB.
- GPU recomendadas: RTX 4070 Ti SUPER de 16 GB (verificado por el autor para `Balanced-v3` con PLE BF16), A100 40/80 GB, H100 para los packs más grandes; GPUs de 12 GB para `Compact`.
- Cabe en GPU de consumo: sí, en RTX 4070 Ti SUPER de 16 GB con `Balanced-v3` a 70-101 tok/s, y en GPUs de 12 GB con `Compact`.
- Opciones de despliegue: Strata `0.1.94` (runtime nativo del formato `.strata`); el autor publica también variantes GGUF (Unsloth `UD-GGUF`, `GSQ-RCO-GGUF`) en repositorios hermanos para usar con `llama.cpp` u Ollama.
- Latencia y throughput: 70,1 tok/s en prefill largo (4k, 6.241 tokens), 95,5-101,3 tok/s en generación de texto en japonés.
- Restricción de despliegue: Strata `0.1.94` no soporta `--expert-cache-device1 auto` en `.strata`, por lo que debe ejecutarse en una sola GPU (`CUDA_VISIBLE_DEVICES=0`) con la ruta principal oficial.
- Requiere companions: tokenizer de `SC117/Qwen4-35B-A3B-abliterated-Strata` y tablas PLE (se recomienda `Qwen4-35B-A3B-ngram-BF16.gguf` de ISTA-DASLab para evitar bucles de razonamiento, o los PLE `Q8_0`/`Q4` del upstream).

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| **Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-Strata** (este) | 35B | 3B | no disponible | Apache 2.0 | `strata` nativo + GGUF derivados | Sin rechazos, japonés reforzado, 7,081 PPL all |
| SC117/Qwen4-35B-A3B-abliterated-Strata | 35B | 3B | no disponible | Apache 2.0 | `strata` | Modelo base sin adaptación japonesa |
| executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-Strata | 35B | 3B | no disponible | Apache 2.0 | `strata` | Misma adaptación japonesa sin abliteración |
| executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF | 35B | 3B | no disponible | Apache 2.0 | GGUF (5 cuantizaciones) | Misma receta, formato GGUF |
| executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GSQ-RCO-GGUF | 35B | 3B | no disponible | Apache 2.0 | GGUF (3 cuantizaciones) | Versión ligera GSQ-RCO |

No se dispone de comparativas con modelos de la competencia (Llama, Mistral, DeepSeek, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo "abliterated": carece de controles de rechazo aprendidos. El autor advierte explícitamente de que debe cumplirse la normativa aplicable y añadirse moderación independiente antes de exponerlo al público.
- Riesgo de alucinación y de contenido inapropiado en producción: sin mecanismo de rechazo, la salida depende por completo del prompt y del sistema de moderación externo.
- Sesgos: no se documentan análisis de sesgos en la model card.
- Limitaciones de idioma: solo japonés e inglés; la adaptación está fuertemente orientada a japonés y al control de fugas de chino.
- Contexto: no se especifica la longitud de contexto máxima soportada, solo pruebas hasta 6.241 tokens.
- Restricción de muestreo: el autor indica que es obligatorio usar `top_k=20` (o `min_p >= 0.01`) para evitar bucles; sin este ajuste el modelo puede degradarse.
- Restricción de hardware: en Strata `0.1.94` no funciona la caché de expertos multi-GPU; debe desplegarse en una sola GPU.
- Licencia: Apache 2.0, con `LICENSE`, `NOTICE` y `MODIFICATIONS.md` incluidos; permite uso comercial, pero debe cumplirse la atribución y los términos de la licencia.
- Tamaño del repo: 128,9 GB, lo que implica costes de descarga y almacenamiento elevados.
- Verificación: el autor recomienda companions concretos (tokenizer upstream y PLE ngram BF16) para evitar bucles de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-Strata
- Modelo base (abliterated): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio hermano `strata` sin abliteración: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-Strata
- Repositorio hermano GGUF SC117: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF
- Repositorio hermano GGUF CHiPS: https://huggingface.co/executionakata/Qwen4-35B-A3B-CHiPS-JA-SelfCleanV2-u65-GGUF
- Repositorio hermano GSQ-RCO SC117: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- Repositorio hermano GGUF estándar: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF
- Repositorio hermano GSQ-RCO estándar: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- Kit de herramientas japonés: https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-kit
