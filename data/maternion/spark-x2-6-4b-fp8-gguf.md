# maternion/Spark-X2.6-4B-FP8-GGUF

## Resumen

Spark-X2.6-4B-FP8-GGUF es la conversión a formato GGUF del checkpoint FP8 del modelo Spark-X2.6-4B, desarrollado por XHToken (repositorio original) y empaquetado de forma independiente por el usuario maternion. Se trata de un modelo de lenguaje de 4.113.222.144 parámetros (aproximadamente 4,1 mil millones) orientado a tareas de agente en dispositivos ("on-device agents"), con soporte nativo para inglés y chino y licencia Apache 2.0.

La particularidad de esta conversión es que preserva los pesos originales en formato FP8 (`F8_E4M3`) sin dequantizarlos, manteniendo sus escalas por canal de salida (`[n_out, 1]`). Esto lo convierte en una copia prácticamente sin pérdida respecto al checkpoint FP8 liberado, con un tamaño de 4,15 GiB y aproximadamente 8,05 bits por peso (bpw). No se trata de una cuantización de 8 bits derivada del modelo BF16, sino de una reempaquetadura del modelo FP8 original.

El modelo resulta relevante para quienes necesitan ejecutar un LLM de ~4B con capacidades de agente en hardware de consumo, manteniendo la fidelidad numérica del checkpoint original. La conversión requiere una build reciente de llama.cpp (b12818 o superior) para interpretar correctamente las escalas externas FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Spark, clase `Spark2_5Model` en el conversor) |
| Parametros totales | 4.113.222.144 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa `-c 8192`) |
| Tipos de cuantizacion | FP8 `F8_E4M3` con escalas `F32` por canal de salida; no re-cuantizable con `llama-quantize` |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (180 tensores `F8_E4M3`, 180 escalas `F32`, 253 `F32` para normas y escalas, 37 `BF16` para embedding y attention gate) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que el conversor emplea una clase `Spark2_5Model` y de que el modelo incluye una proyección de atención fusionada almacenada como `self_attn.q_k_v_proj.weight`, así como una proyección `g_proj` que el conversor renombra a `attn_gate`. El GGUF contiene 180 tensores `F8_E4M3` correspondientes a todas las proyecciones matmul, cada uno con su escala `F32` por canal de salida, además de 37 tensores `BF16` para el token embedding y una attention gate de anchura 16. No se especifica en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO.

La innovación técnica destacable de esta ficha es el proceso de conversión: se preserva el formato FP8 original sin dequantizar, aplicando las escalas por canal en inferencia mediante `ggml_mul_mat_ext`. El conversor requirió dos añadidos a `conversion/spark2_5.py` (`_map_fp8_weight_names` y `_transform_fp8_scale`) para mapear correctamente la proyección fusionada `q_k_v_proj` y para propagar la escala por fila sin permutarla. Sin estos métodos, el conversor no falla, sino que descarta silenciosamente las escalas y produce un archivo BF16 de 8,2 GB; por eso el autor verificó los tipos de tensor leyendo el GGUF con `GGUFReader`.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Orientación declarada a tareas de agente en dispositivo ("on-device agents for real-world tasks").
- Soporte multilingüe limitado a inglés y chino.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de razonamiento multi-paso: no disponible en la información.
- Capacidades de visión, audio o modo thinking: no disponible en la información.

## Casos de uso

