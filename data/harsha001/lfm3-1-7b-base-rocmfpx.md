# Harsha001/LFM3-1.7B-Base-ROCmFPX

## Resumen

LFM3-1.7B-Base-ROCmFPX es una cuantizacion en formato GGUF del modelo base LiquidAI/LFM3-1.7B-Base, publicada por el usuario Harsha001. No se trata de un modelo nuevo, sino de una conversion a tipos de peso de baja precision especificos del fork ROCmFPX de llama.cpp, orientados a GPU AMD (ROCm/HIP), Vulkan y, en particular, a la plataforma Strix Halo. El modelo subyacente es un transformer de 1.728.801.742 parametros (aproximadamente 1,73 mil millones) sin ajuste conversacional, pensado para fine-tuning y generacion de texto por continuacion.

La relevancia de esta publicacion es practica: ofrece pesos cuantizados de 8, 6 y 4 bits con una divergencia KL frente a BF16 medida y comparada con cuantizaciones estandar de llama.cpp (Q8_0, Q6_K, Q4_K_M). El archivo de 6 bits, recomendado por el autor, iguala el tamano de un Q6_K estandar pero con menor divergencia KL (0,0031 frente a 0,0039) y mayor coincidencia de token top (96,9% frente a 96,6%). El repositorio ocupa 7,2 GB y acumula 3265 descargas.

