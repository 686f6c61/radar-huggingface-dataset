# Gavin-chen/Qwen3.5-9B-Q3_8-Q2_8-GGUF

## Resumen
Qwen3.5-9B-Q3_8-Q2_8-GGUF es un conjunto de checkpoints GGUF pre-cuantizados de Qwen3.5-9B, un modelo de lenguaje de 8.953.803.264 parametros (aproximadamente 9.000 millones) publicado por el usuario Gavin-chen. No es un modelo nuevo, sino una requantizacion del checkpoint Qwen3.5-9B-Q4_K_S.gguf de Unsloth, realizada con una familia propietaria de cuantizacion asimetrica de microbloques denominada Q3_8, Q3_16, Q2_8 y Q2_16 (QK = 256, 2x SoA, alineacion de 2 bytes y precision mixta estatica por defecto, sin dependencias de kernels IQ).

El objetivo es ofrecer pesos de Qwen3.5-9B más compactos que las variantes Q4_K_S estandar, manteniendo una tasa de coincidencia top-1 alta con el original medido en WikiText-2. Los cuatro archivos ocupan entre 3.23 GiB (Q2_16) y 4.21 GiB (Q3_8), frente a los 5.01 GiB del Q4_K_S de referencia, lo que facilita ejecutar un modelo de 9B en GPU de consumo de 8 GB como la RTX 4060.

La relevancia practica es la reduccion de huella de memoria y el aumento de velocidad de generacion (48-55 t/s en RTX 4060) a cambio de una perdida de calidad dependiente del nivel de cuantizacion, desde el 89,88% de coincidencia top-1 con Q3_8 hasta el 74,23% con Q2_16. El uso requiere un fork especifico de llama.cpp, lo que limita la portabilidad frente a cuantizaciones GGUF convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-9B; metadatos de arquitectura no incluidos en la informacion) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_8 (3.5625 bpw), Q3_16 (3.3125 bpw), Q2_8 (2.5625 bpw), Q2_16 (2.3125 bpw); microbloques QK = 256, SoA 2x, precision mixta estatica |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible solo con el fork Gavin0725/llama.cpp-q3_8) |
| Tamano del repositorio | 15.8 GB (incluye los cuatro archivos) |
| Tamanos por archivo | Q3_8: 4.21 GiB; Q3_16: 3.88 GiB; Q2_8: 3.39 GiB; Q2_16: 3.23 GiB |

## Arquitectura y entrenamiento
No se dispone en la informacion proporcionada de detalles sobre la arquitectura interna del Qwen3.5-9B original (tipo de transformer, atencion, capas, entrenamiento o datos). Lo que si se documenta es el proceso de cuantizacion aplicado por el autor: los pesos se requantizan a partir de Qwen3.5-9B-Q4_K_S.gguf usando la matriz de importancia imatrix_unsloth.gguf_file de Unsloth. El esquema emplea una familia de codebooks en espejo asimetricos sin sesgo, con microbloques de 256 pesos, dos matrices de escalas en formato SoA (structure of arrays), alineacion de 2 bytes y precision mixta estatica por defecto, sin dependencias de los kernels IQ de llama.cpp.

La innovacion destacable es meramente de compresion: se compara el formato Q3_8 frente a IQ3_S y Q3_K con los mismos 4.08 GiB, obteniendo mejor perplejidad (7.7986 frente a 8.0684 y 8.5682) y mayor velocidad de prompt processing en RTX 4060 (1805,4 frente a 1072,9 y 1661,6 t/s en pp512). No se menciona en la informacion disponible si Qwen3.5-9B base emplea RLHF, DPO u otras tecnicas de ajuste, ni datos sobre el proceso de entrenamiento original.

## Capacidades
- Generacion de texto conversacional: el autor etiqueta el modelo como conversacional y sugiere ejecutarlo con llama-cli -cnv.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.5-9B, aunque no se detallan en la model card.
- Tool calling y agentes: no especificado en la informacion disponible.
- Capacidades multilingues: no especificadas en la informacion disponible.
- Capacidades especiales (modo thinking, vision, audio): no especificadas en la informacion disponible.
- Ejecucion con cuantizacion agresiva: soporta niveles Q2 (2.56 y 2.31 bpw) para entornos con menos de 4 GB de VRAM util.

