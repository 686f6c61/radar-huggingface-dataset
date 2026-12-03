# hstolte/Qwen3.8-Flash-Next-HTR

## Resumen

Qwen3.8-Flash-Next-HTR es una cuantización del modelo Qwen3.8-Flash-Next (desarrollado por el equipo Qwen de Alibaba) publicada por el usuario hstolte bajo el esquema propietario Halo Trellis (HTR). No se trata de un modelo entrenado desde cero, sino de una conversión de pesos orientada específicamente a hardware AMD Strix Halo / Radeon 8060S (arquitectura `gfx1151`, RDNA 3.5), acompañada de un runtime de inferencia propio (vLLM HTR) que implementa kernels y gestión de memoria adaptados a esa APU.

El modelo base cuenta con 53.986.623.187 parámetros (aproximadamente 54 mil millones) según los metadatos de safetensors, y el repositorio ocupa 182,1 GB. La relevancia de esta ficha radica en que documenta un caso poco habitual: una cuantización de precisión mixta con runtime cerrado, pensada para ejecutar un modelo de gran tamaño en una APU de memoria unificada de 128 GB, con decodificación especulativa (MTP-3) y caché KV INT8 por token y cabeza.

La model card reporta métricas muy concretas de rendimiento end-to-end sobre Strix Halo (prefill de 1.080–1.121 tok/s, decode de 51–66 tok/s según contexto, y ganancias de hasta +30,6% en decodificación a 107K de contexto con la versión v0.3.0 del runtime). Estos datos provienen exclusivamente del autor y no han sido replicados de forma independiente en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-Flash-Next); cuantizacion Halo Trellis (HTR) con runtime vLLM HTR |
| Parametros totales | 53.986.623.187 (~54B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; las pruebas del autor cubren hasta 107K tokens y mencionan configuracion "1M KV8" |
| Tipos de cuantizacion | Halo Trellis (HTR); variantes Htr5Core (recomendada) y Bf16Core (referencia en BF16); KV cache `int8_per_token_head` |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `license: other` en Hugging Face) |
| Formato de pesos | safetensors (repo de 182,1 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer autoregresivo del que no se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Lo que si documenta la model card es la intervencion del autor: una cuantizacion Halo Trellis generada con el toolkit HTR (que incluye calibracion Multi-Scale BF16 Self-Gen con las tecnicas `MaCa`, `softp_sq_blend` y `CurveTQ`), disenada para preservar la calidad del checkpoint original reduciendo el peso en memoria.

La innovacion tecnica principal no esta en los pesos sino en el runtime. vLLM HTR v0.3.0 incorpora una reescritura de kernels y gestion de memoria para RDNA 3.5 (`gfx1151`), con decodificacion especulativa MTP-3, cache KV INT8 por token y cabeza, `--max-num-batched-tokens 4096`, cliente `AsyncInprocClient` de proceso unico y optimizaciones de arranque en frio (de 388,2 s a 167,3 s en v0.2.7). El modelo se distribuye con una variante de referencia en BF16 (Bf16Core) para investigacion.

## Capacidades

- Generacion de texto conversacional y continuacion de texto (pipeline `text-generation`).
- Razonamiento multi-turno con ventanas de contexto largas: el autor valida Needle-in-a-Haystack de 20K a 107K tokens con 4/4 aciertos.
- Decodificacion especulativa mediante drafter MTP-3 integrado en el runtime, que acelera la generacion sin cambiar los pesos.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas no esta cumplimentado en Hugging Face.
- Vision, audio o modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local con contexto largo: desplegado sobre una APU Strix Halo de 128 GB, el modelo puede mantener conversaciones multi-turno con decenas de miles de tokens de historial, apoyandose en la cache KV INT8 y en las pruebas de recuperacion a 107K tokens reportadas por el autor.
- Analisis de documentos extensos en el borde: resumen y extraccion de informacion de contratos, informes o expedientes que superen los 50K tokens, aprovechando el prefill de aproximadamente 1.100 tok/s medido en esa franja de contexto.
- Prototipado de agentes sobre hardware de consumo: al ejecutarse en una APU con memoria unificada en lugar de GPUs discretas de datacenter, permite iterar en local sobre flujos de razonamiento sin coste de nube, aunque el soporte de tool calling no esta documentado.
- Investigacion en cuantizacion: la variante Bf16Core sirve como referencia para comparar la fidelidad de Halo Trellis frente al checkpoint en BF16, util para equipos que estudian tecnicas de compresion.
- Servicio de inferencia de un solo nodo: con vLLM HTR y `c=4` el autor reporta 106,95 tok/s agregados en decodificacion sobre secuencias de 6,2K, adecuado para pequenos equipos internos.
- Evaluacion de hardware AMD RDNA 3.5: el modelo y su runtime constituyen un banco de pruebas reproducible para medir rendimiento de kernels en `gfx1151` antes de invertir en infraestructura.

## Benchmarks y rendimiento

Los unicos datos disponibles son mediciones end-to-end del autor sobre AMD Strix Halo (`gfx1151`, 128 GB), variante Htr5Core, `1M KV8 + MTP-3 + mbt=4096`, `AITER=0`. No son benchmarks academicos (MMLU, HumanEval, GSM8K) y no se comparan con otros modelos.

| Metrica | Baseline | v0.3.0 (Wave 1-9) | Delta |
|---|---:|---:|---:|
| Memoria GTT (idle / post-107K) | 84,98 GiB | 82,72 / 82,41 GiB | -2,27 / -2,57 GiB |
| Prefill (20K / 52K / 107K) | 992-1.062 tok/s | 1.080-1.121 tok/s | +8,1% a +13,0% |
| Decode c=1 Greedy | 48,69 tok/s | 51,12 tok/s | +5,0% |
| Decode c=1 @ 20K | 63,20 tok/s | 66,48 tok/s | +5,2% |
| Decode c=1 @ 52K | 50,08 tok/s | 60,37 tok/s | +20,5% |
| Decode c=1 @ 107K | 47,49 tok/s | 62,00 tok/s | +30,6% |
| Multi-seq c=4 (c=4 x 6,2K) | no disponible | 106,95 sum_dc / 92,62 agg_wall tok/s | -8,0% wall |
| Needle-in-a-Haystack (20K-107K) | no disponible | 4/4 PASS | Verificado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: AMD Strix Halo / Radeon 8060S con arquitectura `gfx1151` (RDNA 3.5) y 128 GB de memoria unificada. El autor reporta un consumo de GTT de 82,41-82,72 GiB en idle y tras 107K de contexto.
- VRAM estimada: no aplica en el sentido convencional; al usar memoria unificada, el modelo reside en GTT. El repo completo pesa 182,1 GB, por lo que es imprescindible descargar solo una variante (Htr5Core o Bf16Core), no el repositorio entero.
- GPUs recomendadas: exclusivamente la familia Strix Halo (`gfx1151`) segun el autor. No hay soporte documentado para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en el sentido de que Strix Halo es una APU de consumo profesional; no se documenta compatibilidad con GPUs discretas de consumo.
- Opciones de despliegue: imagen de contenedor `ghcr.io/hawgauto/vllm-htr:v0.3.0` (digest `sha256:ab797be6...`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 1.080-1.121 tok/s a 20K-107K; decode de 51,12 tok/s greedy y hasta 66,48 tok/s a 20K; 106,95 tok/s agregados con `c=4`. Arranque en frio de 167,3 s (v0.2.7).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-HTR (este) | ~54B | no disponible (probado a 107K) | qwen-community-1.0 | Hugging Face + runtime HTR | Cuantizacion para `gfx1151` |
| Qwen/Qwen3.8-Flash-Next (base) | ~54B (segun este repo) | no disponible | qwen-community-1.0 | Hugging Face | Pesos originales sin cuantizar |
| ERNIE-5.5-Flash-Preview-HTR v3 | 280B MoE | no disponible | no disponible | Hugging Face + runtime HTR | Mismo autor y runtime; 101,87 GiB en BF16 |
| Bf16Core (variante del mismo repo) | ~54B | no disponible | qwen-community-1.0 | Hugging Face | Referencia BF16 para investigacion |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware extremadamente especifica: el modelo esta construido para `gfx1151` (Strix Halo) y su runtime no documenta soporte para otras GPUs.
- Runtime propietario y no estandar: vLLM HTR es un fork con imagen de contenedor fijada por digest; no se garantiza compatibilidad con vLLM upstream, llama.cpp ni Ollama.
- Licencia `qwen-community-1.0` etiquetada como `other`: es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial; la informacion disponible no detalla restricciones concretas.
- Idiomas soportados no declarados: no se puede asumir calidad multilingue sin evaluacion propia.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones de fidelidad publicadas para esta cuantizacion.
- Sesgos: no documentados en la informacion disponible.
- Benchmarks no verificados de forma independiente: todas las cifras de rendimiento provienen del autor y de una unica configuracion de hardware.
- La cuantizacion Halo Trellis puede degradar la calidad respecto al checkpoint BF16; el autor ofrece Bf16Core como referencia, pero no publica una comparacion de calidad.
- El repositorio completo ocupa 182,1 GB y contiene varias variantes; descargar el repo entero es innecesario y costoso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hstolte/Qwen3.8-Flash-Next-HTR
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Runtime vLLM HTR v0.3.0: https://github.com/HawgAuto/vllm-htr/releases/tag/htr-v0.3.0
- Toolkit HTR v0.3.0: https://github.com/HawgAuto/HTR/releases/tag/v0.3.0
- Notas de version v0.2.13: https://github.com/HawgAuto/vllm-htr/releases/tag/v0.2.13
- Notas de version v0.2.9: https://github.com/HawgAuto/vllm-htr/releases/tag/v0.2.9
- Modelo hermano ERNIE-5.5-Flash-Preview-HTR: https://huggingface.co/hstolte/ERNIE-5.5-Flash-Preview-HTR
- Paper referenciado en los tags (arXiv:2406.11235): https://arxiv.org/abs/2406.11235
