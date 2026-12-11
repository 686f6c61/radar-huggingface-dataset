# CMKL/MANGO2-Inkling-2-Mini-GGUF

## Resumen

MANGO2-Inkling-2-Mini-GGUF es la distribucion en formato GGUF del modelo CMKL/MANGO2-Inkling-2-Mini, un ajuste fino supervisado en tailandes desarrollado por la Universidad CMKL a partir del modelo base thinkingmachines/Inkling-2-Mini. Se trata de un transformer con bucles (looped-transformer) de arquitectura MoE dispersa que combina 26.400 millones de parametros totales con 3.400 millones de parametros activos por token, e incorpora entrada multimodal de texto e imagen. El repositorio incluye el modelo principal en siete precisiones, el proyector de vision (mmproj), un borrador DSpark de decodificacion especulativa reentrenado para tailandes y la matriz de importancia usada en las cuantizaciones K-quant.

La relevancia de esta ficha reside en que ofrece un empaquetado listo para llama.cpp de un modelo bilingue tailandes-ingles con capacidad de vision, algo poco comun en el ecosistema abierto, y con un conjunto de cuantizaciones documentado con mediciones de divergencia KL frente a BF16. El repositorio ocupa 177,1 GB y esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial. La arquitectura `inkling2_loop` esta implementada en llama.cpp a partir del release b13085.

El modelo resuelve el problema de disponer de un LLM abierto con buen rendimiento en tailandes, soporte de tool calling en ingles y capacidad de procesar imagenes, todo ello desplegable en hardware de consumo mediante cuantizaciones de 4 bits. La ficha se centra en las especificaciones tecnicas, la conversion GGUF y las capacidades del modelo, segun la informacion disponible en la model card del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped-transformer MoE dispersa (`inkling2_loop`), 24 capas fisicas, capas 6-17 ejecutadas 3 veces con pesos compartidos, 128 expertos con 8 activos |
| Parametros totales | 26.070.385.152 (26,07 B) |
| Parametros activos | 3.400 millones (3,4 B) |
| Longitud de contexto | No disponible en la informacion proporcionada (las mediciones de KLD usan contexto de 2.048 tokens) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, NVFP4 + Q8_0, IQ4_XS; mmproj en BF16; DSpark en BF16 y Q8_0 |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un looped-transformer con mezcla de expertos dispersa: de las 24 capas fisicas, las capas 6 a 17 se ejecutan tres veces reutilizando los mismos pesos, y la capa MoE cuenta con 128 expertos de los que 8 se activan por token. El checkpoint original almacena los expertos de las capas 0-19 en NVFP4 y los de las capas 20-23 en MXFP8, con el resto de matrices en bf16. La conversion a GGUF se realizo con llama.cpp release b13085 (commit `aa16847d7`), sin modificaciones sobre el convertidor upstream `convert_hf_to_gguf.py`, seguido de `llama-quantize` y `llama-imatrix`.

El ajuste fino supervisado en tailandes (SFT) parte de thinkingmachines/Inkling-2-Mini y emplea LoRA segun las etiquetas del repositorio. La matriz de importancia se calculo sobre el GGUF BF16 con unos 400.000 tokens (197 fragmentos de 2.048 tokens) de conversaciones en formato chat del propio modelo: 50 % tailandes, 40 % ingles y 10 % tool calling en ingles, excluyendo las filas usadas para medir calidad. El borrador DSpark de decodificacion especulativa tiene 3 capas y tamano de bloque 8, y fue reentrenado para tailandes. La plantilla de chat Jinja del modelo base esta embebida en todos los ficheros, con control de esfuerzo de razonamiento (por defecto 0,9) y temperatura por defecto de 1,0 registrada en los metadatos GGUF.

## Capacidades

- Generacion de texto y razonamiento en tailandes e ingles, con modo de razonamiento configurable mediante el control de esfuerzo de razonamiento de la plantilla de chat.
- Entrada multimodal de texto e imagen: el modelo procesa imagenes junto con texto y produce texto, requiriendo el fichero `mmproj` para la entrada visual.
- Tool calling y function calling, con datos de calibracion especificos de tool calling en ingles (10 % del presupuesto de tokens de la matriz de importancia).
- Soporte de decodificacion especulativa mediante el borrador DSpark reentrenado para tailandes, que acelera la generacion.
- Capacidades bilingues tailandes-ingles, con ajuste fino supervisado especifico para tailandes.
- Compatible con llama.cpp y con endpoints compatibles (etiqueta `endpoints_compatible`).

## Casos de uso