Conviene senalar que el autor ha anunciado que los archivos se eliminaran en un plazo de una a dos semanas para liberar espacio, manteniendo el README como documentacion. Ademas, los ficheros solo se han verificado en CPU y no se han probado aun en hardware AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI/LFM3-1.7B-Base); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 1.728.801.742 (aproximadamente 1,73B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ROCmFPX 8-bit (Q8_0_ROCMFPX con escalas por tensor), ROCmFPX 6-bit (Q6_0_ROCMFPX con escalas por tensor), ROCmFP4-FAST 4-bit para Strix Halo (attention y capa de salida en 8-bit) |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF |

Tamano de los archivos publicados:

| Archivo | Tamano | Pesos | Divergencia KL vs BF16 | Mismo token top que BF16 |
|---|---:|---|---:|---:|
| `LFM3-1.7B-Base-Q8_0_ROCMFPX.gguf` | 1,80 GB | ROCmFPX 8-bit | 0,0007* | 98,7%* |
| `LFM3-1.7B-Base-Q6_K_ROCMFPX.gguf` (recomendado) | 1,43 GB | ROCmFPX 6-bit | 0,0031 | 96,9% |
| `LFM3-1.7B-Base-Q4_0_ROCMFP4_STRIX_O8.gguf` | 1,06 GB | ROCmFP4-FAST 4-bit para Strix Halo | 0,040* | 89,7%* |
| Q8_0 estandar (referencia, no subido) | 1,85 GB | llama.cpp Q8_0 | 0,0006 | 98,7% |
| Q4_K_M estandar (referencia, no subido) | 1,10 GB | llama.cpp Q4_K_M | 0,0267 | 92,0% |
| Q6_K estandar (referencia, no subido) | 1,43 GB | llama.cpp Q6_K | 0,0039 | 96,6% |

Las metricas se midieron sobre 40 fragmentos de 512 tokens de WikiText-2 (split de test) frente al GGUF BF16, en CPU. Los asteriscos indican que los datos de los archivos de 8 y 4 bits proceden de una ejecucion de octubre con recetas casi identicas; los archivos nuevos solo pasaron una prueba corta de respuesta.

## Arquitectura y entrenamiento

El modelo subyacente es LiquidAI/LFM3-1.7B-Base, el checkpoint preentrenado de la familia LFM3 de Liquid AI, sin ajuste conversacional. La informacion proporcionada no detalla la arquitectura interna (tipo de atencion, capas, dimensiones), el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas del modelo base mas alla de su identificacion como modelo de la familia LFM3.

Lo que si documenta esta publicacion es el proceso de cuantizacion: conversion a GGUF BF16 con el script `convert_hf_to_gguf.py` del fork, calculo de una importance matrix a partir del archivo BF16 sobre un texto de calibracion general (`calibration_datav3`) en fragmentos de 512 tokens, y cuantizacion con `llama-quantize --imatrix` para todos los archivos. El archivo de 6 bits se genero con `LLAMA_ROCMFPX_TENSOR_SCALE=1`, que almacena una escala potencia de dos por tensor de pesos (aplicada en tiempo de ejecucion sin configuracion adicional), y con `--token-embedding-type q6_K`. El soporte de LFM3 en el fork proviene del pull request #31252 de llama.cpp; LFM3-Omni y LFM3-Audio requieren trabajo adicional upstream.

## Capacidades

- Generacion de texto por continuacion: es un modelo base, por lo que la tarea natural es completar texto a partir de un prefijo.
- Fine-tuning: el checkpoint esta pensado para ajuste posterior en tareas especificas.
- No incluye ajuste conversacional: el autor indica explicitamente que para chat debe usarse LFM3-1.7B en lugar de esta version base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponibles; no se documentan para este checkpoint base.
- Razonamiento multi-paso y agentes: no disponibles; no se documentan.
- Capacidades especiales (vision, audio, modo de razonamiento): no disponibles en esta publicacion; el autor menciona que LFM3-Omni y LFM3-Audio existen en la familia pero requeriran soporte adicional en llama.cpp.

## Casos de uso

- Fine-tuning de dominio especifico: al ser un modelo base de 1,73B sin ajuste conversacional, es adecuado como punto de partida para ajustar con datos propios (por ejemplo, clasificacion de texto o generacion de informes) en equipos con recursos limitados, dado que el archivo de 6 bits ocupa 1,43 GB.
- Generacion de texto por continuacion en local: el modelo puede ejecutarse en GPU AMD mediante el fork ROCmFPX con Vulkan o HIP/ROCm, usando `llama-completion` con un prefijo y un numero de tokens a generar, lo que encaja en tareas de autocompletado o redaccion asistida sin conexion.
- Prototipado en Strix Halo: el archivo de 4 bits ROCmFP4-FAST esta disenado para los kernels FP4 rapidos del fork en AMD Strix Halo, con attention y capa de salida en 8-bit, lo que permite experimentar con un modelo de 1,73B en un equipo con memoria unificada.
- Evaluacion de cuantizaciones: los datos de divergencia KL y coincidencia de token top frente a BF16 permiten comparar el impacto de distintos esquemas de cuantizacion (ROCmFPX frente a Q8_0, Q6_K y Q4_K_M estandar) en un modelo concreto, util para investigacion sobre compresion de pesos.
- Inferencia en entornos con GPU AMD y Vulkan: el fork soporta Vulkan ademas de HIP/ROCm, de modo que el modelo puede desplegarse en equipos AMD donde las builds estandar de llama.cpp no ofrecen los tipos de peso ROCmFPX.
- Base para pipelines de generacion de codigo o texto tecnico tras ajuste: el modelo base puede especializarse mediante fine-tuning en corpus de codigo o documentacion, y luego cuantizarse de nuevo con la misma receta documentada (importance matrix mas `llama-quantize --imatrix`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de calidad son las metricas de cuantizacion frente a BF16 sobre WikiText-2:

| Metrica | ROCmFPX 8-bit | ROCmFPX 6-bit | ROCmFP4 4-bit Strix | Q8_0 estandar | Q6_K estandar | Q4_K_M estandar |
|---|---:|---:|---:|---:|---:|---:|
| Divergencia KL vs BF16 | 0,0007* | 0,0031 | 0,040* | 0,0006 | 0,0039 | 0,0267 |
| Mismo token top que BF16 | 98,7%* | 96,9% | 89,7%* | 98,7% | 96,6% | 92,0% |
| Tamano | 1,80 GB | 1,43 GB | 1,06 GB | 1,85 GB | 1,43 GB | 1,10 GB |

Medido sobre 40 fragmentos de 512 tokens de WikiText-2 (test), frente al GGUF BF16, en CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo mas la cache KV y overhead del runtime; es decir, alrededor de 1,1 GB para el archivo de 4 bits, 1,45 GB para el de 6 bits y 1,85 GB para el de 8 bits, sin contar la cache KV (no se documenta la longitud de contexto, por lo que no puede estimarse su tamano).
- GPU recomendadas: el autor cita AMD Strix Halo (objetivo `gfx1151`) y RX 7900 (`gfx1100`) como destinos del fork ROCmFPX; tambien es posible usar Vulkan.
- GPU consumer: por tamano, el modelo cabe en cualquier GPU consumer con 2 GB o mas de VRAM libre, pero los tipos de peso ROCmFPX requieren el fork HV3002/ROCmFPX; las builds estandar de llama.cpp, LM Studio u Ollama pueden no cargar estos archivos.
- Opciones de despliegue: fork HV3002/ROCmFPX de llama.cpp, compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151` (o `gfx1100` para RX 7900); ejecucion con `build/bin/llama-completion -m <archivo> -ngl 99 -p "<prefijo>" -n <tokens>`.
- Latencia y throughput: no disponibles; los archivos solo se han verificado en CPU y no se han probado en hardware AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Base-ROCmFPX (esta publicacion) | 1,73B | No disponible | KL 0,0031 (6-bit), 0,0007 (8-bit), 0,040 (4-bit) | LFM Open License v1.0 | GGUF en Hugging Face; archivos previstos para borrado |
| LiquidAI/LFM3-1.7B-Base (original) | 1,73B | No disponible | BF16 de referencia | LFM Open License v1.0 | Pesos originales en Hugging Face |
| Cuantizaciones estandar de llama.cpp (Q8_0, Q6_K, Q4_K_M) del mismo modelo | 1,73B | No disponible | KL 0,0006 / 0,0039 / 0,0267 | LFM Open License v1.0 | No subidas en este repositorio; generables con llama.cpp estandar |
| LFM3-1.7B (version con ajuste conversacional) | No disponible | No disponible | No disponible | LFM Open License v1.0 (presumiblemente) | Mencionada por el autor para uso de chat |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye otros modelos de la misma categoria.

## Limitaciones y advertencias

- Es un modelo base sin ajuste conversacional: no debe usarse directamente como asistente de chat; para eso el autor remite a LFM3-1.7B.
- Los archivos ROCmFPX (8 bits, 6 bits y el de 4 bits para Strix) requieren el fork HV3002/ROCmFPX; llama.cpp estandar, LM Studio, Ollama y otras builds pueden no cargarlos.
- Los archivos solo se han comprobado en CPU y no se han probado en hardware AMD; el rendimiento real en GPU AMD no esta verificado.
- El archivo de 4 bits para Strix Halo diverge mas de BF16 que un Q4_K_M estandar (0,040 frente a 0,0267) y solo coincide en el 89,7% de tokens top; el autor recomienda los archivos de 6 u 8 bits cuando la calidad importa mas que la velocidad y el tamano.
- El autor ha anunciado que los archivos se eliminaran en una o dos semanas (aviso del 13 de diciembre de 2026); quien necesite los pesos debe descargarlos antes.
- Licencia LFM Open License v1.0: el uso comercial esta permitido para empresas con ingresos anuales inferiores a 10 millones de dolares; por encima de esa cifra no queda cubierto. Hay que leer el archivo LICENSE antes de usar los pesos.
- No es una publicacion oficial de Liquid AI; todo el credito del modelo corresponde a sus autores.
- Riesgo de alucinacion, sesgos conocidos y limitaciones de idioma: no se documentan en la informacion proporcionada.
- La longitud de contexto no esta disponible, lo que impide planificar despliegues que dependan de ventanas largas.
- LFM3-Omni y LFM3-Audio requieren trabajo adicional en llama.cpp upstream y no estan soportados por este fork en el momento de la publicacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Harsha001/LFM3-1.7B-Base-ROCmFPX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Fork ROCmFPX de llama.cpp: https://github.com/HV3002/ROCmFPX
- Pull request de soporte LFM3 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/31252
- Modelo relacionado mencionado por el autor (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
