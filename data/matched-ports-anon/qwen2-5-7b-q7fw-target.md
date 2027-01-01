# matched-ports-anon/Qwen2.5-7B-q7fw-target

## Resumen

Qwen2.5-7B-q7fw-target es un checkpoint de referencia publicado por el equipo anonimo `matched-ports-anon` para el benchmark del articulo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (en revision). No es un modelo pensado para uso general: es el objetivo no afinado de dicho benchmark, obtenido aplicando preentrenamiento continuado sobre FineWeb a Qwen/Qwen2.5-7B (commit `d1497293`). El resultado es un modelo de 7.615.616.512 parametros en bfloat16 con arquitectura Qwen2 transformer y ventana de contexto de 32.768 tokens (caracteristica heredada de Qwen2.5-7B).

Su relevancia es metodologica: permite comparar diferencias de pesos entre ejecuciones emparejadas y puntuar metodos de portabilidad de ajuste de instrucciones entre modelos relacionados. Se distribuye bajo Apache 2.0, en safetensors fragmentados (15,2 GB) y sin datos de instruccion ni de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (Qwen2.5-7B base) |
| Parametros totales | 7.615.616.512 (7,6 B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-7B; no se indica configuracion distinta en la model card) |
| Tipos de cuantizacion | Pesos publicados en bfloat16; no se publican cuantizaciones GGUF/AWQ/GPTQ |
| Idiomas soportados | Ingles mayoritario (FineWeb); calidad en otros idiomas no medida |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors fragmentados, config.json, generation_config.json, tokenizer, chat_template.jinja, SHA256SUMS |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B (commit `d149729398750b98c0af14eb82c78cfe92750796`) y se somete a preentrenamiento continuado con prediccion de siguiente token sobre texto crudo de FineWeb (HuggingFaceFW/fineweb). El entrenamiento consiste en 1.000 pasos de optimizador con 32.000 tokens por paso (aproximadamente 33 millones de tokens), secuencias empaquetadas a 1.024 tokens, tasa de aprendizaje 2e-5, pesos en float32 con autocast en bfloat16 y semilla 0. No se emplean datos de instruccion ni RLHF/DPO.

Esta version corresponde al paso final (1.000) del preentrenamiento continuado. La referencia afinada posterior (`matched-ports-anon/Qwen2.5-7B-q7fw-TN-100k`) aplica la receta de ajuste de instrucciones del benchmark. Los pesos publicados son una copia en bfloat16 mediante redondeo a par mas cercano de los pesos de entrenamiento en float32 (no se liberan los originales). El identificador de objetivo del benchmark es `q7fw` (FineWeb, texto web) y su modelo donante es `matched-ports-anon/Qwen2.5-7B-donor-B-100k` (receta del benchmark, semilla 0).

## Capacidades

- Generacion de texto autoregresiva (next-token prediction) sobre texto crudo.
- Continuacion de texto y modelado de lenguaje; no hay ajuste de instrucciones ni de chat.
- Plantilla de chat incluida (`chat_template.jinja`), pero su uso responde al protocolo del benchmark, no a una capacidad entrenada.
- Multilingue limitado: el dataset de entrenamiento es mayoritariamente ingles.
- No dispone de tool calling, razonamiento multi-paso entrenado, modo de pensamiento ni vision.
- Evaluacion reportada: IFEval (prompt-level strict, 541 prompts, greedy, seed 0, `reference/a40_cut`) 30,9 %.

## Casos de uso

