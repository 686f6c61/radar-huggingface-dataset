# kingjones777/Granite-4.1-30B-ROCmFP4-GGUF

## Resumen

Granite-4.1-30B-ROCmFP4-GGUF es una cuantización comunitaria del modelo denso ibm-granite/granite-4.1-30b de IBM, publicada por el usuario kingjones777. Su interés principal es que introduce los tipos de tensor ROCmFP4 y ROCmFPX, formatos de 4 y 8 bits nativos para GPU AMD que no existen en llama.cpp estándar, y que han sido empaquetados en cuatro variantes GGUF con tamaños entre 16,34 GB y 30,27 GB.

El trabajo está orientado a AMD Strix Halo (gfx1151, Ryzen AI MAX+ 395 con 128 GB de memoria unificada y ROCm 7.2.4). Incluye mediciones reales de decoding y prefill con llama-bench, además de una verificación de correctitud y de integridad de cada artefacto. La cuantización de 4 bits alcanza 13,07 tokens/s en decoding y 292,81 tokens/s en pp512, con un rendimiento efectivo de 213,7 GB/s, el 83,5 % del ancho de banda máximo teórico del chip.

Es relevante ahora porque el modelo base, de arquitectura densa con 28.865.728.512 parámetros y contexto de 131.072 tokens, es una opción Apache 2.0 apta para despliegue en hardware de consumo o workstations con memoria unificada, y esta cuantización demuestra que es posible ejecutarlo a 4 bits en placas AMD sin depender de CUDA. La contrapartida es que los ficheros no cargan en llama.cpp, Ollama ni LM Studio de serie: requieren una build con soporte ROCmFPX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (64 capas, hidden 4096, FFN 32768, GQA 32 cabeceras de consulta y 8 de clave/valor) |
| Parametros totales | 28.865.728.512 (28,87 mil millones) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits por peso, dos escalas por cada 32 pesos), ROCmFPX de 6 y 8 bits, Q6_K, Q8_0; normas y escalas en FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuatro ficheros: Q4_0_ROCMFP4_COHERENT, Q6_0_ROCMFPX_AGENT, Q8_0_ROCMFPX, Q8_0_ROCMFPX_AGENT) |

Variantes incluidas en el repositorio:

| Fichero | Ftype | Tamano | Bits por peso | `token_embd` | Decoding | pp512 |
|---|---|---|---|---|---|---|
| granite-4.1-30b-Q4_0_ROCMFP4_COHERENT.gguf | 102 | 15,23 GiB (16,34 GB) | 4,53 | Q6_K | 13,07 t/s | 292,81 t/s |
| granite-4.1-30b-Q6_0_ROCMFPX_AGENT.gguf | 114 | 24,98 GiB (26,82 GB) | 7,43 | Q8_0 | 7,73 t/s | 210,63 t/s |
| granite-4.1-30b-Q8_0_ROCMFPX.gguf | 111 | 27,74 GiB (29,78 GB) | 8,25 | Q8_0 | 7,05 t/s | 297,23 t/s |
| granite-4.1-30b-Q8_0_ROCMFPX_AGENT.gguf | 115 | 28,19 GiB (30,27 GB) | 8,39 | Q8_0 | 6,87 t/s | 309,14 t/s |

## Arquitectura y entrenamiento

El modelo base es un transformer denso sin mezcla de expertos: 64 capas, dimensión oculta 4096, red feed-forward de 32.768 y atención con agrupación de consultas de 32 cabeceras de atención frente a 8 cabeceras de clave/valor. El vocabulario es de 100.352 tokens y la ventana de contexto de 131.072 tokens. Este repositorio no entrena un modelo nuevo: parte de los shards BF16 GGUF publicados por IBM (ibm-granite/granite-4.1-30b-GGUF, fichero 00001-of-00005) y los recuantiza directamente, sin reconversión desde safetensors.

