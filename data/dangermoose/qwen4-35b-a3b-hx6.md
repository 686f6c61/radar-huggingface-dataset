# dangermoose/Qwen4-35B-A3B-HX6

## Resumen

Qwen4-35B-A3B-HX6 es una cuantización del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario dangermoose bajo licencia Apache 2.0. Se trata de un transformer MoE con 30.650.804.883 parámetros totales en safetensors y un encoder de visión de 27 capas, pensado para tareas image-text-to-text y conversacionales. El modelo base emplea una arquitectura MoE con 256 expertos enrutados y top_k=8, lo que implica que solo una fracción de los parámetros se activa por token.

La aportación principal de esta ficha es el formato HexInt6 (HX6), un esquema de cuantización de enteros simétricos de 6 bits con codebook en el rango [-31, 31], combinado con HexInt8 (HX8) para la columna densa. El autor lo presenta como una alternativa sin calibración a FP8 (E4M3) y MXFP8, orientada a preservar mejor la fidelidad de pesos y a evitar los problemas de acumulación de FP8 en GPUs Ada y Blackwell consumer. El checkpoint ocupa 52,2 GB en total, con un núcleo GPU de aproximadamente 27,9 GiB en formatos HX6/HX8.

Es relevante ahora porque el ecosistema de cuantización se ha centrado en el rango de 2 a 4 bits, mientras que el tramo de 6 a 8 bits apenas ha evolucionado. Este modelo propone un formato de 6,125 bits por peso con rotación Hadamard offline y clipping MSE, manteniendo el encoder de visión en BF16 exacto y el núcleo sensible en BF16. La model card reporta validación en 2x RTX 4090 D, 8x RTX 4090 D y una DGX Spark GB10.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con encoder de visión ViT de 27 capas; 40 capas, 256 expertos enrutados, top_k=8 |
| Parametros totales | 30.650.804.883 (según safetensors) |
| Parametros activos | No disponible (el modelo base es MoE con top_k=8; el número exacto de parámetros activos no se indica) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | HexInt6 (HX6, 6,125 bpw) en expertos MoE enrutados; HexInt8 (HX8, 8,125 bpw) en columna densa L4-39; BF16 exacto en núcleo sensible, visión, routers, embeddings y lm_head; FP8 E4M3 en tabla PLE; BF16 en capa MTP draft |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (49 shards, 52,2 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con 40 capas y 256 expertos enrutados con top_k=8, lo que significa que solo el 3,125% de los expertos enrutados se lee por token. Incluye un encoder de visión ViT de 27 capas, una columna densa de atención y shared-expert en las capas L4-39, routers, indexadores QSA, hiperconexiones, embeddings, lm_head y normas. Dispone además de una tabla de embeddings N-gram por capa (PLE) de 20,48B en la capa 1 y una capa MTP draft de 0,86B, presumiblemente para decodificación especulativa.

La cuantización HX6 sustituye los bits de exponente de FP8 por un codebook entero simétrico de 6 bits en [-31, 31], con dos pasos offline sin coste en tiempo de ejecución: una rotación Hadamard block-diagonal (RHT-128) que rota cada bloque de reducción de 128 elementos con un vector de signos Rademacher determinista y una transformada H_128 normalizada, y un clipping MSE offline con una rejilla de 8 puntos de recorte (r entre 0,72 y 1,00) por bloque de 128 pesos, con la escala óptima en MSE horneada en una escala FP16 por bloque. El resultado son 6,125 bits por peso: 16 valores de 6 bits empaquetados en 3 uint32 más una escala FP16 por cada 128 pesos. La columna densa L4-39 se cuantiza a HexInt8 (INT8 g128 con RHT-128 y mse_grid, 8,125 bpw, 43,93 dB de SQNR agregado). El mismo peso empaquetado se descomprime sin ramas a s8 para prefill INT8->INT32 (W6A8) y se ensancha a FP32 FMA contra activaciones BF16 para decode limitado por ancho de banda (W6A16). No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline image-text-to-text y la etiqueta conversational.
- Procesamiento de imagen y texto combinados mediante el encoder de visión de 27 capas, preservado en BF16 exacto.
- Razonamiento multimodal: la model card reporta evaluación de Vision con cuatro brazos (4-Arm) y coincidencia estricta 24/24 en el formato HX6.
- Soporte de decodificación especulativa mediante la capa MTP draft de 0,86B preservada en BF16.
- Ejecución dual W6A8 (prefill INT8->INT32) y W6A16 (decode FP32 FMA contra BF16), lo que permite distintos regímenes de inferencia.
- Compatibilidad con tensor parallelism: la rotación RHT-128 es invariante a TP sin colectivos adicionales, según el autor.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Despliegue multimodal en GPUs de consumo: el núcleo GPU de 27,90 GiB (29,96 GB) permite ejecutar el modelo en configuraciones de 2x RTX 4090 D con TP2, según la validación del autor, lo que facilita prototipos de visión y lenguaje sin hardware de centro de datos.
- Servicio de inferencia en DGX Spark: la model card valida una única DGX Spark GB10 con 128 GB UMA y TP1, adecuada para entornos de escritorio o laboratorio que necesitan un modelo multimodal de 30B con visión activa.
- Prefill de contexto largo: el autor reporta una mejora del 51,5% en prefill de 64K en GB10 frente a MXFP8, útil para tareas de resumen de documentos extensos o análisis de imágenes con prompts largos.
- Decode limitado por ancho de banda: el modo W6A16 con ensanchamiento directo a FP32 FMA está pensado para decode, con mejoras de 1,29x a 1,66x en GB10 y de 1,85x a 2,13x en MoE SM121 frente a MXFP8, adecuado para chatbots interactivos.
- Investigación en formatos de cuantización: el formato HX6 está completamente especificado y es sin calibración, por lo que sirve como referencia para implementar o comparar esquemas de 6 bits en vLLM, SGLang, llama.cpp o TensorRT-LLM.
- Evaluación de fidelidad de visión: al preservar el encoder ViT en BF16 y reportar Vision 24/24 estricto, el checkpoint es útil para pipelines de image-text-to-text donde la degradación de la visión es crítica.
- Experimentación con decodificación especulativa: la capa MTP draft en BF16 permite probar técnicas de speculative decoding en un modelo MoE multimodal cuantizado.

## Benchmarks y rendimiento

La model card proporciona datos de calidad y velocidad frente al profesor BF16 y a eidonix/Qwen4-35B-A3B-MXFP8. Se reproducen a continuación.

| Formato | Tamano nucleo GPU | vs BF16 | vs MXFP8 | KLD etapa 0 vs BF16 | Vision (4-Arm) | Velocidad vs MXFP8 |
|---|---:|---:|---:|---:|:---:|---|
| BF16 (profesor) | 66,09 GiB (71,0 GB) | — | +30,20 GiB | 0,0211 (suelo B=1) | — | 1,00x |
| MXFP8 (eidonix) | 35,89 GiB (38,5 GB) | -45,7% | — | 0,0414 (59,6% VisMatch) | 23/24 | 1,00x base MXFP8 |
| HexInt6 (HX6/HX8) | 27,90 GiB (30,0 GB) | -57,8% | -7,99 GiB (-22,3%) | 0,0284-0,0299 (-28% a -32%) | 24/24 estricto | 1,85x-2,13x MoE SM121; +51,5% prefill 64K y 1,29x-1,66x decode en GB10; +0,9% a +17,3% en SM89 TP2 |

Datos de SQNR por componente reportados por el autor: expertos MoE enrutados HX6 con 31,62 dB; columna densa HX8 con 43,93 dB; tabla PLE en FP8 con 31,57 dB. La model card menciona además que FP8 en Ada (SM89) trunca la acumulación de tensor cores a unos 13 bits de mantisa, lo que colapsa la coincidencia greedy de visión del 59,6% al 8,3%. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: núcleo GPU de 27,90 GiB (29,96 GB) en HX6/HX8; el total del repo es de 52,2 GB, que incluye la tabla PLE de 19,07 GiB en FP8 (respaldada en RAM de host o disco) y la capa MTP draft de 1,60 GiB en BF16.
- GPU validadas por el autor: 2x RTX 4090 D (SM89, TP2), 8x RTX 4090 D (SM89, DP2 x TP4) y una única NVIDIA DGX Spark (SM121, GB10 con 128 GB UMA, TP1).
- Cabe en GPU de consumo: sí, en 2x RTX 4090 D según la validación del autor; el núcleo de 29,96 GB no cabe en una sola RTX 4090 de 24 GB.
- Opciones de despliegue: el autor publica ramas de referencia Flare/CUDA; el formato está especificado para que vLLM, SGLang, llama.cpp, TensorRT-LLM o motores propios lo implementen. No se confirma soporte nativo en esas herramientas en la información disponible.
- Latencia y throughput: en DGX Spark GB10 se reporta +51,5% en prefill de 64K y 1,29x-1,66x en decode frente a MXFP8; en SM121 MoE se reporta 1,85x-2,13x; en SM89 TP2, entre +0,9% y +17,3%. No se proporcionan valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HX6 (este) | 30,65B (safetensors) | No disponible | KLD 0,0284-0,0299; Vision 24/24; núcleo 27,90 GiB | Apache 2.0 | Hugging Face, 44 descargas |
| Qwen4-35B-A3B (BF16, profesor) | No disponible en la información | No disponible | KLD 0,0211 (suelo B=1); núcleo 66,09 GiB | Apache 2.0 (según base) | Hugging Face |
| eidonix/Qwen4-35B-A3B-MXFP8 | No disponible en la información | No disponible | KLD 0,0414; Vision 23/24; núcleo 35,89 GiB | No disponible en la información | Hugging Face |

La comparativa se limita a las tres variantes mencionadas en la model card; no se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida de fidelidad: el KLD frente al profesor BF16 es de 0,0284-0,0299, superior al suelo de 0,0211 del BF16, aunque inferior al 0,0414 de MXFP8.
- El formato HX6/HX8 es propietario del autor y requiere motores de inferencia que lo implementen; las ramas de referencia Flare/CUDA son un punto de partida, no un estándar adoptado por vLLM, SGLang o llama.cpp según la información disponible.
- La tabla PLE de 20,48B en FP8 (19,07 GiB) debe residir en RAM de host o disco, lo que añade requisitos de memoria del sistema y puede afectar la latencia.
- El núcleo GPU de 29,96 GB no cabe en GPUs de consumo de 24 GB; se necesitan al menos 2x RTX 4090 D o hardware con mayor VRAM.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación específicos de este checkpoint; estos dependen del modelo base Qwen4-35B-A3B.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes derivados.
- El checkpoint tiene 44 descargas y 0 likes en el momento de la consulta, lo que indica validación comunitaria limitada.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, por lo que la evaluación de capacidades generales queda pendiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dangermoose/Qwen4-35B-A3B-HX6
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización MXFP8 comparada: https://huggingface.co/eidonix/Qwen4-35B-A3B-MXFP8
- Paper referenciado en los tags: arxiv:2510.25602 (https://arxiv.org/abs/2510.25602)
