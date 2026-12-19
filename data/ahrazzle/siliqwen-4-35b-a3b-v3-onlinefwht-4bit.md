# ahrazzle/SiliQwen-4-35B-A3B-v3-OnlineFWHT-4bit

## Resumen

SiliQwen-4-35B-A3B-v3-OnlineFWHT-4bit es una copia cuantizada a 4 bits del modelo multimodal Qwen4-35B-A3B de Qwen, desarrollada por Moissanite Labs / Foundation-0 (usuario ahrazzle de Hugging Face). El modelo base es un transformer de mezcla de expertos (MoE) que procesa texto e imagenes y genera respuestas, donde solo una fraccion de las subredes expertas se activa por token. La ficha corresponde a la tercera iteracion de la linea SiliQwen-4, que sustituye las versiones previas basadas en `.slqw` y LoRA por una cuantizacion compatible con `transformers` estandar.

La innovacion principal es mantener la rotacion Fast Walsh-Hadamard (FWHT) en linea sobre las activaciones de entrada en lugar de plegar los pesos rotados de vuelta a BF16, lo que elimina lo que los autores denominan "impuesto de plegado" en el enrutamiento de expertos. El checkpoint ocupa 43,20 GiB en disco repartidos en 11 shards, con 23,532 GiB de VRAM residente y 24,135 GiB de pico, lo que permite ejecutarlo en una GPU de 24 GB. La perplexity en WikiText-2 es de 9,7502 frente a 9,7696 del modelo original en 16 bits, practicamente identica, a costa de una caida de velocidad de decodificacion de 9,81 a 6,86 tokens por segundo con el kernel Triton incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) multimodal texto-imagen, con tabla de embeddings hasheada de n-gramas (PLE) |
| Parametros totales | No disponible de forma verificada; la tabla de embeddings hasheada tiene 20,48B entradas |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits para 36 capas de expertos, INT8 para 4 capas de expertos, 16 bits para routers y capas de vision, INT8 para la tabla PLE en CPU |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (11 shards, 43,20 GiB en disco) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura completa de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 40 capas y 256 expertos, que procesa entradas de texto e imagen. No se ha realizado entrenamiento adicional ni recuperacion mediante LoRA: la adaptacion consiste exclusivamente en compresion de pesos. La cuantizacion aplica 4 bits a 36 capas de expertos y mantiene 4 capas en 8 bits segun un ranking de sensibilidad, mientras que los routers y las capas de vision permanecen en 16 bits porque un error pequeno en un router desvia el token a un experto incorrecto. La tabla de embeddings hasheada de n-gramas (20,48B entradas) se almacena en INT8 en memoria de CPU (19,67 GiB, frente a 38,2 GiB en 16 bits).