## Casos de uso
- Despliegue en GPU de consumo de 8 GB: como Q3_16 (3.88 GiB) o Q3_8 (4.21 GiB) caben holgadamente en una RTX 4060 8 GB con -ngl 99, es adecuado para prototipos locales de un modelo de 9B con calidad cercana a Q4_K_S (88-90% de coincidencia top-1).
- Generacion de texto en tiempo real en estaciones de trabajo modestas: el rendimiento medido de 48-55 t/s en tg128 permite interactuar en modo conversacional (llama-cli -cnv) con latencias percibidas bajas.
- Aplicaciones con restriccion estricta de memoria en pipelines de inferencia: en entornos con apenas 4 GB de VRAM util, Q2_8 (3.39 GiB) permite servir el modelo aunque con una perdida notable de fidelidad (77,22% de coincidencia top-1).
- Procesamiento por lotes de prompts largos: con un prompt processing de alrededor de 1900-1970 t/s en pp512 con RTX 4060, es util para tareas offline de resumen o extraccion sobre documentos cuando no existe un presupuesto de memoria mayor.
- Evaluacion comparativa de nuevas cuantizaciones: el repositorio incluye metricas de perplejidad, KLD y coincidencia top-1 frente a Q4_K_S, por lo que sirve como referencia de estudio para investigadores que comparan esquemas de cuantizacion sub-4 bits.
- Integracion en proyectos de investigacion sobre compresion de modelos: con licencia Apache 2.0 y pesos publicos, se puede reutilizar para reproducciones experimentales del benchmark y extender la familia de cuantizaciones.
- Ejecucion de un asistente local de un solo usuario sin API externa: la combinacion de tamano reducido, licencia permisiva y llama.cpp permite un servicio personal sin costes de nube.

## Benchmarks y rendimiento
Resultados medidos en WikiText-2 (50 chunks, c=512, -ngl 99) frente al Q4_K_S base (5.01 GiB, PPL 7,5640; 1759,1 t/s pp512 y 40,39 t/s tg128 en RTX 4060). Valores "default" (precision mixta estatica) primero y "pure 0-protection" entre parentesis cuando difieren.

| Formato | Tamano | BPW efectivo | PPL (50c) | Same Top-1 | pp512 (t/s) | tg128 (t/s) |
|---|---:|---:|---:|---:|---:|---:|
| Q4_K_S (base) | 5.01 GiB | — | 7,5640 | 100,00% | 1759,1 | 40,39 |
| Q3_8 (default) | 4.21 GiB | 4,0367 | 7,7986 | 89,88% (88,75%) | 1974,0 (1805,4) | 48,45 (47,86) |
| Q3_16 (default) | 3.88 GiB | 3,7198 | 7,9501 | 87,21% (87,29%) | 1820,1 (1824,3) | 51,43 (50,82) |
| IQ3_S | 4.08 GiB | — | 8,0684 | — (87,98%) | — (1072,9) | — (39,27) |
| Q3_K | 4.08 GiB | — | 8,5682 | — (84,65%) | — (1661,6) | — (48,47) |
| Q2_8 (default) | 3.39 GiB | 3,2548 | 9,8215 | 77,22% (75,43%) | 1952,0 (1893,5) | 55,14 (53,49) |
| IQ2_XS / IQ2_S | 3.18 GiB | — | 10,5245 | — (72,76%) | — (1719,0) | — (47,80) |
| Q2_16 (default) | 3.23 GiB | 3,1000 | 11,2164 | 74,23% (70,49%) | 1952,4 (1898,5) | 51,13 (55,86) |

