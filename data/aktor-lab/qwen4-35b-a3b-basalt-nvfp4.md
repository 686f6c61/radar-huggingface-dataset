# aktor-lab/Qwen4-35B-A3B-Basalt-NVFP4

## Resumen

Qwen4-35B-A3B-Basalt-NVFP4 es un empaquetado cuantizado del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado originalmente por el equipo Qwen (Alibaba). Este artefacto concreto lo publica aktor-lab, un proyecto de ingenieria centrado en optimizaciones de inferencia sobre hardware NVIDIA Blackwell, y combina expertos enrutados cuantizados en NVFP4 con una columna densa en Q6_K dentro de un unico fichero `.basalt` de 46,2 GB.

El modelo resuelve el problema de desplegar un MoE de 35B parametros totales en GPUs de consumo y estaciones de trabajo Blackwell (sm_120 y sm_121), incluyendo tarjetas de 16 GB como la RTX 5060 Ti. Ademas de la cuantizacion, el pack integra el drafter especulativo DFlash2 de RadixArk, de modo que la decodificacion especulativa funciona sin descarga ni conversion adicional.

Es relevante porque demuestra un pipeline completo de cuantizacion mixta (expertos en NVFP4, columna densa en Q6_K) con verificacion de divergencia KL frente al modelo BF16, resultados de throughput por carga de trabajo y comprobaciones de correccion bit-exacta. La licencia del artefacto es "other": las recetas y la model card son Apache-2.0, pero los pesos del drafter no declaran licencia segun el editor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (segun denominacion del modelo base) |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | Hasta 131K verificado en pruebas (16K / 64K / 127K en retrieval); contexto maximo oficial no disponible |
| Tipos de cuantizacion | Expertos enrutados NVFP4 (tipo 40, lossless), columna densa Q6_K, drafter en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | other (recetas y model card Apache-2.0; drafter sin licencia declarada) |
| Formato de pesos | `.basalt` monofichero (46.176.596.756 bytes); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE: 35B parametros totales de los que 3B se activan por token. Este artefacto no reentrena el modelo; es una conversion de pesos. Los expertos enrutados proceden de `Enntity/Qwen4-35B-A3B-NVFP4` (cuantizacion NVFP4 de tipo 40 descrita como lossless, Apache-2.0) y la columna densa se convierte desde el checkpoint BF16 oficial de Qwen a Q6_K mediante la opcion `--dense-from`.

La innovacion principal es el formato Basalt: un unico fichero que contiene el modelo cuantizado y, como seccion `dflash2-nvfp4`, el drafter especulativo DFlash2 de RadixArk, eliminando pasos de conversion y descargas separadas. El motor Basalt incluye recetas de decodificacion especulativa (MTP por defecto en el tier de 16 GB, DFlash2 en tiers de 32 GB, 96 GB y DGX Spark) y flags de kernel como `dense_tc_mtile_2cta` o `native_q80_unmasked_mma`. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto en cuatro regimenes de carga verificados: prosa, codigo, conversacion y salida estructurada.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (capacidades especificas del base no detalladas en la informacion disponible).
- Recuperacion en contexto largo: pruebas superadas de retrieval con 16K, 64K y 127K tokens (18/18 y 654/654 needles en distintos tests).
- Decodificacion especulativa integrada mediante DFlash2, con ganancias de throughput de hasta +8,01% por carga de trabajo.
- Soporte multilingue: no disponible.
- Tool calling, function calling y uso agentico: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Despliegue local en GPU de consumo: el pack esta disenado para tarjetas Blackwell de 16 GB como la RTX 5060 Ti, con un tier `16gb` que usa la receta MTP sin drafter externo. Permite ejecutar un MoE de 35B en hardware de gama media.
- Servicio de inferencia multi-cliente en estacion de trabajo: el tier `32gb-5090` y `32gb-pro4500` activa DFlash2 automaticamente y alcanza 156-177 tokens/s con `c=8` en RTX PRO 6000, adecuado para equipos pequenos con concurrencia moderada.
- Procesamiento de documentos largos: con contexto verificado de hasta 127K tokens y retrieval exacto en pruebas, sirve para resumir o consultar contratos, informes o bases de codigo extensas.
- Generacion de codigo en pipelines internos: el regimen `code` mantiene 465-618 tokens/s en `c=1` y escala a 46 tokens/s en `c=64`, util para autocompletado o generacion por lotes en CI.
- Salida estructurada para APIs: el regimen `structured` muestra las mayores ganancias con DFlash2 (+8,01% en `c=32`), lo que lo hace adecuado para generar JSON validado en backends.
- Nodos de borde con DGX Spark: el tier `spark` (GB10, 121 GiB, sm_121) permite ejecutar el modelo completo con drafter integrado en un dispositivo compacto.
- Experimentacion en cuantizacion: el repositorio de recetas y los receipts publicados permiten reproducir la comparacion KLD frente a BF16 y validar cambios de kernel.

## Benchmarks y rendimiento

Divergencia frente al modelo BF16 (KL agrupada, 34.884 filas, 96 conversaciones, KV fp16, `max_context 1024`):

