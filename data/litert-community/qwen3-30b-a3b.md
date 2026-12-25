# litert-community/Qwen3-30B-A3B

## Resumen
Qwen3-30B-A3B es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Qwen (Alibaba). Cuenta con 30.500 millones de parametros totales, de los cuales solo 3.300 millones se activan por token, lo que permite un equilibrio entre capacidad y coste computacional. Esta ficha corresponde a la version convertida y cuantizada por litert-community para el ecosistema LiteRT-LM de Google, empaquetada como ficheros `.litertlm` listos para ejecutarse en el entorno de ejecucion LiteRT-LM.

El modelo original resuelve tareas de generacion de texto, razonamiento y codigo con un modo de pensamiento activado por defecto mediante etiquetas think. La propuesta de litert-community es portable e hibrida entre CPU y GPU (WebGPU en sistemas Apple Silicon): incluye el modelo completo en un unico fichero con cuantizacion mixta int4/int8, con dos variantes segun el tamano de la cache KV (2048 o 4096 tokens). Con LiteRT-LM 0.20.1 alcanza 101,49 tokens/s en decodificacion sobre un Apple M4 Max con WebGPU.

Su relevancia actual reside en la combinacion de un MoE de 30B con cuantizacion mixta agresiva en un solo fichero de ~20,65 GB, con licencia Apache 2.0 y ejecucion local en hardware de consumo de Apple Silicon. La documentacion incluye mediciones de rendimiento por iteracion del grafo y verificaciones de precision (12 preguntas y una conversacion de 3 turnos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) transformer, 48 capas, 128 expertos por capa, 8 activos por token |
| Parametros totales | 30.500 millones (30,5 B) |
| Parametros activos | 3.300 millones (3,3 B) |
| Longitud de contexto | 2048 o 4096 tokens (cache KV fijada por variante del fichero) |
| Tipos de cuantizacion | Mixta int4 blockwise (block 32) en expertos; atencion q/k/v/o y lm_head en int4 o int8 segun variante; router, normas y tabla de tokens en fp32; cache KV fp32 |
| Idiomas soportados | Ingles (segun metadatos del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (formato LiteRT-LM, con grafo y pesos embebidos) |
| Tamano del fichero | 20,65 GB (unos 20.650.316.480 bytes) |
| Libreria | litert-lm (libreria: litert-lm) |
| Modelo base | Qwen/Qwen3-30B-A3B |
| Descargas | 896 |
| Likes | 0 |
| Creado | 2026-11-03 |
| Actualizado | 2026-12-25 |

## Arquitectura y entrenamiento
La arquitectura corresponde al modelo base Qwen3-30B-A3B de Qwen: 48 capas transformer con 128 expertos por capa y enrutamiento top-8, 30,5B parametros totales y 3,3B activos. El modelo base proviene del repositorio Qwen/Qwen3-30B-A3B; la version de litert-community es una conversion cuantizada de ese modelo, realizada con la API tensorial de LiteRT y empaquetada con `litert-lm-builder` 0.19.0. No se mencionan en la informacion disponible datos de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO), por lo que no pueden detallarse para el modelo original desde esta ficha.

La innovacion tecnica de esta conversion radica en el grafo optimizado para GPU: RMSNorm, las normas q/k con RoPE, la escritura en cache KV y los matmuls de atencion se agrupan en operaciones compuestas `odml.*`; el router aplica softmax solo a los top-8 logits; cada proyeccion q/k/v por capa se fusiona en una unica operacion completamente conectada que alimenta `odml.qkv_norm_rope`; y el nucleo de atencion (dos matmuls, mascara y softmax) se empaqueta en `odml.sdpa_transposed`. Los expertos de cada capa se agrupan en una operacion `moe` personalizada con activacion SiLU. El 2026-11-11 esta reescritura del grafo supuso un +43,5 % de velocidad de decodificacion en el fichero de 2048 tokens y un +56,0 % en el de 4096 tokens sobre WebGPU respecto a los ficheros anteriores. El 2026-12-05 se confirmo que el fichero de 2048 tokens mejoraba otro 16,8 % en decodificacion y un 15,4 % en prefill al pasar atencion y lm_head a int4 blockwise. Se realizaron 12 preguntas y una conversacion de 3 turnos en modo greedy como verificacion de precision; no se reportan metricas de calidad de entrenamiento adicionales.

