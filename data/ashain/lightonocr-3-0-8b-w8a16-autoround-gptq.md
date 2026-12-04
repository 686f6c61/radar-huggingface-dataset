# Ashain/LightOnOCR-3-0.8B-W8A16-AutoRound-GPTQ

## Resumen

LightOnOCR-3-0.8B W8A16 (AutoRound, GPTQ) es una cuantizacion de pesos a 8 bits del modelo LightOnOCR-3-0.8B de LightOn, un modelo vision-lenguaje end-to-end de aproximadamente 853 millones de parametros disenado especificamente para OCR y comprension de documentos. Esta version concreta, publicada por el usuario Ashain, aplica la herramienta Intel AutoRound 0.17.0 y exporta los pesos del decodificador en formato GPTQ con cuantizacion W8A16 (pesos int8, activaciones fp16), manteniendo en bf16 el codificador visual, los embeddings y las proyecciones de atencion lineal que son sensibles a la precision.

La relevancia de este build radica en que reduce el peso en disco de 1,71 GB a 1,26 GB y la memoria de pesos en GPU de 1,63 GiB a 1,22 GiB, lo que permite ejecutar el modelo en GPUs de consumo con 6 GB de VRAM como una RTX 3050 Laptop, liberando ademas espacio para una cache KV mas grande (de 87.771 a 114.297 tokens bajo el mismo limite de memoria). El autor reporta que, sobre 13 paginas de prueba, la salida es identica caracter por caracter a la del modelo BF16 original, lo que sugiere que la perdida de calidad es practicamente nula en tareas de transcripcion.

El modelo esta pensado para transcripcion de paginas de documentos (articulos academicos, tablas, graficos, transcripciones, matematicas manuscritas) y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. No obstante, la validacion es limitada: 13 paginas no constituyen un benchmark y solo se probo el modo de transcripcion con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (codificador visual + decodificador transformer con atencion lineal hibrida, familia qwen3_5) |
| Parametros totales | 852.985.920 (852,99 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion; el ejemplo de despliegue usa `--max-model-len 8192` |
| Tipos de cuantizacion | W8A16 (pesos int8, activaciones fp16), GPTQ, group size 32, simetrico |
| Idiomas soportados | Ingles (segun metadatos); el modelo base se describe como multilingue en el paper |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `quantization_config` GPTQ), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base LightOnOCR-3-0.8B es un modelo vision-lenguaje end-to-end que combina un codificador visual (mantenido en bf16 en esta cuantizacion) con un decodificador de la familia qwen3_5. El decodificador incluye capas de atencion lineal (`linear_attn`) con proyecciones `in_proj_qkv`, `in_proj_z`, `out_proj`, `in_proj_a` e `in_proj_b`, ademas de las proyecciones estandar de atencion (`self_attn.*_proj`) y las capas MLP. Esta version cuantizada solo modifica la precision de almacenamiento de los pesos del decodificador (`mlp.*`, `self_attn.*_proj`, `linear_attn.{in_proj_qkv, in_proj_z, out_proj}`); el resto se conserva en bf16.

El proceso de cuantizacion se realizo con AutoRound 0.17.0 (exportado a GPTQ), con 200 iteraciones de ajuste por bloque y calibracion sobre `NeelNanda/pile-10k` (128 muestras de 2048 tokens, solo texto publico). El tiempo total fue de 21 minutos en una RTX 3050 Laptop. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF/DPO; la model card del build cuantizado no lo detalla y remite al paper del modelo original (arXiv:2601.14251).

## Capacidades

- Transcripcion de documentos completos a partir de la imagen de la pagina (texto, tablas, graficos, titulos).
- Comprension de documentos: articulos academicos, informes tecnicos, tablas densas, graficos de lineas, transcripciones y matematicas manuscritas.
- Modo `grounding` (localizacion de elementos en la pagina): la model card indica que deberia funcionar, pero no fue probado por el autor del build.
- Generacion conversacional de image-text-to-text mediante plantilla de chat.
- Capacidad de desactivar el modo de razonamiento mediante `enable_thinking: false` en el template de chat.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: el modelo base se describe como multilingue en el paper, pero los metadatos de este build solo declaran ingles.

## Casos de uso

