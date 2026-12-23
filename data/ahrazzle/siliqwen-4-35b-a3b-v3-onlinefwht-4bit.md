# ahrazzle/SiliQwen-4-35B-A3B-v3-OnlineFWHT-4bit

## Resumen

SiliQwen-4-35B-A3B-v3-OnlineFWHT-4bit es una cuantizacion de 4 bits del modelo multimodal de mezcla de expertos Qwen/Qwen4-35B-A3B, publicada por el autor ahrazzle bajo el sello Moissanite Labs / Foundation-0. El modelo base es un transformer MoE de 35B parametros totales con 3B activos por token, capaz de procesar texto e imagenes (pipeline image-text-to-text) y disponible en ingles y chino. Esta version cuantizada mantiene la arquitectura multimodal completa sin recuperacion LoRA y se carga con transformers estandar (`AutoModelForImageTextToText` / `AutoModelForCausalLM`).

La innovacion principal es la rotacion online mediante Fast Walsh-Hadamard Transform (FWHT): en lugar de rotar los pesos y redondearlos de vuelta a 16 bits, el modelo conserva los pesos rotados y rota cada activacion de entrada en tiempo de ejecucion en FP32. Esto evita la perturbacion de enrutamiento que introduce el plegado de matrices en modelos MoE con 256 expertos. El resultado es un checkpoint de 43,20 GiB en disco repartido en 11 shards, con 23,532 GiB de VRAM residente (24,135 GiB de pico), que cabe en una GPU de 24 GB.

El compromiso declarado por el autor es honesto: la perplejidad en WikiText-2 held-out es 9,7502 frente a 9,7696 del original en 16 bits (practicamente identica), pero la velocidad de decodificacion cae de 9,81 tok/s a 6,86 tok/s con el kernel Triton incluido. No es un modelo nuevo, sino una compresion de investigacion orientada a reducir el consumo de memoria a la mitad manteniendo la calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-language), tipo `qwen4_moe` |
| Parametros totales | 35B (segun nombre del modelo base; recuento no verificado por el autor de la ficha) |
| Parametros activos | 3B (segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (36 capas de expertos), INT8 (4 capas de expertos), 16-bit (routers y capas de vision), INT8 para la tabla de embeddings PLE en CPU |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (11 shards, 43,20 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos por capa y enrutamiento top-8, disenado para procesar texto e imagenes. La cuantizacion de ahrazzle aplica varias tecnicas combinadas: rotacion FWHT online sobre las activaciones de entrada (`x @ Q` en FP32) para dispersar valores atipicos antes de cuantizar; cuantizacion PC-WSC+DRQ de 4 bits sobre los pesos rotados; precision clasificada por sensibilidad (las 4 capas de expertos mas sensibles a la compresion se mantienen en 8 bits, las otras 36 en 4 bits, y routers y capas de vision en 16 bits para no alterar el enrutamiento); y una tabla de embeddings hashed n-gram de 20,48B entradas fijada en memoria CPU como INT8 (19,67 GiB, frente a 38,2 GiB en 16 bits).

El autor documenta que plegar una matriz de pesos rotada de vuelta a BF16 (`(W Q) Q^T -> BF16`) introduce una perturbacion relativa de Frobenius de 3e-8, suficiente para invertir el 3,83% de las decisiones de enrutamiento top-8 en 40 capas y anadir una penalizacion de divergencia KL de 0,0226 en WikiText-2 antes de cuantizar un solo bit. La rotacion online elimina ese coste. Ademas, se incluye un kernel Triton fusionado W4A16 GEMV que multiplica pesos de 4 bits por activaciones sin desempaquetarlos a 16 bits, con una mejora de 2,23x frente a PyTorch plano. No se dispone de informacion sobre el proceso de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y respuestas conversacionales en ingles y chino.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text): descripcion de imagenes, OCR de alta resolucion y respuesta visual a preguntas (VQA).
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades especificas en la model card).
- Carga mediante transformers estandar con `AutoModelForImageTextToText` y `AutoModelForCausalLM`.
- Inferencia acelerada con kernel Triton fusionado W4A16 GEMV (2,23x sobre PyTorch plano).
- Filtro opcional de vision de 345 KB que detecta patrones de alta frecuencia en imagenes y bloquea exploits visuales estaticos (0/12 falsos positivos en tarjetas OCR limpias).
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en cuantizacion de baja precision de modelos MoE: el modelo sirve como referencia reproducible para estudiar el efecto de la rotacion online FWHT y la cuantizacion PC-WSC+DRQ en el enrutamiento de expertos, con metricas publicadas de perplejidad y divergencia KL.
- Despliegue de un modelo multimodal de 35B en una unica GPU de 24 GB: permite ejecutar tareas de vision-lenguaje (OCR, VQA) en hardware consumer de gama alta o en instancias cloud de una sola tarjeta, con 23,532 GiB de VRAM residente y 24,135 GiB de pico.
- OCR de documentos de alta resolucion: la model card reporta 12/12 aciertos en tarjetas OCR/VQA frente a 11/12 del modelo en 16 bits, lo que lo hace adecuado para extraccion de texto en imagenes dentro de pipelines documentales.
- Respuesta visual a preguntas (VQA) en produccion con restricciones de memoria: el modelo conserva las capas de vision en 16 bits, por lo que mantiene la calidad multimodal del original mientras reduce el peso de los expertos a 4 bits.
- Evaluacion comparativa de kernels de inferencia: el kernel Triton incluido permite medir throughput (6,86 tok/s en H200 frente a 3,08 tok/s en PyTorch plano) y comparar estrategias de desempaquetado de pesos de 4 bits.
- Filtrado defensivo de entradas visuales: el guard de vision opcional de 345 KB puede integrarse como primera capa de saneamiento en sistemas que reciben imagenes de usuarios no confiables, aunque el autor advierte que no es una defensa completa contra ataques adaptativos.
- Prototipado de asistentes bilingues ingles-chino con capacidad de imagen: el soporte de ambos idiomas y la carga estandar en transformers facilitan la integracion en entornos de investigacion sin infraestructura personalizada.

