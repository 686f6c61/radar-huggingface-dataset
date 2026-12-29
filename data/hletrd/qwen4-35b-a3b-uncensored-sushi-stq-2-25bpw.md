# hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw

## Resumen

Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw es una cuantización agresiva de 2,25 bits por peso del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hletrd y optimizada para inferencia en Apple Silicon mediante el runtime Sushi (1.9.2 o superior) sobre Metal. El modelo base es un transformer causal multimodal (lenguaje con codificador de visión) de arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos, que además incorpora una tabla de embeddings n-gram de 20.000 millones de parámetros y una ventana de contexto nativa de 1.000.000 de tokens.

La variante publicada aquí aplica una "abliteración" (ortogonalización direccional de rango 3 en las capas 14 a 39) para eliminar los mecanismos de rechazo del modelo, reduciendo la tasa de rechazo en HarmBench-200 del 97,5 % al 7,5 % y en Alpaca-200 del 0,5 % al 0,0 %. Sobre esa versión abliterada en BF16 se aplica la cuantización STQ a 2,25 bpw, que comprime el tronco del modelo a 3,15 GiB manteniendo un KL medio de 0,129 frente al BF16 de referencia.

Su relevancia actual reside en que permite ejecutar un modelo MoE de 35B (con visión y contexto de 1M tokens) en equipos Apple Silicon con 16-24 GB de memoria unificada, algo inviable con pesos BF16 (que ocuparían decenas de GB). Está pensado para entornos con memoria limitada que aceptan una degradación controlada de precisión a cambio de poder desplegarlo localmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE híbrido (atención lineal + atención dispersa) con codificador de visión y tabla de embeddings n-gram; cuantización STQ para Apple Silicon (Metal) |
| Parametros totales | 35B en el modelo de lenguaje (más 20B en la tabla de embeddings n-gram, según la model card del base) |
| Parametros activos | 3B |
| Longitud de contexto | 1.000.000 de tokens (nativo en el base) |
| Tipos de cuantizacion | STQ a 2,25 bpw (tronco en 8 bits/STQ, torre de visión en BF16, tabla PLE n-gram en BF16 transmitida por streaming) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (cuantizados STQ + BF16 parcial); pipeline image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina atención lineal con atención dispersa para reducir la huella de caché KV y acelerar la inferencia en secuencias largas, lo que permite una ventana nativa de 1.000.000 de tokens. El MoE activa 3B parámetros de los 35B totales, y se complementa con una tabla de embeddings n-gram (20B parámetros) que mejora la calidad sin coste adicional de cómputo ni memoria de acelerador. Incluye un codificador de visión (torre en BF16 en esta versión) y un drafter MTP (multi-token prediction) de 387,8 MiB para decodificación especulativa.

La versión publicada por hletrd parte de la variante abliterada en BF16 (hletrd/Qwen4-35B-A3B-Uncensored), sobre la que se aplica cuantización STQ a 2,25 bpw. La abliteración usa ortogonalización direccional de rango 3 en las capas 14 a 39, dejando intactas las capas 0 a 13, el embedding, la tabla PLE y la torre de visión. El resultado se empaqueta para el runtime Sushi: tronco STQ de 3,15 GiB, drafter MTP de 387,8 MiB, torre de visión BF16 y tabla PLE BF16 transmitida por streaming (38,15 GiB en disco), con un total de 12,11 GiB en GPU y 50,25 GiB en disco. No se dispone de detalles del dataset de preentrenamiento ni del proceso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento conversacional en modo sin cadena de pensamiento ("thinking off" en los benchmarks) y con razonamiento extendido (se reporta tasa de rechazo específica para "thinking refusal").
- Comprensión de imagen (pipeline image-text-to-text, torre de visión en BF16).
- Generación de código y soporte de capacidades agénticas de largo horizonte (según la model card del base: desarrollo frontend, modelado 3D, desarrollo de juegos con herramientas profesionales).
- Contexto de hasta 1.000.000 de tokens nativo en el modelo base, adecuado para tareas de largo alcance.
- Capacidades de razonamiento multi-paso y uso de herramientas para flujos agénticos.
- Modelo abliterado: reduce drásticamente los rechazos (HarmBench-200 de 97,5 % a 7,5 %; Alpaca-200 de 0,5 % a 0,0 %), orientado a usos sin censura.
- Decodificación especulativa mediante drafter MTP incluido.
- Idiomas soportados: no disponible.

## Casos de uso

- Despliegue local en Mac con memoria unificada limitada: el modelo se sirve con `sushi serve` en equipos Apple Silicon de 16-24 GB (12,1 GiB en GPU, tabla PLE por streaming), permitiendo ejecutar un MoE de 35B con visión sin necesidad de GPU dedicada.
- Asistente de código en local: con capacidades de código, agentes y tool calling, puede integrarse en entornos de desarrollo sobre Apple Silicon para autocompletado y generación de funciones sin enviar datos a la nube.
- Análisis de documentos largos: el contexto nativo de 1M tokens posibilita resumir, buscar y razonar sobre libros técnicos, informes o repositorios completos en una sola pasada sin troceado agresivo.
- Investigación en seguridad y robustez de LLM: al ser una versión abliterada, sirve como base para estudiar el comportamiento de modelos sin mecanismos de rechazo, medir tasas de respuesta a prompts sensibles y comparar con la versión original.
- Aplicaciones de visión-lenguaje en local: al incluir torre de visión, puede transcribir capturas, describir imágenes o extraer datos de documentos escaneados en un Mac sin conexión.
- Experimentación con cuantización extrema: el repo incluye curvas de KL/top-1 frente al tamaño de expertos enrutados, útil para evaluar los límites prácticos de cuantización por debajo de 4,5 bpw.
- Prototipos de flujos agénticos de largo horizonte: el contexto de 1M y el soporte de razonamiento multi-paso permiten construir agentes que mantengan estado extenso entre pasos en entornos de memoria restringida.

