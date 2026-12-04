# aiueo52/Qwen3.8-Flash-Next-HyperLoop

## Resumen

Qwen3.8-Flash-Next HyperLoop es un conjunto de adaptadores de bucle recurrente (looped transformer) para el modelo base Qwen/Qwen3.8-Flash-Next, un MoE de 125B parámetros con 51,2B en PLE. Lo desarrolla el usuario aiueo52 y no constituye un modelo independiente: requiere el checkpoint estándar RadixArk/Qwen3.8-Flash-Next-NVFP4 y un fork específico de SGLang (`hyperloop`) para ejecutarse. La propuesta es desplazar el razonamiento multi-paso hacia profundidad latente repitiendo las 16 capas centrales (16..31) entre 2 y 3 veces mediante adaptadores ligeros de 69,2M parámetros, sin tocar los pesos del tronco.

El resultado declarado por el autor es una reducción del 58-72% en la longitud de las cadenas de razonamiento (etiquetas think) en tareas de código, con una subida de la tasa de acierto en coding del 71,7% al 96,7-98,3% y una mejora de velocidad de 1,38-1,89 veces frente al modelo sin bucle. Todo el entrenamiento se realizó en una única GPU RTX PRO 6000 Blackwell de 96 GB mediante MLX-CUDA13 sobre la base NVFP4 congelada.

Es relevante ahora porque demuestra que es posible obtener mejoras sustanciales de eficiencia en razonamiento sin reentrenar el modelo completo, únicamente con adaptadores de ~265 MB en FP32. La licencia es la qwen-community-license-1.0, lo que condiciona el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped transformer con adaptadores sobre Qwen4Exp (3:1 GDN + QSA sparse attention + MoE de 512 expertos + 51,2B PLE) |
| Parámetros totales | 69.232.256 parámetros entrenables en los adaptadores (modelo base: 125B MoE + 51,2B PLE) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el autor reporta pruebas con 8×48K en el preset s1b2k) |
| Tipos de cuantización | Base NVFP4; adaptadores en FP32 en disco y BF16 en VRAM; KV cache con RHT-256 + OCP MXFP4 |
| Idiomas soportados | en, ja |
| Licencia | qwen-community-license-1.0 (other) |
| Formato de pesos | safetensors (adapter.safetensors, 854 tensores, FP32, ~265 MB) + adapter_config.json |

## Arquitectura y entrenamiento

La arquitectura parte del modelo Qwen3.8-Flash-Next, descrito por el autor como Qwen4Exp: una combinación 3:1 de GDN (gated delta network) y QSA (sparse attention), con un MoE de 512 expertos y 51,2B parámetros en PLE. Sobre ese tronco congelado, los adaptadores aplican un esquema de bucle recurrente: las capas 0..15 (stem) se ejecutan una vez, las capas 16..31 (core) se repiten T veces (T=2 genera 64 capas virtuales, T=3 genera 80) con slots de caché KV/GDN distintos por pasada, y las capas 32..47 (coda) se ejecutan una vez. Los adaptadores entrenables incluyen WorkspaceEntry (rango 128), CrossPassMixer por capa (rango 128), LoRA de routing y salida (rango 16) sobre qkv_proj, o_proj, in_proj_qkvz, in_proj_ba, out_proj y el router MoE, más LoRA de rango 16 en las 8 capas finales. No se modifica ningún peso del tronco.

El entrenamiento se realizó en una sola RTX PRO 6000 Blackwell de 96 GB con MLX-CUDA13 y consta de varias etapas. La etapa 1 (stage1_1536) aplica 400 pasos con seq_len=1536, supervisión profunda T=3, anclaje KL disperso top-K a T=1, alineación MTP con QSA congelada y un banco de retención. La etapa RLVR (rlvr2) parte de la anterior con 260 prompts × G=6 rollouts on-policy verificados mediante tests unitarios de Python y corrección exacta de matemáticas y lógica, seguidos de 260 pasos de GSPO recortado con KL fuerte a T=1 (0,20), guard de parada en etiquetas think, pérdida MTP congelada y 20% de retención. La variante s1b2k continúa 400 pasos con seq_len=2048 sobre 3.165 elementos, y synth parte de s1b2k con 300 prompts × G=6 en balance T=2/T=3 y 280 pasos adicionales.