- Puntuacion de metodos de portabilidad de ajuste: uso previsto como referencia no afinada (objetivo T) al evaluar metodos que transfieren vectores de chat entre modelos relacionados, empleando los scorers del benchmark.
- Analisis de diferencias de pesos: comparacion directa entre Qwen2.5-7B original, este checkpoint y las referencias/donantes emparejadas para medir el efecto de 1.000 pasos de preentrenamiento continuado.
- Calibracion de recetas de preentrenamiento continuado: punto de comparacion reproducible (semilla 0, hiperparametros fijados) frente a otras ejecuciones del mismo benchmark.
- Estudios de sensibilidad a la precision: al ser una copia bfloat16 de pesos float32, sirve para analizar el impacto del redondeo en las metricas del benchmark.
- Validacion de pipelines de evaluacion: modelo compatible con transformers 5.x (config con `rope_parameters` y `dtype`) y con vLLM, apropiado para probar protocolos de puntuacion en lm-evaluation-harness 0.4.13.
- Investigacion academica en transferencia de ajuste: experimento controlado sobre 36 modelos con preentrenamiento continuado comparable.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| IFEval (prompt-level strict) | 30,9 % | 541 prompts, greedy, respuestas cortadas, seed 0, `reference/a40_cut`, bfloat16, vLLM 0.31.0 |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otros. El autor solo reporta la perdida sobre texto propio del dominio medida por el propio benchmark, sin cifra publicada en la model card.

## Requisitos de hardware

- Inferencia en bfloat16: aproximadamente 15,2 GB de pesos; con KV cache y overhead se recomienda al menos 24 GB de VRAM para secuencias largas.
- En consumer GPU: cabe en una RTX 4090 (24 GB) en bfloat16 con cuantizacion/limite de contexto; en cuantizacion de 8 bits (no publicada, derivada por el usuario) cabria en GPUs de 16 GB; en 4 bits, en GPUs de 8-12 GB, con perdida de calidad no evaluada.
- GPUs recomendadas: A100 40/80 GB, H100 80 GB o L40S para bfloat16 sin restricciones de contexto; RTX 4090 para contexto moderado.
- Despliegue: transformers 5.x (el config usa `rope_parameters` y `dtype`) o vLLM; tambien compatible con text-generation-inference segun las etiquetas del repositorio. El benchmark evaluo con vLLM 0.31.0 y lm-evaluation-harness 0.4.13, decodificacion greedy en bfloat16.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-q7fw-target | 7,6 B | 32.768 | Base preentrenado + 1.000 pasos continuados en FineWeb | Apache 2.0 | Hugging Face (matched-ports-anon) |
| Qwen2.5-7B-q7fw-TN-100k | 7,6 B | 32.768 | Mismo modelo con receta de ajuste de instrucciones del benchmark | Apache 2.0 | Hugging Face (matched-ports-anon) |
| Qwen/Qwen2.5-7B | 7,6 B | 32.768 | Base original de Qwen, sin afinado | Apache 2.0 | Hugging Face (Qwen) |
| matched-ports-anon/Qwen2.5-7B-donor-B-100k | 7,6 B | 32.768 | Base entrenado con la receta del benchmark (semilla 0) | Apache 2.0 | Hugging Face (matched-ports-anon) |

El rendimiento comparativo de estos cuatro artefactos solo se mide en el benchmark de referencia (IFEval: 30,9 % para este checkpoint como referencia no afinada); no hay resultados de MMLU/HumanEval publicados en la informacion disponible.

## Limitaciones y advertencias

- No es un asistente: no tiene ajuste de instrucciones ni de seguridad, y puede generar texto falso, danoso u ofensivo.
- Uso fuera de alcance: productos, medicina, legal o finanzas; cualquier uso prohibido por la licencia o por los terminos de uso aceptable del modelo base.
- Entrenamiento con una sola ejecucion (semilla 0); calidad en su dominio medida unicamente con la perdida de texto propio del benchmark.
- Datos mayoritariamente en ingles; no se ha medido la calidad en otros idiomas o dominios.
- Plantilla de chat presente pero no entrenada: su uso es solo el protocolo del benchmark.
- Copia bfloat16 sin liberar los pesos float32: diferencias con el modelo original al nivel de redondeo bfloat16.
- Sesgos y alucinaciones no evaluados; no se realizo evaluacion de seguridad.
- Licencia Apache 2.0, coherente con Qwen/Qwen2.5-7B; el texto de preentrenamiento (FineWeb) es ODC-BY 1.0 y no se redistribuye.

## Enlaces

- Hugging Face: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-q7fw-target
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Referencia afinada: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-q7fw-TN-100k
- Donante: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-donor-B-100k
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
