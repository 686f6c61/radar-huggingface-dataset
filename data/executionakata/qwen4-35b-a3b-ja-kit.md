# executionakata/Qwen4-35B-A3B-ja-kit

## Resumen

Qwen4-35B-A3B-ja-kit es un conjunto de artefactos de optimización para japonés construido sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de arquitectura Mixture of Experts (MoE) desarrollado por Alibaba Qwen. El kit lo publica el usuario executionakata bajo licencia Apache-2.0 y no contiene pesos completos del modelo, sino piezas auxiliares: una cabeza de salida (`output.weight`) en formato GGUF Q6_K con filas anuladas, un vector de control para guiar el estilo de prosa japonesa, tablas de prohibición de tokens y scripts de parcheo.

El problema que aborda es concreto: el modelo base filtra tokens en chino simplificado y coreano durante la generación, especialmente en tareas de código y prosa larga. El kit anula 50.822 filas del vocabulario marcadas como `ja-strict` (logit exactamente cero) manteniendo las 197.498 restantes bit-idénticas, y añade un vector de control que reduce la perplejidad de prosa japonesa de 37,734 a 37,006 sin degradar la generación de código (acuerdo Top-1 del 98,70%).

Es relevante para quienes despliegan Qwen4-35B-A3B en producción japonesa con llama.cpp, Ollama, LM Studio o Strata, porque ofrece una vía de mitigación sin reentrenamiento, con sobrecarga de runtime nula y compatible con las cuantizaciones oficiales de Unsloth. El repositorio ocupa 0,4 GB y no incluye el modelo base, que debe descargarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), modelo base Qwen4-35B-A3B |
| Parametros totales | 79.872 (dato safetensors del repo del kit; el nombre del modelo indica 35B totales y 3B activos en el base) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q8_0, Q5_K, Q4_K, F16, BF16, F32, IQ4_XS, IQ4_NL, MXFP4 (soportados por el script de parcheo) |
| Idiomas soportados | ja, en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (artefactos); el modelo base en safetensors |

## Arquitectura y entrenamiento

El kit no entrena un modelo nuevo: opera sobre Qwen4-35B-A3B, un transformer MoE con 35B parámetros totales y 3B activos por token. Los artefactos publicados son tres componentes. Primero, una cabeza de salida independiente (`strata/output-head-ja-strict-q6_k.gguf`, 417,18 MB) que replica `output.weight` con 50.822 filas del vocabulario puestas a cero exacto y el resto idéntico bit a bit (SHA-256 `3aca187e...` verificado contra las cuantizaciones UD-IQ4_XS, UD-Q4_K_S y UD-Q4_K_XL de Unsloth). Segundo, un vector de control en modo `project` ortogonalizado por Gram-Schmidt sobre las capas 34 a 38 con escala 0,8, construido a partir de prompts contrastivos japoneses de autoría propia. Tercero, tablas de prohibición de tokens pregeneradas (`ja-strict` con 50.822 tokens y `ja-novel` con 105.074 tokens y sesgo blando de -5,0 sobre prosa inglesa).

La innovación técnica principal es la anulación exacta de logits en la cabeza de salida sin parchear el código fuente de Strata ni introducir sobrecarga en runtime. El autor aporta una prueba en float32 crudo sobre 24 volcados (248.320 tokens) que muestra `max |z_head[banned]| = 0.0` y `max |z_head[unbanned] - z_ref[unbanned]| = 0.0`, con `min(z_(20)) = +7.33` y `min(z_(64)) = +5.85`, lo que garantiza probabilidad cero de tokens prohibidos bajo cualquier `top_k <= 64`. No se documentan datos de entrenamiento del modelo base ni procesos de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento en japonés e inglés sobre el modelo base Qwen4-35B-A3B.
- Generación de código con mitigación de fugas de chino simplificado y coreano (acuerdo Top-1 del 100% en la condición `head_zero`).
- Prosa creativa japonesa de formato largo con el preset `ja-novel` (sesgo blando de -5,0 sobre prosa inglesa).
- Modo thinking del modelo base, con muestreo oficial recomendado (temperature=1.0, top_p=0.95, top_k=20, min_p=0.0).
- Integración con `Loop.safetensors` oficial para pases de razonamiento iterativo (`loop_passes=2`).
- Soporte de tool calling y function calling heredado del modelo base (no documentado específicamente en el kit).
- Capacidades multilingües limitadas a ja y en por diseño del kit; el chino simplificado y el coreano quedan explícitamente bloqueados.
- Parcheo directo de GGUF para llama.cpp, Ollama y LM Studio mediante `scripts/patch_lm_head_ja.py`.

## Casos de uso

- Auditoría de código multiarchivo en producción: el kit reporta 95/100 en una ablación real de 50 ejecuciones con prompts de 17K a 41K tokens usando UD-Q4_K_S + CVEC + ja-strict + Loop.safetensors, frente a 91/100 del modelo stock con 78 fugas de chino simplificado y 16 de hangul. Adecuado para pipelines de revisión automatizada donde las fugas de idioma rompen el formato de salida.
- Generación de código en CI/CD: el parcheo de la cabeza de salida con `patch_lm_head_ja.py` permite producir un GGUF parcheado en unos 10 segundos y desplegarlo en llama.cpp u Ollama sin modificar el runtime.
- Escritura creativa japonesa de formato largo: el preset `ja-novel` con 105.074 tokens prohibidos y sesgo de -5,0 sobre prosa inglesa mantiene el registro japonés en novelas y relatos extensos.
- Atención al cliente en japonés: el vector de control reduce la perplejidad de prosa japonesa a 37,006 (-0,728 frente al stock) manteniendo coherencia en conversaciones multi-turno.
- Despliegue con Strata sin parchear el código fuente: la opción `--native-head-gguf` permite usar la cabeza anulada como artefacto independiente con sobrecarga cero.
- Investigación sobre control de vocabulario: las tablas `ja-strict`, `ja-novel` y `ja-tech` y el generador `generate_ban_list.py` sirven para estudiar sesgos de vocabulario y técnicas de steering con vectores de control.
- Localización de documentación técnica: la combinación de `ja-strict` con el vector de control permite generar documentación japonesa sin contaminación de términos en chino simplificado.