La innovación técnica está en el formato de cuantización. ROCmFP4 almacena cada peso en 4,5 bits con dos escalas por cada grupo de 32 pesos, y los tipos ROCmFPX añaden precisión de 6 y 8 bits nativa para GPU AMD. Las normas y las escalas se mantienen en FP32. Las variantes AGENT conservan más tensores de salida de atención en mayor precisión, algo útil para tool calling y, en modelos con cabecera de borrador, para decodificación especulativa; Granite-4.1-30b no tiene cabecera de borrador ni MTP/EAGLE, por lo que ahí AGENT solo aporta precisión a coste de velocidad. El modelo tiene `tie_word_embeddings = true`, de modo que no existe el tensor `output.weight`: la cabeza de salida es `token_embd.weight`.

No hay información disponible en la documentación proporcionada sobre volumen de tokens de entrenamiento, composición del dataset ni si IBM empleó RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en modo conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y respuesta a preguntas factuales y aritméticas: la verificación del autor comprueba 3/3 aciertos en 17×23 = 391, capital de Japón = Tokio y días de 2024 = 366.
- Ventana de contexto de 131.072 tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Mayor fidelidad en tool calling en las variantes AGENT, que retienen tensores de atención a más precisión.
- Capacidades multilingües: no disponible en la información proporcionada.
- No se documentan modos de razonamiento extendido, visión, audio ni decodificación especulativa en este modelo.

## Casos de uso

- Asistente local sobre documentos largos: los 131.072 tokens de contexto permiten cargar memorandos, informes o bases de código completas en una sola sesión sin troceado agresivo, y la variante de 4 bits deja margen de memoria en equipos con 32 GB o más.
- Atención al cliente multi-turno en hardware AMD: el modelo es conversacional y la variante Q4_0_ROCMFP4_COHERENT genera a 13,07 tokens/s en Strix Halo, suficiente para respuestas en streaming con latencia percibida baja.
- Automatización de tareas de back office (extracción de campos, resúmenes de correos, clasificación): las variantes AGENT están pensadas para tool calling, de modo que el modelo puede invocar funciones de consulta o escritura en sistemas internos.
- I+D con licencia permisiva: Apache 2.0 permite uso comercial y modificación, por lo que sirve como base para ajuste fino o para integrarse en productos propietarios sin obligaciones de copyleft.
- Prototipado en estaciones de trabajo AMD sin CUDA: al ejecutarse sobre ROCm 7.2.4 con llama.cpp del fork ROCmFPX, cubre entornos donde no hay GPU NVIDIA y se evita la cuantización de menor calidad.
- Evaluación comparativa de formatos de cuantización: el repositorio publica medidas de tres ejecuciones por variante y un análisis de ancho de banda (81-83 % del pico de 256 GB/s), lo que lo convierte en un banco de pruebas reproducible para estudiar el impacto de 4, 6 y 8 bits.

## Benchmarks y rendimiento

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks académicos en la información disponible. Los únicos datos medidos son los de inferencia del autor con `llama-bench -n 300 -p 512 -r 3`, descartando el calentamiento, en un Ryzen AI MAX+ 395 con 128 GB unificados y ROCm 7.2.4:

| Cuantizacion | Run 1 (t/s) | Run 2 (t/s) | Run 3 (t/s) | Mediana (t/s) | Ancho de banda efectivo | % del pico |
|---|---|---|---|---|---|---|
| Q4_0_ROCMFP4_COHERENT (102) | 13,0720 | 13,0714 | 13,0671 | 13,07 | 213,7 GB/s | 83,5 % |
| Q6_0_ROCMFPX_AGENT (114) | 7,72874 | 7,72838 | 7,72677 | 7,73 | 207,3 GB/s | 81,0 % |
| Q8_0_ROCMFPX (111) | 7,03671 | 7,05450 | 7,05481 | 7,05 | 210,0 GB/s | 82,0 % |
| Q8_0_ROCMFPX_AGENT (115) | 6,90177 | 6,86858 | 6,87124 | 6,87 | 208,0 GB/s | 81,2 % |

