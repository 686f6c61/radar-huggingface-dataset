# executionakata/Qwen4-35B-A3B-ja-kit

## Resumen

Qwen4-35B-A3B-ja-kit es un conjunto de artefactos ligeros de optimización para japonés sobre el modelo base Qwen/Qwen4-35B-A3B, publicado por executionakata bajo licencia Apache-2.0. No se trata de un modelo completo ni de un fine-tuning: el autor indica explícitamente que no se han reentrenado ni ajustado los pesos del modelo base. En su lugar, distribuye cabezas de salida independientes en formato GGUF (arquitectura Strata), LoRA de rango 1 en F32 compatibles con llama.cpp, sondas calibradas en `.npz` y tablas de `logit_bias` para aplicar en tiempo de ejecución.

El objetivo es reducir la contaminación de chino en las respuestas en japonés (etiqueta "no-zh-leak") y mejorar la calidad del texto japonés en dos perfiles: Track A, orientado a código y uso general sobre una base Unsloth, y Track B, orientado a chat y prosa creativa en japonés sobre una base denominada Heretic-v2. El repositorio pesa 3,8 GB e incluye artefactos de aproximadamente 397,85 MiB por cabeza, LoRA de 0,96 MiB y tablas de bloqueo de unos 4,5 MB.

La relevancia actual radica en que propone una vía de adaptación al japonés sin tocar los pesos del modelo base, lo que permite reutilizar cuantizaciones existentes (UD-IQ4_XS, UD-Q4_K_S, UD-Q4_K_XL) y aplicar los artefactos mediante `--native-head-gguf` y `--lora` en llama.cpp. El modelo base es un MoE de 35B de parámetros totales y 3B activos, aunque el tamaño exacto de los pesos no se detalla en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según etiquetas del repositorio); artefactos Strata de cabeza de salida y LoRA rango 1 |
| Parametros totales | 35B (según el nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (según el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (cabezas Strata), F32 (LoRA rango 1); compatible con UD-IQ4_XS, UD-Q4_K_S, UD-Q4_K_XL, Q8_0 PLE |
| Idiomas soportados | ja, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cabezas, LoRA, CVEC), NPZ (sondas), tablas de logit_bias |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado desde cero, sino artefactos de inferencia para el modelo base Qwen4-35B-A3B, que es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos. Los componentes distribuidos son: cabezas de salida Strata en GGUF Q6_K con ponderación por importancia (el autor reporta una reducción del 20,8% en RMSE de logits frente a RTN), LoRA de rango 1 en F32 aplicables con `--lora` en llama.cpp, sondas de 2048 dimensiones calibradas con segundos momentos de activación, y tablas de `logit_bias` pregeneradas.

El mecanismo de control de idioma se basa en el zeroing estricto de 53.492 filas del vocabulario (incluidas 252 prefijos UTF-8 estáticos) y en la atenuación condicional de 92.205 filas de prosa inglesa, manteniendo 102.623 filas bit a bit. Track A emplea una sonda "Paired Loop-Invariant" para `lp=1` y `lp=2`; Track B usa una sonda específica para Heretic-v2 con cierre de vías de escape (espacios, `.take`, `/all`, Latin-1/Ext, prefijos UTF-8 de 2 bytes y `功能`). No se detallan datos de entrenamiento del modelo base, ni número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en japonés e inglés con control de fuga de chino (etiqueta "no-zh-leak").
- Perfil de código y uso general (Track A) y perfil de chat, prosa y creación literaria en japonés (Track B).
- Aplicación de LoRA de rango 1 sobre cuantizaciones existentes de llama.cpp sin parchear el binario.
- Uso de cabezas de salida alternativas mediante `--native-head-gguf` con perfiles `coding` y `novel`.
- Control en tiempo de ejecución mediante tablas de `logit_bias` (categorías `ja-strict`, `ja-zh-only`, `ja-novel`).
- Modo CVEC opcional para Strata (`--cvec-mode project`), desactivado por defecto y no debe pasarse a llama.cpp.
- Soporte de razonamiento con presupuesto de tokens (`reasoning_budget_tokens`), según las pruebas del autor con `T=1.0` y 4096 tokens.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Chat en japonés con control de idioma: aplicar Track B con las tablas `ja-novel` y la cabeza Strata para conversaciones multi-turno donde se quiere evitar la aparición de caracteres chinos, usando `top_k=20` o `min_p>=0.01` como exige el autor.
- Generación de prosa y ficción en japonés: Track B está diseñado para escritura creativa y textos largos; el autor reporta pruebas con respuestas de hasta 14.506 caracteres y cero fugas de idiomas extranjeros.
- Asistente de código en japonés: Track A con perfil `coding` y LoRA rango 1 sobre cuantizaciones Unsloth, adecuado para completar y revisar código con explicaciones en japonés.
- Despliegue en local con llama.cpp, Ollama o LM Studio: los repositorios hermanos Full-GGUF permiten ejecutar el modelo cuantizado en equipos de consumo aplicando las cabezas y LoRA sin recompilar.
- Evaluación de calidad de cuantización: las sondas `.npz` y las tablas de bloqueo permiten reproducir las métricas del autor (Top-1, KL, PPL) sobre posiciones concretas con `quant_quality.py`.
- Filtrado de salidas en producción: las tablas de `logit_bias` pueden aplicarse en tiempo de ejecución para forzar respuestas estrictamente en japonés en pipelines de atención al cliente o generación de contenido.
- Investigación sobre adaptación lingüística sin fine-tuning: el kit sirve como referencia metodológica para modificar el comportamiento lingüístico de un MoE mediante cabezas y sesgos de logits en lugar de reentrenar.

## Benchmarks y rendimiento

Los datos provienen de las mediciones del autor sobre 5.994 posiciones con `quant_quality.py`, comparando cada configuración frente al mismo modelo `IQ4_NL` sin artefactos.

| Condición | code Top-1 / KL / PPL | english Top-1 / KL | agent Top-1 / KL | ja_novel PPL (mejora) | ja_novel EN/1k | Top-64 prohibidos |
|---|---|---|---|---|---|---|
| Track A `coding` (`lp=1`) | 99,00% / 0,00086 / 1,976 | 97,50% / 0,00179 | 99,30% / 0,00088 | 36,217 (-3,94%) | 1,24 (-54,4%) | 0 / 5.994 |
| Track A `coding` (`lp=2`) | 99,40% / 0,00087 / 1,960 | 98,10% / 0,00176 | 99,50% / 0,00206 | 36,170 (-3,94%) | 1,19 (-56,3%) | 0 / 5.994 |
| Track B `Heretic-v2` (`lp=1`, CVEC OFF) | 98,30% / 0,00246 / 1,973 | 97,40% / 0,00180 | 99,30% / 0,00216 | 36,684 (-6,36%) | 0,58 (-81,8%) | 0 / 5.994 |

Con configuración `Q8_0` PLE (21,76 GB), el autor reporta para Track A: KL de código 0,00087, `ja_novel` PPL -3,92%/-3,89%, `opencode_ja_eval.py` 80/80 completados, fuga de idiomas extranjeros 0/0, Suite C = 1,000 y Suite R = 1,000. Para Track B: `ja_novel` PPL 36,754 (-6,27%), EN/1k 0,38 (-85,4%) y cero fugas en 40 respuestas a cuatro temperaturas y en un texto de 14.506 caracteres.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el autor menciona cuantizaciones `UD-Q4_K_XL` de 11,52 GB y `Q8_0` PLE de 21,76 GB para el modelo base, a las que se suman las cabezas Strata (397,85 MiB cada una) y las tablas de bloqueo (unos 4,5 MB).
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado explícitamente; el tamaño de 11,52 GB en `UD-Q4_K_XL` sugiere que podría ejecutarse en GPUs con 16 GB o más, pero el dato no está verificado en la información disponible.
- Opciones de despliegue: llama.cpp (con `--native-head-gguf`, `--lora` y `--cvec-mode project`), LM Studio y Ollama mediante los repositorios Full-GGUF hermanos.
- Latencia y throughput: no disponible.
- Configuración de muestreo obligatoria según el autor: `temperature=1.0`, `top_p=0.95`, `top_k=20`, `min_p=0.0`, `repeat_penalty=1.0`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ja-kit (este) | 35B totales / 3B activos (base) | no disponible | Apache-2.0 | GGUF, LoRA, sondas, tablas | Artefactos de adaptación al japonés, sin reentrenar el base |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache-2.0 (según el kit) | Pesos del modelo base | Sin optimización específica para japonés |
| Qwen4-35B-A3B-ja-coding-GGUF (Track A) | 35B totales / 3B activos | no disponible | Apache-2.0 | Full-GGUF listo para usar | Misma metodología, empaquetado completo para LM Studio/Ollama |
| Qwen4-35B-A3B-Heretic-v2-ja-chat-GGUF (Track B) | 35B totales / 3B activos | no disponible | Apache-2.0 | Full-GGUF listo para usar | Base Heretic-v2 orientada a chat y prosa sin censura |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y formato de distribución.

## Limitaciones y advertencias

- El kit no incluye pesos del modelo base: requiere descargar Qwen/Qwen4-35B-A3B o los repositorios Full-GGUF hermanos.
- El zeroing estricto devuelve `logit = 0.0` (no `-inf`); si no se activa `top_k=20` o `min_p >= 0.01`, los tokens bloqueados pueden aparecer en la muestra.
- El componente CVEC (`cvec/qwen4_ja_project_gs.gguf`) está desactivado por defecto y el autor advierte de que no debe pasarse a llama.cpp.
- El alcance del recuento de parámetros no está verificado; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir del nombre del modelo.
- Los benchmarks son mediciones del propio autor sobre 5.994 posiciones y no han sido replicados de forma independiente.
- Solo se declaran los idiomas ja y en; no hay evidencia de rendimiento en otros idiomas.
- Track B se basa en una variante "Heretic-v2" descrita como sin censura, lo que puede implicar riesgos de contenido en producción.
- No se documentan sesgos conocidos, tasas de alucinación ni restricciones adicionales de licencia más allá de Apache-2.0.
- La longitud de contexto del modelo base no figura en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-kit
- Repositorio GitHub del kit: https://github.com/executionakata/Qwen4-35B-A3B-ja-kit
- Track A (coding, Full-GGUF): https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-coding-GGUF
- Track B (Heretic-v2, chat japonés, Full-GGUF): https://huggingface.co/executionakata/Qwen4-35B-A3B-Heretic-v2-ja-chat-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
