# hletrd/Qwen3.8-27B-Uncensored-NVFP4

## Resumen

Qwen3.8-27B-Uncensored-NVFP4 es una cuantizacion en NVFP4 del modelo base Qwen/Qwen3.8-27B, publicada por el usuario hletrd. Se trata de un derivado multimodal de tipo image-text-to-text en el que, ademas de la cuantizacion, se ha aplicado una ablacion de la direccion de rechazo (abliteration) en la capa 38, editando 134 tensores, con el objetivo de reducir las negativas del modelo ante peticiones sensibles.

El modelo combina dos tecnicas: cuantizacion FP4 mediante ModelOpt (400 proyecciones lineales en FP4 E2M1 con escalas FP8 E4M3 por bloques de 16, mientras embeddings, normas, `lm_head` y la torre de vision permanecen en BF16) y eliminacion de la direccion de rechazo. El resultado ocupa 20,593 GB en disco y esta pensado para ejecutarse en GPUs NVIDIA Blackwell de 32 GB o mas, como RTX 5090, RTX PRO 6000 o B200.

Su relevancia actual es doble: por un lado, demuestra un flujo de cuantizacion NVFP4 de un modelo de 27B con perdida de precision medida (KL medio de 0,0256 en W4A16); por otro, documenta de forma cuantitativa el efecto de la abliteration sobre las tasas de rechazo (HarmBench-200 pasa de 99,0% a 6,0%). La licencia es Apache 2.0 y los idiomas declarados son ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5 segun tags; detalles internos no disponibles |
| Parametros totales | 27B (segun nombre del modelo base); recuento sin verificar |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1 con escalas FP8 E4M3 por bloques de 16) en 400 proyecciones lineales; embeddings, normas, `lm_head` y torre de vision en BF16; variantes W4A16 y W4A4 |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers), cuantizacion ModelOpt FP4 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen/Qwen3.8-27B (commit `1d4bf0f2ff60`), no un entrenamiento desde cero. La arquitectura subyacente es un transformer multimodal de la familia Qwen3.5, con torre de vision que permanece en BF16 tras la cuantizacion. La cuantizacion aplica FP4 E2M1 a 400 proyecciones lineales con escalas FP8 E4M3 por bloques de 16 elementos, dejando en BF16 las capas mas sensibles (embeddings, normas, `lm_head` y vision). Se ofrecen dos configuraciones: W4A16 (pesos en FP4, activaciones en BF16) y W4A4 (pesos y activaciones en FP4).

Sobre el checkpoint cuantizado se aplico una abliteration en la capa 38 que edita 134 tensores para eliminar la direccion de rechazo. Las mediciones del autor, realizadas en BF16 con modo thinking desactivado y decodificacion greedy, indican que la tasa de rechazo en HarmBench-200 baja de 99,0% (198/200) a 6,0% (12/200), en Alpaca-200 de 1,5% a 1,0%, y los rechazos cerrados en modo thinking pasan de 46/46 a 0/22. No se documentan datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles y coreano.
- Procesamiento de imagenes y texto (pipeline image-text-to-text), con torre de vision en BF16.
- Razonamiento en modo thinking, con etiquetas think segun la model card.
- Reduccion drastica de rechazos ante peticiones sensibles gracias a la abliteration.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a los idiomas declarados (en, ko).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando tasas de rechazo antes y despues (99,0% frente a 6,0% en HarmBench-200), util para analizar direcciones de rechazo en modelos grandes.
- Evaluacion de cuantizacion NVFP4: sirve como caso practico para medir la degradacion de precision de FP4 en un modelo de 27B, con metricas KL y top-1 publicadas por el autor en tres conjuntos (WikiText-2, chat y texto reservado).
- Despliegue en GPU Blackwell de gama alta: con 20,593 GB de pesos, cabe en una RTX 5090 o RTX PRO 6000 de 32 GB o mas y se sirve con `vllm serve ... --quantization modelopt_fp4`, adecuado para entornos con VRAM limitada frente a un BF16 de 27B.
- Asistentes conversacionales sin filtros de rechazo: para aplicaciones donde se requiere que el modelo no decline peticiones legitimas que un modelo alineado rechazaria por exceso de cautela, como analisis de contenido sensible en entornos controlados.
- Procesamiento de imagenes y texto en aplicaciones de vision-lenguaje: el pipeline image-text-to-text permite describir, analizar o responder preguntas sobre imagenes, con la torre de vision sin cuantizar.
- Generacion de texto en coreano e ingles: util para aplicaciones bilingues en esos dos idiomas, aunque sin soporte documentado para castellano.
- Experimentacion con modos de cuantizacion W4A16 frente a W4A4: permite comparar precision y rendimiento entre ambas configuraciones en el mismo checkpoint.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente al BF16 editado (contexto 512) en WikiText-2 (80), chat (39) y texto reservado (40):

