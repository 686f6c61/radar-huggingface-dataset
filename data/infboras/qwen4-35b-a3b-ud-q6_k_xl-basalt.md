# infboras/Qwen4-35B-A3B-UD-Q6_K_XL-Basalt

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Qwen (Alibaba), con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token. Esta ficha describe el paquete de inferencia `infboras/Qwen4-35B-A3B-UD-Q6_K_XL-Basalt`, una conversion al formato Basalt (motor de inferencia basado en GGUF) creada por el usuario infboras a partir de la cuantizacion `UD-Q6_K_XL` de Unsloth.

El objetivo del paquete es ocupar un punto intermedio que ningun otro paquete oficial de Basalt cubre: mayor precision que el paquete oficial `NVFP4` (expertos enrutados en `Q6_K`, ~6,6 bpw, frente a ~4,25 bpw) y una tabla n-grama (PLE) en `Q8_0` en lugar de `IQ4_NL`, pero aun mas ligero que el paquete oficial de 8 bits `MXFP8` (50,26 GiB frente a ~57,6 GiB). El modelo esta disenado para saturar una maquina con 16 GB de VRAM y 32 GB de RAM.

El autor declara que el paquete funciona y ha sido medido de forma preliminar (banda de calidad de 8 bits, con aproximadamente la mitad de KLD que el paquete oficial `NVFP4` en la misma bateria completa), pero advierte explicitamente de que no se recomienda para produccion ni para trabajo serio, al no existir evaluacion en tareas downstream, contexto largo ni multiples configuraciones de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con proyecciones de atencion cuantizadas, hyper-connections y splits `ssm_alpha/beta`; incluye torre de vision y drafter DFlash 2 |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones (~3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `UD-Q6_K_XL` (expertos enrutados `Q6_K`, ~6,6 bpw; tabla n-grama PLE en `Q8_0`; proyecciones de atencion `Q8_0`; indexers y `ple_key/ple_value` en `BF16`) |
| Idiomas soportados | Multilingue (sin listado especifico en la informacion disponible) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | Basalt (pack de inferencia de archivo unico construido desde GGUF; 50,26 GiB) |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen4-35B-A3B`, un MoE de 35B parametros con ~3B activos. Segun el censo de tensores del GGUF recogido en la model card, el pack contiene 912 tensores: `Q8_0` x431, `F32` x335, `Q6_K` x120, `BF16` x24 y `F16` x1. Las proyecciones de atencion (`attn_k/v`, `attn_q`, `attn_output`) estan en `Q8_0`; los expertos enrutados en `Q6_K`; las hyper-connections y los splits `ssm_alpha/beta` en `Q8_0`; los indexers y `ple_key/ple_value` en `BF16`. La tabla n-grama (PLE, `per_layer_token_embd.weight`) ocupa el segundo shard del GGUF original y esta en `Q8_0`.

El pack se construyo con el convertidor de Basalt v0.8.0 a partir de la cuantizacion `UD-Q6_K_XL` de Unsloth (dos shards: 30.450.999.392 B y 21.760.487.616 B). Mediante `--sections-from` se copiaron byte a byte tres secciones del paquete oficial `NVFP4` de Basalt: el drafter DFlash 2 (`dflash2`), la torre de vision CLIP (`vision/mmproj`) y `mtp/draft_vocab`. La seccion `vision/text_vocab` se regenero desde el tokenizador del propio GGUF. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en modo multilingue.
- Razonamiento y generacion de codigo (capacidades esperadas del modelo base; no verificadas en la model card del pack).
- Capacidad de vision: el pack incluye la torre de vision CLIP (`vision/mmproj`) copiada del paquete oficial `NVFP4`.
- Decodificacion especulativa mediante el drafter DFlash 2 (`RadixArk/Qwen4-35B-A3B-Dflash2`), que permite acelerar la generacion.
- Arquitectura MoE con ~3B parametros activos, lo que reduce el coste computacional por token frente a un modelo denso de 35B.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion e investigacion de cuantizaciones MoE: el pack sirve para comparar la calidad de `Q6_K` frente a `NVFP4` y `MXFP8` en el motor Basalt, con mediciones de KLD contra la referencia BF16.
- Despliegue en estaciones de trabajo con 16 GB de VRAM y 32 GB de RAM: el modelo cabe en ese perfil gracias a que los expertos que no entran en VRAM se evaluan en CPU y la tabla PLE se transmite desde SSD con `--ple-io direct`.
- Experimentacion con decodificacion especulativa: el drafter DFlash 2 incluido permite probar tecnicas de aceleracion de inferencia en un MoE de ~3B activos.
- Prototipos de generacion de texto multilingue en entornos de desarrollo con recursos limitados, aprovechando la licencia Apache-2.0 para uso interno.
- Pruebas de pipelines de vision-lenguaje: la torre CLIP incluida permite validar flujos multimodales en el motor Basalt.
- Benchmarking de infraestructura: el pack esta dimensionado para saturar exactamente 16 GB de VRAM y 32 GB de RAM, por lo que es util para medir el rendimiento de un sistema en ese perfil concreto.
- Estudio de tablas PLE: la tabla `Q8_0` (RMSE 0,0053 frente a BF16, ~14x menor que `IQ4_NL` con 0,0758) permite investigar el impacto de la precision de la tabla n-grama en la calidad final.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Banda de calidad (frente a BF16) | Banda de 8 bits (medicion preliminar) |
| KLD frente al paquete oficial `NVFP4` | Aproximadamente 2x menor en la misma bateria completa |
| RMSE de tabla PLE `Q8_0` frente a BF16 | 0,0053 |
| RMSE de tabla PLE `IQ4_NL` frente a BF16 | 0,0758 |
| RMSE de tabla PLE `Q5_1` frente a BF16 | 0,0377 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica que no existe evaluacion en tareas downstream, contexto largo ni multiples configuraciones de hardware.

## Requisitos de hardware

- VRAM estimada: disenado para 16 GB de VRAM y 32 GB de RAM. Los 24,61 GiB de expertos `Q6_K` no caben completos en 16 GB, por lo que los expertos restantes residen en RAM de host y se evaluan en CPU mediante el tier de expertos compartidos con swaps adaptativos.
- La tabla n-grama `Q8_0` (20,27 GiB) se transmite desde SSD fila a fila con `--ple-io direct` (valor por defecto), sin coste adicional de RAM.
- `--ple-io ram` no es viable en 32 GB de RAM: bloquear la tabla completa (20,27 GiB) junto con los ~17 GiB de expertos residentes en RAM supera los 31 GiB y el arranque se rechaza.
- GPU recomendadas: no disponible de forma especifica. El autor remite a otras cuantizaciones segun el perfil: por debajo de 16 GB de VRAM o 32 GB de RAM, la escalera oficial `STQ` (`Qwen4-35B-A3B-STQ-3.000bpw-16GB`, `-2.750bpw-12GB`, `-2.500bpw-8GB`) o el paquete `NVFP4`; con 24 GB de VRAM o mas, el paquete oficial 8 bits `MXFP8` (que mantiene todos los expertos en la tarjeta).
- Opciones de despliegue: motor Basalt v0.8.0 (unico formato soportado por este pack). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo / paquete | Parametros | Precision | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| `infboras/Qwen4-35B-A3B-UD-Q6_K_XL-Basalt` (este) | 35B totales, ~3B activos | `Q6_K` (~6,6 bpw) + PLE `Q8_0` | 50,26 GiB | Apache-2.0 | Objetivo 16 GB VRAM + 32 GB RAM |
| `Qwen4-35B-A3B-NVFP4.basalt` (oficial) | 35B totales, ~3B activos | `NVFP4` (~4,25 bpw) + PLE `IQ4_NL` | 32,02 GiB | Apache-2.0 | Menor precision; deja mas margen de memoria |
| `Qwen4-35B-A3B-MXFP8.basalt` (oficial) | 35B totales, ~3B activos | 8 bits (`MXFP8`) | ~57,6 GiB | Apache-2.0 | Todos los expertos en GPU; mas cercano a BF16 |
| `Qwen4-35B-A3B-STQ-*` (oficial) | 35B totales, ~3B activos | 2,500-3,000 bpw | no disponible | Apache-2.0 | Escalera para equipos de 8-16 GB |

## Limitaciones y advertencias

- El autor declara explicitamente que el pack no se recomienda para produccion ni para trabajo serio.
- Medicion de calidad preliminar y de una sola maquina: no hay evaluacion en tareas downstream, contexto largo ni multiples configuraciones de hardware.
- La longitud de contexto no esta documentada en la informacion disponible.
- El pack depende exclusivamente del motor Basalt v0.8.0; no se ha verificado compatibilidad con otros motores de inferencia.
- `--ple-io ram` no es viable en 32 GB de RAM; debe usarse `--ple-io direct`.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0, sin restricciones adicionales conocidas para uso comercial.
- El rendimiento depende del almacenamiento SSD (la tabla PLE se lee fila a fila) y de la memoria de host, no solo de la GPU.

## Enlaces

- Hugging Face: https://huggingface.co/infboras/Qwen4-35B-A3B-UD-Q6_K_XL-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Paquete oficial NVFP4 de Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
