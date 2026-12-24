# jyohukuchan/Qwen3.5-9B-FuseSpec

## Resumen

Qwen3.5-9B-FuseSpec es un adaptador LoRA de investigación publicado por el usuario jyohukuchan sobre el modelo base Qwen/Qwen3.5-9B, orientado a evaluar decodificación especulativa mediante el método FuseSpec (arXiv:2612.37709). No es un modelo de lenguaje autónomo: se trata de un proof-of-concept de 195,1 millones de parámetros entrenables que se carga junto al backbone congelado de 8,95 mil millones de parámetros del modelo base.

El adaptador implementa un esquema de drafting basado en bloques paralelos con atención bidireccional sobre tokens [MASK], combinado con una cabeza de corrección de bigramas y un micro-verificador de 4 capas. Se entrenó durante 5.000 pasos sobre 11.672 trayectorias generadas por el propio profesor (self-generated), con rango LoRA r=256 y alpha=512 en 32 capas del backbone, que combina 24 capas Gated DeltaNet (GDN) con 8 capas de Full-Attention.

Su relevancia es estrictamente experimental: demuestra paridad greedy sin pérdida (100,0% lossless, 0 mismatches duros en 160 prompts) y una mejora del +46,8% en velocidad frente al MTP-1 nativo (147,16 tok/s frente a 100,24 tok/s con M=4), pero también expone un cuello de botella arquitectónico: al ser el 75% de las capas estrictamente causales (GDN), la atención bidireccional solo opera sobre 8 de 32 capas, limitando el ratio de aceptación y haciendo que FuseSpec quede por detrás de un drafter bidireccional dedicado (DFlash-2) entre un 22,1% y un 39,4% en el escenario c=1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 24 capas Gated DeltaNet (GDN, causal estricta con conv1d y recurrencia lineal) + 8 capas Full-Attention; adaptador LoRA + bigram head + micro-verificador |
| Parametros totales | 8.953.803.264 en el backbone congelado + 195.111.555 entrenables en el adaptador (total ≈ 9,15B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No especificada en la información disponible; la evaluación cubre prompts de 2K a 14,6K tokens (media 1.815 tokens) |
| Tipos de cuantizacion | No disponible para el adaptador; el backbone se evaluó en BF16 y FP8 (kv=fp8) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (227 tensores: 161 BF16, 66 F32; 402.974.028 bytes para `fusespec_adapter.safetensors`) |

## Arquitectura y entrenamiento

El adaptador consta de cuatro componentes entrenables sobre el backbone congelado Qwen3.5-9B: (1) Row-Gated LoRA con r=256 y alpha=512 aplicado a las proyecciones q/k/v/o y a `in_proj_qkv` y `out_proj` de las capas GDN en las 32 capas (188,74M parámetros); (2) una cabeza de corrección de bigramas con proj_dim=256, mlp_dim=512 y top_k=256 (3,41M); (3) un micro-verificador de 4 capas con hidden=176, 8 cabezas, ffn=704 y max_ctx=32 (2,96M); y (4) una única embedding de [MASK] de dimensión H=4096. El mecanismo FuseSpec realiza drafting paralelo por bloques de bloques [MASK] con atención bidireccional, y el parámetro M controla el tamaño del bloque especulativo; el número total de filas evaluadas por ronda es N=8·M+8 aproximadamente.

Se entrenó durante 5.000 pasos sobre 11.672 trayectorias generadas por el modelo profesor y se evaluó en 160 prompts no solapados (40 de matemáticas, 40 de código, 40 de chat y 40 de contexto largo de 2K-14,6K tokens) en BF16 sobre dos AMD Radeon AI PRO R9700 con ROCm 10.2. La verificación greedy sin pérdida obtuvo 0 mismatches duros en todos los modos; los empates ULP en BF16 se verificaron dentro de una tolerancia dinámica de max(0,25, 4,0 · ULP).

## Capacidades

- Generación de texto autoregresiva mediante el modelo base Qwen3.5-9B (el adaptador no añade capacidades, solo acelera la decodificación).
- Decodificación especulativa en bloque con drafting paralelo mediante tokens [MASK] (FuseSpec) y verificación greedy sin pérdida.
- Corrección de bigramas opcional en la cabeza de drafting (comparado frente a la variante sin bigramas).
- Verificación incremental mediante un micro-verificador de 4 capas y contexto máximo de 32 tokens.
- Soporte de 10 modos de evaluación calibrados (M=1 a M=8, con y sin bigrama, más AR y MTP-1).
- Razonamiento y generación de código matemáticas heredados del modelo base, con mayor ratio de aceptación observado en prompts de matemáticas (τ=4,31-4,52).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en decodificación especulativa: sirve como banco de pruebas reproducible para estudiar el comportamiento de FuseSpec sobre arquitecturas híbridas GDN+attention, midiendo aceptación por dominio y latencia calibrada.
- Validación de pérdida nula (lossless) en esquemas de verificación: el adaptador permite comprobar paridad greedy con tolerancias ULP en BF16 usando 160 prompts etiquetados por dominio.
- Análisis de cuellos de botella en modelos híbridos: cuantificar cómo la proporción de capas causales (24/32 GDN) limita el ratio de aceptación τ al comparar M=1..8 frente a MTP-1 nativo y DFlash-2.
- Evaluación de coste de verificación por bloque: la fórmula calibrada AR + 1,45 + 0,26·(M-1) + 0,00002·M·(ctx-512) ms permite proyectar latencia a distintos tamaños M y longitudes de contexto hasta 16K tokens.
- Estudio de rendimiento en contexto largo: los 40 prompts de contexto largo (2K-14,6K tokens) permiten medir el impacto del contexto en la aceptación especulativa (τ=2,3858 con M=3).
- Comparativa de drafters sobre AMD R9700 con ROCm: el repositorio publica proyecciones de tok/s a c=1 frente a MTP-1 y DFlash-2, útil para equipos que planifiquen despliegues sobre GPUs AMD.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 160 prompts (Math/Code/Chat/Long-Ctx, 40 cada uno), BF16, R9700 a c=1:

| Modo | Filas N | τ overall | Latencia calibrada (ms/rnd) | Proy. tok/s | vs AR | vs MTP-1 | Math τ | Code τ | Chat τ | Long-Ctx τ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Vanilla AR | 1 | 1,0080 | 15,88 | 62,97 | 1,00× | 0,63× | 1,0079 | 1,0081 | 1,0080 | 1,0079 |
| Native MTP-1 | 2 | 1,8426 | 18,38 | 100,24 | 1,59× | 1,00× | 1,9419 | 1,8392 | 1,7712 | 1,8254 |
| FuseSpec M=1 (+Bigram) | 16 | 2,0357 | 17,36 | 117,28 | 1,86× | 1,17× | 2,7631 | 1,9418 | 1,7352 | 1,9482 |
| FuseSpec M=2 (+Bigram) | 24 | 2,5377 | 17,64 | 143,83 | 2,28× | 1,43× | 4,0927 | 2,4038 | 2,0481 | 2,3294 |
| FuseSpec M=3 (No Bigram) | 32 | 2,6078 | 17,93 | 145,45 | 2,31× | 1,45× | 4,1967 | 2,5157 | 2,0818 | 2,3858 |
| FuseSpec M=4 (No Bigram) ★ | 40 | 2,6806 | 18,22 | 147,16 | 2,34× | 1,47× | 4,31–4,52 | No disponible | No disponible | No disponible |

Notas adicionales del autor:

- Ratio de aceptación máximo en M=8 (Oracle): τ=2,7297 (raw_k*=2,8250).
- Tasa de acierto de rama en M=1: 42,83% (3968 hit / 4920 partial / 376 fresh).
- Paridad lossless: 0 mismatches duros en 160 prompts × 10 modos; empates BF16 (77-82 por modo) verificados dentro de tolerancia; `gpu_lora_verify_max_abs_diff = 0.0`.
- Frente a DFlash-2 (drafter bidireccional dedicado de 210M FP8, B=8), FuseSpec queda entre un -22,1% y un -39,4% por detrás en el escenario c=1.

## Requisitos de hardware

- VRAM para el backbone Qwen3.5-9B congelado: ~18 GB en BF16 (8,95B parámetros), ~9-10 GB en FP8; añadir ~0,4 GB para el adaptador `fusespec_adapter.safetensors` (402 MB).
- GPU evaluadas en la model card: 2× AMD Radeon AI PRO R9700 con ROCm 10.2.
- GPU compatibles con ROCm recomendadas: Radeon AI PRO R9700, MI300X; en el ecosistema NVIDIA, H100, A100 o RTX 4090 (24 GB) pueden alojar el backbone en BF16 con holgura ajustada.
- En consumer GPU: RTX 4090 (24 GB) cabe con BF16 y el adaptador; tarjetas de 16 GB requieren cuantización del backbone (no se proporcionan ficheros GGUF para el adaptador).
- Opciones de despliegue: no se especifican en la información disponible; el autor marca el repo como `inference: false`, por lo que no hay un endpoint listo. El modelo base Qwen3.5-9B puede servirse con vLLM o TGI, pero la integración FuseSpec requiere implementar la lógica de drafting y verificación descrita en el paper.
- Latencia calibrada (c=1): AR 15,73 ms @ 512 / 15,91 ms @ 2K / 17,58 ms @ 16K; MTP-1 = AR + 2,50 ms; FuseSpec M = AR + 1,45 + 0,26·(M-1) + 0,00002·M·(ctx-512) ms; DFlash-2 = AR + 2,62..2,98 ms.
- Throughput proyectado: hasta 147,16 tok/s con M=4 y 242,46 tok/s en prompts de matemáticas con M=5.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | τ / rendimiento | Licencia |
|---|---|---:|---|---|---|
| Qwen3.5-9B-FuseSpec | Adaptador LoRA de drafting | 195,1M entrenables sobre 8,95B | 2K-14,6K evaluado | τ=2,6806, 147,16 tok/s (M=4) | Apache 2.0 |
| Native MTP-1 (Qwen3.5-9B) | Cabeza de predicción multi-token nativa | Incluida en el backbone | Idem al backbone | τ=1,8426, 100,24 tok/s | Apache 2.0 |
| DFlash-2 (210M FP8) | Drafter bidireccional dedicado de 5 capas | 210M | No disponible | 188,9-242,8 tok/s, τ=3,5-4,5 (c=1) | No disponible |
| Vanilla AR (Qwen3.5-9B) | Decodificación autoregresiva | 8,95B | Idem al backbone | τ=1,0080, 62,97 tok/s | Apache 2.0 |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargar Qwen/Qwen3.5-9B por separado; no funciona con `pipeline("text-generation")` estándar ni tiene fichero GGUF.
- Cuello de botella arquitectónico notable: 24 de 32 capas (75%) son GDN estrictamente causales, por lo que la atención bidireccional solo cubre 8 capas; el ratio de aceptación satura en τ=2,7297 (Oracle, M=8) y M=1 apenas llega al 42,83% de acierto de rama, obligando a usar M=3-4 y anulando la ventaja de latencia frente a DFlash-2 (18,22 ms vs 18,53 ms).
- Depende del ajuste de calibración y de la tolerancia ULP (max(0,25, 4,0 · ULP)) en BF16; fuera de ese régimen no hay garantía de paridad lossless.
- Los benchmarks proceden de una única configuración (2× R9700, ROCm 10.2, c=1); no hay datos sobre NVIDIA, multi-stream ni batch>1.
- Las cifras de tok/s son proyecciones calibradas a partir de latencias AR y de la fórmula del autor, no medidas directas de extremo a extremo en todos los modos.
- Licencia Apache 2.0 (permite uso comercial), pero el propio autor lo etiqueta como `research` y `inference: false`; no se asume soporte ni garantías de producción.
- Riesgo de alucinación: heredado del modelo base Qwen3.5-9B; el adaptador no mitiga sesgos ni errores de contenido.
- Sesgos e idiomas: no disponibles en la información proporcionada; no hay evaluación multilingüe publicada.
- Repo recién creado (24/12/2026) con 0 descargas y 0 likes; la reproducibilidad depende de la fecha de creación y de posibles cambios futuros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jyohukuchan/Qwen3.5-9B-FuseSpec
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper FuseSpec: arXiv:2612.37709 (según referencia de la model card)
- Ficheros de la ficha en el repo: `config.json`, `eval_results_summary.json`, `README.md`, `SOURCE_MODEL_CARD.md`, `LICENSE`, `SHA256SUMS.txt`
