# Kalarislabs/Bujji

## Resumen

Bujji es un modelo de decisión de tipo "System 1" desarrollado por KalarisLabs, construido sobre el modelo base `google/gemma-4-26B-A4B-it` (26,8 mil millones de parámetros totales, 3,8 mil millones activos en arquitectura MoE). El modelo no está orientado a la generación libre de texto, sino a la calibración de probabilidad de decisión de un solo token: transforma una instrucción en una elección entre opciones indexadas mediante el esquema `Decision: [` → `1]..k]`, lo que permite usar el modelo como clasificador de decisiones con confianza calibrada.

La propuesta central es convertir un LLM generativo en un motor de decisión de baja latencia y alta fiabilidad, con métricas explícitas de calibración (ECE, Brier), consistencia ante el orden de opciones (flip-rate) y abstención ante llamadas a herramientas. El autor reporta 22,25 ms de latencia p50 en GPU Blackwell con vLLM en FP8, una precisión global del 84,08% en un conjunto held-out de 1.256 ítems y una ECE de 0,0567, frente a 0,2058 del modelo base.

El modelo se distribuye en varias precisiones (BF16, MXFP8, NVFP4) con verificación de integridad de cuantización, y está pensado para despliegues de inferencia de baja latencia donde se necesita una decisión discreta con probabilidad asociada, no texto libre. La información pública disponible es la model card del autor; no hay resultados independientes ni datos de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (hereda la de `google/gemma-4-26B-A4B-it`) |
| Parametros totales | 26,8 B (26,98 GiB en MXFP8; 48,10 GiB en BF16) |
| Parametros activos | 3,8 B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, MXFP8 (e4m3fn, bloque 32), NVFP4 (e2m1, bloque 16) |
| Idiomas soportados | en (inglés) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (11 shards en BF16) |
| Modelo base | google/gemma-4-26B-A4B-it |
| Metodo de ajuste | SFT con `LLM-as-Jev` + EP expert LoRA, GRPO offline (`RLCD²`), calibración de temperatura |
| Temperatura calibrada | T* = 0,981511 |
| Latencia p50 (Blackwell, vLLM FP8) | 22,25 ms (p95 40,75 ms) |
| Huella en runtime (vLLM) | 28,53 GiB |
| Tokens de caché KV medidos | 489.041 |

## Arquitectura y entrenamiento

Bujji conserva la arquitectura del modelo base Gemma-4 26B-A4B, un transformer con mezcla de expertos de 26,8 B de parámetros totales y 3,8 B activos por token. Sobre esa arquitectura, el autor aplica un pipeline de post-entrenamiento en tres etapas. La primera combina SFT unificado con calibración de índice de opción (`LLM-as-Jev`) y repetición de razonamiento duro y seguridad, usando 77.099 filas verificadas y descontaminadas (51.438 de SFT y 25.661 de calibración, incluidas 3.000 filas RLAF de Mistral), con PEFT y LoRA por expertos (EP expert LoRA) y `HALO_FLEX_SLIDING=0`.

La segunda etapa aplica GRPO offline (`RLCD²`) con Halo 1.3.0, `ReferenceMode.ADAPTERS_OFF`, `loss_type=dapo`, recompensas anticolusión `(r - p_theta)` y `kl_beta=0.04`, sobre 3.000 grupos RL estratificados (paperclip 800, when2call 600, evalsafe 600, hle 500, omniscience 300, secjev 200) entrenados en una RTX PRO 6000. La tercera etapa es una calibración post-hoc de temperatura mediante búsqueda convexa 1D y minimización NLL por sección áurea de 30 pasos sobre 500 filas estratificadas, que fija T* = 0,981511. La innovación técnica destacable es el esquema de decisión de un solo token: el modelo emite `Decision: [` seguido de un índice `1]..k]`, lo que permite leer directamente una distribución de probabilidad sobre las opciones y calibrarla, en lugar de generar texto y parsearlo.

## Capacidades

- Clasificación de decisiones entre opciones indexadas mediante el esquema `Decision: [1]..k]` con probabilidad calibrada por opción.
- Calibración de confianza: ECE de 0,0567 y Brier de 0,1133 en el conjunto held-out de 1.256 ítems (frente a 0,2058 y 0,2112 del base).
- Consistencia ante el orden de opciones: flip-rate del 0,83% (1 de 120 pares invertidos).
- Calibración de llamada a herramientas y abstención: puntuación de 73,32 en `nvidia/When2Call` (frente a 44,46 del base).
- Razonamiento de apoyo en modo replay (datos de razonamiento duro y seguridad incluidos en el SFT), aunque la salida operativa es la decisión.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Enrutado de consultas en atención al cliente: el modelo recibe la consulta y las opciones de departamento o acción, y devuelve el índice con probabilidad calibrada; la ECE baja permite fijar umbrales de derivación a humano con garantías.
- Decisión de llamada a herramienta en agentes: con la mejora en `When2Call` (44,46 → 73,32), el modelo sirve como política de "llamar o no llamar" y de selección de herramienta antes de invocar un orquestador.
- Clasificación de seguridad y moderación: el entrenamiento incluye datos `evalsafe` y `secjev`; el modelo puede etiquetar contenido con opciones discretas y confianza asociada para pipelines de revisión.
- Selección de respuesta en sistemas de recuperación (RAG): dado un conjunto de pasajes candidatos indexados, el modelo elige el más relevante como decisión de un token, con latencia de decenas de milisegundos.
- Triaje de tickets o incidencias: asignación de categoría y prioridad entre opciones fijas, con probabilidad calibrada para ordenar la cola de revisión.
- Control de calidad de pipelines de decisión: el flip-rate del 0,83% permite usar el modelo en evaluaciones A/B donde el orden de presentación de opciones no debe alterar el resultado.
- Despliegue de baja latencia en producción: con 22,25 ms p50 en vLLM FP8 sobre Blackwell y 28,53 GiB de huella, encaja en servicios con SLA de 45 ms y caché KV de 489.041 tokens.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (conjunto held-out de 1.256 ítems, RTX PRO 6000):

