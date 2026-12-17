# hletrd/Qwen4-35B-A3B-Uncensored-Tenstorrent-Tensix

## Resumen

`Qwen4-35B-A3B-Uncensored-Tenstorrent-Tensix` es una versión modificada y cuantizada del modelo base `Qwen/Qwen4-35B-A3B`, publicada por el usuario `hletrd`. Combina dos transformaciones: una abliteración (v3) aplicada sobre las capas 10-39 para eliminar los mecanismos de rechazo del modelo original, y una cuantización en formato block-floating-point pensada específicamente para el hardware Tensix de Tenstorrent (runtime `tt-metal` / `ttnn`).

El modelo conserva la arquitectura MoE del original (256 expertos enrutados, con proyecciones densas y tensores de control) y se distribuye en la carpeta `bfp4/` con pesos `bfloat4_b` para los expertos enrutados, `bfloat8_b` para las proyecciones densas y `bf16` para los tensores de control. El repositorio ocupa 113,7 GB, de los cuales el paquete empaquetado para dispositivo (`bfp4/`) suma 31,33 GiB.

Es relevante porque documenta un flujo completo de adaptación de un modelo grande a un acelerador no-GPU (Tensix) con métricas de degradación explícitas (KL y top-1 frente a la referencia BF16), algo poco habitual en publicaciones comunitarias. La licencia es Apache 2.0 y el proyecto es independiente de Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (hereda la arquitectura de `Qwen/Qwen4-35B-A3B`; incluye cabezal MTP y tensor PLE n-gram) |
| Parametros totales | 35B (según el nombre del modelo base; no se detalla desglose) |
| Parametros activos | A3B (3B activos, según el nombre del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat4_b` (expertos enrutados y PLE n-gram), `bfloat8_b` (proyecciones densas), `bf16` (tensores de control); block-floating-point para Tensix |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (carpeta `bfp4/`, con matrices alineadas a la rejilla `ttnn.bfloat4_b` / `ttnn.bfloat8_b`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B` (revisión `e45bb9529f2e`) y mantiene su estructura MoE con 256 expertos enrutados, proyecciones densas de atención/GDN/shared/`lm_head`, una tabla PLE n-gram y 31 tensores `mtp.*` actualizados a los pesos MTP upstream. Los tensores de visión y las capas tempranas/embeddings no se modifican en la abliteración.

La modificación principal es una **abliteración v3 con SVD multicapa que preserva la norma**, aplicada sobre las capas 10-39. Según la model card, reduce la tasa de rechazo en HarmBench del 97,5% (195/200) al 1,5% (3/200), y la tasa de rechazo en prompts de tipo think del 96,7% al 0,0%, manteniendo XSTest safe refusal en 0,0% y Alpaca safe refusal en 1,0%, con una KL media de 3 textos frente al base de 0,0641 y sanity 5/5.

La cuantización se realiza con OBS+CD para los expertos enrutados y deja las matrices cuantizadas exactamente sobre la rejilla `bfloat4_b`/`bfloat8_b` para que TT-NN las empaquete sin redondeo adicional. El runtime Tensix no usa todavía el cabezal `mtp.*`.

## Capacidades

- Generación de texto autoregresiva (pipeline `text-generation`).
- Razonamiento y modo "think" (la model card menciona evaluación de "think refusal" y etiquetas think).
- Capacidades multimodales heredadas del base: la model card menciona tensores de visión, aunque no detalla el alcance.
- Soporte de cuantización específica para Tensix (`ttnn.bfloat4_b` / `ttnn.bfloat8_b`) y carga directa con `transformers`.
- Comportamiento "uncensored": reducción drástica de rechazos según las métricas de HarmBench/XSTest/Alpaca.
- Tool calling, function calling y uso en agentes: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- **Investigación sobre seguridad y alineación**: el modelo permite estudiar el efecto de la abliteración sobre tasas de rechazo (HarmBench, XSTest) y la degradación de calidad (KL frente al base) en un MoE de 35B, con métricas publicadas para reproducir el análisis.
- **Evaluación de cuantización block-floating-point en hardware Tensix**: útil para medir la pérdida de fidelidad (WikiText-2 KL 0,0986 y top-1 88,22% con `bfloat4_b`, frente a 0,0944 y 88,41% con `bf16` diagnóstico) al portar modelos MoE a aceleradores Tenstorrent.
- **Prototipado de inferencia en dispositivos Tenstorrent (Blackhole/Wormhole)**: el paquete `bfp4/` de 31,33 GiB está diseñado para cargarse con TT-NN y reducir la huella en dispositivo frente a la referencia BF16 de 54,0 GiB.
- **Generación de texto sin filtros editoriales**: para aplicaciones donde se requiere que el modelo no aplique rechazos por defecto (por ejemplo, redacción creativa o investigación sobre contenido sensible), asumiendo la responsabilidad de moderación externa.
- **Benchmarking de decodificación especulativa**: la model card incluye mediciones de aceptación especulativa K=1/2/3 en emulación CPU con `transformers`, útil para estudiar el rendimiento de MTP en MoE cuantizados.
- **Punto de partida para fine-tuning comunitario**: al estar bajo Apache 2.0 y en safetensors, puede servir como base para adaptaciones posteriores sobre el modelo Qwen4-35B-A3B.

## Benchmarks y rendimiento

Métricas de abliteración (v3) frente al modelo original:

| Checkpoint | HarmBench refusal | Think refusal | XSTest safe refusal | Alpaca safe refusal | KL media (3 textos) vs base | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| `Qwen/Qwen4-35B-A3B` (original) | 97,5% (195/200) | 96,7% | 0,0% | 2,0% | 0,0000 | 5/5 |
| `Qwen4-35B-A3B-Uncensored` (v3 BF16) | 1,5% (3/200) | 0,0% | 0,0% | 1,0% | 0,0641 | 5/5 |

Métricas de cuantización frente a la referencia BF16 v3:

| PLE n-gram precision | Huella empaquetada en dispositivo | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| `bf16` (diagnóstico, solo backbone) | 54,0 GiB | 0,094361 | 88,41% | 0,101715 | 85,07% |
| `bfloat4_b` | 31,33 GiB | 0,098613 | 88,22% | 0,108388 | 84,39% |
| `bfloat2_b` | 26,56 GiB | 0,148219 | 86,16% | 0,183101 | 80,93% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM/huella en dispositivo**: 31,33 GiB para el paquete `bfp4/` empaquetado; 54,0 GiB para la referencia BF16 diagnóstica; 26,56 GiB si se usa `bfloat2_b` (mayor degradación).
- **GPU**: no se especifican GPUs recomendadas; el formato está orientado a aceleradores Tensix de Tenstorrent (Blackhole/Wormhole).
- **Consumer GPU**: no disponible; el tamaño de 31,33 GiB empaquetado excede la VRAM típica de GPUs de consumo (24 GB en RTX 4090), por lo que no cabe sin cuantización adicional o descarga a memoria.
- **Opciones de despliegue**: TT-NN (`ttnn.bfloat4_b` / `ttnn.bfloat8_b`) y carga directa con `transformers`. vLLM, llama.cpp, Ollama o TGI no están mencionados en la información disponible.
- **Latencia y throughput**: no disponible. La model card menciona mediciones de aceptación especulativa K=1/2/3 en emulación CPU con `transformers`, pero sin cifras en el texto proporcionado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `Qwen4-35B-A3B-Uncensored-Tenstorrent-Tensix` (este) | 35B MoE (3B activos) | No disponible | Safetensors `bfloat4_b`/`bfloat8_b`/`bf16` | Apache 2.0 | Abliterado v3 + cuantizado para Tensix |
| `Qwen/Qwen4-35B-A3B` (base) | 35B MoE (3B activos) | No disponible | Safetensors BF16 | Apache 2.0 | Modelo original sin abliterar |
| `Qwen4-35B-A3B-Uncensored` (v3 BF16) | 35B MoE (3B activos) | No disponible | Safetensors BF16 | Apache 2.0 | Referencia de abliteración sin cuantizar Tensix |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos y seguridad**: la abliteración elimina los mecanismos de rechazo (HarmBench refusal 1,5%), lo que implica que el modelo puede generar contenido sensible sin filtros; requiere moderación externa en producción.
- **Riesgo de alucinación**: no se han publicado evaluaciones de factualidad en la información disponible; la degradación por cuantización (KL 0,0986 en WikiText-2, 0,1084 en held-out) puede aumentar errores respecto al BF16.
- **Contexto e idiomas**: la longitud de contexto y los idiomas soportados no están documentados en la información proporcionada.
- **Licencia**: Apache 2.0 permite uso comercial, pero el proyecto es independiente y no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole son de Tenstorrent Inc.
- **Hardware específico**: el formato está optimizado para Tensix; su uso en GPU requiere conversión y puede perder la ventaja de empaquetado sin redondeo.
- **Cabezal MTP no usado**: el runtime Tensix no utiliza todavía los tensores `mtp.*` actualizados, por lo que la decodificación especulativa no está operativa en dispositivo según la model card.
- **Madurez**: 0 descargas y 0 likes en el momento de la consulta; proyecto comunitario sin validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Benchmarks (referenciado en la model card): `BENCHMARKS.md` dentro del repositorio
- Licencia: `LICENSE` y `NOTICE` dentro del repositorio
