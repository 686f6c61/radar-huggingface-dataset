# hletrd/Qwen3.5-9B-Uncensored-GGUF

## Resumen

Qwen3.5-9B-Uncensored-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen3.5-9B de Alibaba, publicada por el usuario hletrd. Se trata de una variante "abliterated" (sin censura) obtenida mediante la eliminacion de una direccion por capa relacionada con el rechazo de peticiones, con 65 canales de norma alta puestos a cero en las capas 6 a 27. El resultado es un modelo que reduce drasticamente la tasa de rechazos en pruebas como HarmBench-200, pasando del 98,5% al 0,5%, mientras mantiene un rendimiento casi identico al original en benchmarks estandar.

El modelo conserva la arquitectura y los 8.953.803.264 parametros del Qwen3.5-9B original, orientado a generacion de texto conversacional en ingles. Su relevancia radica en que ofrece los beneficios del modelo base en un formato ligero y ejecutable en GPU de consumo mediante llama.cpp, pero sin las restricciones de seguridad del modelo original. El repo pesa 42,9 GB e incluye multiples niveles de cuantizacion ademas de un archivo imatrix (8,72 MB) para cuantizacion de importacion.

La licencia es Apache 2.0, lo que permite uso comercial y modificacion sin restricciones adicionales reseñables, aunque conviene revisar las implicaciones de una variante sin censura en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-9B, no disponible informacion de innovaciones) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ejemplo de uso con 8192 tokens; Q8_0 cabe en GPU de 12 GB con 32K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer derivado de Qwen/Qwen3.5-9B mediante un proceso de "abliteracion": se calcula la direccion de rechazo por capa (media de los estados activados en respuestas de rechazo) y se proyecta fuera esa direccion. El cambio concreto del autor elimina una direccion por capa con 65 canales de norma alta puestos a cero en las capas 6 a 27 (escala 0,9, 44 tensores). Los embeddings y la cabeza del modelo de lenguaje no se modifican. Es importante señalar que las cuantizaciones GGUF se generan a partir de los pesos BF16 de la variante sin censura, y el autor publica ademas el modelo completo en BF16.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si se aplico RLHF, DPO u otras tecnicas. Si se informa de un archivo imatrix (8,72 MB) destinado a mejorar la calidad de las cuantizaciones de importacion. Para el modelo modificado no hay entrenamiento adicional: la ablacion es una edicion de pesos post-entrenamiento, por lo que no hubo ajuste fino ni RLF incluido en el proceso de uncensoring.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento general y matematicas (segun benchmarks del modelo base: GSM8K 93,93%).
- Seguimiento de instrucciones (IFEval 83,36% en el original).
- Probable soporte de tool calling y agentes propio de la familia Qwen3.5, aunque la model card no lo detalla.
- Modo "thinking" mencionado en las metricas del autor (refusal con thinking off), lo que indica compatibilidad con etiquetas think.
- Inferencia local via llama.cpp, con soporte de flags como `--jinja` y `-ngl 99`.
- Cuantizaciones de 9,53 GB (Q8_0) hasta 3,92 GB (Q2_K), lo que permite despliegue en hardware muy variado.

## Casos de uso

- Atencion al cliente sin filtros de rechazo: el modelo puede gestionar conversaciones multi-turno donde el modelo original se bloquearia por politicas de seguridad, manteniendo el contexto de la conversacion (el ejemplo de uso emplea 8192 tokens).
- Generacion de codigo y asistente de programacion local: con 8,95B de parametros y menores tasas de rechazo, puede integrarse en entornos de desarrollo donde se requiere ayuda sin restricciones, usando llama.cpp y cuantizacion Q4_K_M o Q5_K_M.
- Analisis de documentos y resumen en ingles: el modelo procesa textos largos (soporte de ventanas de hasta 32K segun la nota de hardware) para extraer informacion o generar resumenes.
- Investigacion academica sobre seguridad de modelos: la ablacion documentada y los benchmarks comparativos (HarmBench-200) permiten estudiar el efecto de eliminar la censura sin reentrenar.
- Generacion creativa y escritura de ficcion: un modelo sin censura permite generar contenido que el original rechazaria, util en guiones, narrativa o experimentos linguisticos.
- Inferencia en GPU de consumo: las cuantizaciones Q4_K_M (5,68 GB) y Q8_0 (9,53 GB) permiten ejecutar el modelo en GPUs de 12 GB, facilitando prototipado y demos en portatiles o estaciones domesticas.

