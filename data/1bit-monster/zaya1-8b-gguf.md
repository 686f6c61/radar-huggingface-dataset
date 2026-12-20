# 1bit-MONSTER/ZAYA1-8B-GGUF

## Resumen

ZAYA1-8B-GGUF es la conversión a formato GGUF del modelo Zyphra/ZAYA1-8B, realizada por el usuario 1bit-MONSTER como parte de su proyecto "1bit engine", un fork de llama.cpp orientado a ejecutar modelos en GPUs HRX y otros aceleradores. El modelo base ZAYA1-8B pertenece a la familia Zyphra (junto a Zamba, Zamba2, ZR1, BlackMamba y Mamba) y cuenta con 8.840.233.464 parámetros en pesos completos, según los metadatos del Hub.

El repositorio ofrece 18 cuantizaciones GGUF distintas, desde F16 (17,74 GB) hasta IQ3_XXS (3,66 GB), generadas con imatrix y validadas mediante `llama-perplexity --kl-divergence` contra el modelo en F16 sobre ventanas de wikitext-2. La recomendación destacada del autor es `ZAYA1-8B-ZQ8L0b.gguf` (10,90 GiB), que alcanza un 96,7 % de coincidencia top-1 frente a BF16 y sirve bajo colocación estricta HRX a ~46 tok/s en Strix Halo. El resto de cuantizaciones publicadas quedan por debajo del umbral del 95 % de mismo top-1 que el autor se ha fijado, y se mantienen solo por compatibilidad.

La relevancia de esta ficha radica en que ZAYA1-8B no tenía distribución GGUF previa, y en que el autor documenta de forma inusualmente detallada el impacto de cada nivel de cuantización en un modelo sensible a la cuantización por su ruta de atención recurrente y sus expertos enrutados. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (el autor menciona "routed experts" y "recurrent attention path", lo que sugiere arquitectura híbrida con MoE) |
| Parametros totales | 8.840.233.464 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, ZQ8L0b, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_1, Q4_K_M, Q4_K_S, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XXS |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo base ZAYA1-8B es un modelo de la familia Zyphra, que incluye también Zamba, Zamba2, ZR1, BlackMamba y Mamba. La model card del repositorio GGUF describe ZAYA1 como un modelo con "routed experts" (expertos enrutados, indicativo de mezcla de expertos) y una "recurrent attention path" (ruta de atención recurrente). El autor señala explícitamente que esta combinación de expertos enrutados y atención recurrente hace que ZAYA1 sea "inusualmente sensible a la cuantización".

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas específicas del modelo base más allá de las mencionadas.

La conversión a GGUF es propia del autor (implementación `zaya.py` en su fork de llama.cpp), no un re-host de una conversión existente. La validación se realizó contra el modelo original en transformers en FP32 sobre CPU, con un acuerdo top-1 forzado por el profesor de 95/96 posiciones para F16; el propio checkpoint BF16 de Hugging Face alcanza 91/96 frente a FP32, por lo que la conversión pierde menos que el redondeo a BF16. La tokenización coincide exactamente con el tokenizer del modelo en wikitext, código y texto mixto.

## Capacidades

- Generación de texto conversacional (el repositorio está etiquetado como `conversational`).
- Razonamiento y generación de código: no confirmado explícitamente en la información disponible, pero plausible dado el formato de evaluación con wikitext y código.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están listados).
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades de visión o audio: no disponible.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integración con infraestructura de despliegue tipo TGI o similares.

## Casos de uso

- Despliegue en hardware de consumo con VRAM limitada: la cuantización `ZAYA1-8B-ZQ8L0b.gguf` (10,90 GiB) permite ejecutar el modelo en GPUs de 12-16 GB, y las variantes Q4/Q5 (5-6,5 GB) caben en GPUs de 8 GB, a costa de una degradación medible (69-79 % de mismo top-1 frente a BF16).
- Inferencia en CPU con llama.cpp: el autor reporta validaciones y mediciones en CPU, y la cuantización Q8_0 alcanza 6.273 tok/s en prefill y 87 tok/s en decode sobre GPU HRX; en CPU los números son inferiores pero el modelo es ejecutable sin GPU dedicada.
- Evaluación comparativa de cuantizaciones: el repositorio documenta KLD y coincidencia top-1 para 18 cuantizaciones, lo que lo convierte en un recurso para investigadores que quieran medir el impacto de la cuantización en modelos híbridos MoE con atención recurrente.
- Servicio conversacional de baja latencia en Strix Halo: el autor reporta ~46,9 tok/s de decode con `ZQ8L0b` bajo colocación estricta HRX, adecuado para asistentes interactivos en hardware integrado AMD.
- Integración en pipelines de CI/CD para validación de conversiones GGUF: el método de validación (known-answer check con la capital de Francia, más KLD contra F16) es replicable y sirve como plantilla para control de calidad de cuantizaciones.
- Prototipado de aplicaciones con modelos Apache 2.0: la licencia permisiva permite uso comercial sin restricciones adicionales, adecuado para productos que necesiten un modelo de 8B ejecutable en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor proporciona métricas de calidad de cuantización (KLD y coincidencia top-1 frente a F16) y de velocidad de inferencia en GPU HRX:

| Fichero | Tamano (GB) | KLD medio vs F16 | Mismo top-1 | Velocidad HRX pp512 / tg128 (tok/s) |
|---|---|---|---|---|
| zaya1-8b-f16.gguf | 17,74 | 0 (referencia) | 100 % | 1.439 / 47 |
| ZAYA1-8B-ZQ8L0b.gguf | 10,90 | 0,0075 | 96,7 % | 553 / 46,9 |
| zaya1-8b-Q8_0.gguf | 9,49 | 0,0320 | 91,6 % | 6.273 / 87 |
| zaya1-8b-Q6_K.gguf | 7,35 | 0,1089 | 85,1 % | 5.376 / 97 |
| zaya1-8b-Q5_K_M.gguf | 6,43 | 0,2186 | 79,2 % | 5.908 / 92 |
| zaya1-8b-Q4_K_M.gguf | 5,57 | 0,5722 | 69,3 % | 5.975 / 134 |
| zaya1-8b-Q3_K_M.gguf | 4,51 | 0,9299 | 60,7 % | 4.682 / 98 |
| zaya1-8b-IQ3_XXS.gguf | 3,66 | 1,9008 | 45,1 % | 1.203 / 61 |

Las cuantizaciones Q2_K, IQ2_M, IQ2_S, IQ2_XXS e IQ1_M no se publican porque fallaron el known-answer check (bucles o ruido) y presentan KLD entre 2,7 y 13,9.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~3,7 GB (IQ3_XXS) y 17,7 GB (F16) solo para pesos; la opción recomendada `ZQ8L0b` ocupa 10,90 GiB.
- GPU recomendadas: el autor valida en GPU HRX (arquitectura propietaria de su engine) y en Strix Halo (APU AMD con memoria unificada). No se reportan mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en GPUs de 12-16 GB con `ZQ8L0b`; en GPUs de 8 GB con cuantizaciones Q4/Q5 (5-6,5 GB), aunque con degradación significativa de calidad.
- Opciones de despliegue: llama.cpp (vía fork del autor, pin `7c4f4885`), 1bit engine, y presumiblemente cualquier runtime compatible con GGUF (Ollama, LM Studio) aunque no está confirmado en la información.
- Latencia y throughput: en Strix Halo con `ZQ8L0b`, ~46 tok/s de decode; en GPU HRX, 553 tok/s de prefill y 46,9 tok/s de decode para `ZQ8L0b`, y hasta 134 tok/s de decode con `Q4_K_M` (a costa de 69,3 % de mismo top-1).

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables de la misma categoría (8B, MoE/híbrido, Apache 2.0, GGUF). La familia Zyphra incluye Zamba, Zamba2, ZR1, BlackMamba y Mamba, pero no se aportan sus especificaciones para una comparación cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| ZAYA1-8B (este repo) | 8,84B | No disponible | Apache 2.0 | Sí (18 cuantizaciones) |
| Zamba2 / ZR1 / BlackMamba | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sensibilidad extrema a la cuantización: el autor documenta que ZAYA1 pierde calidad rápidamente por debajo de Q8; solo `ZQ8L0b` supera su umbral del 95 % de mismo top-1, y las cuantizaciones Q4/Q3 caen al 45-79 %, lo que en la práctica limita el uso a configuraciones de 11 GB o más si se requiere fidelidad.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación; el modelo base no tiene benchmarks públicos en esta ficha.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales conocidas.
- Caveats de producción: las cuantizaciones distintas de `ZQ8L0b` están explícitamente marcadas como "por debajo del umbral" y "publicadas solo por compatibilidad"; el autor advierte de que el repositorio estuvo bajo revisión (engine#3660) por este motivo.
- Las mediciones de velocidad de la columna de octubre proceden de ficheros con receta de build no registrada y no se re-midieron sobre los bytes actuales; los números de rendimiento deben tomarse con cautela.
- El despliegue validado se limita al 1bit engine (fork de llama.cpp) en GPU HRX y Strix Halo; no hay confirmación de funcionamiento en otros runtimes GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/ZAYA1-8B-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1-8B
- Motor 1bit (fork de llama.cpp): https://github.com/1bit-MONSTER/engine
- Issue de revisión del repositorio: https://github.com/1bit-MONSTER/engine/issues/3660
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