| Metrica | Pack B-Q6K | Baseline jesdga @ 85d2c8607e |
|---|---|---|
| KLD agrupada | 0,0686 | 0,0879 |
| Acuerdo top-1 | 93,51% | 92,66% |

Throughput de decodificacion con DFlash2 en RTX PRO 6000 Blackwell 96 GB (tokens/s por stream, entre parentesis variacion frente a `--spec 0`):

| Concurrencia | Prosa | Codigo | Conversacion | Estructurado |
|---|---|---|---|---|
| c=1 | 618,81 (+0,23%) | 465,16 (-0,10%) | 455,32 (-4,42%) | 554,06 (+0,39%) |
| c=8 | 156,80 (+7,05%) | 167,19 (+5,06%) | 170,50 (+5,76%) | 177,67 (+5,72%) |
| c=16 | 105,34 (+3,13%) | 111,63 (+5,56%) | 114,16 (+5,92%) | 118,50 (+5,72%) |
| c=32 | 75,17 (+4,88%) | 74,56 (+5,06%) | 74,58 (+6,24%) | 74,31 (+8,01%) |
| c=64 | 45,73 (+6,13%) | 46,45 (+6,15%) | 46,41 (+6,40%) | 45,39 (+7,23%) |

Correccion y estabilidad verificadas: 0 spills de ptxas, 704/704 paridad greedy bit-exacta (spec 0, spec 8, G2), 18/18 retrieval en contexto largo, 218/218 soak de 360 s con `c=8` a 32K (654/654 needles, 0 errores, deriva -2,86%), y 896/896 paridad `div=0` en la comparacion previa sobre RC3. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero ocupa 46,2 GB (43,0 GiB); los tiers de 16 GB y 32 GB implican offload parcial o estrategias de memoria especificas del motor Basalt no detalladas.
- GPU soportadas: NVIDIA Blackwell sm_120 (RTX 5060 Ti 16 GB, RTX 5070 Ti, RTX 5080, RTX 5090, RTX PRO 4000/4500/5000/6000) y sm_121 (DGX Spark GB10, 121 GiB).
- Cabe en GPU de consumo: si, en RTX 5060 Ti 16 GB mediante el tier `16gb` con receta MTP; en RTX 5090 con tier `32gb-5090`.
- Opciones de despliegue: exclusivamente el motor Basalt mediante el instalador y el launcher de `aktor-lab/Qwen4-Basalt-NVFP4`. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en RTX PRO 6000 a 600 W, 618,81 tokens/s en `c=1` para prosa y 45,39-46,45 tokens/s en `c=64` segun carga. Datos para otras tarjetas no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Basalt-NVFP4 (este) | 35B totales / 3B activos | hasta 131K verificado | NVFP4 + Q6_K, drafter integrado | other | Blackwell sm_120/sm_121 |
| Enntity/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | NVFP4 (solo expertos) | Apache-2.0 | no disponible |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | no disponible | Basalt (pack anterior) | no disponible | Blackwell |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | BF16 | Apache-2.0 | GPU de datacenter |

El pack mejora al baseline Basalt de jesdga en KLD (0,0686 frente a 0,0879) y anade el drafter integrado. Frente al BF16 original, la ventaja es el tamano (46,2 GB frente a un checkpoint BF16 mucho mayor) a costa de una divergencia medible.

## Limitaciones y advertencias

- La licencia es "other": las recetas y la model card son Apache-2.0, pero los pesos del drafter DFlash2 no tienen licencia declarada por su editor, lo que genera incertidumbre para uso comercial.
- La evaluacion de calidad se limita a divergencia KL agrupada; no se calculo desglose por carga de trabajo ni se publicaron benchmarks academicos.
- Dependencia total del motor Basalt y de hardware Blackwell: no funciona en GPUs Ampere, Ada ni en CPU, y no hay rutas de despliegue alternativas.
- El rendimiento varia por tarjeta y tier; los datos publicados se centran en RTX PRO 6000 y no cubren todas las GPU listadas.
- En `c=1` con conversacion y DFlash2 se observa una regresion del -4,42% frente a decodificacion plana.
- El tier de 16 GB usa MTP por defecto; activar DFlash2 requiere un directorio externo, lo que anula parte de la ventaja del pack monofichero.
- Idiomas soportados, sesgos y riesgo de alucinacion no estan documentados en la informacion disponible; se heredan del modelo base Qwen4-35B-A3B.
- El contexto maximo oficial del modelo base no se detalla; el limite verificado experimentalmente es 131K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-Basalt-NVFP4
- Repositorio de recetas y launcher: https://github.com/aktor-lab/Qwen4-Basalt-NVFP4
- Perfil del autor en Hugging Face: https://huggingface.co/aktor-lab
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Expertos NVFP4 de origen: https://huggingface.co/Enntity/Qwen4-35B-A3B-NVFP4
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Baseline Basalt de jesdga: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Commit RC5 del motor Basalt: https://github.com/Maxrio9/basalt/commit/a012d6dfaec1a16a9a575a8881839817410976f0
- Perfiles de los autores: https://x.com/lasse_ai y https://x.com/niklaslenz_ai