## Capacidades
- Generacion de texto y razonamiento en ingles.
- Modo de pensamiento activado por defecto en la plantilla de chat del modelo base: cada respuesta comienza con un bloque delimitado por etiquetas think.
- Ejecucion local en el ecosistema LiteRT-LM sobre WebGPU (GPU de Apple Silicon) y CPU.
- Ejecucion con cache KV fijo de 2048 o 4096 tokens; no soporta mas contexto que el configurado en cada fichero.
- Soporte de conversaciones multiturno dentro del limite de contexto del fichero elegido.
- Generacion de codigo y tareas de razonamiento general propias del modelo base Qwen3-30B-A3B (no se documentan evaluaciones especificas de esas capacidades en esta conversion).
- No se declara soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- Idiomas: el metadato del repositorio declara unicamente ingles (`en`).

## Casos de uso
- Inferencia local en equipos Apple Silicon: uso de los ficheros litertlm sobre WebGPU en un Mac con chip M-series para tareas de generacion de texto que quepan en 2048 o 4096 tokens, con 80-101 tokens/s de decodificacion segun variante medidos en un M4 Max.
- Prototipado de aplicaciones de chat en ingles: la plantilla de chat del modelo base activa el modo de razonamiento mediante etiquetas think, lo que permite usado en prototipos de asistente conversacional con trazabilidad del razonamiento.
- Desarrollo de herramientas sobre LiteRT-LM: el paquete se puede integrar como runtime local mediante la libreria `litert-lm` de PyPI (0.20.1), para aplicaciones de escritorio o integraciones en Python.
- Evaluacion de trade-offs entre cuantizacion int4 e int8 en atencion y lm_head: los dos ficheros con las mismas expertos difieren en la precision de atencion y lm_head y en la activaciones declaradas (fp16 vs fp32), lo que permite comparar rendimiento y calidad en un mismo hardware.
- Investigacion sobre cuantizacion mixta por bloques: los scripts publicados (`int4_attention.py`, `decode_rewrite.py`, `gpu_rewrite.py`) permiten reproducir el pipeline de conversion y experimentar con otras configuraciones de bloques y precision.
- Despliegue con presupuesto de memoria estricto: un unico fichero de 20,65 GB contiene pesos, grafo y tokenizer, facilitando distribuciones reproducibles en entornos con capacidad de memoria fija.
- Uso en CPU de escritorio: el fichero de 4096 tokens esta disenado para ejecutarse en CPU de computadora, lo que permite procesar preguntas y respuestas de hasta 4096 tokens sin GPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Si existen mediciones de rendimiento de inferencia:

| Metrica | Valor | Entorno |
|---|---|---|
| Decodificacion, fichero 2048 tokens | 101,49 tokens/s | Apple M4 Max, WebGPU, LiteRT-LM compilado desde fuente |
| Decodificacion, fichero 4096 tokens | 80,50 tokens/s | Apple M4 Max, WebGPU, LiteRT-LM compilado desde fuente |
| Mejora decodificacion grafo GPU (2026-11-11) | +43,5 % (2048) / +56,0 % (4096) | Mismo hardware y ejecucion |
| Mejora decodificacion (2026-12-05) | +16,8 % (2048, atencion y lm_head int4) | WebGPU, mismo hardware |
| Mejora prefill (2026-12-05) | +15,4 % (2048) | WebGPU, mismo hardware |
| Regresion prefill CPU (2026-12-05) | -6 % aproximadamente (4096, con el mismo cambio) | CPU |
| Verificacion de precision | 12/12 preguntas y conversacion de 3 turnos | Greedy, WebGPU y CPU |

## Requisitos de hardware
- Tamano del fichero: 20,65 GB en disco por variante; la memoria en ejecucion debe alojar los pesos cuantizados mas la cache KV (fp32 en el grafo) y las activaciones declaradas (fp16 en el fichero 2048, fp32 en el 4096).
- GPU recomendada segun mediciones: Apple M4 Max con WebGPU.
- CPU: la documentacion indica que el fichero de 4096 tokens puede ejecutarse en CPU de computadora; no se proporcionan tiempos concretos de CPU en la informacion disponible.
- No se documenta ejecucion en GPUs NVIDIA o AMD ni se especifica VRAM necesaria para tarjetas de consumo; no disponible.
- Opciones de despliegue: runtime LiteRT-LM 0.20.1 de PyPI (0.19.1 no ejecuta los ficheros por la activacion SiLU en el nodo `moe`), o LiteRT-LM compilado desde fuente.
- Latencia y throughput: 101,49 tokens/s de decodificacion con el fichero de 2048 tokens y 80,50 tokens/s con el de 4096 en Apple M4 Max con WebGPU (LiteRT-LM compilado desde fuente). No se reporta prefill en tokens/s de forma absoluta, solo mejoras relativas.
- Importante: los pesos cuantizados no son directamente compatibles con vLLM, llama.cpp, Ollama o TGI; el formato `.litertlm` es especifico de LiteRT-LM.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato y disponibilidad |
|---|---|---:|---|---|
| Esta ficha: litert-community/Qwen3-30B-A3B | 30,5 B / 3,3 B | 2048 o 4096 tokens (cache KV fija) | Apache 2.0 | Ficheros `.litertlm`, LiteRT-LM 0.20.1 |
| Qwen/Qwen3-30B-A3B (modelo base) | 30,5 B / 3,3 B | No disponible en esta ficha (el modelo base y su model card original) | Apache 2.0 | Pesos safetensors, transformers; ejecucion en vLLM, etc. |
| Alternativas de misma categoria | No disponible | No disponible | No disponible | No disponible |

