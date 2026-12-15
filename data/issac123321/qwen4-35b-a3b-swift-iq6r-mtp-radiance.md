# issac123321/qwen4-35b-a3b-swift-iq6r-mtp-radiance

## Resumen

`issac123321/qwen4-35b-a3b-swift-iq6r-mtp-radiance` es una cuantización en formato radiance IQ6R del modelo `ukisai/Swift-Qwen4-35B-A3B`, un fine-tune de razonamiento eficiente de `Qwen/Qwen4-35B-A3B` (Alibaba Cloud). El modelo es un MoE de 35B parámetros totales con aproximadamente 3B activos por token (según la nomenclatura A3B), orientado a generación de texto con modo de razonamiento configurable.

La relevancia de esta ficha radica en que el contenedor aplica la receta de cuantización IQ6R publicada por gostar77 sobre los pesos del fine-tune de UkisAI, empleando Hessians de calibración `grams-long` derivados del modelo original. Incluye el bloque MTP (multi-token prediction) nativo cuantizado para decodificación especulativa, lo que permite acelerar la inferencia en hardware con poca VRAM.

El autor reporta que el fine-tune reduce los tokens de razonamiento en modo `xhigh` aproximadamente un 29 % respecto al contenedor base, a cambio de una decodificación un 6 % más lenta, lo que se traduce en una mejora de aproximadamente 1,3× en tiempo de pared para tareas con razonamiento intensivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con expertos enrutados) con bloque MTP nativo; arch `qwen4exp` |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | Hasta 400 000 tokens en la configuración de servicio medida (`max-model-len 400000`) |
| Tipos de cuantizacion | IQ6R (radiance): expertos enrutados en u6 trellis (GPTQ + TCQ-16 `mad`, FWHT-128), 38 expertos outlier en BF16; tronco en int8 GPTQ rotado; router, hyper-connections, norms, embedding y vision tower en BF16; tabla PLE n-gram en BF16; drafter MTP en int8 RTN |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | radiance `.rad` (RAD2), archivo único `qwen4-35b-a3b-swift-iq6r-long-mtp.rad` de 72 504 414 208 bytes (67,52 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 35B parámetros totales con aproximadamente 3B activos por token, identificado internamente como `qwen4exp`. Incluye una torre de visión (vision tower) en BF16, una tabla PLE n-gram de 38,15 GiB y un bloque MTP (multi-token prediction) nativo que actúa como drafter para decodificación especulativa. El fine-tune de UkisAI está orientado a eficiencia de razonamiento: reduce la cantidad de tokens de pensamiento en modo `xhigh` respecto al modelo original.

La cuantización se realizó con radiance 2.6.0 (`rad-convert`) sobre 4× GPU RDNA4 (gfx1201), aplicando la receta de gostar77 con Hessians de calibración `grams-long`. Los expertos enrutados usan un esquema u6 trellis combinando GPTQ y TCQ-16 con transformada FWHT-128; los 38 expertos outlier se mantienen en BF16 según la regla de la receta. El tronco usa int8 GPTQ rotado, y el drafter MTP se cuantiza con int8 RTN sin FP8. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el fine-tune de UkisAI.

## Capacidades

- Generación de texto con modo de razonamiento configurable (`reasoning_effort`, con niveles como `none` y `xhigh`).
- Razonamiento multi-paso y tareas de pensamiento intensivo, con reducción de tokens de razonamiento respecto al base.
- Capacidades multilingües limitadas a inglés y chino.
- Decodificación especulativa mediante bloque MTP nativo (`draft-coupling on`), con tasa de aceptación de borradores reportada de 0,350.
- Soporte de visión a través de la torre de visión incluida en BF16.
- Capacidad de contexto largo: hasta 400 000 tokens en la configuración medida.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento intensivo con coste controlado: el modelo está calibrado en `reasoning_effort=xhigh` y reduce los tokens de pensamiento un 29 % respecto al contenedor base, lo que resulta adecuado para pipelines de razonamiento donde el coste por consulta importa.
- Atención al cliente multilingüe en inglés y chino: la ventana de hasta 400 000 tokens permite gestionar conversaciones multi-turno con historial extenso sin truncar contexto.
- Procesamiento de documentos largos: la longitud de contexto de 400 000 tokens permite analizar informes, contratos o expedientes completos en una sola pasada.
- Despliegue en hardware con VRAM limitada: el formato IQ6R reduce el peso a 67,52 GiB, permitiendo servir el modelo en 2× GPU de 32 GB con `tp 2` y caché KV en int8.
- Tareas con entrada de imagen: la torre de visión en BF16 permite escenarios de comprensión visual combinados con razonamiento textual.
- Servicio de generación de texto de baja latencia: la decodificación especulativa con MTP y la caché KV residente (`kv-resident 1000000`) están orientadas a cargas interactivas con TTFT bajo.
- Evaluación de recetas de cuantización: el repositorio incluye resultados A/B y archivos de resultados (`results/clean-2026-12-13/`), útil para investigadores que comparan formatos IQ6R frente a BF16.

## Benchmarks y rendimiento

Los datos disponibles provienen de la comparación A/B del autor entre este contenedor Swift y el contenedor IQ6R de gostar77 del modelo original, medida el 2026-12-13 con radiance 2.9.0, carga limpia por brazo y muestras de velocidad condicionadas a TTFT ≤ 60 ms e in-flight ≤ 1 (6/6 limpias en ambos brazos).

| Metrica | Swift (este repo) | Base (gostar77) |
|---|---|---|
| Ítems de respuesta exacta (10 evaluados, greedy, effort=none) | 8/10 | 7/10 |
| Tokens de razonamiento en xhigh (batería de 3 ítems) | 645 | 906 (−29 %) |
| Tokens/s de decodificación mediana (protocolo story, 9×512) | 176,0 | 187,4 (−6 %) |
| Aceptación de borrador MTP (`draft_accept`) | 0,350 | 0,387 |

La única diferencia de precisión es un ítem de tipo `Wednesday + 100 days` que el contenedor base falla. El autor indica que el balance neto para trabajo con razonamiento intensivo es de aproximadamente 1,3× en tiempo de pared (29 % menos tokens de pensamiento, 6 % más lento en decodificación). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 67,52 GiB; la configuración medida usa 2× GPU de 32 GB (64 GB totales) con `tp 2`, `kv-cache-dtype i8` y `kv-resident 1000000`.
- RAM del host: presupuesto de aproximadamente 40 GiB, porque la tabla PLE n-gram (38,15 GiB en BF16) se lee desde RAM del host al cargar.
- GPU recomendadas: el autor midió en 4× RDNA4 (gfx1201) para la conversión y en 2× 32 GB RDNA4 para el servicio. No se dispone de datos de rendimiento en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en una única GPU de consumo de 24 GB; requiere al menos 2× GPU de 32 GB o equivalente con tensor parallelism.
- Opciones de despliegue: exclusivamente radiance 2.6.0 o superior (verificado en 2.9.0). No se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI para el formato `.rad`.
- Latencia y throughput: decodificación mediana de 176,0 tokens/s en la configuración medida; TTFT condicionado a ≤ 60 ms en las muestras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Swift IQ6R radiance) | 35B totales / ~3B activos | 400 000 tokens (config. medida) | 8/10 respuesta exacta; 645 tokens xhigh; 176,0 tok/s | Apache-2.0 | Hugging Face, formato `.rad` |
| gostar77/qwen4-35b-a3b-iq6r-radiance (base) | 35B totales / ~3B activos | No disponible | 7/10 respuesta exacta; 906 tokens xhigh; 187,4 tok/s | Apache-2.0 | Hugging Face, formato `.rad` |
| ukisai/Swift-Qwen4-35B-A3B (BF16) | 35B totales / ~3B activos | No disponible | No disponible en la información | Apache-2.0 (gated) | Hugging Face, gated |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / ~3B activos | No disponible | No disponible en la información | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Los datos de calibración de los Hessians provienen del modelo original, no de Swift; el fine-tune desplaza la distribución de tokens de pensamiento, por lo que los Hessians son una aproximación y no se pudo medir KL frente a Swift en BF16 (no cabía en la máquina de construcción).
- La cabeza MTP es la del modelo original, no reentrenada por UkisAI; la aceptación de borradores varía según la carga de trabajo y Swift acepta aproximadamente un 10 % menos que la cabeza original a igual forma de prompt, lo que explica toda la diferencia de velocidad de decodificación.
- El formato `.rad` (RAD2) solo es servible con radiance 2.6.0 o superior; no hay soporte documentado en ecosistemas estándar como vLLM, llama.cpp u Ollama.
- Requiere aproximadamente 40 GiB de RAM del host para la tabla PLE n-gram al cargar, además de la VRAM de las GPU.
- Idiomas limitados a inglés y chino; no hay soporte declarado de castellano.
- Riesgo de alucinación: no disponible en la información proporcionada.
- Sesgos conocidos: no disponible en la información proporcionada.
- Licencia Apache-2.0 en todo el linaje (modelo original, fine-tune, receta y Hessians); el autor declara no estar afiliado ni respaldado por Alibaba Cloud, Qwen ni UkisAI, y no ofrece garantía.
- El repositorio tiene 94 descargas y 3 likes en el momento de la consulta; es un artefacto reciente (creado el 2026-12-12) sin validación comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/issac123321/qwen4-35b-a3b-swift-iq6r-mtp-radiance
- Modelo base del fine-tune: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Receta y Hessians de cuantización: https://huggingface.co/gostar77/qwen4-35b-a3b-iq6r-radiance
- Herramienta radiance: https://codeberg.org/StillDeadcode/radiance
