# ldd19/Qwen4-35B-A3B-W4A16-RTN

## Resumen

Qwen4-35B-A3B-W4A16-RTN es una cuantizacion no oficial en int4 del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario ldd19. Se trata de una cuantizacion de solo pesos (W4A16: pesos int4, activaciones en BF16) aplicada exclusivamente a los expertos enrutados de las 40 capas del decodificador, manteniendo el resto del checkpoint original intacto bit a bit. El objetivo declarado es ejecutar un modelo MoE de gran tamano en dos tarjetas consumer Ampere de 20 GB (RTX 3080 de 20 GB) mediante los kernels Marlin int4 para MoE de vLLM y SGLang.

El modelo base es un Mixture-of-Experts con 56.823.261.843 parametros totales segun los safetensors del repositorio (el nombre comercial "35B-A3B" hace referencia a los parametros activos por token, no al total). Integra ademas componentes poco habituales: tabla n-gram (PLE), expertos compartidos, hiperconexiones, atencion dispersa con indexer, capas Gated DeltaNet y una torre de vision, lo que lo situa como un modelo multimodal image-text-to-text con contexto de hasta 256K tokens.

La relevancia de esta ficha es practica: demuestra que es posible servir un MoE multimodal de esta escala en hardware consumer con perdida de calidad medida y acotada (GSM8K estricto 0.869 frente a 0.886 del NVFP4 de referencia en vLLM, diferencia dentro del ruido estadistico), y ofrece datos de rendimiento reales en 2x RTX 3080 20 GB con tensor parallel 2. La licencia Apache 2.0 facilita su adopcion comercial, aunque al ser una cuantizacion de terceros no cuenta con el respaldo del equipo original de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa, Gated DeltaNet, hiperconexiones y torre de vision (qwen4_moe) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | aproximadamente 3B por token (denominacion A3B del modelo base) |
| Longitud de contexto | hasta 256K tokens (evaluado con needles de 8K a 250K; 32K en las pruebas de rendimiento) |
| Tipos de cuantizacion | int4 simetrico, group size 128, sin zero point, solo pesos (W4A16); formato compressed-tensors pack-quantized |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del Qwen4-35B-A3B original. La arquitectura del modelo base combina un backbone MoE de 40 capas de decodificador con mecanismos adicionales: atencion dispersa con un indexer dedicado, capas Gated DeltaNet (modelo de estado recurrente hibrido), hiperconexiones, expertos compartidos ademas de los enrutados, una tabla n-gram (PLE) de gran tamano y una torre de vision para entrada image-text-to-text. Incluye tambien una capa MTP (multi-token prediction) para decodificacion especulativa.

En cuanto al proceso de cuantizacion, solo se modificaron los expertos enrutados (`mlp.experts.*.{gate_proj, up_proj, down_proj}`), dividiendo el `gate_up_proj` fusionado en proyecciones separadas por experto. El metodo es round-to-nearest con busqueda de clipping por grupo (ratio de escala entre 1.0 y 0.8, minimizando el error cuadratico del grupo), sin datos de calibracion ni GPTQ/AWQ. El error relativo cuadratico medio sobre todos los tensores de expertos es 1.17e-2, con coseno respecto a los pesos BF16 de aproximadamente 0.993. Permanecen sin tocar, copiados bit a bit de la revision c06f0c19 del checkpoint BF16: tabla n-gram, embeddings, lm_head, router, expertos compartidos, pesos de hiperconexion, atencion, atencion dispersa, indexer, Gated DeltaNet, normas, torre de vision y capa MTP con sus expertos. El repositorio ocupa 62 GB, de los cuales 38 GB corresponden a la tabla n-gram en BF16, que vLLM mantiene por defecto en memoria de host fijada y por tanto no consume VRAM.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto largo (hasta 256K tokens verificados con needles).
- Razonamiento matematico: GSM8K 5-shot con 0.869 de coincidencia estricta en esta cuantizacion.
- Comprension de imagenes (image-text-to-text): ChartQA con 0.825 de precision relajada en vLLM.
- Comprension de video: MVBench con 0.713 de media en dos ejecuciones.
- Decodificacion especulativa mediante capa MTP integrada (BF16, sin cuantizar), con longitud de aceptacion de 1.69 a 1.76 tokens por paso.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: la model card remite a la del modelo original para los ajustes de chat y thinking; no se detalla aqui.

