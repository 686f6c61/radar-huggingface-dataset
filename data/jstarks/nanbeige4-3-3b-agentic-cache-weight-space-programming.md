# jstarks/Nanbeige4.3-3B-Agentic-Cache-Weight-Space-Programming

## Resumen

Nanbeige4.3-3B-Agentic-Cache-Weight-Space-Programming es una variante modificada del modelo Nanbeige4.3-3B, publicada por el usuario jstarks bajo licencia Apache 2.0. No es un modelo entrenado desde cero, sino una reprogramación en el espacio de pesos (Weight-Space Programming, WSP v2) del modelo base, empaquetada en formato GGUF Q4_K_M con cuantización de KV cache q5_1. La modificación afecta a 8 de los 201 tensores del modelo, incluyendo la capa de salida y tensores de la capa 21, además de promover 5 tensores `attn_k.weight` a Q8_0 para mitigar valores atípicos.

El objetivo declarado es mejorar el rendimiento en tareas agénticas (uso de herramientas, razonamiento multi-paso y sesiones de terminal multi-turno) y optimizar el uso de la caché de prefijos, algo crítico en despliegues con agentes que reutilizan contexto. Según la model card, la variante v2 con proxy y decodificación especulativa DFlash2 eleva la puntuación `agent100` de 73/100 a 85/100 y multiplica por 3,32 el throughput de decodificación (de 84,41 a 280,5 tok/s) en una RTX 4070 Ti de 12 GiB.

La arquitectura subyacente es un transformer con bucles ("looped transformer"): 22 capas físicas con `num_loops = 2`, lo que resulta en 44 capas lógicas de KV. Los pesos completos en el Hub suman 4.169.800.704 parámetros (aproximadamente 4,17B), y el repositorio ocupa 8,4 GB. El modelo está orientado a generación de texto conversacional con soporte de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), 22 capas físicas × `num_loops = 2` = 44 capas lógicas de KV |
| Parametros totales | 4.169.800.704 (según metadatos del Hub) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | Hasta 144K tokens en 12 GiB de VRAM con KV q5_1/q4_0 (11.559 MiB); 128K con q5_1/q5_1 |
| Tipos de cuantizacion | GGUF Q4_K_M (principal); el script de bake soporta BF16, Q8_0, Q6_K y Q4_K_M; KV cache q5_1/q5_1 o q5_1/q4_0 |
| Idiomas soportados | No disponible (la model card no especifica lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp); repositorio de 8,4 GB |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer con bucles: 22 capas físicas que se ejecutan dos veces (`num_loops = 2`), generando 44 capas lógicas de KV cache. Esta variante no añade entrenamiento nuevo; aplica una reprogramación en el espacio de pesos (WSP v2) de forma cerrada sobre los pesos del modelo base. Concretamente, modifica 8 de los 201 tensores: `output.weight`, `blk.21.attn_output.weight`, `blk.21.ffn_down.weight` y 5 tensores `attn_k.weight` que se promocionan a Q8_0 para tratar valores atípicos ("outlier-K transplant"). Los 193 tensores restantes permanecen byte a byte idénticos, y la model card reporta paridad de logits top-1 (`|Δtop1| <= 0.00007`) en 3 de 3 pruebas en vivo.

La model card menciona además una plantilla de chat Jinja segura para caché de prefijos, un proxy compatible con la API de OpenAI consciente de la caché de prefijos, y decodificación especulativa mediante el drafter DFlash2 oficial de Nanbeige. También se ofrece una variante opcional `v2-en90k` con vocabulario podado de inglés y código (de 166.144 a 90.624 tokens), que reduce el tamaño en 418 MiB pero baja la puntuación `VAL_28` de 21/28 a 18/28 y es incompatible con DFlash2. No se dispone de datos sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas (lista exacta no disponible).
- Tool calling / function calling, con etiquetas think para modo de razonamiento (`enable_thinking=True`).
- Razonamiento multi-paso y flujos agénticos en sesiones de terminal multi-turno.
- Gestión eficiente de caché de prefijos (99,95% de aciertos en `CACHE_BENCH` según la model card).
- Decodificación especulativa opcional con DFlash2 para acelerar la generación (hasta 280,5 tok/s reportados).
- Compatibilidad con la API de OpenAI mediante el proxy incluido en el repositorio.
- Capacidad de contexto largo (hasta 144K tokens en 12 GiB de VRAM con KV q5_1/q4_0).

## Casos de uso

- Agentes de terminal multi-turno: el modelo está optimizado para sesiones largas con reutilización de prefijos; la caché de prefijos al 99,95% reduce el TTFT a 19,5 ms, lo que hace viable mantener conversaciones largas con herramientas en entornos de desarrollo.
- Asistentes de código con tool calling: puede integrarse en pipelines que invocan herramientas (ejecución de comandos, edición de ficheros) gracias a su soporte de function calling y a la plantilla Jinja segura para caché.
- Despliegue local en GPU de consumo: con Q4_K_M y KV q5_1/q5_1 cabe en una RTX 4070 Ti de 12 GiB con contexto de 128K, lo que permite ejecutar agentes en estaciones de trabajo sin GPU de datacenter.
- Servidores compatibles con OpenAI: el proxy incluido expone una API compatible con OpenAI, facilitando la integración en aplicaciones existentes que ya usan ese formato.
- Prototipado de agentes con razonamiento explícito: el modo `enable_thinking=True` permite activar razonamiento paso a paso para tareas que requieren planificación.
- Evaluación de técnicas de optimización de inferencia: el repositorio incluye scripts de bake cross-quant y benchmarks (`agent100`, `CACHE_BENCH`, `tbench10`) útiles para investigar WSP, caché de prefijos y decodificación especulativa.
- Entornos con restricciones de memoria: la variante `v2-en90k` reduce el uso de VRAM a 7.322 MiB con 64K de contexto, adecuada para GPUs de 8 GiB, a costa de menor precisión en tareas no inglesas.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, medidos en una RTX 4070 Ti de 12.282 MiB con KV q5_1/q5_1:

| Metrica | Base (Q4_K_M) | v1 Baked | v2 + Proxy + DFlash2 | Delta neto |
|---|---|---|---|---|
| `agent100` Overall (`enable_thinking=True`) | 73/100 (73,0%) | 81/100 (81,0%) | 85/100 (85,0%) | +12,0 pp |
| Holdout (`S1..S9`, 30) | 23/30 | 26/30 | 27/30 (90,0%) | +4 |
| Established (70) | 50/70 | 55/70 | 58/70 | +8 |
| `cut_mid_think` cutoffs | 15 | 10 | 0 | -15 |
| Mean decode (tok/s) | 84,41 | 82,2 | 280,5 | 3,32× |
| `CACHE_BENCH` prefix hit | 71,17% | 74,68% | 99,95% | +28,78 pp |
| `CACHE_BENCH` TTFT (ms) | 196,0 | 185,7 | 19,5 | 10,1× |
| `tbench10` (WSL2 en vivo) | 3/10 | 4/10 | 4/10 (sin DFlash2) | +1 |
| Contexto máximo en 12 GiB | 128K (11.744 MiB) | 128K (11.531 MiB) | 144K (11.559 MiB, q5_1/q4_0) | +16K |

Resultados adicionales: DFlash2 en modo standalone alcanza 252,47 tok/s (2,92× sobre 86,55 tok/s). La variante `v2-en90k` obtiene 18/28 (64,3%) en `VAL_28` frente a 21/28 del v2 completo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M pesa 2,7386 GiB; con KV q5_1/q5_1 y contexto de 128K ocupa 11.531 MiB; con KV q5_1/q4_0 y 144K ocupa 11.559 MiB. La variante `v2-en90k` usa 7.322 MiB con 64K de contexto.
- GPU recomendadas: RTX 4070 Ti (12 GiB) es la plataforma de referencia en la model card; cabe en GPUs de consumo de 12 GiB o superiores. Para 144K de contexto se requiere al menos 12 GiB.
- Cabe en GPU de consumo: sí, en RTX 4070 Ti o superiores con 12 GiB; la variante `en90k` cabe en GPUs de 8 GiB para contextos de hasta 64K.
- Opciones de despliegue: llama.cpp (compatible con el formato GGUF y con `draft-dflash2`), proxy compatible con OpenAI incluido en el repositorio (`run_nanbeige3b_proxy.py`); vLLM, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput: TTFT de 19,5 ms con caché de prefijos al 99,95%; decodificación de 280,5 tok/s con DFlash2 en `agent100` y 252,47 tok/s en standalone. Nota: `llama.cpp b13269` con `draft-dflash2` sufrió un cierre del servidor en el turno 2 de `tbench10` multi-turno; se recomienda omitir `--dflash2` en sesiones de terminal multi-turno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Agentic-Cache-WSP v2 (este) | 4,17B | Hasta 144K (12 GiB) | `agent100` 85/100; 280,5 tok/s con DFlash2 | Apache 2.0 | GGUF en Hugging Face |
| Nanbeige4.3-3B (base) | 4,17B | 128K en 12 GiB | `agent100` 73/100; 84,41 tok/s | Apache 2.0 | Hugging Face (modelo base, GGUF oficial) |
| Nanbeige4.3-3B-GGUF (oficial RL-QAT) | 4,17B | 128K en 12 GiB | No disponible en la información | Apache 2.0 | GGUF oficial en Hugging Face |

No se dispone de datos de benchmarks de otros modelos de la misma categoría (3B-4B) en la información proporcionada, por lo que la comparativa se limita a las variantes del propio Nanbeige4.3-3B.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni del proceso de WSP; se desconoce su comportamiento en dominios sensibles.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; el modelo base no incluye datos de entrenamiento en la información disponible.
- Idiomas: la lista de idiomas soportados no está disponible; la variante `en90k` está podada a inglés y código, por lo que degrada el rendimiento en otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero la model card pide atribuir al equipo Nanbeige por el modelo base, el GGUF oficial y el drafter DFlash2.
- Caveat de producción: `llama.cpp b13269` con `draft-dflash2` provoca un cierre del servidor en el turno 2 de sesiones multi-turno (`tbench10`); se debe omitir `--dflash2` en esos casos.
- La variante `v2-en90k` es incompatible con DFlash2 y reduce la precisión en `VAL_28` (18/28 frente a 21/28).
- El modelo depende de código personalizado (`custom_code` en los tags) y de un proxy propio para la API compatible con OpenAI; no es un despliegue estándar de llama.cpp sin esos componentes.
- Los benchmarks reportados proceden del propio autor en una única configuración de hardware (RTX 4070 Ti); no hay validación independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jstarks/Nanbeige4.3-3B-Agentic-Cache-Weight-Space-Programming
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- GGUF oficial: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Drafter DFlash2: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2-GGUF