## Capacidades

- Generación de texto y razonamiento multi-paso en profundidad latente mediante repetición de capas.
- Generación de código con cadenas de razonamiento comprimidas (reducción del 58-72% en tokens de pensamiento).
- Razonamiento matemático, evaluado sobre GSM8K en modos Direct y Think.
- Compresión extrema de cadenas de pensamiento con el preset s1b2k (mediana de 112 tokens, -90,0%).
- Soporte de contexto largo: pruebas con 8×48K en el preset s1b2k alcanzando VT 1.000.
- Capacidades multilingües limitadas a inglés y japonés según la model card.
- Ejecución sobre SGLang con el fork `hyperloop` y soporte de KV cache empaquetado MXFP4.
- No se menciona soporte de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso

- Generación de código en producción con latencia reducida: el preset synth ofrece coding think 58/60 (96,7%) en 64,0 s, 1,89 veces más rápido que el modelo sin bucle, adecuado para pipelines de CI/CD donde el tiempo de respuesta es crítico.
- Asistentes de programación interactivos: la reducción del 72,3% en tokens de pensamiento (de 1.157 a 320) disminuye el coste por consulta y mejora la experiencia en editores y chat de código.
- Razonamiento matemático verificado: GSM8K Direct 196/200 y GSM8K Think 99/100 con el preset rlvr2 permiten usar el modelo en tareas de resolución de problemas con corrección automática.
- Procesamiento de contexto largo: el preset s1b2k alcanza 8×48K con VT 1.000 (104/104 perfecto), útil para análisis de documentos extensos o repositorios completos.
- Despliegue en una sola GPU de 96 GB: el KV cache MXFP4 de T=2 usa un 29,1% menos de VRAM que FP8 T=1, lo que permite servir el modelo en una RTX PRO 6000 Blackwell sin clúster.
- Evaluación comparativa de técnicas de razonamiento latente: los tres presets (synth, rlvr2, s1b2k) permiten medir el compromiso entre profundidad de bucle, velocidad y precisión en un mismo hardware.
- Investigación en adaptadores eficientes: con solo 69,2M parámetros entrenables y sin copias extra de expertos MoE, sirve como referencia para experimentos de ajuste sobre modelos MoE de gran tamaño.

## Benchmarks y rendimiento

| Preset | T | Coding Think | Coding Direct | GSM8K Direct | GSM8K Think | MTP | Velocidad |
|---|---|---|---|---|---|---|---|
| synth | 2 | 58/60 (96,7%) | no disponible | 196/200 | no disponible | 4,58 | 64,0 s (1,89× más rápido) |
| rlvr2 | 3 | 59/60 (98,3%) | 60/60 (100%) | 196/200 | 99/100 | 4,59 | 1,38× más rápido |
| rlvr2 | 2 | no disponible | no disponible | no disponible | no disponible | no disponible | VT 0,975 (7/8) en 8×48K |
| s1b2k | 3 | 58/60 (0 errores, mediana 112 tok, -90,0%) | no disponible | 197/200 (98,5%) | no disponible | no disponible | 1,64× más rápido |
| s1b2k | 2 | 59/60 (0 truncamientos) | no disponible | no disponible | no disponible | no disponible | 68,2 s (1,78× más rápido) |
| Stock T=1 | 1 | 71,7% | no disponible | no disponible | no disponible | no disponible | referencia |

Datos adicionales reportados: el preset rlvr2 con T=2 alcanza VT 0,975 (7/8) en 8×48K, paridad exacta con el modelo sin bucle; el preset s1b2k con T=3 logra 8×48K 104/104 con VT 1,000. En throughput, synth alcanza 237,2 tok/s con c=1 (96,5% del stock).