- Digitalizacion masiva de archivos PDF: procesar lotes de paginas renderizadas a 400 DPI y redimensionadas a 2048 px en el lado mayor, obteniendo transcripciones con una throughput de hasta 13,9 paginas/minuto en una GPU de 6 GB, lo que permite indexar corpus documentales en hardware modesto.
- Extraccion de tablas de informes financieros o tecnicos: el modelo transcribe tablas densas y estructuradas, util para pipelines de ETL documental donde se necesita convertir tablas en texto o CSV posteriormente.
- Conversion de articulos academicos a Markdown o texto plano: al transcribir titulos, cuerpo, tablas y graficos, se puede alimentar un repositorio de conocimiento o un sistema RAG con contenido de papers.
- Procesamiento de transcripciones y actas: la model card incluye una transcripcion de audiencia entre las paginas de prueba, lo que sugiere utilidad para digitalizar documentos legales o administrativos.
- Reconocimiento de matematicas manuscritas: aunque la cobertura es limitada (una sola pagina de prueba), el modelo puede transcribir formulas y calculos manuscritos, util para digitalizar apuntes o examenes.
- Despliegue en entornos con GPU de consumo: gracias a los 1,22 GiB de pesos en memoria, se puede servir en una RTX 3050 Laptop (6 GB) o GPUs similares, ideal para prototipos, demos locales o procesamiento en el borde sin infraestructura de datacenter.
- Servicio OCR via API compatible con OpenAI: el ejemplo de la model card usa el cliente OpenAI contra un servidor vLLM, lo que permite integrarlo en aplicaciones existentes que ya consumen APIs de chat con imagenes.

## Benchmarks y rendimiento

La model card no presenta benchmarks estandar (MMLU, HumanEval, OmniDocBench, etc.). Solo reporta una comparacion directa contra el modelo BF16 original sobre 13 paginas publicas:

| Metrica | Original (BF16) | Este build (8-bit) |
|---|---|---|
| Paginas identicas al original | referencia | 13 / 13 |
| Tamano de descarga | 1,71 GB | 1,26 GB |
| Pesos en memoria GPU | 1,63 GiB | 1,22 GiB |
| Cache KV con el mismo limite de memoria | 87.771 tokens | 114.297 tokens |
| Throughput | 10,7 paginas/min | 13,9 paginas/min |

Medido en vLLM 0.34.0 con decodificacion greedy sobre una RTX 3050 Laptop (6 GB), dos paginas a la vez. El autor advierte que 13 paginas son una comprobacion de sanidad, no un benchmark, y que la comparacion es contra la salida del modelo original, no contra una transcripcion humana.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,22 GiB solo para pesos; con cache KV y overhead del runtime, el autor lo ejecuta en una GPU de 6 GB.
- GPU recomendadas: RTX 3050 Laptop (6 GB) validada por el autor; cualquier GPU consumer con 6 GB o mas (RTX 3060, 4060, 4070, etc.) deberia ser suficiente. Para mayor throughput, A100, H100 o L40S.
- Cabe en GPU consumer: si, confirmado en RTX 3050 Laptop de 6 GB.
- Opciones de despliegue: vLLM (unica opcion probada, con `--trust-remote-code`); carga con transformers no probada.
- Latencia y throughput estimados: 13,9 paginas/minuto en RTX 3050 Laptop con dos paginas concurrentes; el modelo BF16 logra 10,7 paginas/minuto en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LightOnOCR-3-0.8B W8A16 (este build) | 853 M | No disponible (ejemplo usa 8192) | W8A16 GPTQ | Apache 2.0 | Hugging Face, vLLM |
| LightOnOCR-3-0.8B (original BF16) | 853 M | No disponible | BF16 | Apache 2.0 | Hugging Face |
| Otros modelos OCR/VLM de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks ni especificaciones de modelos alternativos comparables (por ejemplo, otros OCR basados en VLM de tamano similar), por lo que la comparativa cuantitativa queda limitada al modelo base.

## Limitaciones y advertencias

- Conjunto de prueba muy pequeno: 13 paginas no constituyen un benchmark como OmniDocBench; los resultados comparan contra la salida del modelo original, no contra una transcripcion humana.
- Cobertura de escritura manual muy limitada: solo una pagina de prueba es manuscrita; revisar la salida cuando los valores manuscritos sean criticos.
- Solo se probo el modo de transcripcion (imagen de pagina sin prompt de texto); el modo `grounding` deberia funcionar pero no esta validado.
- Solo se probo con vLLM; la carga con transformers no esta testeada.
- Hereda todas las limitaciones del modelo original LightOnOCR-3-0.8B.
- Idioma: los metadatos declaran solo ingles, aunque el paper del modelo base lo describe como multilingue; verificar el rendimiento en otros idiomas antes de usarlo en produccion.
- Riesgo de alucinacion: no se reporta explicitamente, pero es inherente a los modelos generativos; en OCR puede manifestarse como texto inventado en regiones ilegibles.
- Sesgos conocidos: no disponibles en la informacion.
- Licencia Apache 2.0 permite uso comercial, pero el autor del build no esta afiliado ni respaldado por LightOn; citar el trabajo original segun el BibTeX de la model card.
- El ejemplo de despliegue requiere `--trust-remote-code`, lo que implica ejecutar codigo del repositorio; revisar antes en entornos sensibles.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/Ashain/LightOnOCR-3-0.8B-W8A16-AutoRound-GPTQ
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-0.8B
- Paper del modelo original: https://arxiv.org/abs/2601.14251
- Intel AutoRound: https://github.com/intel/auto-round
- Dataset de calibracion: https://huggingface.co/datasets/NeelNanda/pile-10k
