# davetha/Qwen4-35B-A3B-Radiance-MX2.8-DFlash2

## Resumen

Qwen4-35B-A3B-Radiance-MX2.8-DFlash2 es una cuantizacion de precision mixta del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario davetha bajo licencia Apache 2.0. Se distribuye como un contenedor del runtime Radiance 2.5.0 y combina expertos cuantizados con precision por capa, seleccionados mediante divergencia KL medida contra el modelo bf16, junto con el drafter Qwen4-35B-A3B-Dflash2 de RadixArk integrado para decodificacion especulativa.

El objetivo es permitir ejecutar un modelo MoE de 35B parametros totales en una GPU de 16 GB de VRAM, manteniendo una calidad cercana al modelo original. El build MX2.8 emplea una media de 2.8 bits por peso en los expertos enrutados (11.90 GiB), con el resto del modelo anadido unos 4 GiB adicionales en la tarjeta y una tabla n-gram de 19 GiB residente en RAM del sistema.

La relevancia de esta ficha radica en que demuestra una tecnica de cuantizacion no uniforme guiada por metricas (knapsack sobre precios de KL por unidad) aplicada a un MoE grande, con resultados documentados de divergencia KL, coincidencia top-1 y perplejidad frente a bf16. Es un ejemplo practico de optimizacion extrema para hardware de consumo y de despliegue en ROCm/RDNA4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); contenedor Radiance 2.5.0 con expertos de precision mixta |
| Parametros totales | 35B (heredado del modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos, segun denominacion del modelo base) |
| Longitud de contexto | 32K tokens en la configuracion de servicio incluida (16 GiB VRAM, 2 secuencias) |
| Tipos de cuantizacion | IQR-V4 trellis (2-bit en `tcq=15`, 3-bit, 4-bit, 5-bit), trunk `attn_qg`/`ssm_inz` 5-bit trellis, resto int8 rotado, mixers E4M3, vision tower en bf16, drafter lineales int8 rotados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Radiance (`.rad`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35B parametros totales y aproximadamente 3B activos. Esta publicacion no reentrena el modelo: aplica una cuantizacion post-entrenamiento sobre los pesos del modelo base. La innovacion principal es la seleccion de precision por capa y proyeccion: cada una de las 20 unidades (banda de 4 capas × `gate_up`/`down`) se precio intercambiandola sola a 2, 3, 4 o 5 bits en un build uniforme y midiendo el cambio de KL (60 swaps en total). Un knapsack exacto eligio la mezcla de menor KL que cabe en el presupuesto de bytes. El resultado: todas las proyecciones de expertos a 3 bits excepto `gate_up` en las capas 24-35 a 2 bits.

El formato es IQR-V4 trellis calibrado con GPTQ (expertos rotados fwht128, act order), con el trunk en 5 bits trellis, el resto en int8 rotado, mixers y tabla n-gram en E4M3 y el vision tower en bf16. El drafter DFlash2 de RadixArk se integra para decodificacion especulativa. La evaluacion de calidad se realizo con el evaluador KL integrado de Radiance sobre 48 documentos retenidos y 106.780 posiciones puntuadas (codigo fuente, Q&A de codigo, tool calling, prosa tecnica y documentos de contexto largo de ~24K tokens), sin solapamiento con los datos de calibracion. No se dispone de informacion sobre el dataset de entrenamiento original del modelo base ni sobre fases de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B.
- Codigo y matematicas: el modelo base esta orientado a tareas de codigo; la evaluacion de calidad incluye codigo fuente y Q&A de codigo.
- Tool calling / function calling: incluido en el conjunto de evaluacion de calidad del autor.
- Vision: el contenedor incluye un vision tower bf16 (0.83 GiB) que puede residir en VRAM o en RAM del sistema.
- Contexto largo: soporta hasta 32K tokens en la configuracion de servicio de 16 GB; la evaluacion incluye documentos de ~24K tokens.
- Decodificacion especulativa: integra el drafter DFlash2 para acelerar la generacion.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de 16 GB: ejecutar un MoE de 35B completamente en GPU en tarjetas consumer de 16 GB (o con ~16 GB libres), usando la configuracion YAML incluida con presupuesto de 16 GiB, contexto de 32K y 2 secuencias.
- Asistencia de codigo en estacion de trabajo: el modelo base esta orientado a codigo y la evaluacion de calidad cubre codigo fuente y Q&A; adecuado para autocompletado y generacion en local sin depender de la nube.
- Agentes con tool calling: la evaluacion incluye tool calling y el modelo soporta function calling, lo que permite integrarlo en pipelines de agentes con llamadas a herramientas.
- Procesamiento de documentos tecnicos largos: con 32K de contexto y buen rendimiento en documentos de ~24K tokens, sirve para resumir y consultar documentacion tecnica.
- Despliegue en hardware AMD ROCm/RDNA4: el contenedor esta pensado para ROCm con dispositivos `/dev/kfd` y `/dev/dri`, util para entornos con GPUs AMD.
- Servicio con offload a RAM: si se dispone de RAM del sistema, el modo `expert_tiered` permite ejecutar cuantizaciones mayores (por ejemplo IQ4R-V4) manteniendo los expertos calientes en VRAM y el resto en RAM fijada.
- Vision en local: el vision tower incluido permite tareas de comprension de imagenes en el mismo despliegue, ubicando el tower en RAM si la VRAM es ajustada.

## Benchmarks y rendimiento

El autor publica metricas de calidad (divergencia KL frente a bf16) sobre 48 documentos retenidos y 106.780 posiciones puntuadas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Build | Pesos expertos | Bits medios | KL media vs bf16 | Mediana | p99.9 | Top-1 match | PPL vs bf16 |
|---|---:|---:|---:|---:|---:|---:|---:|
| IQ2R-V4 (2-bit uniforme) | 8.90 GiB | 2.0 | 0.1365 | 0.0400 | 4.26 | 86.5% | +4.34% |
| MX2.8 | 11.90 GiB | 2.8 | 0.0682 | 0.0178 | 2.83 | 90.7% | +0.92% |
| IQ3R-V4 (3-bit uniforme) | 12.66 GiB | 3.0 | 0.0558 | 0.0140 | 2.32 | 91.5% | +0.77% |
| MX3.2 | 13.40 GiB | 3.2 | 0.0493 | 0.0123 | 2.42 | 92.0% | +0.68% |
| IQ4R-V4 (4-bit uniforme) | 16.40 GiB | 4.0 | 0.0327 | 0.0077 | 1.49 | 93.5% | +0.33% |
| IQ5R-V4 (5-bit uniforme) | 20.50 GiB | 5.0 | 0.0254 | 0.0058 | 1.10 | 94.2% | +0.21% |

El autor indica que los resultados de velocidad en una tarjeta estan pendientes de medicion y se anadiran a la model card.

## Requisitos de hardware

- VRAM: 16 GiB para el build MX2.8 en la configuracion incluida (32K de contexto, 2 secuencias). Los expertos ocupan 11.90 GiB; el trunk, `lm_head`, mixers, vision tower y drafter suman unos 4 GiB adicionales en la tarjeta.
- RAM del sistema: la tabla n-gram de 19 GiB reside en RAM; en modo offload se anaden 16 GiB de RAM fijada para expertos (ademas de los ~21 GiB de la tabla n-gram).
- GPU: el contenedor esta orientado a ROCm/RDNA4 (dispositivos `/dev/kfd` y `/dev/dri`). No se especifican modelos de GPU concretos en la informacion disponible.
- Cabe en GPU consumer de 16 GB (o con ~16 GB libres en una mayor).
- Despliegue: contenedor Docker `stilldeadcode/radiance:2.5.0` con configuracion YAML; requiere `--ulimit memlock=-1:-1` para fijar RAM en modo offload.
- Opciones de offload: `placement: expert_tiered` con `host-pool-mib`, `expert-profile` + `expert-pin-top` para mantener expertos calientes residentes, y `weights-disk-tier: true` para transmitir pesos frios desde disco.
- Ajustes si no cabe: reducir `max-model-len` o `max-num-seqs`, o usar `kv-cache-dtype: i6r`.
- Latencia y throughput: no disponibles (el autor indica que las mediciones de velocidad estan pendientes).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL vs bf16) | Licencia | Formato |
|---|---|---|---|---|---|
| MX2.8 (esta ficha) | 35B totales / ~3B activos | 32K (config. 16 GB) | 0.0682 KL media, 90.7% top-1 | Apache 2.0 | Contenedor Radiance |
| IQ2R-V4 (uniforme 2-bit) | 35B totales / ~3B activos | 32K (config.) | 0.1365 KL media, 86.5% top-1 | Apache 2.0 | Contenedor Radiance |
| IQ3R-V4 (uniforme 3-bit) | 35B totales / ~3B activos | 32K (config.) | 0.0558 KL media, 91.5% top-1 | Apache 2.0 | Contenedor Radiance |
| IQ4R-V4 (uniforme 4-bit) | 35B totales / ~3B activos | 32K (config.) | 0.0327 KL media, 93.5% top-1 | Apache 2.0 | Contenedor Radiance |