## Casos de uso

- Despliegue de un MoE multimodal en hardware consumer: el caso central de esta cuantizacion es servir el modelo en 2x RTX 3080 de 20 GB con tensor parallel 2, ocupando 10.9 GiB de pesos por GPU en vLLM y dejando espacio para KV cache de hasta 268.101 tokens con 64 slots y contexto de 32K.
- Analisis de documentos extensos con imagenes: gracias a la ventana de 256K tokens y a la torre de vision, se pueden procesar informes con graficos y tablas (ChartQA 0.825) junto con texto largo en una sola peticion, util para auditoria documental o extraccion de datos de informes financieros.
- Procesamiento de video para monitorizacion: con MVBench en 0.713, el modelo puede clasificar y describir eventos en clips de video, por ejemplo para moderacion de contenido o analisis de grabaciones de vigilancia.
- Razonamiento matematico asistido: con GSM8K estricto de 0.869, es adecuado para tutoria automatizada de problemas aritmeticos de varios pasos o para verificacion de calculos en pipelines de datos.
- Servicio de chat con concurrencia moderada: los datos muestran 911 tok/s de salida a 64 usuarios en vLLM y 704-747 tok/s a 16 usuarios, lo que permite montar un endpoint de chat interno para equipos de decenas de usuarios sobre dos GPUs consumer.
- Evaluacion e investigacion de cuantizacion: el repositorio incluye comparativas detalladas frente a NVFP4 en vLLM y SGLang, por lo que sirve como referencia reproducible para estudiar el impacto de W4A16 RTN en modelos MoE multimodales.
- Prototipado de agentes con contexto largo: la capacidad de recuperar needles en prompts de hasta 250K tokens (45/45 encontrados) permite construir asistentes que razonen sobre repositorios completos o historiales extensos antes de escalar a hardware de datacenter.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en 2x RTX 3080 20 GB (SM86), tensor parallel 2, sin P2P, contexto de 32K. Comparacion con RadixArk/Qwen4-35B-A3B-NVFP4:

| Metrica | vLLM NVFP4 | vLLM W4A16 (este) | SGLang NVFP4 | SGLang W4A16 (este) |
|---|---|---|---|---|
| Pesos por GPU | 11.6 GiB | 10.9 GiB | 12.2 GiB | 11.8 GiB |
| KV cache, 64 slots, 32K (tokens) | 214.481 | 268.101 | 200.704 | 246.528 |
| tok/s salida, 1 usuario | 108 | 110 | 93.9 | 95.3 |
| ms por token de salida, 1 usuario | 8.98 | 8.74 | 10.32 | 10.16 |
| tok/s salida, 4 usuarios | 321 | 332 | 284.4 | 287.7 |
| tok/s salida, 16 usuarios | 678 | 704-747 | 633.6 | 640.3 |
| tok/s salida, 64 usuarios | 812 | 911 | 1.019,1 | 1.037,8 |
| TTFT, prompt de 8K | 1.94 s | 1.92 s | 1.97 s | 1.97 s |
| tok/s con MTP (1 draft), 1 usuario | 152.7 | 154.4 | 128.3 | 128.0 |
| tok/s con MTP (1 draft), 16 usuarios | 719.8 | 734.3 | 645.3 | 655.2 |
| GSM8K estricto (1.319 preguntas, 5-shot) | 0.886 | 0.869 | 0.863 | 0.875 |
| ChartQA (imagen, 200 items, relajado) | 0.825 | 0.825 | 0.830 | 0.798 |
| MVBench (video, 200 items, media de 2) | 0.662 | 0.713 | 0.680 | 0.710 |
| Needles encontrados (8K-250K, 256K ctx) | - | 45/45 | - | - |
| TTFT, prompt de 127K / 250K | - | 28.6 s / 58.4 s | - | - |

Notas: el error estandar de GSM8K es aproximadamente ±0.009; la diferencia por pregunta frente a NVFP4 es -0.017 ± 0.010 en vLLM y +0.012 ± 0.010 en SGLang, sin significacion estadistica. SGLang resulta entre un 9 y un 13% mas lento que vLLM de 1 a 16 usuarios y aproximadamente un 14% mas rapido a 64 usuarios. MTP anade un 37%, 23% y 7% de throughput a 1, 4 y 16 usuarios en vLLM, y un 34%, 20% y 2% en SGLang. Con MTP, GSM8K a 200 preguntas da 0.880 en vLLM (0.895 sin MTP con los mismos flags).

