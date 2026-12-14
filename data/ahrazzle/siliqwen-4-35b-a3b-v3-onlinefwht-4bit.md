# ahrazzle/SiliQwen-4-35B-A3B-v3-OnlineFWHT-4bit

## Resumen

SiliQwen-4-35B-A3B v3 es una cuantizacion de 4 bits del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollada por Moissanite Labs / Foundation-0 (usuario ahrazzle en Hugging Face). El objetivo es reducir el peso en VRAM de un modelo de mezcla de expertos (MoE) de 35B parametros totales hasta unos 23,5 GiB, de modo que quepa en una unica GPU de 24 GB, manteniendo la arquitectura multimodal completa (vision y texto) y la interoperabilidad con `transformers`, sin recuperacion mediante LoRA.

La innovacion central es mantener la rotacion Fast Walsh-Hadamard Transform (FWHT) por bloques de forma online sobre las activaciones de entrada, en lugar de plegar la rotacion inversa sobre los pesos en BF16. Segun el autor, ese plegado introduce un error de redondeo que altera el 3,83% de las decisiones de enrutamiento top-8 en las 40 capas MoE y anade una penalizacion de divergencia KL de 0,0226 en WikiText-2 antes de cuantizar. Al evitar ese paso, la version v3 reporta una perplejidad de 9,7502 en WikiText-2 (frente a 9,7696 del BF16 de referencia) y una KL de 0,068006.