- Atencion al cliente en tailandes: el modelo puede gestionar conversaciones multi-turno en tailandes con calidad cercana a BF16 incluso en cuantizacion Q4_K_M (KLD de 0,0070 en tailandes), lo que permite desplegarlo en servidores modestos.
- Procesamiento de documentos con imagenes: al aceptar entrada image-text-to-text, puede extraer y resumir informacion de capturas, formularios o documentos escaneados, combinando el proyector de vision BF16 con cualquiera de las cuantizaciones del modelo.
- Asistentes de codigo y tool calling en ingles: el soporte de function calling y la calibracion especifica en tool calling lo hacen adecuado para pipelines de agentes que invocan APIs externas.
- Despliegue en hardware de consumo: la cuantizacion IQ4_XS (15,1 GB, 4,62 bpw) permite ejecutar el modelo en GPUs consumer de gama alta con llama.cpp, manteniendo una divergencia KL baja frente a BF16.
- Generacion de texto bilingue en produccion: la licencia Apache 2.0 permite integrar el modelo en productos comerciales sin restricciones de uso, con cuantizaciones Q4_K_M (18,1 GB) como opcion por defecto para amplia compatibilidad de backends.
- Aceleracion de inferencia en tailandes: el borrador DSpark Q8_0 (404 MB) permite decodificacion especulativa para reducir latencia en cargas de trabajo en tailandes.
- Investigacion en arquitecturas looped-transformer: el repositorio documenta la implementacion `inkling2_loop` en llama.cpp y las mediciones de KLD, lo que facilita reproducir y comparar cuantizaciones.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Si incluye mediciones de divergencia KL de cada cuantizacion frente al GGUF BF16, con contexto de 2.048 tokens, sobre 30 fragmentos de conversaciones reservadas en tailandes e ingles y 40 fragmentos de wikitext-2:

| Fichero | KLD tailandes | KLD ingles | KLD wikitext-2 | Mismo token top tailandes | Mismo token top ingles | Mismo token top wikitext-2 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 0,0036 | 0,0053 | 0,0029 | 98,1 % | 98,1 % | 97,7 % |
| NVFP4 | 0,0034 | 0,0045 | 0,0028 | 98,1 % | 98,2 % | 97,9 % |
| Q6_K | 0,0039 | 0,0048 | 0,0031 | 98,1 % | 98,1 % | 97,7 % |
| Q5_K_M | 0,0049 | 0,0060 | 0,0042 | 97,8 % | 97,9 % | 97,4 % |
| Q4_K_M | 0,0070 | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos de Q4_K_M e IQ4_XS estan truncados en la informacion proporcionada. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: IQ4_XS 15,1 GB; NVFP4 17,6 GB; Q4_K_M 18,1 GB; Q5_K_M 20,4 GB; Q6_K 23,9 GB; Q8_0 27,8 GB; BF16 52,2 GB. A estas cifras hay que sumar el proyector de vision (642 MB) si se usa entrada de imagen y el borrador DSpark (749 MB en BF16 o 404 MB en Q8_0) si se usa decodificacion especulativa.
- GPU recomendadas: para BF16, A100/H100 de 80 GB o multi-GPU; para Q8_0 y Q6_K, GPUs de 32-48 GB como A100 40 GB o RTX 6000 Ada; para Q4_K_M e IQ4_XS, GPUs consumer de 24 GB como RTX 4090 o RTX 3090.
- Cabe en GPU consumer: si, en RTX 4090/3090 (24 GB) con Q4_K_M o IQ4_XS, y potencialmente en GPUs de 16 GB solo con IQ4_XS y offloading parcial.
- Opciones de despliegue: llama.cpp (release b13085 o posterior), Ollama y otros backends compatibles con GGUF; la etiqueta `endpoints_compatible` sugiere soporte en endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada; el borrador DSpark esta pensado para acelerar la generacion en tailandes mediante decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MANGO2-Inkling-2-Mini | 26,07 B / 3,4 B | no disponible | Apache 2.0 | GGUF en Hugging Face |
| thinkingmachines/Inkling-2-Mini (modelo base) | 26,4 B / 3,4 B | no disponible | no disponible | Hugging Face |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables para establecer una comparativa cuantitativa. El modelo base Inkling-2-Mini comparte arquitectura y tamano, pero no se detalla su licencia ni su contexto en la informacion disponible.

## Limitaciones y advertencias

- El ajuste fino esta orientado a tailandes e ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea inferior.
- La longitud de contexto no se especifica en la informacion proporcionada; las mediciones de KLD usan 2.048 tokens, por lo que no hay garantias documentadas sobre ventanas mayores.
- Riesgo de alucinacion inherente a los LLM, no cuantificado en la model card; en tareas de extraccion de informacion de imagenes conviene validar las salidas.
- Las cuantizaciones de 4 bits (Q4_K_M, IQ4_XS) introducen divergencia respecto a BF16 (KLD de 0,0070 en tailandes para Q4_K_M); para usos sensibles se recomienda Q6_K o superior.
- En las cuantizaciones K-quant, los tensores `ffn_down_exps` (filas de 1.152, no multiplo de 256) caen a formatos alternativos por limitacion de llama.cpp, lo que puede afectar ligeramente a la calidad.
- El borrador DSpark esta reentrenado para tailandes; su utilidad en ingles no esta documentada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad documentada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/CMKL/MANGO2-Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/CMKL/MANGO2-Inkling-2-Mini
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- llama.cpp: https://github.com/ggml-org/llama.cpp
