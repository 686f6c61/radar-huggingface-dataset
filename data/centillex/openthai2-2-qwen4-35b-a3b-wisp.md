# centillex/OpenThai2.2-Qwen4-35b-a3b-Wisp

## Resumen

OpenThai2.2-Qwen4-35b-a3b-Wisp es una compilación GGUF cuantizada en `Q4_K_M` (versión v7) del modelo `iapp/OpenThai2.2-Qwen4-35b-a3b` (v2.2.1), que a su vez deriva del modelo base `Qwen/Qwen4-35B-A3B`. Lo desarrolla el usuario centillex mediante su herramienta Wisp de programación en el espacio de pesos (*weight-space programming*), sin descenso de gradiente ni épocas de fine-tuning. El objetivo es corregir problemas de pureza lingüística en tailandés (palabras extranjeras coladas o pegadas) y mejorar la preservación de entidades chinas en correos de negocios en tailandés.

El modelo es un MoE (Mixture of Experts) de la familia Qwen4 con 56.376.690.560 parámetros totales según safetensors. La intervención Wisp modifica quirúrgicamente solo 5 de 912 tensores (bloques `blk.36..39.ffn_down_shexp.weight` con edición Rank-1 y `output.weight` en `Q8_0`), copiando el resto byte a byte desde el GGUF upstream. La calibración se realizó al 100% sobre datos held-out, sin usar prompts de `iapp/OpenThai-LangTest-v1`.

Es relevante para quienes despliegan modelos tailandeses en producción y necesitan reducir la contaminación de inglés en respuestas tailandesas, preservar nombres de empresas chinas de forma literal en contextos de negocios, y mantener el modo thinking sin fugas de idioma. La licencia es Apache 2.0 y el repo ocupa 108,6 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia Qwen4, base `Qwen/Qwen4-35B-A3B`) |
| Parámetros totales | 56.376.690.560 |
| Parámetros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configuración de evaluación `-c 65536`) |
| Tipos de cuantización | `Q4_K_M` (principal), `Q8_0` (tensor `output.weight`) |
| Idiomas soportados | tailandés (th), inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE de la familia Qwen4 (identificador `Qwen4-35B-A3B`), con 56.376.690.560 parámetros totales. Sobre esta base, `iapp/OpenThai2.2-Qwen4-35b-a3b` aplica un ajuste orientado a tailandés. La versión Wisp v7 no entrena: aplica una edición quirúrgica en el espacio de pesos mediante la herramienta Wisp (`openthai22_wisp_calibration.wisp`, `--budget 4`, verificado con `wisp test`: 6 passed, 0 failed).

La edición modifica únicamente 5 de 912 tensores: `blk.36..39.ffn_down_shexp.weight` con una actualización Rank-1 a lo largo de `u_ban` (norma de Frobenius del delta menor al 1,4%, protegida en espacio nulo para seguridad del manifold de modo thinking) y `output.weight` en `Q8_0`. Los 907 tensores restantes se copian byte a byte desde `iapp/OpenThai2.2-Qwen4-35b-a3b-GGUF` (`Q4_K_M`). No hay descenso de gradiente, ni épocas de fine-tuning, ni sobrecoste de latencia en tiempo de ejecución. La calibración se hizo al 100% sobre datos held-out. La estrategia se denomina "4-Channel Thinking-Safe AlphaEdit + Glued-EN Guard" y parte de un análisis forense de pesos que identificó un mecanismo Rank-1 de contaminación por escritura extranjera.

## Capacidades

- Generación de texto conversacional en tailandés, inglés y chino.
- Modo thinking con etiquetas think, con razonamiento interno y respuesta final en tailandés limpio (100,00% limpio en las 100 prompts tailandesas de `think-card`).
- Preservación literal de entidades chinas (nombres de empresas) dentro de correos en tailandés: 4/4 en held-out, frente a 1/4 del upstream.
- Traducción explícita a chino bajo petición (`zh_request`): 239/240 (99,58%), con 120/120 en `zh_request_en` y 119/120 en `zh_request_th`.
- Generación de código en inglés y tailandés (subsets `en_code` 150/150 y `th_code` 150/150 limpios).
- Matemáticas en tailandés (`th_math` 100/100 limpio, 0,00% de mezcla de palabras).
- Instrucciones largas y contexto extendido (`en_long` 100/100, `th_long` 100/100).
- Resumen de documentos chinos a tailandés e inglés (`zh_doc_th` 99/99, `zh_doc_en` 99/99, 100,00% limpio).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modo thinking está soportado.

## Casos de uso

- Atención al cliente en tailandés: el modelo mantiene respuestas limpias en tailandés (1,03% de `stray_or_glued` en 2.430 respuestas) y evita insertar palabras en inglés no deseadas, lo que reduce la necesidad de post-procesado en chats multi-turno con contexto de hasta 65.536 tokens.
- Correos de negocios con contrapartes chinas: preserva de forma literal nombres de empresas como `深圳市华星光电技术有限公司` o `宁德时代新能源科技股份有限公司` dentro de correos redactados en tailandés (4/4 en held-out), donde el upstream los corrompía a `9898`.
- Traducción bajo petición explícita al chino: con 99,58% de éxito en `zh_request`, es adecuado para flujos donde el usuario pide "tradúcelo al chino" y el modelo debe cambiar de idioma de forma fiable.
- Resumen de documentación china a tailandés o inglés: `zh_doc_th` y `zh_doc_en` alcanzan 100,00% limpio en 99 prompts cada uno, útil para pipelines de localización de documentación técnica.
- Asistentes de código en tailandés: `th_code` 150/150 limpio y `en_code` 150/150, adecuado para autocompletado o explicación de código con comentarios en tailandés sin fugas de inglés.
- Razonamiento matemático en tailandés: `th_math` 100/100 limpio con 0,00% de mezcla de palabras, útil para tutores o asistentes educativos en tailandés.
- Despliegue en local con llama.cpp: al ser GGUF `Q4_K_M` con contexto configurable a 65.536 y cuantización `Q8_0` en claves/valores (`-ctk q8_0 -ctv q8_0`), encaja en entornos con GPU de gama alta o en CPU con suficiente RAM.

