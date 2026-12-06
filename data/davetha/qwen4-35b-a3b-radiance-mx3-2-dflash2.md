# davetha/Qwen4-35B-A3B-Radiance-MX3.2-DFlash2

## Resumen

Qwen4-35B-A3B-Radiance-MX3.2-DFlash2 es una cuantizacion de precision mixta del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario davetha bajo el formato contenedor Radiance 2.5.0. No se trata de un modelo entrenado desde cero, sino de una compilacion de pesos comprimidos que combina expertos enrutados a distinta precision (2, 3, 4 y 5 bits) seleccionados mediante un algoritmo de mochila (knapsack) que minimiza la divergencia KL respecto al modelo original en bf16. El resultado ocupa unos 13,40 GiB en pesos de expertos y cabe completo en una GPU de 20 GB de VRAM a 128K de contexto con 4 secuencias concurrentes.

La propuesta resuelve un problema practico muy concreto: desplegar un modelo MoE de 35B parametros totales en tarjetas consumer de 24 GB o en GPUs de 32 GB que tambien atienden el escritorio. Frente a una cuantizacion uniforme de 3 bits (IQ3R-V4), esta mezcla reduce la KL media un 12% con solo 0,74 GiB adicionales de peso de expertos, y mejora en todos los dominios evaluados: codigo, tool calling, prosa tecnica y contexto largo.

El paquete integra ademas el drafter Qwen4-35B-A3B-Dflash2 de RadixArk para decodificacion especulativa, lo que acelera la generacion sin cambiar la distribucion de salida. La licencia es Apache 2.0, heredada del modelo base, y el repositorio ocupa 39,6 GB en total (incluye tabla n-gram de 19 GiB que reside en RAM del sistema).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion hibrida y torre de vision, segun modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (modelo base) |
| Parametros activos | A3B, aproximadamente 3B activos por token (modelo base) |
| Longitud de contexto | 128K tokens (131072) en la configuracion de servicio incluida |
| Tipos de cuantizacion | Mezcla por capa: 2, 3, 4 y 5 bits en expertos enrutados; tronco con trellis 5-bit en `attn_qg`/`ssm_inz` y int8 rotado en el resto; mixers E4M3; torre de vision bf16; drafter en int8 rotado |
| Idiomas soportados | no disponible (heredados del modelo base, no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Radiance `.rad` (IQR-V4 trellis calibrado con GPTQ, fwht128-rotated, act order) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con aproximadamente 35B parametros totales y unos 3B activos por token, lo que permite un coste de computo por token comparable a un modelo denso de 3B. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento original ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card de Qwen.

La innovacion tecnica de esta publicacion reside en el proceso de cuantizacion. Cada una de las 20 unidades (banda de 4 capas × proyeccion gate_up o down) se precio individualmente midiendo el cambio de KL al sustituirla por 2, 3, 4 o 5 bits en una compilacion por lo demas uniforme, con 60 intercambios en total. Un algoritmo exacto de mochila selecciono la mezcla de menor KL que cabe en el presupuesto de bytes. Las proyecciones down van a 4 bits en las capas 4-19 y 24-31, y a 3 bits en el resto; todos los gate_up van a 3 bits. La calibracion se realizo con GPTQ sobre el formato IQR-V4 con trellis rotado fwht128 y act order, con 2 bits a `tcq=15`.

El paquete incorpora el drafter DFlash2 de RadixArk para decodificacion especulativa, con sus capas lineales en int8 rotado. Ademas, Radiance soporta offload por niveles: los expertos mas usados residen en VRAM y el resto en RAM fijada (pinned), con una puntuacion de calor estilo LFU que decae con el tiempo, copia anticipada de expertos para prefill y prefetch de la siguiente capa durante decode.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Generacion de codigo y respuesta a preguntas sobre codigo, evaluados explicitamente en el conjunto de calibracion KL.
- Tool calling y function calling, tambien presentes en la evaluacion de calidad.
- Prosa tecnica y documentos de contexto largo (hasta ~24K tokens en la evaluacion KL).
- Capacidades de vision: el paquete incluye torre de vision en bf16, por lo que el modelo conserva entrada multimodal del base.
- Decodificacion especulativa mediante el drafter DFlash2 integrado, que acelera la generacion.
- Soporte de agentes y razonamiento multi-paso mediante tool calling y contexto largo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU consumer de 24 GB: la configuracion de una tarjeta con presupuesto de 20 GiB de VRAM a 128K de contexto y 4 secuencias permite servir el modelo en una RTX 4090 o similar sin offload.
- Asistente de codigo en produccion: el modelo mantiene buena calidad en generacion y Q&A de codigo segun la evaluacion KL, y el soporte de tool calling permite integrarlo en pipelines de CI/CD para revision de parches o generacion de tests.
- Agentes con tool calling multi-paso: la ventana de 128K y la capacidad de function calling lo hacen adecuado para orquestacion de tareas con varias llamadas encadenadas y contexto acumulado.
- Analisis de documentos largos: la configuracion admite hasta 131072 tokens, util para resumir o extraer informacion de contratos, informes o bases de codigo extensas en una sola pasada.
- Atencion al cliente automatizada: 4 secuencias concurrentes y contexto largo permiten gestionar conversaciones multi-turno con historial extenso en una sola GPU.
- Servicio multiusuario en GPU de 32 GB: con 32 GB hay margen para contexto adicional o mas secuencias simultaneas, adecuado para equipos pequenos o entornos de investigacion.
- Inferencia multimodal ligera: la torre de vision en bf16 permite procesar imagenes junto a texto, por ejemplo para describir capturas o extraer datos de documentos escaneados.
- Despliegue con offload en RAM: si la VRAM es insuficiente, el modo `expert_tiered` mantiene los expertos calientes en GPU y el resto en RAM fijada, permitiendo ejecutar cuantizaciones mayores (por ejemplo IQ4R-V4) en el mismo presupuesto de 20 GiB.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) sino una evaluacion de divergencia KL frente al modelo en bf16, medida con el evaluador integrado de Radiance (`kld-record` / `kld-ref`, top-512 + cola) sobre 48 documentos reservados y 106.780 posiciones puntuadas.