Datos adicionales de KLD medios frente a Q4_K_S: Q3_8 0,0689 (99% KLD 0,559); Q3_16 0,0890 (99% KLD 0,672); Q2_8 0,3236 (99% KLD 2,397); Q2_16 0,4386 (99% KLD 3,107); IQ3_S 0,0740; Q3_K 0,1250; IQ2_XS/IQ2_S 0,3834. No se han publicado resultados de benchmarks academicos tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: entre 3.23 GiB y 4.21 GiB segun el archivo (sin contar el contexto KV cache, que depende del modelo base y no se detalla).
- GPU recomendadas: el autor valida el conjunto en una RTX 4060 de 8 GB con -ngl 99 y llama.cpp con backend CUDA. Funciona igualmente en cualquier NVIDIA con capacidad CUDA y al menos 4-6 GB de VRAM. Para H100, A100 o RTX 4090 son compatibles pero se desaprovechan enormemente, ya que el modelo costaria cargar por completo sin necesidad de cuantizar tan agresivamente.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB como RTX 4060, RTX 3070 o superiores; en 6 GB con Q2_8/Q2_16 probablemente tambien, siempre que el contexto no sea grande.
- Opciones de despliegue: exclusivamente el fork Gavin0725/llama.cpp-q3_8 mediante llama-cli o llama-server. Los GGUFs Q3_8/Q3_16/Q2_8/Q2_16 no se cargan en el llama.cpp estandar ni en vLLM, Ollama o TGI sin adaptacion previa.
- Latencia y throughput medidos en RTX 4060: pp512 entre 1820 y 1974 t/s; tg128 entre 48,45 y 55,14 t/s en configuracion por defecto. La variante Q4_K_S base de referencia rinde 1759,1 t/s pp512 y 40,39 t/s tg128.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto | PPL (50c, RTX 4060) | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| Qwen3.5-9B Q3_8 (este repo) | ~8.95B | 4.21 GiB | no disponible | 7,7986 | Apache 2.0 | llama.cpp fork Gavin0725 |
| Qwen3.5-9B Q4_K_S (Unsloth, base) | ~8.95B | 5.01 GiB | no disponible | 7,5640 | Apache 2.0 | llama.cpp estandar |
| Qwen3.5-9B IQ3_S | ~8.95B | 4.08 GiB | no disponible | 8,0684 | Apache 2.0 | llama.cpp estandar |
| Qwen3.5-9B Q3_K | ~8.95B | 4.08 GiB | no disponible | 8,5682 | Apache 2.0 | llama.cpp estandar |
| Qwen3.5-9B IQ2_XS / IQ2_S | ~8.95B | 3.18 GiB | no disponible | 10,5245 | Apache 2.0 | llama.cpp estandar |

Frente a las cuantizaciones convencionales, el Q3_8 ofrece mejor perplejidad y velocidad que IQ3_S y Q3_K con un tamano practicamente identico, a costa de requerir un fork de llama.cpp. Los niveles Q2_8 y Q2_16 son algo peores que IQ2 en tamano equivalente en perplejidad (9,82 y 11,22 frente a 10,52) pero con mayor velocidad de generacion y coincidencia top-1 ligeramente superior en Q2_8 (75,43% frente a 72,76%). Otros modelos comparables de 9B de la familia Qwen no estan documentados en la informacion disponible.

## Limitaciones y advertencias
- Requiere obligatoriamente el fork Gavin0725/llama.cpp-q3_8 para cargar los archivos Q3_8, Q3_16, Q2_8 y Q2_16; no funciona con llama.cpp upstream, Ollama, vLLM ni TGI sin modificaciones.
- Perdida notable de calidad respecto a Q4_K_S: la coincidencia top-1 baja al 89,88% en Q3_8, al 87,21% en Q3_16, al 77,22% en Q2_8 y al 74,23% en Q2_16. En Q2_8 y Q2_16 la degradacion es sustancial y puede provocar errores de razonamiento o salidas incoherentes.
- Riesgo de alucinacion incrementado: al estar cuantizado por debajo de 4 bits, el modelo acumula errores numericos que pueden aumentar la generacion de contenido incorrecto o repetitivo.
- No se dispone de informacion sobre idiomas soportados, longitud de contexto o sesgos del modelo base Qwen3.5-9B; esas limitaciones se heredan del modelo original y no se han evaluado en este repositorio.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion, pero conviene revisar la licencia del modelo base (Qwen3.5-9B de Unsloth) por si impone terminos adicionales no recogidos en la model card.
- Perplejidad medida unicamente sobre WikiText-2 y con un solo hardware (RTX 4060); el comportamiento en tareas reales (codigo, matematicas, agentes) no ha sido evaluado ni documentado.
- Repositorio nuevo (0 descargas y 0 likes en el momento de la consulta): no existe validacion comunitaria de la estabilidad del fork ni de los pesos.
- La model card indica que los archivos estan optimizados para precision mixta estatica por defecto; usar la opcion --pure con --leave-output-tensor --token-embedding-type Q4_K cambia las cifras de calidad y velocidad respecto a las tablas presentadas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Gavin-chen/Qwen3.5-9B-Q3_8-Q2_8-GGUF
- Fork de llama.cpp: https://github.com/Gavin0725/llama.cpp-q3_8
- Informe de benchmarks: https://github.com/Gavin0725/llama.cpp-q3_8/blob/master/BENCHMARK_REPORT.md
- Modelo base de Unsloth: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Showcase hermano LFM2.5-230M: https://huggingface.co/Gavin-chen/LFM2.5-230M-Q3_8-Q2_8-GGUF
- Showcase hermano Gemma-4-12B-It-QAT: https://huggingface.co/Gavin-chen/gemma-4-12B-it-qat-Q3_8-Q2_8-GGUF