## Benchmarks y rendimiento

Resultados del autor sobre `quant_quality.py` (5.994 posiciones, UD-Q4_K_XL, sin `logit_bias` en runtime):

| Condicion | All Top-1 | All KL | code Top-1 / KL | ja_novel PPL | Banned Top-1/20/64 | Foreign/1k (T=1, k=20) |
|---|---:|---|---:|---:|---|---:|
| UD-Q4_K_XL (no_ja) [REF] | 100,00% | 0,00000 | 100,00% / 0,00000 | 37,734 | 0 / 416 / 1.344 | 2,275 |
| UD-Q4_K_XL (ja_cvec) | 95,58% | 0,01770 | 98,70% / 0,00419 | 37,423 | 0 / 421 / 1.479 | 1,995 |
| UD-Q4_K_XL (head_zero) | 100,00% | 0,00119 | 100,00% / 0,00000 | 37,294 (-0,440) | 0 / 0 / 0 | 0,000 |
| UD-Q4_K_XL (head_zero + CVEC) | 95,58% | 0,01884 | 98,70% / 0,00419 | 37,006 (-0,728) | 0 / 0 / 0 | 0,000 |

Prueba en float32 crudo (24 volcados, 248.320 tokens): `max |z_head[banned]| = 0.0`, `max |z_head[unbanned] - z_ref[unbanned]| = 0.0`, `min(z_(20)) = +7.33`, `min(z_(64)) = +5.85`.

Thinking en vivo con Loop.safetensors oficial (`loop_passes=2`, sin `logit_bias`): 4.096 tokens generados en 4 prompts, incluido cebo en chino simplificado, con 0 fugas de idioma extranjero.

Ablación de auditoría de código real (50 ejecuciones, prompts de 17K a 41K tokens): UD-Q4_K_S + CVEC + ja-strict + Loop.safetensors (`loop_passes=2`) obtiene 95/100 (loop1=84, loop2=95, +11 puntos, 10/10 completaciones limpias, 0 bucles de thinking, 0 fugas) frente a 91/100 del stock no-ja con 78 fugas de chino simplificado y 16 de hangul.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El kit solo publica artefactos de 0,4 GB; el modelo base Qwen4-35B-A3B debe alojarse aparte.
- GPU recomendadas: no disponible. El modelo base de 35B totales y 3B activos requiere GPU de datacenter o consumer de gama alta según cuantización, pero el autor no documenta cifras.
- Compatibilidad con GPU consumer: no disponible para el modelo base; los artefactos del kit son ligeros (417 MB la cabeza, 314 KB el vector de control) y no añaden requisitos propios.
- Despliegue: Strata con `--native-head-gguf` (recomendado, sin parcheo), llama.cpp, Ollama y LM Studio mediante `patch_lm_head_ja.py`. Cuantizaciones mínimas recomendadas: UD-Q4_K_S, UD-Q4_K_XL o Q8_0; evitar UD-IQ4_XS con steering o Loop.safetensors por bucles de repetición en etiquetas think.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ja-kit | 35B totales / 3B activos (base) | no disponible | Optimización japonesa sobre MoE (cabeza anulada + vector de control) | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | MoE multilingüe sin mitigación de fugas | Apache-2.0 | Hugging Face (oficial) |
| Unsloth UD-Q4_K_XL de Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Cuantización dinámica del base | Apache-2.0 | Hugging Face (Unsloth) |

No se dispone de datos de benchmarks comparativos con otros modelos japoneses (por ejemplo, variantes de Swallow o Sarashina) en la información proporcionada. El kit no compite en parámetros con el modelo base, sino que lo modifica; la comparación relevante es contra el propio base sin artefactos, donde el autor reporta 91/100 frente a 95/100 en la ablación de auditoría de código.

## Limitaciones y advertencias

- El kit no incluye los pesos del modelo base: es necesario descargar Qwen/Qwen4-35B-A3B por separado y aplicar los artefactos.
- La cabeza anulada requiere mantener `top_k=20` (valor oficial) o `min_p >= 0.01`. Si se desactivan simultáneamente `top_k=0` y `min_p=0.0`, la masa residual de softmax sobre las 50.822 filas anuladas puede llegar al 9,12% en el peor caso.
- Con UD-IQ4_XS combinado con steering o Loop.safetensors se han observado bucles de repetición en etiquetas think; el autor recomienda UD-Q4_K_S, UD-Q4_K_XL o Q8_0.
- El vector de control reduce el acuerdo Top-1 global al 95,58% (frente al 100% del stock) aunque mantiene el 98,70% en código; puede afectar a tareas fuera de prosa japonesa.
- El bloqueo de idioma es duro: el chino simplificado y el coreano quedan excluidos por diseño, lo que impide reutilizar el artefacto en despliegues multilingües que los requieran.
- Riesgo de alucinación del modelo base no evaluado en la información disponible; el kit no aborda factualidad.
- Sesgos conocidos del modelo base no documentados en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación comunitaria independiente.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-kit
- Repositorio fuente: https://github.com/executionakata/Qwen4-35B-A3B-ja-kit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