- Asistentes conversacionales en local: el modelo puede gestionar diálogos multi-turno en inglés o chino ejecutándose íntegramente en hardware de consumo gracias a su tamaño de ~4B y su empaquetado FP8 de 4,15 GiB.
- Agentes de escritorio o móviles: su orientación declarada a "on-device agents" lo hace adecuado para orquestar tareas locales (automatización de UI, gestión de archivos) sin depender de la nube.
- Despliegue en estaciones de trabajo con GPU de gama media: al caber en memorias de 8-12 GB en FP8, permite servir inferencia con llama.cpp en equipos sin aceleradores de datacenter.
- Prototipado de pipelines de agentes: la compatibilidad con endpoints y su licencia Apache 2.0 facilitan integrarlo en entornos de desarrollo y pruebas sin restricciones comerciales.
- Aplicaciones bilingües inglés-chino: útil para herramientas de traducción, atención al cliente o documentación que requieran ambos idiomas de forma nativa.
- Referencia de fidelidad numérica: al preservar los pesos FP8 originales, sirve como baseline de comparación frente a cuantizaciones de 8 bits derivadas del BF16 en experimentos de evaluación de calidad.
- Investigación en cuantización: útil para estudiar el impacto de preservar escalas por canal frente a re-cuantizar, dado que el archivo no puede pasar por `llama-quantize`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa 4,15 GiB; con overhead de contexto y KV cache, se recomienda al menos 6-8 GB de VRAM para `-c 8192`.
- GPU verificada por el autor: AMD Radeon RX 9060 XT con ROCm (`-dev ROCm0 -ngl 99 -c 8192 -fa on`).
- Backends soportados para aplicar las escalas FP8: CPU, CUDA/HIP (ROCm) y Metal.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (por ejemplo, RTX 3060 Ti/4060 Ti, RX 9060 XT), siempre que la build de llama.cpp sea b12818 o superior.
- Opciones de despliegue: llama.cpp (obligatorio build b12818 o superior, commit `a38695013`); no compatible con versiones anteriores (b12816 o inferiores fallan al cargar).
- Latencia y throughput: no disponible en la información.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B-FP8-GGUF | 4,11B | no disponible | GGUF FP8 preservado | Apache 2.0 | Hugging Face (maternion) |
| Spark-X2.6-4B-FP8 (original) | 4,11B | no disponible | compressed-tensors FP8 | Apache 2.0 | Hugging Face (XHToken) |
| Alternativas de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones de modelos competidores de la misma categoría para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Requiere llama.cpp build b12818 o superior (commit `a38695013`); versiones anteriores abortan con un error de forma de tensor en `blk.0.attn_output.scale`.
- `llama-quantize` no puede re-cuantizar este archivo: `F8_E4M3` es un tipo de almacenamiento con escalas externas, por lo que no sirve como entrada a una escalera de cuantización.
- El conversor estándar puede descartar silenciosamente las escalas y generar un BF16 de 8,2 GB sin error visible; conviene verificar los tipos de tensor con `GGUFReader`.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano.
- No se han publicado benchmarks, por lo que el rendimiento real en tareas de razonamiento, código o matemáticas no está cuantificado.
- Riesgo de alucinación y sesgos: no disponible en la información (no se documentan evaluaciones de seguridad ni de sesgo).
- Licencia Apache 2.0 permite uso comercial, pero el autor de esta conversión es independiente y no está afiliado ni respaldado por XHToken; para producción conviene contrastar con el checkpoint original.
- Longitud de contexto máxima no documentada; el ejemplo de ejecución usa 8192 tokens, pero no se confirma como límite arquitectónico.

## Enlaces

- Repositorio GGUF: https://huggingface.co/maternion/Spark-X2.6-4B-FP8-GGUF
- Modelo base FP8: https://huggingface.co/XHToken/Spark-X2.6-4B-FP8
- Commit de llama.cpp requerido: https://github.com/ggml-org/llama.cpp/commit/a38695013
- Pull request de soporte FP8/NVFP4: https://github.com/ggml-org/llama.cpp/pull/28898
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Slack de XHToken: https://join.slack.com/t/tokenspark/shared_invite/zt-432qf8l2f-5~dLyXv8uETr0P0UuC07nw
- Discord de XHToken: https://discord.gg/kTDE2Hg8aw
- YouTube: https://www.youtube.com/@SparkLLM
- dev.to: https://dev.to/sparkllm
- Bluesky: https://bsky.app/profile/sparkllm.bsky.social
- X: https://x.com/sparkllm
- Zhihu: https://www.zhihu.com/people/zhiikz7qh7m
- WeChat (imagen QR): https://huggingface.co/XHToken/Spark-X2.6-4B-FP8/resolve/main/images/xhtoken-wechat.jpg