## Requisitos de hardware

- VRAM estimada: 10.9 GiB de pesos por GPU en vLLM con tensor parallel 2 (11.8 GiB en SGLang), mas KV cache y estado de Gated DeltaNet. La tabla n-gram de 38 GB se mantiene en memoria de host fijada en vLLM y no ocupa VRAM.
- GPU recomendadas para el escenario validado: 2x RTX 3080 de 20 GB (SM86). Los kernels Marlin int4 MoE requieren GPU Ampere o superior.
- Cabe en GPU consumer: si, en 2x RTX 3080 20 GB; no esta validado en una sola GPU consumer en la informacion disponible.
- Opciones de despliegue: vLLM y SGLang con kernels Marlin int4 para MoE. SGLang requiere una build de desarrollo con `--enable-linear-replayssm-spec --max-running-requests 32` para MTP. Otros motores (llama.cpp, Ollama, TGI) no estan documentados para este checkpoint.
- Latencia y throughput medidos: 110 tok/s de salida a 1 usuario en vLLM (8.74 ms por token), 911 tok/s a 64 usuarios, TTFT de 1.92 s con prompt de 8K y 58.4 s con prompt de 250K. Con MTP: 154.4 tok/s a 1 usuario y 734.3 tok/s a 16 usuarios.
- Memoria adicional con MTP: 0.85 GiB por GPU en vLLM y 1.72 GB en SGLang (incluye copia de embeddings y capas de salida).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | GSM8K (vLLM) | MVBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| ldd19/Qwen4-35B-A3B-W4A16-RTN | 56.8B totales, ~3B activos | 256K | int4 W4A16 RTN | 0.869 | 0.713 | Apache 2.0 | Hugging Face, 174 descargas |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 56.8B totales, ~3B activos | 256K | NVFP4 | 0.886 | 0.662 | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 56.8B totales, ~3B activos | 256K | BF16 | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base porque la informacion proporcionada no incluye datos de modelos de otros fabricantes con caracteristicas equivalentes. Frente al NVFP4, este checkpoint ocupa menos VRAM (10.9 frente a 11.6 GiB), deja mas KV cache (268.101 frente a 214.481 tokens) y rinde mejor en MVBench, con GSM8K dentro del ruido. El BF16 original es la referencia de calidad, pero no se publican sus resultados en esta informacion.

## Limitaciones y advertencias

- Cuantizacion no oficial: no esta hecha ni respaldada por Qwen; para capacidades, entrenamiento y limitaciones reales debe consultarse la model card del modelo base.
- Perdida de calidad medible aunque pequena: error relativo cuadratico medio de 1.17e-2 en los tensores de expertos y coseno de 0.993 frente a BF16; GSM8K estricto baja de 0.886 a 0.869 en vLLM respecto al NVFP4 de referencia, aunque la diferencia por pregunta queda dentro del ruido.
- Metodo sin calibracion: al usar RTN con busqueda de clipping y no GPTQ/AWQ, la degradacion puede ser mayor en tareas no evaluadas (codigo, matematicas complejas, idiomas distintos del ingles).
- Resultados sensibles al hardware y al arranque: la propia model card indica que las salidas greedy varian entre arranques del servidor en este hardware y que ejecuciones previas de 200 preguntas dieron entre 0.875 y 0.920.
- Requiere kernels especificos: depende de los kernels Marlin int4 MoE de vLLM y SGLang; SGLang necesita una build de desarrollo para MTP. No hay soporte documentado en llama.cpp, Ollama o TGI.
- Memoria de host: la tabla n-gram de 38 GB debe residir en RAM del sistema en vLLM, lo que exige un servidor con suficiente memoria de host aunque no consuma VRAM.
- Idiomas soportados: no disponible; no se puede confirmar el comportamiento multilingue de esta cuantizacion.
- Sesgos y alucinacion: no disponible en la informacion proporcionada; se remite a la model card del modelo base.
- Tool calling y uso como agente: no disponible en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero al ser una cuantizacion de terceros conviene validar la procedencia y la revision del checkpoint base (c06f0c19) antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ldd19/Qwen4-35B-A3B-W4A16-RTN
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