| Compilacion | Pesos de expertos | Bits medios | KL media vs bf16 | Mediana | p99.9 | Top-1 match | PPL vs bf16 |
|---|---:|---:|---:|---:|---:|---:|---:|
| IQ2R-V4 (uniforme 2-bit) | 8,90 GiB | 2,0 | 0,1365 | 0,0400 | 4,26 | 86,5% | +4,34% |
| MX2.8 | 11,90 GiB | 2,8 | 0,0682 | 0,0178 | 2,83 | 90,7% | +0,92% |
| IQ3R-V4 (uniforme 3-bit) | 12,66 GiB | 3,0 | 0,0558 | 0,0140 | 2,32 | 91,5% | +0,77% |
| MX3.2 (esta publicacion) | 13,40 GiB | 3,2 | 0,0493 | 0,0123 | 2,42 | 92,0% | +0,68% |
| IQ4R-V4 (uniforme 4-bit) | 16,40 GiB | 4,0 | 0,0327 | 0,0077 | 1,49 | 93,5% | +0,33% |
| IQ5R-V4 (uniforme 5-bit) | 20,50 GiB | 5,0 | 0,0254 | 0,0058 | 1,10 | 94,2% | +0,21% |

Los pesos de expertos indicados ocupan VRAM; el resto del modelo anade unos 4 GiB en la tarjeta (tronco, lm_head, mixers, torre de vision, drafter), y la tabla n-gram de 19 GiB permanece en RAM del sistema. La model card indica que los resultados de velocidad en una tarjeta estan pendientes de medicion.

## Requisitos de hardware

- VRAM estimada: 20 GiB de presupuesto en la configuracion incluida (13,40 GiB de expertos + ~4 GiB del resto del modelo + cache KV), a 128K de contexto y 4 secuencias.
- GPU recomendadas: tarjetas de 24 GB (RTX 4090, RX 7900 XTX) o de 32 GB (RTX 5090, segun generacion) que tambien atiendan el escritorio. El paquete esta orientado a ROCm y RDNA4 segun los tags, con soporte de `/dev/kfd` y `/dev/dri` en el ejemplo de Docker.
- Cabe en GPU consumer: si, en tarjetas de 24 GB o superiores con el presupuesto de 20 GiB configurado.
- Opciones de despliegue: contenedor Docker `stilldeadcode/radiance:2.5.0` con el fichero `qwen4-35b-mx32-df2-20gb.radiance.yaml`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Offload: modo `expert_tiered` con `host-pool-mib` para expertos en RAM fijada; requiere `--ulimit memlock=-1:-1`. En amdgpu el total fijado esta limitado a aproximadamente RAM − RAM/64 − 1,5 GiB.
- Latencia y throughput: no disponibles; la model card indica que las mediciones de velocidad en una tarjeta estan pendientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KL media vs bf16 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen4-35B-A3B-Radiance-MX3.2-DFlash2 | 35B totales, ~3B activos | 128K | 0,0493 | Apache 2.0 | Hugging Face (davetha) |
| Qwen4-35B-A3B-Radiance-IQ3R-V4 | 35B totales, ~3B activos | no disponible | 0,0558 | Apache 2.0 | Hugging Face (davetha) |
| Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2 | 35B totales, ~3B activos | no disponible | 0,0327 | Apache 2.0 | Hugging Face (davetha) |
| Qwen4-35B-A3B-Radiance-IQ4.3R-RCO | 35B totales, ~3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face (rkcth) |

La comparativa se limita a otras cuantizaciones del mismo modelo base, ya que la model card no proporciona datos frente a modelos de otros autores. Frente a IQ3R-V4, esta compilacion mejora la KL media un 12% con 0,74 GiB mas de expertos; frente a IQ4R-V4, sacrifica algo de calidad (KL 0,0493 vs 0,0327) a cambio de 3 GiB menos de VRAM en expertos.

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo nuevo: la calidad esta acotada por la del base Qwen4-35B-A3B y por la perdida introducida por la compresion (KL media 0,0493, PPL +0,68% frente a bf16).
- La evaluacion de calidad se limita a divergencia KL sobre 48 documentos; no hay benchmarks de tareas estandar publicados, por lo que el rendimiento real en MMLU, HumanEval o GSM8K no esta verificado.
- El resultado de velocidad en una tarjeta esta pendiente de medicion; no hay datos de latencia ni throughput.
- El offload por niveles no se ha comparado contra las compilaciones mixtas; la model card advierte de que tradea velocidad por PCIe.
- El formato `.rad` requiere el runtime Radiance 2.5.0; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- La tabla n-gram de 19 GiB reside en RAM del sistema, por lo que se necesita memoria del host ademas de la VRAM.
- Idiomas soportados y sesgos conocidos: no disponibles en la informacion proporcionada; heredarian los del modelo base.
- Riesgo de alucinacion: inherente al modelo base, no cuantificado en la model card.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del drafter DFlash2 de RadixArk.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-06; es una publicacion reciente sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-MX3.2-DFlash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Cuantizacion IQ4R-V4 + DFlash2: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2
- Cuantizacion IQ4.3R-RCO (rkcth): https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-IQ4.3R-RCO