La innovacion tecnica central es la rotacion FWHT en linea: los pesos se almacenan ya rotados (`W_rot = W Q`) y cada activacion de entrada se rota al vuelo en FP32 (`x @ Q`) antes de la multiplicacion. Los autores documentan que plegar la matriz rotada de vuelta a BF16 introduce una perturbacion relativa de Frobenius de 3e-8 que basta para invertir el 3,83% de las decisiones de enrutamiento top-8 a lo largo de 40 capas, con un coste de divergencia KL de 0,0226 en WikiText-2 antes de cuantizar un solo bit. La cuantizacion de los pesos rotados usa PC-WSC+DRQ y se acompana de kernels Triton W4A16 GEMV fusionados que multiplican pesos de 4 bits por activaciones sin desempaquetarlos a 16 bits, logrando 2,23 veces la velocidad de PyTorch plano. Incluye ademas un filtro opcional de vision de 345 KB que detecta patrones de alta frecuencia en imagenes para bloquear exploits visuales estaticos.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`), con soporte de OCR y respuesta visual a preguntas (VQA).
- Carga estandar con `transformers` mediante `AutoModelForImageTextToText` y `AutoModelForCausalLM`.
- Inferencia acelerada con kernels Triton W4A16 GEMV fusionados.
- Filtro opcional de vision para bloquear patrones visuales adversarios estaticos.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Procesamiento de documentos escaneados con OCR: el modelo mantiene la rama de vision en 16 bits y logra 12/12 en tarjetas OCR/VQA de alta resolucion, por lo que es adecuado para extraer texto e interpretar formularios o facturas en un unico paso.
- Respuesta visual a preguntas en produccion con presupuesto de VRAM limitado: al caber en una GPU de 24 GB con 23,532 GiB residentes, permite desplegar un modelo MoE multimodal en hardware de gama profesional sin recurrir a multiples GPU.
- Investigacion en cuantizacion de modelos MoE: la combinacion de FWHT en linea, PC-WSC+DRQ y ranking de sensibilidad documentada con metricas de divergencia KL y acuerdo top-1 (86,85%) sirve como referencia reproducible para estudiar el impacto de la cuantizacion en el enrutamiento de expertos.
- Asistentes conversacionales bilingues ingles-chino: los dos idiomas soportados cubren escenarios de atencion al cliente o soporte tecnico en mercados angloparlantes y sinofonos.
- Analisis de imagenes con requisitos de seguridad: el filtro de vision opcional de 345 KB permite anadir una capa de defensa contra exploits visuales estaticos con 0/12 falsos positivos en tarjetas OCR limpias.
- Evaluacion comparativa de calidad de cuantizacion: la perplexity de 9,7502 frente a 9,7696 del original en 16 bits permite usar el modelo como linea base para medir degradacion en tareas downstream sin necesidad de ejecutar el modelo completo en BF16.

## Benchmarks y rendimiento

| Metrica | SiliQwen-4 v3 (4 bits) | Qwen4-35B-A3B (16 bits) |
|---|---|---|
| Perplexity WikiText-2 (held-out) | 9,7502 | 9,7696 |
| Divergencia KL forward | 0,068006 | referencia |
| Acuerdo top-1 | 86,85% | referencia |
| Prompts exactos | 12/12 | 12/12 |
| Tarjetas OCR/VQA | 12/12 | 11/12 |
| Velocidad de decodificacion (H200, Triton) | 6,86 tok/s | 9,81 tok/s |
| Velocidad de decodificacion (H200, PyTorch plano) | 3,08 tok/s | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 23,532 GiB residente y 24,135 GiB de pico en PyTorch, lo que cabe en una GPU de 24 GB.
- Memoria de CPU: 19,67 GiB adicionales para la tabla PLE en INT8.
- GPU recomendadas: el modelo se ha medido en H200; cabe en tarjetas de 24 GB como la RTX 4090 o la RTX 3090, aunque no se han publicado mediciones en esas GPU.
- Almacenamiento: 43,20 GiB en disco en 11 shards safetensors.
- Opciones de despliegue: `transformers` estandar con kernels Triton incluidos; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 6,86 tok/s en decodificacion con Triton en H200 y 3,08 tok/s en PyTorch plano, frente a 9,81 tok/s del modelo en 16 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliQwen-4-35B-A3B v3 (este) | No disponible verificado; tabla PLE de 20,48B entradas | No disponible | Perplexity WikiText-2 9,7502 | Apache 2.0 | Hugging Face, 38 descargas |
| Qwen/Qwen4-35B-A3B (base) | No disponible | No disponible | Perplexity WikiText-2 9,7696 | Apache 2.0 | Hugging Face |
| SiliQwen-4-35B-A3B-8GB-B2-Pro (v1) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face; menos de 8 GiB de VRAM, solo texto, formato `.slqw` |
| siliqwen4-v2-b2pro (v2) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face; formato `.slqw` v5, solo texto |

## Limitaciones y advertencias

- La velocidad de decodificacion cae un 30% respecto al modelo en 16 bits (6,86 frente a 9,81 tok/s en H200), y en PyTorch plano sin Triton baja a 3,08 tok/s.
- Los routers y las capas de vision permanecen en 16 bits, por lo que el ahorro de memoria no es uniforme y el checkpoint sigue ocupando 43,20 GiB en disco.
- Requiere 19,67 GiB de memoria de CPU adicionales para la tabla PLE, lo que debe tenerse en cuenta en entornos con RAM limitada.
- El filtro de vision opcional de 345 KB es un mecanismo de primera linea, no una defensa completa contra ataques adaptativos, segun los propios autores.
- Solo se soportan ingles y chino; no hay datos sobre otros idiomas.
- No se documentan capacidades de tool calling ni de agentes, lo que limita su uso en pipelines que requieran function calling.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El modelo tiene 38 descargas y 0 likes, por lo que no existe validacion comunitaria amplia.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al ser una copia cuantizada de un modelo base, hereda los sesgos de este.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y debe verificarse el cumplimiento de sus condiciones.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliQwen-4-35B-A3B-v3-OnlineFWHT-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio SiliQuant: https://github.com/Moissanite-Labs/siliquant
- Coleccion: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Version v1: https://huggingface.co/ahrazzle/SiliQwen-4-35B-A3B-8GB-B2-Pro
- Version v2: https://huggingface.co/ahrazzle/siliqwen4-v2-b2pro