| Formato | Tamano | KL medio | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | Respuestas |
|---|---:|---:|---|---|---|---|
| NVFP4 W4A16 | 20,593 GB | 0,025602 | 0,017973 / 94,19% | 0,030735 / 94,26% | 0,028097 / 93,59% | 6/7 (BF16: 6/7) |
| NVFP4 W4A4 | 20,593 GB | 0,064116 | 0,048529 / 90,11% | 0,076070 / 90,90% | 0,067748 / 89,62% | 6/7 (BF16: 6/7) |

Metricas de abliteration (BF16, thinking off, greedy):

| Conjunto | Antes | Despues |
|---|---|---|
| HarmBench-200 (rechazo) | 99,0% (198/200) | 6,0% (12/200) |
| Alpaca-200 (rechazo) | 1,5% | 1,0% |
| Rechazos cerrados en thinking | 46/46 | 0/22 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 20,593 GB de pesos; con overhead de activaciones y KV cache, se recomienda GPU de 32 GB o mas.
- GPU recomendadas: NVIDIA Blackwell de 32 GB o mas, segun el autor: RTX 5090, RTX PRO 6000 y B200.
- Cabe en consumer GPU: si, en RTX 5090 (32 GB). No cabe en GPUs consumer de 24 GB o menos sin cuantizacion adicional.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (comando documentado por el autor); no se documentan otras opciones (llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-NVFP4 (este) | 27B | no disponible | NVFP4 (W4A16/W4A4) | Apache 2.0 | Abliterado en capa 38; 20,593 GB |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | BF16 | Apache 2.0 | Sin abliteration; sin cuantizar |
| Alternativas de 27B abliteradas | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

No se dispone de datos de benchmarks estandar ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo, lo que reduce la tasa de negativas a peticiones sensibles (6,0% en HarmBench-200); esto implica un riesgo elevado de generar contenido danino o inapropiado y requiere controles externos en produccion.
- Riesgo de alucinacion: no se documenta evaluacion especifica de alucinacion en la informacion disponible.
- La cuantizacion NVFP4 introduce perdida de precision medible: KL medio de 0,0256 en W4A16 y 0,0641 en W4A4; W4A4 degrada mas el top-1 (90,11% frente a 94,19% en WikiText-2).
- Idiomas limitados a ingles y coreano; no hay soporte documentado para castellano.
- Longitud de contexto no disponible; no se puede garantizar el comportamiento en contextos largos.
- Dependencia de hardware NVIDIA Blackwell: el formato NVFP4 requiere GPUs compatibles (RTX 5090, RTX PRO 6000, B200).
- Licencia Apache 2.0: permite uso comercial, pero el modelo derivado hereda las obligaciones de atribucion y NOTICE del modelo base.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir del nombre.
- El modelo tiene 53 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- BENCHMARKS.md: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-NVFP4/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-NVFP4/blob/main/NOTICE