## Benchmarks y rendimiento

| Metrica | Este modelo (4-bit) | Qwen4-35B-A3B 16-bit |
|---|---|---|
| Perplejidad WikiText-2 (held-out) | 9,7502 | 9,7696 |
| Divergencia KL forward | 0,068006 | referencia |
| Coincidencia top-1 | 86,85% | referencia |
| Prompts exactos | 12/12 | no disponible |
| Tarjetas OCR/VQA | 12/12 | 11/12 |
| Velocidad de decodificacion (H200, Triton) | 6,86 tok/s | 9,81 tok/s |
| Velocidad de decodificacion (H200, PyTorch plano) | 3,08 tok/s | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 23,532 GiB residente y 24,135 GiB de pico en PyTorch, segun el autor. Cabe en una GPU de 24 GB.
- Memoria CPU adicional: 19,67 GiB para la tabla de embeddings PLE en INT8 (frente a 38,2 GiB en 16 bits).
- GPU recomendadas: el autor reporta mediciones en H200; el modelo esta disenado para caber en tarjetas de 24 GB (por ejemplo, RTX 4090 o A10G), aunque no se publican mediciones en esas GPUs.
- Cabe en GPU consumer: si, en tarjetas de 24 GB, siempre que se disponga de al menos 20 GiB de RAM de sistema para la tabla PLE.
- Opciones de despliegue: transformers estandar con `AutoModelForImageTextToText` / `AutoModelForCausalLM`; kernel Triton fusionado incluido. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 6,86 tok/s de decodificacion en H200 con Triton y 3,08 tok/s en PyTorch plano; el kernel Triton ofrece 2,23x de mejora sobre PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliQwen-4-35B-A3B-v3-OnlineFWHT-4bit | 35B totales / 3B activos | no disponible | PPL WikiText-2 9,7502 | Apache 2.0 | Hugging Face (85 descargas) |
| Qwen/Qwen4-35B-A3B (16-bit) | 35B totales / 3B activos | no disponible | PPL WikiText-2 9,7696 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-SLQW4PLE-8GB-B2-Pro-mlabs | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-SLQW-v5-8GB-B2-Pro-mlabs | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |

Las dos versiones SLQW previas de Moissanite Labs renuncian a la vision multimodal y a la interoperabilidad estandar de Hugging Face para lograr una compresion inferior a 8 GiB de VRAM mediante arenas CUDA personalizadas y recuperacion LoRA. La version v3 conserva la arquitectura multimodal completa y la carga estandar a cambio de ocupar 23,532 GiB de VRAM.

## Limitaciones y advertencias

- La velocidad de decodificacion cae de 9,81 tok/s a 6,86 tok/s con el kernel Triton incluido, y a 3,08 tok/s en PyTorch plano.
- Requiere unos 20 GiB de memoria CPU adicional para la tabla de embeddings PLE, lo que puede ser un cuello de botella en entornos con RAM limitada.
- El filtro de vision opcional es una proteccion de primera linea contra exploits visuales estaticos, no una defensa completa contra ataques adaptativos, segun el propio autor.
- Solo se declaran los idiomas ingles y chino; el rendimiento en otros idiomas no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible.
- La cuantizacion introduce una divergencia KL forward de 0,068006 y una coincidencia top-1 del 86,85% respecto al modelo original, lo que implica diferencias en las salidas frente al modelo en 16 bits.
- El recuento de parametros (35B totales / 3B activos) proviene del nombre del modelo y no ha sido verificado por el autor de la ficha.
- La licencia Apache 2.0 se hereda del modelo base; no se especifican restricciones adicionales para uso comercial.
- El modelo tiene 85 descargas y 0 likes en Hugging Face, por lo que su validacion por la comunidad es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/SiliQwen-4-35B-A3B-v3-OnlineFWHT-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio Moissanite Quant: https://github.com/Moissanite-Labs/quant
- Coleccion del autor: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Version previa SLQW4PLE: https://huggingface.co/ahrazzle/Qwen4-35B-A3B-SLQW4PLE-8GB-B2-Pro-mlabs
- Version previa SLQW v5: https://huggingface.co/ahrazzle/Qwen4-35B-A3B-SLQW-v5-8GB-B2-Pro-mlabs
- Perfil del autor: https://huggingface.co/ahrazzle
