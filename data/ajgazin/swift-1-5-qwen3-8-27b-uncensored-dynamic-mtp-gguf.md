# ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-Dynamic-MTP-GGUF

## Resumen

Swift-1.5-Qwen3.8-27B-Uncensored-Dynamic-MTP-GGUF es un conjunto de cuantizaciones GGUF del modelo ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-MTP, que a su vez es una version "abliterated" (sin rechazos) del fine-tune Swift 1.5 Qwen3.8-27B de UkisAI, construido sobre Qwen3.8-27B. Lo publica el usuario ajgazin en Hugging Face y esta pensado para su uso con llama.cpp, incluyendo soporte de vision y decodificacion especulativa mediante una cabeza MTP integrada.

El modelo resuelve el problema de desplegar un modelo de razonamiento de gran tamano en hardware de consumo: ofrece 16 niveles de cuantizacion (desde BF16 de 50,9 GiB hasta RCO-IQ2_XS de 8,2 GiB) con metricas de divergencia KL medidas token a token frente al BF16 de referencia. La variante "Uncensored" reduce los rechazos de 98/100 a 23/100 con una divergencia KL de 0,0884 respecto a Swift 1.5, lo que lo hace relevante para aplicaciones donde el filtrado excesivo resulta problematico.

La ficha de Hugging Face declara 460.730.096 parametros en safetensors, un dato que no concuerda con la nomenclatura "27B" del nombre del modelo; se reproduce tal cual en la tabla de especificaciones con la advertencia correspondiente. El repositorio ocupa 284,8 GB e incluye el proyector de vision mmproj-BF16.gguf (0,9 GiB) necesario para entrada de imagen y video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza MTP para decodificacion autoespeculativa; proyector de vision incluido |
| Parametros totales | 460.730.096 segun safetensors del repo (la nomenclatura del modelo indica 27B; dato no conciliado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en los ejemplos de uso de llama.cpp (-c 32768); maximo nativo no disponible |
| Tipos de cuantizacion | BF16, UD-Q8_K_XL, UD-Q6_K_XL, UD-Q5_K_M, UD-Q5_K_S, UD-Q4_K_XL, UD-Q4_K_S, UD-IQ4_XS, UD-Q3_K_XL, RCO-IQ3_S, UD-IQ3_S, UD-IQ3_XXS, RCO-IQ3_XXS, UD-Q2_K_XL, RCO-IQ2_S, RCO-IQ2_XS |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (license: other) |
| Formato de pesos | GGUF (llama.cpp); tambien safetensors, NVFP4, NInfer y Basalt en repos separados |

## Arquitectura y entrenamiento

El modelo base es un transformer derivado de Qwen3.8-27B, afinado por UkisAI como Swift 1.5 con enfasis en eficiencia de razonamiento, y posteriormente sometido a un proceso de abliteration por ajgazin para eliminar los comportamientos de rechazo. Incorpora una cabeza MTP (multi-token prediction) que permite decodificacion autoespeculativa en llama.cpp mediante --spec-type draft-mtp, cargandose desde el propio GGUF sin necesidad de un fichero draft separado. Dispone ademas de un proyector de vision (mmproj-BF16.gguf) que habilita entrada de imagen y video.

Las cuantizaciones siguen dos esquemas: los ficheros UD-* aplican la asignacion por tensor de Unsloth Dynamic 3.0, mientras que los RCO-* (carpeta RCO/) usan la asignacion GSQ-RCO de ISTA-DASLab y se describen como mas experimentales. La calidad se midio comparando cada quant con su BF16 de origen token a token sobre wikitext-2 (36 secuencias de 8192 tokens, cache KV en f16, llama.cpp commit 94659b076). No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: el modelo piensa antes de responder por defecto (modo thinking con etiquetas think).
- Razonamiento eficiente: el fine-tune Swift 1.5 esta orientado a reducir la longitud de las cadenas de razonamiento.
- Entrada multimodal: imagenes y video mediante el proyector mmproj-BF16.gguf (pipeline image-text-to-text).
- Decodificacion autoespeculativa: cabeza MTP integrada para acelerar la generacion en llama.cpp.
- Comportamiento sin rechazos: 23/100 rechazos frente a 98/100 de Swift 1.5 en la evaluacion del autor.
- Sampling recomendado: temperatura 1.0, top_p 0.95, top_k 20, min_p 0.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en GPU de consumo: con UD-Q4_K_XL (16,4 GiB) o UD-IQ4_XS (13,3 GiB) el modelo cabe en GPUs de 16-24 GB, permitiendo inferencia privada sin conexion a servicios externos.
- Analisis de documentos con imagenes: usando el proyector de vision se pueden procesar capturas, diagramas o fotogramas de video junto con texto en un mismo prompt, util para extraccion de datos de documentos escaneados.
- Generacion de texto creativo sin filtrado: la variante uncensored reduce los rechazos a 23/100, adecuada para ficcion, guiones o contenido editorial donde el filtrado estandar interfiere.
- Servidor de inferencia ligero con llama-server: el binario de llama.cpp con -ngl 99 y contexto de 32768 tokens permite montar un endpoint HTTP local para prototipos y herramientas internas.
- Aceleracion de throughput con MTP: activando --spec-type draft-mtp se aprovecha la cabeza de prediccion multi-token para reducir la latencia por token en generacion larga, especialmente util en tareas de razonamiento extendido.
- Investigacion sobre abliteration y alineacion: la publicacion incluye metricas de KL y tasas de rechazo que permiten estudiar el coste de calidad de eliminar el comportamiento de rechazo en un modelo afinado.
- Evaluacion comparativa de esquemas de cuantizacion: los ficheros tensor_types.tsv, rco_types.tsv y kld_results.csv permiten reproducir y comparar las asignaciones UD frente a RCO por tensor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de calidad de cuantizacion frente al BF16:

| Quant | Tamano | KLD media | Mismo top-1 |
|---|---|---|---|
| BF16 | 50,9 GiB | — | — |
| UD-Q8_K_XL | 29,3 GiB | 0,0068 | 98,8 % |
| UD-Q6_K_XL | 23,6 GiB | 0,0138 | 98,2 % |
| UD-Q5_K_M | 18,4 GiB | 0,0238 | 96,8 % |
| UD-Q5_K_S | 17,4 GiB | 0,0279 | 96,4 % |
| UD-Q4_K_XL | 16,4 GiB | 0,0369 | 95,6 % |
| UD-Q4_K_S | 14,3 GiB | 0,0575 | 94,0 % |
| UD-IQ4_XS | 13,3 GiB | 0,0691 | 92,9 % |
| UD-Q3_K_XL | 12,2 GiB | 0,0789 | 91,7 % |
| RCO-IQ3_S | 11,3 GiB | 0,1084 | 89,5 % |
| UD-IQ3_S | 11,2 GiB | 0,1074 | 89,9 % |
| UD-IQ3_XXS | 10,2 GiB | 0,1353 | 87,8 % |
| RCO-IQ3_XXS | 9,7 GiB | 0,1774 | 86,4 % |
| UD-Q2_K_XL | 9,2 GiB | 0,1902 | 85,1 % |
| RCO-IQ2_S | 8,9 GiB | 0,2349 | 83,8 % |
| RCO-IQ2_XS | 8,2 GiB | 0,3018 | 81,2 % |

Medicion sobre wikitext-2 test (36 x 8192 tokens, cache KV f16, llama.cpp 94659b076). Ademas, el autor reporta 23/100 rechazos frente a 98/100 de Swift 1.5, con KL de 0,0884 respecto a Swift 1.5.

## Requisitos de hardware

- VRAM estimada: desde 8,2 GiB (RCO-IQ2_XS) hasta 29,3 GiB (UD-Q8_K_XL); el BF16 requiere 50,9 GiB. Hay que sumar el proyector de vision (0,9 GiB) si se usa entrada multimodal y el espacio de cache KV para el contexto elegido.
- GPU recomendadas: para cuantizaciones altas (Q8, Q6) se recomienda A100 40/80 GB o H100; para Q4/IQ4 una RTX 4090 de 24 GB es suficiente; para IQ3 y Q2 bastan GPUs de 12-16 GB.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 4080, RTX 3090 y tarjetas de 12-16 GB con las cuantizaciones bajas.
- Opciones de despliegue: llama.cpp (llama-server) es el formato nativo de este repo; para safetensors, vLLM; para GPUs Blackwell, las variantes NVFP4 con vLLM o SGLang, y los packs NInfer y Basalt.
- Latencia y throughput: no disponibles; el autor no publica cifras de tokens por segundo. La cabeza MTP permite decodificacion autoespeculativa que reduce la latencia, pero sin numeros concretos en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-27B-Uncensored-Dynamic-MTP-GGUF | 27B nominal (460.730.096 en safetensors, no conciliado) | 32.768 en ejemplos | 16 niveles UD y RCO con MTP y vision | swift-open-license-1.0 | Variante uncensored con metricas KL publicadas |
| ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-MTP (safetensors) | mismo modelo base | no disponible | safetensors | swift-open-license-1.0 | Formato para transformers y vLLM |
| ukisai/Swift-1.5-Qwen3.8-27b | 27B nominal | no disponible | no disponible | swift-open-license-1.0 | Fine-tune original con razonamiento eficiente; 98/100 rechazos |
| Qwen/Qwen3.8-27B | 27B nominal | no disponible | no disponible | no disponible | Modelo base de la cadena |

## Limitaciones y advertencias

- El dato de parametros totales del repo (460.730.096) no concuerda con la nomenclatura de 27B del modelo; conviene verificar el tamano real antes de planificar el despliegue.
- La abliteration reduce los rechazos a 23/100, lo que implica que el modelo puede generar contenido que otros modelos filtran; es responsabilidad del desplegador aplicar sus propias politicas de moderacion.
- La divergencia KL de 0,0884 respecto a Swift 1.5 indica una degradacion medible de la distribucion de salida tras la abliteration; puede afectar a tareas que dependian de la calibracion original.
- Los quants RCO se describen como mas experimentales que los UD; en las metricas publicadas, RCO-IQ3_S tiene mayor KLD (0,1084) que UD-IQ3_S (0,1074) con tamano similar.
- Las cuantizaciones por debajo de IQ3 (Q2, IQ2) muestran KLD de 0,19 a 0,30 y mismo top-1 de 81-85 %, con degradacion notable de calidad.
- La licencia swift-open-license-1.0 es de tipo "other"; no se dispone del texto completo en la informacion proporcionada, por lo que hay que revisar el enlace de licencia antes de un uso comercial.
- No hay datos publicados de benchmarks de tareas, sesgos conocidos ni rendimiento multilingue.
- El soporte de --spec-type draft-mtp requiere una build de llama.cpp con soporte MTP para qwen35; versiones anteriores no lo cargaran.
- Al usar llama-server -hf hay que indicar el prefijo del quant (:RCO-IQ3_XXS), ya que un nombre sin prefijo puede coincidir con ambos layouts.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-Dynamic-MTP-GGUF
- Modelo base safetensors: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-MTP
- Variante NVFP4: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-NVFP4
- Pack Basalt: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-NVFP4-Basalt
- Variante NInfer: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-NVFP4-NInfer
- Modelo original Swift 1.5: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Licencia: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b/blob/main/LICENSE
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper referenciado: arxiv:2604.18556
- Paper referenciado: arxiv:2605.00649
- Paper referenciado: arxiv:2406.11717
