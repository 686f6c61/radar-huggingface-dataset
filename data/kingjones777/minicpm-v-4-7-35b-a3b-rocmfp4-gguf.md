# kingjones777/MiniCPM-V-4.7-35B-A3B-ROCmFP4-GGUF

## Resumen

MiniCPM-V-4.7-35B-A3B-ROCmFP4-GGUF es una cuantización comunitaria del modelo multimodal openbmb/MiniCPM-V-4.7-35B-A3B, publicada por el usuario kingjones777. No se trata de un modelo nuevo, sino de una serie de builds en formato GGUF optimizados para ROCm sobre GPUs AMD con arquitectura gfx1151 (Strix Halo), empleando un esquema de cuantización propietario denominado ROCmFP4 y la herramienta `superroc-quant`. El modelo base es un transformer multimodal con arquitectura MoE (mezcla de expertos) de 34.659.889.792 parámetros totales, del que se activan aproximadamente 3B por token (según la nomenclatura A3B).

El repositorio ofrece tres ficheros: dos builds de cuantización (LEAN y LEAN-Q6K-trunk) y un drafter de decodificación especulativa (DSpark) en Q8_0. La relevancia de esta ficha radica en que documenta el rendimiento real medido en hardware AMD Strix Halo, un nicho poco cubierto por las cuantizaciones estándar, con datos de perplejidad, latencia y throughput comparados frente al Q4_K_M de referencia. El modelo base está publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con MoE (modelo base); cuantización ROCmFP4 sobre llama.cpp/ROCmFPX |
| Parametros totales | 34.659.889.792 |
| Parametros activos | Aproximadamente 3B (nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible (evaluado hasta 26,8K tokens en pruebas de velocidad) |
| Tipos de cuantizacion | ROCmFP4 LEAN (build A), ROCmFP4 LEAN + Q6_K en matrices de atención y recurrentes del trunk (build C), Q8_0 para el drafter DSpark |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con arquitectura MoE, identificado en los tags como `qwen35moe` y `minicpm-v`. La cuantización se ha realizado con la herramienta `superroc-quant` sobre el fork público ROCmFPX de llama.cpp (commit b41ce12), orientada a la arquitectura AMD gfx1151 (Strix Halo). Se generan dos variantes: la build A (v1-LEAN) aplica cuantización ROCmFP4 estándar, mientras que la build C (SPEC2-C) mantiene ROCmFP4 pero eleva a Q6_K las matrices de atención y las matrices recurrentes del trunk, lo que mejora la fidelidad respecto al modelo original a costa de velocidad de decodificación.

El repositorio incluye además un drafter de decodificación especulativa DSpark en Q8_0 (0,57 GB), conversión del drafter F16 de openbmb. Este drafter solo funciona en la build pre-release "Super Roc"; el fork público ROCmFPX rechaza el fichero porque su cargador `draft-dflash` espera 58 tensores y el fichero contiene 62. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal, heredadas del modelo base MiniCPM-V.
- Procesamiento de imágenes y texto (visión-lenguaje), según la naturaleza del modelo base.
- Decodificación especulativa mediante el drafter DSpark, con aceleraciones de hasta 1,27x en código cuando el drafter está disponible.
- Ejecución en hardware AMD Strix Halo mediante ROCm y el fork ROCmFPX.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Conversación multi-turno (tag `conversational`).
- Soporte de tool calling y capacidades de agente: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en hardware AMD Strix Halo: el modelo está específicamente optimizado para gfx1151, por lo que es adecuado para desplegar un modelo multimodal de 35B en un equipo con Ryzen AI Max+ 395 sin GPU discreta, aprovechando los 19,85-20,18 GB de los ficheros cuantizados.
- Evaluación de calidad frente a velocidad: la build C permite obtener una perplejidad dentro del umbral del 1,02 respecto al original, útil en tareas donde la fidelidad es crítica; la build A prioriza throughput (55,5 tok/s de media en código en el fork público), adecuada para prototipado interactivo.
- Procesamiento de documentos con imágenes: al ser un modelo visión-lenguaje, puede emplearse para extraer información de capturas, diagramas o documentos escaneados en un flujo local.
- Aceleración de generación de código con decodificación especulativa: usando el drafter DSpark en la build Super Roc, se alcanzan 79,3-79,6 tok/s en prompts de código (1,26x sobre la decodificación sin drafter), útil en asistentes de programación locales.
- Benchmarking de cuantizaciones en AMD: el repositorio documenta metodología de perplejidad emparejada y pruebas de prefill/decode, por lo que sirve como referencia para evaluar otras cuantizaciones ROCmFP4.
- Despliegue con llama-server: el quick start documenta la compilación del fork ROCmFPX y el servicio en el puerto 8080, lo que facilita integrar el modelo en aplicaciones locales con API compatible con OpenAI.

## Benchmarks y rendimiento

Perplejidad emparejada sobre `wiki.test.raw`, n_ctx 512, 320 chunks (stock PPL 6,9139):

| Build | PPL | Ratio q vs stock (IC 95%) | Resultado |
|---|---|---|---|
| Stock Q4_K_M | 6,9139 | 1,0000 | Referencia |
| C (SPEC2-C) | 7,0038 | 1,0130 [1,0091; 1,0169] | Pasa umbral 1,02 |
| A (v1-LEAN) | 7,1329 | 1,0317 [1,0274; 1,0360] | No pasa umbral 1,02 |

Velocidad en el fork público ROCmFPX (tok/s):

| Build | Prefill p1k/p4k/p8k | Decode p1k/p4k/p8k | Media código |
|---|---|---|---|
| Stock Q4_K_M | 1008,2 / 981,5 / 921,2 | 59,0 / 56,7 / 54,7 | 55,4 |
| C | 1004,6 / 949,8 / 892,2 | 55,3 / 53,5 / 50,5 | 50,7 |
| A | 1061,2 / 996,8 / 933,2 | 60,8 / 58,3 / 55,8 | 55,5 |

Velocidad en Super Roc (Ryzen AI Max+ 395, drafter off):

| Build | Prefill 1,6K/6,3K/13,4K/26,8K | Decode 1,6K/6,3K/13,4K/26,8K |
|---|---|---|
| Stock Q4_K_M | 894,2 / 956,9 / 918,8 / 815,0 | 55,46 / 54,39 / 52,27 / 49,36 |
| A | 1432,4 / 1518,2 / 1505,2 / 1426,4 | 66,53 / 63,36 / 60,73 / 56,61 |
| C | 1475,2 / 1549,0 / 1529,5 / 1450,4 | 63,25 / 60,88 / 58,39 / 54,63 |

Decodificación especulativa con drafter DSpark (build C, Super Roc, 256 tokens nuevos):

| Configuración | Media tok/s | Aceleración | Aceptados/borradorados |
|---|---|---|---|
| Sin drafter | 62,76 | 1,00 | — |
| k=3 Q8 | 79,30 | 1,263x | 179/211, 140/206, 152/218, 186/201 |
| k=8 Q8 | 79,64 | 1,269x | 197/277, 160/212, 173/257, 204/274 |

En prosa el drafter degrada el rendimiento (0,910/0,801/0,713x con k=3 y 0,854/0,801/0,700x con k=8 a 1K/4K/8K). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los ficheros ocupan 19,85 GB (build A) y 20,18 GB (build C); el drafter añade 0,57 GB. Requiere al menos unos 22-24 GB de memoria unificada o VRAM para margen de contexto.
- GPU objetivo: AMD Strix Halo (gfx1151), probado en Ryzen AI Max+ 395 con memoria unificada.
- No está pensado para GPUs NVIDIA consumer; el fork ROCmFPX está compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`.
- Despliegue: compilación del fork ROCmFPX en el commit b41ce12 y servicio con `llama-server` en el puerto 8080. No se documenta compatibilidad con vLLM, Ollama o TGI en la información disponible.
- Throughput medido: prefill de 894-1549 tok/s y decode de 49-66 tok/s según build y longitud de prompt en Super Roc; en el fork público, decode de 50-61 tok/s.
- Latencia: no se proporcionan cifras de latencia por petición, solo throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-35B-A3B-ROCmFP4 (este) | 34,66B totales, ~3B activos | No disponible | Apache 2.0 | GGUF en HF | Cuantización para AMD gfx1151 |
| MiniCPM-V-4.7-35B-A3B (base) | 34,66B totales, ~3B activos | No disponible | Apache 2.0 | Pesos originales en HF | Referencia de calidad y velocidad |
| Stock Q4_K_M (llama.cpp) | 34,66B totales, ~3B activos | No disponible | Apache 2.0 | GGUF en HF | 21,17 GB, base de comparación |

No se dispone de datos de benchmarks estándar ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La build A no supera el umbral de calidad del 1,02 en perplejidad (ratio 1,0317), por lo que puede degradar la fidelidad en tareas sensibles.
- La build C es más lenta en decodificación (hasta un 4,9 % menos que A) y su ventaja de calidad tiene un coste medible en throughput.
- El drafter DSpark no funciona en el fork público ROCmFPX: el cargador `draft-dflash` rechaza el fichero por número de tensores (espera 58, recibe 62); requiere la build pre-release Super Roc.
- El drafter degrada el rendimiento en prosa (hasta 0,70x en prompts de 8K), por lo que solo es recomendable en código.
- Hardware muy específico: la cuantización está compilada para gfx1151 (Strix Halo); no se garantiza funcionamiento en otras GPUs AMD o NVIDIA.
- No se dispone de información sobre sesgos, idiomas soportados ni comportamiento multilingüe del modelo base.
- Riesgo de alucinación inherente a los modelos de lenguaje: no evaluado en la información disponible.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base openbmb/MiniCPM-V-4.7-35B-A3B para uso comercial.
- El repositorio tiene 0 likes y 1101 descargas; es una publicación comunitaria sin validación oficial de openbmb.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/MiniCPM-V-4.7-35B-A3B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- Fork ROCmFPX: https://github.com/charlie12345/ROCmFPX