| Metrica (n = 1.256) | Base Gemma-4 26B-A4B | Bujji Stage-1+1.5 BF16 | Bujji Stage-2 RLCD² BF16 | Delta vs. base |
|---|---:|---:|---:|---:|
| AA Decision Index v2.1 Proxy | 83,49 | 86,58 | 85,74 | +2,25 pts |
| Precisión global | 77,55% | 84,00% | 84,08% | +6,53% |
| Brier score medio (menor mejor) | 0,2112 | 0,1082 | 0,1133 | -46,4% |
| ECE de calibración (menor mejor) | 0,2058 | 0,0352 | 0,0567 | 3,6× mejor |
| When2Call (held-out) | 44,46 | no disponible | 73,32 | +28,86 pts |
| EvalSafe | no disponible | no disponible | 74,21 | no disponible |
| Flip-rate de simetría | no disponible | 1,67% | 0,83% | no disponible |

Rendimiento de inferencia reportado: p50 de 22,25 ms y p95 de 40,75 ms con vLLM (CUDA Graphs, FlashInfer, Prefix Caching) en FP8 sobre RTX PRO 6000, con 92,13% de precisión en la paridad de 216 ítems y ECE de 0,0472 en ese subconjunto. No hay resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: 48,10 GiB en BF16, 26,98 GiB en MXFP8 y 16,78 GiB en NVFP4 (tamaños de pesos; la huella en runtime medida con vLLM es de 28,53 GiB).
- GPU recomendadas: RTX PRO 6000 (Blackwell) es la plataforma verificada por el autor; para BF16 se necesita al menos 48 GiB de memoria, por lo que encaja en A100 80 GB, H100 80 GB o RTX PRO 6000.
- GPU de consumo: NVFP4 (16,78 GiB) podría caber en GPUs consumer de 24 GB, pero no hay verificación publicada en ese hardware; las exportaciones de baja precisión están verificadas para Blackwell.
- Opciones de despliegue: vLLM (verificado con CUDA Graphs, FlashInfer y Prefix Caching); llama.cpp, Ollama y TGI no están documentados en la información disponible.
- Latencia y throughput: p50 de 22,25 ms y p95 de 40,75 ms en vLLM FP8 sobre RTX PRO 6000; no se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión de decisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bujji (Kalarislabs) | 26,8 B totales / 3,8 B activos | no disponible | 84,08% (held-out 1.256) | gemma | Hugging Face, pesos abiertos |
| Gemma-4 26B-A4B (base) | 26,8 B / 3,8 B activos | no disponible | 77,55% (mismo conjunto) | gemma | Hugging Face |
| Drex (referencia citada por el autor) | no disponible | no disponible | flip-rate 4,2% | no disponible | no disponible |

La comparación con Drex solo está documentada en el flip-rate (0,83% frente a 4,2%). No hay datos públicos de otros modelos de decisión comparables en la información disponible.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; no se documenta soporte multilingüe.
- La evaluación se basa en conjuntos internos del autor (Bujji-LiveEval-2026, AA Decision Index v2.1 Proxy) sin validación independiente publicada.
- El esquema de salida `Decision: [1]..k]` limita el uso a decisiones entre opciones predefinidas; no es un modelo de generación libre.
- Riesgo de alucinación no evaluado de forma específica en la información disponible; el foco está en calibración de decisión, no en fidelidad factual.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de producción.
- Las métricas de latencia y calibración están verificadas en RTX PRO 6000 (Blackwell) con vLLM; el comportamiento en otras GPUs no está documentado.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, sin adopción comunitaria verificable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kalarislabs/Bujji
- Variante BF16: https://huggingface.co/Kalarislabs/Bujji-26B-A4B-BF16
- Variante MXFP8: https://huggingface.co/Kalarislabs/Bujji-FP8
- Variante NVFP4: https://huggingface.co/Kalarislabs/Bujji-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de referencia citado: `nvidia/When2Call` (no se proporciona URL directa en la información disponible)