El modelo conserva los enrutadores MoE, las proyecciones de atencion y el codificador de vision en BF16, cuantiza 36 capas MoE a 4 bits firmados con PC-WSC+DRQ y mantiene las 4 capas MoE de mayor sensibilidad en INT8. Incluye kernels Triton W4A16 GEMV fusionados y una tabla de embeddings PLE (Per-Layer Embedding) de 20,48B en INT8 residente en CPU. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-lenguaje), tipo qwen4_moe |
| Parametros totales | 35B (etiqueta del modelo base; recuento sin verificar) |
| Parametros activos | 3B (etiqueta A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit firmado PC-WSC+DRQ (group_size=64) en 36 capas MoE; INT8 simetrico (group_size=64) en 4 capas MoE; BF16 en enrutadores, atencion y vision; INT8 por fila en tabla PLE |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | safetensors (5 shards, cada uno <= 4,5 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con capacidad multimodal (pipeline image-text-to-text). La cuantizacion aplica una rotacion Kronecker FWHT por bloques ortogonales de potencia de dos: los pesos se almacenan rotados (`W_rot = W Q`) con bloques de 2048, 512, 4304 descompuesto en [4096, 128, 64, 16] y 4608 descompuesto en [4096, 512]. La rotacion inversa se aplica online sobre las activaciones de entrada en FP32 (`x @ Q`) durante la inferencia, de modo que nunca se pliega de vuelta a traves del redondeo BF16.

La asignacion de precision es sensible a la sensibilidad de cada capa: los 40 enrutadores MoE (`mlp.gate`), las proyecciones de atencion y los pesos del codificador de vision permanecen en BF16. De las 40 capas MoE, 36 (9.216 expertos, 14,34 GiB) se cuantizan a 4 bits firmados en el rango [-8, +7] con PC-WSC+DRQ y group_size=64, mientras que las 4 capas de mayor sensibilidad ([16, 21, 23, 30], 1.024 expertos, 3,09 GiB) se mantienen en INT8 simetrico. La tabla PLE (Per-Layer Embedding) de n-gramas con hash, de 20,48B parametros, se comprime de 38,2 GiB en BF16 a 19,67 GiB en INT8 por fila con escalas float32, repartida en 5 shards y residente en CPU. No se aplica recuperacion LoRA. El autor no detalla en la informacion disponible el dataset de entrenamiento original ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Procesamiento multimodal image-text-to-text: descripcion de imagenes, OCR de alta resolucion y respuesta visual a preguntas (VQA).
- Carga estandar con `transformers` mediante `AutoModelForImageTextToText` y `AutoModelForCausalLM`.
- Inferencia con kernels Triton W4A16 GEMV fusionados para decodificacion autorregresiva.
- Guarda de vision opcional (Schmitt multiband vision guard, 345 KB, 86.019 parametros) para filtrar entradas visuales adversariales o de alta frecuencia.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un modelo multimodal de 35B en una unica GPU de 24 GB: la cuantizacion deja los pesos residentes en 23,532 GiB de VRAM, lo que permite ejecutar vision y lenguaje en hardware de gama alta de consumo o estaciones de trabajo con una sola tarjeta.
- OCR y digitalizacion de documentos: el modelo reporta 12/12 aciertos en OCR/VQA de alta resolucion, por lo que es adecuado para extraer texto de imagenes, facturas o formularios en pipelines de automatizacion documental.
- Analisis de imagenes con descripcion en ingles o chino: util para catalogacion de productos, moderacion de contenido visual o generacion de alt-text en aplicaciones bilingues.
- Investigacion en cuantizacion de MoE: la publicacion de la tecnica online FWHT y los kernels Triton sirve como referencia reproducible para estudiar el impacto del plegado de rotaciones en modelos de mezcla de expertos.
- Inferencia en entornos con VRAM limitada pero requisitos multimodales: al mantener la tabla PLE en CPU (19,67 GiB en INT8), el modelo libera VRAM para el resto de pesos y permite cargar el modelo completo sin desbordar la GPU.
- Prototipado de asistentes visuales en local: la carga estandar con `transformers` y la licencia Apache 2.0 facilitan integrar el modelo en cuadernos y aplicaciones de investigacion sin depender de APIs externas.
- Evaluacion de robustez adversarial en vision: la guarda Schmitt opcional permite experimentar con defensas frente a perturbaciones de alta frecuencia en entradas de imagen.

## Benchmarks y rendimiento

| Metrica | SiliQwen-4 v3 (4-bit) | BF16 de referencia |
|---|---|---|
| Perplejidad WikiText-2 (held-out) | 9,7502 | 9,7696 |
| Divergencia KL forward | 0,068006 | no disponible |
| Prompts exactos | 12/12 | no disponible |
| OCR/VQA alta resolucion | 12/12 | 11/12 |
| KL vs 4-bit PC-WSC+DRQ sin rotar | 0,068006 (frente a 0,107644) | no disponible |
| KL vs FWHT con plegado de pesos | 0,068006 (frente a 0,096349) | no disponible |
| Throughput de decodificacion (Triton W4A16 GEMV) | 6,86 tok/s | no disponible |
| Throughput de decodificacion (fallback PyTorch) | 3,08 tok/s | no disponible |
| VRAM residente de pesos | 23,532 GiB | no disponible |
| VRAM pico PyTorch | 24,135 GiB | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 23,532 GiB de pesos residentes en GPU y 24,135 GiB de pico en PyTorch, segun el autor. Requiere ademas 19,67 GiB de RAM del sistema para la tabla PLE en CPU.
- GPU recomendadas: una unica GPU con al menos 24 GB de VRAM, como RTX 4090, RTX 3090, A10G o L4. El modelo esta disenado explicitamente para caber en 24 GB.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 (24 GB), siempre que se disponga de suficiente RAM del sistema para la tabla PLE.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` o `AutoModelForCausalLM`; kernels Triton W4A16 GEMV incluidos. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput: 6,86 tok/s en decodificacion autorregresiva con el kernel Triton, 2,23 veces mas rapido que el fallback PyTorch (3,08 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | VRAM residente | Licencia |
|---|---|---|---|---|---|
| SiliQwen-4-35B-A3B v3 | 35B totales / 3B activos | no disponible | 4-bit + INT8 selectivo | 23,532 GiB | Apache 2.0 |
| SiliQwen-4-35B-A3B-8GB-B2-Pro (v1) | 35B totales / 3B activos | no disponible | D4 + E8 + GL(128)^16 | 7,16 GiB VRAM + 7,80 GiB CPU | Apache 2.0 |
| siliqwen4-v2-b2pro (v2) | 35B totales / 3B activos | no disponible | .slqw v5 | no disponible | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | BF16 | ~70 GiB GPU + 38,2 GiB CPU | Apache 2.0 |

La comparativa se limita a las variantes de la misma familia y al modelo base, ya que no se dispone de datos de benchmarks estandar frente a modelos de otros desarrolladores.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible; no debe asumirse la del modelo base sin verificacion.
- La model card advierte de una limitacion de la guarda de vision: frente a ataques PGD adaptativos de caja blanca, la defensa puede ser superada; los resultados de 0/12 falsos positivos y 3/3 exploits bloqueados corresponden a pruebas estaticas.
- La cuantizacion de 4 bits puede degradar tareas distintas de las medidas (perplejidad, OCR/VQA y prompts exactos); no hay evaluacion publicada en razonamiento, codigo o matematicas.
- El recuento de parametros esta marcado como no verificado por la plataforma; no debe inferirse el tamano real de los pesos a partir de la etiqueta.
- Requiere RAM del sistema para la tabla PLE en CPU; en equipos con poca memoria el modelo no podra cargarse aunque la GPU tenga 24 GB.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero es un riesgo inherente a los modelos generativos multimodales.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base; conviene revisar los terminos del repositorio Qwen original.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/SiliQwen-4-35B-A3B-v3-OnlineFWHT-4bit
- Coleccion del autor: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Repositorio SiliQuant en GitHub: https://github.com/Moissanite-Labs/siliquant
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version v1: https://huggingface.co/ahrazzle/SiliQwen-4-35B-A3B-8GB-B2-Pro
- Version v2: https://huggingface.co/ahrazzle/siliqwen4-v2-b2pro
