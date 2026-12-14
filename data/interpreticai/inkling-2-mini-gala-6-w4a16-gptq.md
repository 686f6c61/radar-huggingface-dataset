# InterpreticAI/Inkling-2-Mini-GALA-6-W4A16-GPTQ

## Resumen

Inkling-2-Mini GALA-6-W4A16-GPTQ es una edicion de contexto largo del modelo multimodal Inkling 2 Mini de Thinking Machines Lab, reimplementada y publicada por Interpretic AI. El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidad de entrada imagen-texto, y esta version introduce una capa de atencion latente propia (denominada GALA-6) que reduce la cache KV de atencion completa de 18 KiB a 2,75 KiB por token, un factor de 6,55x. Los expertos enrutados se almacenan en GPTQ W4A16 con tamano de grupo 128, pensado para GPUs de 24 GB.

La relevancia de esta build es que permite servir un contexto de 1.048.576 tokens con entrada de imagen en una unica RTX 3090, algo inviable con el modelo original a esa longitud. Incluye ademas el modelo borrador DSpark (`mtp.safetensors`) para decodificacion especulativa, lo que mejora el throughput de generacion.

La licencia es Apache 2.0, heredada del modelo original, y el repositorio ocupa 17,4 GB (25 shards de pesos mas el borrador). El modelo requiere parches propios de vLLM publicados por Interpretic; no carga en vLLM estandar, llama.cpp ni MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con atencion latente GALA-6 |
| Parametros totales | no disponible (el recuento del Hub no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | W4A16 GPTQ, group size 128 (expertos enrutados); variante NVFP4 disponible por separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (25 shards, 16,72 GB) + `mtp.safetensors` (0,64 GB) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un transformer con mezcla de expertos y capacidad multimodal de entrada imagen-texto. Sobre esa base, Interpretic AI aplica una reimplementacion de la atencion: cada visita de atencion completa almacena un latente de 512 dimensiones (1.024 para dos visitas) cuantizado a INT4, siguiendo la linea de trabajo del paper GALA (Global Amortized Latent Attention for KV Cache Compression). Esto reduce la cache KV por token de 18 KiB a 2,75 KiB, lo que multiplica por 6,55 la cantidad de tokens que caben en la memoria de la GPU.

Los pesos de los expertos enrutados se cuantizan a GPTQ W4A16 con grupo de 128, mientras que el resto de componentes se mantiene en mayor precision. El paquete incluye un modelo borrador DSpark (`mtp.safetensors`) para decodificacion especulativa. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto muy largo (hasta 1.048.576 tokens).
- Entrada multimodal imagen-texto: procesa imagenes junto con texto en la misma peticion.
- Recuperacion de informacion en contextos extensos: la model card reporta needle retrieval correcto en 3/3 pruebas a 57K, 228K y 455K tokens de entrada.
- Razonamiento matematico basico: verificacion puntual de GSM8K con 19/20 aciertos.
- Decodificacion especulativa mediante el modelo borrador DSpark incluido.
- Servicio mediante API compatible con OpenAI a traves de vLLM parcheado.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar contratos, informes o expedientes de cientos de miles de tokens junto con sus figuras y tablas en una sola pasada, gracias al contexto de 1.048.576 tokens y a la entrada multimodal.
- Recuperacion sobre corpus grandes sin RAG: con una cache KV de 2,75 KiB por token caben mas de 2,3 millones de tokens en una RTX 3090, lo que permite cargar bibliotecas completas en contexto y hacer preguntas directas sin pipeline de recuperacion.
- Asistencia sobre bases de codigo: ingestar un repositorio entero en contexto para responder preguntas de arquitectura o localizar dependencias entre ficheros, aprovechando la ventana larga.
- Procesamiento por lotes en hardware de consumo: desplegar un asistente multimodal en una unica RTX 3090 con 24 GB, reduciendo coste de infraestructura frente a soluciones multi-GPU.
- Revision de documentacion tecnica con diagramas: extraer conclusiones de manuales y planos que combinan texto e imagenes en un mismo prompt.
- Investigacion sobre compresion de cache KV: servir como referencia reproducible para experimentos con atencion latente y cuantizacion INT4, dado que el codigo de parches es publico.
- Prototipado de agentes de contexto largo: usar la API compatible con OpenAI para integrar el modelo en orquestadores existentes sin cambiar el cliente.

## Benchmarks y rendimiento

Medido en una RTX 3090 (24 GB, GPU unlock activado, limite de 420 W) con longitud maxima de 1.048.576 tokens y DSpark activo:

| Prueba | Resultado |
|---|---|
| Pool KV en GPU | 2.382.484 tokens |
| Needle retrieval a 57K / 228K / 455K tokens | 3/3 |
| GSM8K spot check | 19/20 |

Velocidad con cache fria, peticion unica:

| Tokens de entrada | Procesamiento de prompt | Generacion |
|---:|---:|---:|
| 56.967 | 5.724 tokens/s | 146,5 tokens/s |
| 227.607 | 3.853 tokens/s | 72,5 tokens/s |
| 455.175 | 2.739 tokens/s | 46,6 tokens/s |

Los resultados completos de benchmarks de GALA-6 se publican en la model card de la variante NVFP4. No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni otras evaluaciones estandar del modelo base.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 17,4 GB (16,72 GB de pesos + 0,64 GB del borrador), por lo que encaja en 24 GB junto con cache KV y overhead de ejecucion.
- GPU recomendada segun el autor: una RTX 3090 (SM86). No se documentan otras GPU en la informacion disponible.
- Cabe en GPU de consumo: si, en RTX 3090 de 24 GB; no se confirma compatibilidad con GPUs de menos memoria.
- Despliegue: exclusivamente mediante vLLM parcheado por Interpretic (`github.com/INTERPRETIC/gala-6-vllm`), sobre el build HyperInkling SM86 (vLLM 0.34.0rc1, commit `53c1d650c`). La imagen estandar `vllm/vllm-openai`, llama.cpp, MLX y HyperInkling sin parches no pueden cargar el modelo.
- Latencia y throughput: ver tabla de benchmarks; generacion de 146,5 tokens/s con 57K de entrada y 46,6 tokens/s con 455K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| GALA-6-W4A16-GPTQ (este) | no disponible | 1.048.576 | W4A16 GPTQ | Apache 2.0 | Requiere vLLM parcheado; cache KV 2,75 KiB/token |
| Inkling 2 Mini (base) | no disponible | no disponible | BF16 y otras | Apache 2.0 | Cache KV de 18 KiB/token; sin compresion GALA |
| GALA-6-NVFP4 (misma familia) | no disponible | 1.048.576 | NVFP4 | Apache 2.0 | Mismo layout KV, formato alternativo de pesos |

No se dispone de datos para comparar con modelos de otras familias (parametros, benchmarks o contexto) en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia critica de parches propios: sin el repositorio `gala-6-vllm` y el build HyperInkling SM86, el modelo no carga. Esto complica el mantenimiento y la actualizacion a nuevas versiones de vLLM.
- Compatibilidad de hardware restringida: solo se documenta el funcionamiento en RTX 3090; no hay garantia en otras arquitecturas.
- La cuantizacion W4A16 puede degradar la calidad frente al modelo base en tareas sensibles; la model card solo aporta una verificacion puntual de GSM8K (19/20), insuficiente para caracterizar el impacto.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como en cualquier modelo generativo, debe validarse la salida en produccion.
- Idiomas soportados no documentados; no se puede garantizar calidad en castellano u otros idiomas.
- Sesgos conocidos: no disponibles.
- Uso comercial permitido por Apache 2.0, pero sujeto a la politica de uso aceptable de Thinking Machines Lab enlazada en la model card.
- El recuento de parametros del Hub no esta verificado; no debe usarse para inferir tamano de pesos ni VRAM.
- El modelo tiene 38 descargas y 0 likes en el momento de la consulta; la validacion por parte de la comunidad es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InterpreticAI/Inkling-2-Mini-GALA-6-W4A16-GPTQ
- Variante NVFP4: https://huggingface.co/InterpreticAI/GALA-6-NVFP4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de parches vLLM: https://github.com/INTERPRETIC/gala-6-vllm
- Build HyperInkling SM86: https://github.com/Pento95/HyperInkling
- Paper GALA: https://arxiv.org/abs/2612.10105
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Sitio de Interpretic AI: https://interpretic.ai