Todas las alternativas comparadas son cuantizaciones del mismo modelo base Qwen4-35B-A3B dentro del ecosistema Radiance. No se dispone de comparacion con cuantizaciones de otros formatos (GGUF, AWQ) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2.8 bits medios introduce perdida de calidad medible: KL media de 0.0682 y perplejidad +0.92% frente a bf16; el top-1 match es del 90.7%, por debajo de builds de mayor precision.
- El build MX2.8 tiene mas KL que IQ3R-V4 (0.0558) y MX3.2 (0.0493); si hay VRAM suficiente, el autor recomienda MX3.2 o IQ3R-V4.
- La tabla n-gram de 19 GiB debe residir en RAM del sistema, lo que exige abundante memoria host incluso en el modo de 16 GB de VRAM.
- El despliegue requiere el runtime Radiance 2.5.0 y Docker; no es compatible con vLLM, llama.cpp, Ollama ni TGI en el formato distribuido.
- El contenedor esta orientado a ROCm/RDNA4; el soporte en otras plataformas no esta documentado en la informacion disponible.
- En modo offload, el rendimiento depende del ancho de banda de RAM y del disco; el autor advierte de que el coste de velocidad es menor de lo esperado pero no lo cuantifica.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y los resultados de velocidad estan pendientes: no hay validacion independiente publicada.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base Qwen4-35B-A3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-MX2.8-DFlash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Build IQ4R-V4 + DFlash2: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2
- Build IQ4.3R-RCO (referencia del enfoque por unidad): https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-IQ4.3R-RCO