Nota: la unica comparativa directa solida es con el modelo base del que deriva; no se dispone de datos de benchmarks comparativos para ofrecer otra tabla numerica.

## Limitaciones y advertencias
- Riesgo de alucinacion: no se reportan evaluaciones de alucinacion en la informacion disponible; es un riesgo estandar en modelos de lenguaje y debe mitigarse en produccion.
- Contexto limitado y estatico: cada fichero fija la cache KV en 2048 o 4096 tokens. No es posible ampliar contexto mas alla del maximo declarado por fichero sin regenerar el modelo con otra configuracion.
- Sesgos: no se documentan sesgos conocidos especificos, pero al ser un modelo base Qwen con datos predominantemente en ingles, el sesgo estandar de modelos occidentales aplica; no disponible evaluacion al respecto.
- Idiomas: solo se declara ingles (`en`) en los metadatos; no se garantiza un rendimiento correcto en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial; la licencia original de Qwen3-30B-A3B en https://huggingface.co/Qwen/Qwen3-30B-A3B/blob/main/LICENSE debe respetarse (la ficha declara apache-2.0 para la conversion).
- Dependencia de version: el runtime LiteRT-LM 0.19.1 falla con los ficheros (error `moe node #23 unsupported activation='silu'` en CPU; en GPU `moe only supports activation='gelu_tanh'`); es obligatorio LiteRT-LM 0.20.1 o una build desde fuente.
- Compatibilidad de ecosistema: los ficheros `.litertlm` no son cargables por vLLM, llama.cpp, Ollama o TGI; limita el despliegue a LiteRT-LM.
- Consumo de memoria: el peso del fichero (20,65 GB) mas las cachés y activaciones puede exceder la VRAM disponible en muchas GPUs de consumo; la documentacion solo valida ejecucion en Apple Silicon (WebGPU) y CPU.
- Las diferencias de activaciones (fp16 en el fichero 2048, fp32 en el 4096) y de precision en atencion y lm_head implican una calidad numerica ligeramente distinta entre variantes; no se publican evaluaciones de calidad comparativas entre ambas.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/litert-community/Qwen3-30B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Licencia original: https://huggingface.co/Qwen/Qwen3-30B-A3B/blob/main/LICENSE
- Fichero 2048 tokens: https://huggingface.co/litert-community/Qwen3-30B-A3B/blob/main/qwen3_30b_a3b_mixed_int4_ekv2048.litertlm
- Fichero 4096 tokens: https://huggingface.co/litert-community/Qwen3-30B-A3B/blob/main/qwen3_30b_a3b_mixed_int4_ekv4096.litertlm
- Mediciones: https://huggingface.co/litert-community/Qwen3-30B-A3B/blob/main/MEASUREMENTS.md
- Repositorio de conversion: https://github.com/john-rocky/hf-to-litertlm
- Script int4_attention.py: https://github.com/john-rocky/hf-to-litertlm/blob/main/qwen3_30b_a3b_work/int4_attention.py
- Script decode_rewrite.py: https://github.com/john-rocky/hf-to-litertlm/blob/main/qwen3_30b_a3b_work/decode_rewrite.py
- Script gpu_rewrite.py: https://github.com/john-rocky/hf-to-litertlm/blob/main/qwen3_30b_a3b_work/gpu_rewrite.py
- Script set_activation_type_inplace.py: https://github.com/john-rocky/hf-to-litertlm/blob/main/scripts/set_activation_type_inplace.py
- arXiv citado en tags: arXiv:2505.09388