El ratio de velocidad entre 4 y 8 bits es de 1,85×, coherente con el ratio inverso de tamaños (1,82×), lo que indica que el cuello de botella es el ancho de banda de memoria y no la capacidad de cómputo. No se comparó con modelos alternativos.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 16,34 GB para la variante de 4 bits, 26,82 GB para la mixta de 6/8 bits, 29,78 GB para Q8_0 y 30,27 GB para Q8_0_AGENT, más overhead del contexto y de la caché KV.
- GPU objetivo: AMD Ryzen AI MAX+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada y ROCm 7.2.4, la plataforma donde se midieron los datos. No hay datos publicados para A100, H100 ni RTX 4090.
- Caben en GPU de consumo con memoria suficiente: la variante de 4 bits (16,34 GB) es la única con opciones realistas en tarjetas de 24 GB si el backend soportase ROCmFP4, aunque el autor no documenta pruebas en ese hardware.
- Opciones de despliegue: exclusivamente una build de llama.cpp del fork ROCmFPX (https://github.com/charlie12345/ROCmFPX). Los ficheros no cargan en llama.cpp estándar, Ollama, LM Studio ni TGI, porque los tipos de tensor Q4_0_ROCMFP4_* y Q*_0_ROCMFPX* no están en mainline.
- Latencia y throughput medidos: 13,07 tokens/s de decoding y 292,81 tokens/s de prefill (pp512) con la variante de 4 bits; 6,87-7,73 tokens/s de decoding y 210,63-309,14 tokens/s de prefill con las variantes de 6 y 8 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite-4.1-30B-ROCmFP4-GGUF (esta cuantizacion) | 28,87 B | 131.072 | 13,07 t/s decoding y 292,81 t/s pp512 en Q4 (Strix Halo) | Apache 2.0 | GGUF solo para llama.cpp ROCmFPX |
| ibm-granite/granite-4.1-30b (modelo base) | 28,87 B | 131.072 | no disponible | Apache 2.0 | Pesos originales; sin cuantizaciones ROCmFP en la informacion disponible |
| ibm-granite/granite-4.1-30b-GGUF (BF16, fuente de esta cuantizacion) | 28,87 B | 131.072 | no disponible | Apache 2.0 | GGUF BF16 en cinco shards; carga en llama.cpp estándar |
| Alternativas CUDA de 30 B con cuantizacion GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de la misma categoría con mediciones en el mismo hardware, por lo que la comparativa se limita al modelo base y a su distribución BF16.

## Limitaciones y advertencias

- Incompatibilidad de backend: los tensores ROCmFP4 y ROCmFPX no existen en llama.cpp mainline, por lo que estos ficheros no funcionan en Ollama, LM Studio ni TGI. Usar otra build producirá errores de carga o resultados incorrectos.
- No hay cabecera de borrador, MTP ni EAGLE en el modelo base, de modo que no se puede aplicar decodificación especulativa; las variantes AGENT no aportan la aceleración que tendrían en modelos con draft head.
- La variante Q6_0_ROCMFPX_AGENT no es un punto intermedio en tamaño: cae en 7,43 bits por peso y se comporta como las de 8 bits, con menor velocidad (7,73 t/s frente a 7,05 t/s de Q8_0 e inferior prefill, 210,63 frente a 297,23 t/s).
- Al auditar tensores hay que evitar buscar `output.weight`: los embeddings están atados (`tie_word_embeddings = true`), la cabeza es `token_embd.weight` y la búsqueda da falsos positivos contra `blk.N.attn_output.weight`.
- La verificación del autor es mínima (3 preguntas de correctitud y comprobación de tamaños de fichero); no hay evaluación de alucinación, sesgos ni calidad en tareas largas.
- Idiomas soportados y comportamiento multilingüe: no disponible en la información proporcionada.
- Licencia Apache 2.0: permisiva para uso comercial y redistribución, pero conviene conservar atribución a IBM Granite y al fork ROCmFPX.
- Todas las métricas proceden de un solo equipo, con una única configuración de `llama-bench`; no hay datos de latencia extremo a extremo con el modelo cargado en una aplicación real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Granite-4.1-30B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-30b
- GGUF BF16 de IBM (fuente de la cuantizacion): https://huggingface.co/ibm-granite/granite-4.1-30b-GGUF
- Fork de llama.cpp con soporte ROCmFP4/ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Paper, blog, demo: no disponible en la informacion proporcionada.