## Requisitos de hardware

- GPU: una RTX PRO 6000 Blackwell de 96 GB es el hardware de referencia del autor; no se documentan otros perfiles.
- VRAM: los adaptadores ocupan ~138 MB en BF16; el modelo base NVFP4 de 125B MoE requiere el grueso de la memoria. El KV cache MXFP4 de T=2 usa un 29,1% menos de VRAM que FP8 T=1.
- No se indica compatibilidad con GPUs de consumo (RTX 4090, etc.) en la información disponible.
- Despliegue: SGLang con el fork `aiueo52/sglang-rtxpro6000` (rama `flash-next-fast`) y `aiueo52/hyperburst-rtxpro6000`; requiere FlashInfer 0.6.17 y el script `assemble_flashinfer.py`.
- Variables de entorno clave: `FLASH_NEXT_EDITION=hyperloop`, `LOOP_PRESET=synth|rlvr2|s1b2k`, `SGLANG_LOOPED_CKPT`, `SGLANG_LOOPED_NUM_PASSES`, `SGLANG_QSA_PACKED_MXFP4=1`.
- Throughput: 237,2 tok/s con concurrencia c=1 en el preset synth.
- No se documentan latencias para otros presets ni configuraciones de concurrencia superiores.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Coding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next HyperLoop (synth, T=2) | 69,2M adaptadores + 125B MoE base | no disponible | 96,7% | qwen-community-license-1.0 | Hugging Face |
| Qwen3.8-Flash-Next HyperLoop (rlvr2, T=3) | 69,2M adaptadores + 125B MoE base | no disponible | 98,3% | qwen-community-license-1.0 | Hugging Face |
| Qwen3.8-Flash-Next (stock T=1) | 125B MoE + 51,2B PLE | no disponible | 71,7% | qwen-community-license-1.0 | Hugging Face |
| RadixArk/Qwen3.8-Flash-Next-NVFP4 | 125B MoE + 51,2B PLE | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos de otros autores en la información proporcionada, por lo que la comparación se limita a las variantes del propio modelo base y sus presets.

## Limitaciones y advertencias

- No es un modelo independiente: requiere el checkpoint RadixArk/Qwen3.8-Flash-Next-NVFP4 y un fork específico de SGLang; no funciona con llama.cpp, Ollama ni TGI estándar.
- Idiomas limitados a inglés y japonés según la model card; el rendimiento en castellano no está documentado.
- Licencia qwen-community-license-1.0: revisar las restricciones de uso comercial antes de desplegar en producción.
- Los benchmarks reportados por el autor son de tamaño reducido (60 tareas de coding, 200 de GSM8K) y no han sido verificados de forma independiente.
- Riesgo de alucinación no cuantificado en la información disponible.
- El entrenamiento se realizó en una única GPU con MLX-CUDA13; la reproducibilidad en otros entornos no está garantizada.
- La reducción agresiva de tokens de pensamiento (hasta -90% en s1b2k) puede degradar la calidad en tareas que requieran razonamiento extenso no cubiertas por los benchmarks.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación por parte de la comunidad.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aiueo52/Qwen3.8-Flash-Next-HyperLoop
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Checkpoint NVFP4 requerido: https://huggingface.co/RadixArk/Qwen3.8-Flash-Next-NVFP4
- Fork de SGLang: https://github.com/aiueo52/sglang-rtxpro6000/tree/flash-next-fast
- Repositorio Hyperburst: https://github.com/aiueo52/hyperburst-rtxpro6000
- Proyecto loopedqwen (MIT): https://github.com/jasontitus/loopedqwen
- Dataset de destilación: https://huggingface.co/datasets/Jackrong/Qwen3.8-Flash-Next-Distill
- Dataset de destilación 40K: https://huggingface.co/datasets/meromorphic/Qwen3.8-27B-Distillation-40K
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
