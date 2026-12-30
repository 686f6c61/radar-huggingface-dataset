# ggufvault/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-9B-DomainMix-16in1-GGUF es la version cuantizada en formato GGUF del checkpoint inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1, publicada por ggufvault el 27 de diciembre de 2026. El modelo base es un merge de dominio de 16 expertos sobre Qwen3.5-9B, con 9.197.093.888 parametros y arquitectura Qwen3_5ForConditionalGeneration, orientado a tareas de imagen-texto (image-text-to-text) con vision y OCR.

La relevancia de este repositorio es practica: ofrece archivos cuantizados estaticos (Q6_K, Q5_K_M, Q4_K_M) y un proyector multimodal mmproj listos para ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de GPU de datacenter. Segun las cifras del autor del modelo base, el merge mejora de forma marcada sobre Qwen3.5-9B en GSM8K (+25,63), MMLU (+17,40) y MATH-500 (+29,80), lo que lo situa como una alternativa ligera para razonamiento, matematicas y analisis de documentos visuales en equipos de consumo.

La cuantizacion se calibro con un corpus especifico de vision multimodal (VLM OCR/GUI/Chart Probes combinado con Bartowski v5 y OpenHermes-2.5), lo que la orienta a tareas de OCR con layout, analisis de graficas y grounding de coordenadas. La licencia Apache 2.0 y el soporte declarado de ingles, chino y multilingue facilitan su evaluacion y uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, text + vision) |
| Parametros totales | 9.197.093.888 (9,65B segun la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona una prueba de 16K Thinking en MATH-500) |
| Tipos de cuantizacion | GGUF estaticos: Q6_K, Q5_K_M, Q4_K_M; variantes iQuants (IQ4_NL, IQ4_XS, IQ3_M) en repo aparte |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (+ mmproj para vision) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion GGUF generada con llama.cpp a partir de inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1, que a su vez deriva de Qwen/Qwen3.5-9B. Se trata de un modelo multimodal de generacion condicionada por texto e imagen, con un proyector visual (mmproj) y plantilla de chat ChatML "thinking-ready" de 7.756 caracteres embebida en `tokenizer.chat_template` (compatible con `--jinja`). Los tokens de parada/EOS son `<|im_end|>` y `<|im_start|>`; no se han publicado detalles especificos del proceso de merger de los 16 expertos ni de la composicion del dataset de entrenamiento.

La calibracion de la cuantizacion se realizo con el corpus `vlm_multimodal` (VLM Vision / OCR / GUI Calibration Mix), compuesto por VLM OCR/GUI/Chart Probes, Bartowski v5 y teknium/OpenHermes-2.5. El objetivo declarado es preservar la calidad en prompts de OCR con layout, analisis de graficas, grounding de coordenadas y dialogo multimodal. No se documentan detalles de RLHF, DPO ni de decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento conversacional en ingles, chino y otros idiomas (multilingual).
- Comprension de imagen: pipeline image-text-to-text con texto e imagen en la misma conversacion.
- OCR con deteccion de layout y extraccion de texto de documentos.
- Analisis de graficas y tablas.
- Grounding de coordenadas y tareas de interfaz grafica (GUI / screenshot understanding).
- Razonamiento matematico y de codigo con modo "thinking" (etiquetas think en la plantilla de chat).
- Soporte de tool calling / function calling mediante bloque `<tool_call>` en la plantilla.
- Integracion con `transformers`, llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Endpoints compatibles (tag `endpoints_compatible`).

## Casos de uso

- Digitalizacion de facturas y albaranes: el modelo puede recibir una imagen de documento y devolver los campos estructurados; la calibracion en OCR/layout y OCR-Bench (50,40 sobre 49,62 del base) lo hace adecuado para extraccion documental local.
- Atencion al cliente multimodal: permite al usuario adjuntar una captura de pantalla de un error y obtener diagnostico en la misma conversacion multi-turno, con la plantilla ChatML y el proyector visual ya preparados.
- Automatizacion de escritorio y agentes GUI: el modelo ofrece grounding de coordenadas (ScreenSpot-Pro 46,87 frente a 41,75 del base) para localizar elementos de interfaz y emitir acciones mediante `tool_call`.
- Analisis de graficas e informes: interpreta imagenes con graficas y produce resumenes o tablas (por ejemplo, extraer series de tiempo de un grafico) con la calibracion `Chart Probes`.
- Asistencia en matematica y razonamiento paso a paso: activando el modo thinking (etiquetas think) el modelo alcanza 95,38 en GSM8K y 81,00 en MATH-500 segun las cifras del base, util como tutor en entornos sin conexion.
- Revision de codigo con razonamiento visual: combina capturas de errores, diagramas de arquitectura o fragmentos de documentacion tecnica con generacion de codigo (LiveCodeBench 38,29 frente a 26,86 del base).
- Despliegue local en portatiles y estaciones de trabajo: al estar cuantizado en Q4_K_M/Q5_K_M/Q6_K y caber en GPUs consumer con llama.cpp u Ollama, permite prototipos privados sin enviar datos a terceros.