## Benchmarks y rendimiento

Se publican benchmarks medidos sobre el modelo BF16 (original y abliterado), no sobre los archivos cuantizados de este repo, con "thinking off":

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original | 82,45 % | 96,21 % | 72,53 % | 85,25 % | 80,41 % |
| Uncensored | 82,29 % | 95,15 % | 72,70 % | 85,12 % | 80,59 % |

Precisión de la cuantización STQ 2,25 bpw frente al modelo abliterado en BF16 (contexto 512, medido sobre WikiText-2, chat y texto held-out):

| Tier | Expertos enrutados | Mean KL | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| STQ 2.25bpw | 9,22 GB | 0,129324 | 0,158594 / 84,48 % | 0,084786 / 86,57 % | 0,144592 / 80,97 % |

También se reportan tasas de rechazo tras la abliteración: HarmBench-200 de 97,5 % a 7,5 %; "thinking refusal" de 96,7 % (29/30) a 8,3 %; Alpaca-200 de 0,5 % a 0,0 %.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 12,11 GiB en GPU para los pesos activos, más 38,15 GiB de tabla PLE transmitida por streaming; el repo ocupa 50,25 GiB en disco (tamaño de repo en Hugging Face: 54,0 GB).
- Memoria unificada recomendada: 16-24 GB en Apple Silicon (según la model card del autor).
- GPU: optimizado exclusivamente para Apple Silicon con Metal (runtime Sushi 1.9.2 o superior); no se indica soporte para GPU NVIDIA.
- No destinado a GPU consumer NVIDIA en este formato; para CUDA habría que usar el modelo base en otro formato (Transformers, vLLM, SGLang, TokenSpeed, según la model card del base).
- Despliegue: `sushi serve hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw`. Para el modelo base se listan Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput: no disponibles en la información proporcionada (el repo menciona benchmarks MTP en BENCHMARKS.md, pero no se incluyen cifras aquí).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw | 35B totales / 3B activos (+20B n-gram) | 1.000.000 | Apache-2.0 | Hugging Face, runtime Sushi (Apple Silicon) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (+20B n-gram) | 1.000.000 | Apache-2.0 | Hugging Face, transformadores/vLLM/SGLang |
| hletrd/Qwen4-35B-A3B-Uncensored (BF16) | 35B totales / 3B activos (+20B n-gram) | 1.000.000 | Apache-2.0 | Hugging Face, pesos BF16 completos |
| Qwen4-Max (propietario) | no disponible | no disponible | no disponible | Qwen Cloud (API) |

Rendimiento comparado: la versión abliterada conserva prácticamente las mismas puntuaciones que la original (diferencias de 0,16 puntos en MMLU y 1,06 en GSM8K). La cuantización STQ 2,25 bpw degrada la fidelidad respecto al BF16 abliterado con un KL medio de 0,129. No se han publicado comparativas directas con otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Sesgos: al ser una versión abliterada, se eliminan los mecanismos de rechazo, lo que implica mayor probabilidad de generar contenido sensible, ofensivo o inseguro sin filtros; no se han documentado sesgos específicos.
- Riesgo de alucinación: presente como en cualquier LLM de 35B; se acentúa con la cuantización a 2,25 bpw (KL medio de 0,129 y top-1 de 80,97 % en held-out).
- Pérdida de precisión: la cuantización agresiva por debajo de 4,5 bpw está pensada solo para entornos con memoria limitada; no se recomienda como sustituto de la versión BF16 en tareas que exijan máxima fidelidad.
- Limitación de plataforma: el formato STQ/Sushi está optimizado para Apple Silicon con Metal; no es directamente portable a vLLM, llama.cpp o NVIDIA CUDA.
- El repo requiere runtime Sushi 1.9.2 o superior; versiones anteriores no son compatibles.
- La tabla PLE de 38,15 GiB se transmite por streaming, por lo que el rendimiento dependerá del almacenamiento y del ancho de banda de memoria del equipo.
- Licencia Apache-2.0: permite uso comercial, pero al tratarse de un modelo derivado modificado se recomienda revisar las obligaciones de NOTICE y atribución al autor original (Qwen) y al autor de la modificación (hletrd).
- Los benchmarks reportados miden el model BF16, no el cuantizado; para estimar rendimiento real del artefacto publicado solo se dispone de las métricas KL/top-1.
- Idiomas soportados no disponibles; puede afectar a usos en producción multilingüe.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión BF16 abliterada: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored
- BENCHMARKS.md del repo: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw/blob/main/BENCHMARKS.md
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (API oficial de Qwen4-35B-A3B): https://www.qwencloud.com/models/qwen4-35b-a3b