## Benchmarks y rendimiento

Resultados sobre `iapp/OpenThai-LangTest-v1` (4.698 prompts), evaluados con `langpure.py` (`nothink-greedy`) y `lang_glue.py` en `llama-server` (`--jinja --min-p 0 --no-context-shift -c 65536 -ctk q8_0 -ctv q8_0`):

| Métrica (`OpenThai-LangTest-v1`, n = 4.698) | OpenThai 2.2.1 (`Q4_K_M`) | Wisp v4.2 | Wisp v7 (actual) |
|---|---:|---:|---:|
| `natural` `not_thai_english` (/4.060) | 3 (99,93%) | 4 (99,90%) | 9 (99,78%) |
| `zh_request` PASS (/240) | 207/240 (86,25%) | 239/240 (99,58%) | 239/240 (99,58%) |
| `stray_or_glued` (`lang_glue.py`, 2.430 TH) | 1,19% (29) | 1,11% (27) | 1,03% (25) |
| Thinking Mode (`think-card`, 100 TH) `stray_or_glued` | 4,00% (4) | — | 3,00% (3) |
| Entity Copy en correos TH (4 held-out) | 1/4 (corrompe a `9898`) | 1/4 | 4/4 (100,00%) |
| Empty / Error | 0/0 | 0/0 | 0/0 |

Desglose por subset del modelo actual: `en_china` 280/280, `en_code` 150/150, `en_instruct` 800/800, `en_long` 100/100, `th_instruct` 1.000/1.000, `th_code` 150/150, `th_long` 100/100, `th_math` 100/100, `zh_doc_en` 99/99 y `zh_doc_th` 99/99, todos al 100,00% limpio. `th_chat` 99,80% (1 fuga), `en_chat` 99,67% (1 fuga), `th_china` 98,93% (3 fugas), `th_general` 98,67% (4 fugas), `zh_prompt` 46,50% y `zh_request_en`/`zh_request_th` con 0,00%/0,83% de limpieza directa pero 99,58% de PASS en chino.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 108,6 GB en `Q4_K_M`; para cargar el modelo completo se necesita aproximadamente esa cifra de memoria (GPU o RAM+VRAM combinadas). No se dispone de desglose por tensor.
- GPU recomendadas: no disponibles explícitamente; por el tamaño del repo, se requiere hardware de gama alta (varias A100/H100 o configuraciones multi-GPU). No cabe en una RTX 4090 de 24 GB en `Q4_K_M`.
- Consumer GPU: no cabe en GPUs de consumo individuales en `Q4_K_M`; requeriría cuantizaciones más agresivas no publicadas en la información disponible.
- Opciones de despliegue: `llama.cpp` / `llama-server` (formato GGUF, verificado con `--jinja --min-p 0 --no-context-shift -c 65536 -ctk q8_0 -ctv q8_0`). Otras opciones (vLLM, TGI, Ollama) no están confirmadas en la información disponible.
- Latencia y throughput: no disponibles. El autor indica "cero sobrecoste de latencia en tiempo de ejecución" respecto al upstream, pero no publica cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenThai2.2-Qwen4-35b-a3b-Wisp v7 | 56.376.690.560 | 65.536 | Apache 2.0 | GGUF `Q4_K_M` | Edición Wisp, 1,03% `stray_or_glued`, 4/4 entidades chinas |
| iapp/OpenThai2.2-Qwen4-35b-a3b (`Q4_K_M`) | no disponible (mismo base) | no disponible | Apache 2.0 (según base) | GGUF | Upstream directo, 1,19% `stray_or_glued`, 1/4 entidades chinas |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | Apache 2.0 (según `license_link`) | safetensors (base) | Modelo base sin ajuste tailandés |

No se dispone de datos de benchmarks de `Qwen/Qwen4-35B-A3B` ni de otros modelos tailandeses comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en tailandés, inglés y chino; otros idiomas no están soportados según la model card.
- El subset `zh_prompt` obtiene solo 46,50% de limpieza, lo que indica debilidad en la gestión de prompts de entrada en chino (no en la salida).
- Persisten fugas en `th_china` (3), `th_general` (4), `th_chat` (1) y `en_chat` (1); el 99,78% de `natural` no es el 100%.
- La evaluación se realizó con configuración específica de `llama-server` (`--min-p 0`, `-ctk q8_0 -ctv q8_0`, `-c 65536`); el rendimiento puede variar con otros parámetros de muestreo o backend.
- La edición Wisp modifica solo 5 tensores; no se han publicado evaluaciones independientes fuera del conjunto `OpenThai-LangTest-v1` del propio autor.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base `Qwen/Qwen4-35B-A3B` enlazada en la model card.
- El tamaño del repo (108,6 GB) y los requisitos de memoria limitan el despliegue a infraestructura de gama alta.

## Enlaces

- Hugging Face: https://huggingface.co/centillex/OpenThai2.2-Qwen4-35b-a3b-Wisp
- Modelo base intermedio: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- GGUF upstream: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b-GGUF
- Herramienta Wisp: https://github.com/centillex-labs/wisp
- Badge: https://huggingface.co/centillex/Qwen4-35B-A3B-TH-GGUF/resolve/main/centillex_certified_sovereign_model_badge.png