## Benchmarks y rendimiento

Las cifras siguientes provienen del autor del modelo base (inclusionAI) y son referencia pre-cuantizacion; no hay datos de benchmarks publicados para los GGUF cuantizados de este repositorio.

| Categoria | Benchmark | Base | UniMerge | Delta |
|---|---|---:|---:|---:|
| Vision general | MMStar | 67,53 | 70,53 | +3,00 |
| Vision general | MMMU | 57,78 | 60,33 | +2,55 |
| Razonamiento | BBH | 52,44 | 53,78 | +1,34 |
| Vision general | MMBench-EN | 89,90 | 90,60 | +0,70 |
| Multilingue | C-Eval | 77,27 | 77,86 | +0,59 |
| LLM General | GSM8K | 69,75 | 95,38 | +25,63 |
| LLM General | MMLU | 67,23 | 84,63 | +17,40 |
| LLM Vertical | AfriMMLU | 41,80 | 50,00 | +8,20 |
| LLM Vertical | FLORES-200 | 60,55 | 62,13 | +1,58 |
| MLLM General | Jev-Decisions | 55,40 | 66,50 | +11,10 |
| MLLM General | HR-Bench-4K | 72,62 | 78,63 | +6,01 |
| MLLM General | ScreenSpot-Pro | 41,75 | 46,87 | +5,12 |
| MLLM General | ZoomBench | 48,70 | 51,66 | +2,96 |
| MLLM General | olmOCR-Bench | 49,62 | 50,40 | +0,78 |
| MLLM Vertical | EmbSpatial | 70,40 | 81,60 | +11,20 |
| MLLM Vertical | Chinese-EcomQA | 74,57 | 77,46 | +2,89 |
| MLLM Vertical | PathVQA | 36,90 | 37,30 | +0,40 |
| 16K Thinking | MATH-500 | 51,20 | 81,00 | +29,80 |
| 16K Thinking | LiveCodeBench | 26,86 | 38,29 | +11,43 |
| Media Common-8 (5 benchmarks) | - | 68,98 | 70,62 | +1,64 |
| Media Specialist (14 benchmarks) | - | 54,81 | 64,42 | +9,61 |

## Requisitos de hardware

- VRAM orientativa de inferencia (9,2B parametros, pesos + proyector visual): ~5,5 GB en Q4_K_M, ~6,8 GB en Q5_K_M y ~8,0 GB en Q6_K, sin contar la cache KV ni los tensores de vision; con contexto largo puede sumar 1-2 GB adicionales.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090 (24 GB) para Q5_K_M/Q6_K con contexto amplio; A100/H100 o L40S para despliegues multi-usuario o contextos de 16K o superiores.
- GPU consumer: cabe con holgura en RTX 4070 Ti/4080 y en GPUs de 8-12 GB con Q4_K_M; el proyector visual y la cache KV requieren margen adicional.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; en servidor se puede usar `transformers` con el modelo base. Para el modelo multimodal en llama.cpp es necesario cargar el `mmproj` junto al GGUF.
- Latencia y throughput: no disponibles (no hay mediciones publicadas para estas cuantizaciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Uni-Merge-Qwen3.5-9B-DomainMix-16in1-GGUF | 9,20B (9,65B) | no disponible | Apache 2.0 | Quantizacion GGUF multimodal con mmproj, Q4_K_M/Q5_K_M/Q6_K |
| inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 | 9,20B (9,65B) | no disponible | Apache 2.0 | Checkpoint original sin cuantizar, pesos base |
| Qwen/Qwen3.5-9B | 9,2B aprox. | no disponible | Apache 2.0 | Modelo base de Qwen; sirve de referencia para los deltas de benchmark |
| ggufvault/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-i1-GGUF | 9,20B (9,65B) | no disponible | Apache 2.0 | Variante iQuants (IQ4_NL, IQ4_XS, IQ3_M) del mismo merge |

No hay benchmarks publicados para los archivos GGUF, ni datos de contexto y de rendimiento de alternativas, que permitan una comparativa cuantitativa directa entre cuantizaciones.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks sobre los GGUF cuantizados; los deltas presentados corresponden al modelo base sin cuantizar.
- Riesgo de alucinacion en OCR y grounding de coordenadas cuando la imagen tiene baja resolucion, texto muy pequeno o graficas densas (ZmBench y olmOCR-Bench mejoran poco respecto al base).
- El soporte de idiomas se declara como en, zh y multilingual, pero no hay evaluacion especifica en castellano; las tareas multilingues como FLORES-200 mejoran solo +1,58 puntos.
- La longitud de contexto no aparece en la informacion disponible; no asumir ventanas de 32K o mayores sin verificacion.
- El proceso de merge de 16 expertos no esta documentado en detalle; posible olvido de capacidades del modelo base no capturado por los benchmarks.
- En llama.cpp/Ollama la parte de vision depende de cargar correctamente el `mmproj`; sin el, solo hay text-only.
- La licencia Apache 2.0 permite uso comercial, pero puede haber condiciones heredadas del modelo base de inclusionAI que conviene revisar antes de produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante iQuants: https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