## Benchmarks y rendimiento

El autor publica datos de rendimiento del modelo BF16 (sin cuantizar) y de la calidad de las cuantizaciones. Los benchmarks estandar comparan el original y la variante uncensored (thinking off):

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original Qwen3.5-9B | 69,78% | 93,93% | 70,90% | 78,60% | 83,36% |
| Uncensored | 69,68% | 93,86% | 70,82% | 78,74% | 83,55% |

La tasa de rechazo (HarmBench-200) baja del 98,5% al 0,5%, mientras que en Alpaca-100 se mantiene en 1,0%. La calidad de las cuantizaciones se mide con divergencia KL y top-1 frente al BF16 original (chunks de 512 tokens):

| Quant | Tamano | WikiText-2 KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|
| Q8_0 | 9,53 GB | 0,0027 / 98,16% | 0,0014 / 98,19% |
| Q6_K | 7,36 GB | 0,0056 / 97,20% | 0,0033 / 97,22% |
| Q5_K_M | 6,49 GB | 0,0079 / 96,30% | 0,0057 / 96,58% |
| Q4_K_M | 5,68 GB | 0,0191 / 94,10% | 0,0172 / 94,21% |
| IQ4_XS | 5,26 GB | 0,0246 / 92,91% | 0,0238 / 93,25% |
| Q3_K_M | 4,68 GB | 0,0737 / 88,10% | 0,0752 / 87,94% |
| Q2_K | 3,92 GB | 0,1815 / 80,89% | 0,1973 / 80,75% |

No se han publicado resultados de benchmarks sobre los archivos GGUF concretos; las mediciones se realizaron sobre los modelos BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,92 GB (Q2_K) y 9,53 GB (Q8_0) solo para pesos; sumar overhead de contexto (32K segun el autor para Q8_0 en 12 GB).
- GPU recomendadas: RTX 3060/4070 de 12 GB o superiores para Q8_0 con contexto largo; RTX 4090, A100 o H100 para mayor margen y throughput.
- Cabe en GPU de consumo: si, desde modelos de 12 GB (Q8_0) hasta GPUs de 8 GB con cuantizaciones Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), potencialmente Ollama por compatibilidad GGUF, y servidores que consuman GGUF; no se menciona vLLM ni TGI para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-9B-Uncensored-GGUF | 8,95B | no disponible (32K en Q8_0 segun nota) | MMLU 69,7%; GSM8K 93,9%; HarmBench 0,5% | Apache 2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3.5-9B | 8,95B | no disponible | MMLU 69,8%; GSM8K 93,9%; HarmBench 98,5% | Apache 2.0 | Hugging Face (BF16) |
| hletrd/Qwen3.5-9B-Uncensored | 8,95B | no disponible | Mismos benchmarks que el GGUF | Apache 2.0 | Hugging Face (BF16) |

No se dispone de datos de otros modelos "uncensored" comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentacion; al ser un modelo sin censura, puede generar contenido ofensivo o peligroso.
- Riesgo de alucinacion: inherente al modelo base; la ablacion no lo mitiga.
- Limitaciones de contexto o idioma: solo ingles; la ventana de contexto exacta no se documenta en la ficha, aunque se cita 32K en Q8_0.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el distribuidor debe evaluar los riesgos legales y eticos de desplegar un modelo sin censura en produccion.
- Caveats importantes: las cuantizaciones Q2_K y Q3_K_M degradan notablemente la calidad (top-1 ~80% y ~88%); se recomienda Q4_K_M o superior para produccion. La model card no documenta soporte de tool calling ni de agentes de forma explicita.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-GGUF
- Modelo BF16 sin cuantizar: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Benchmark detallado (BENCHMARKS.md): https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-GGUF/blob/main/LICENSE
- Paper Qwen3.5: no disponible en la informacion proporcionada.
