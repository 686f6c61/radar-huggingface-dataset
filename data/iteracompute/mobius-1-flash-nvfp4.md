# IteraCompute/mobius-1-flash-NVFP4

## Resumen
`mobius-1-flash-NVFP4` es una cuantizacion en NVFP4 (formato `W4A16`) del modelo `vllm-sr/mobius-1-flash`, un decision model multimodal construido sobre la arquitectura hibrida `qwen3_5` e identificado por su autor como un Loop Transformer. La publica IteraCompute, y el modelo base declarado es tambien `Qwen/Qwen3.5-9B`, segun los metadatos del repositorio. El pipeline declarado es `zero-shot-classification`.

El modelo combina un backbone hibrido con capas delta recurrentes Gated DeltaNet y atencion completa, un codificador de vision propio y seis extensiones de tarea (`box`, `extract`, `relation`, `span`, `track`, `verify`). La cuantizacion reduce el peso del backbone de 14,78 GiB a 5,53 GiB (-62,6 %) manteniendo en precision nativa el codificador de vision, la cabeza de lectura y los adaptadores de las extensiones.

Su relevancia practica es que permite ejecutar un modelo multimodal de decision con 44 capas efectivas en GPUs de consumo de 12-16 GB, estandarizando la carga mediante `compressed-tensors` y manteniendo compatibilidad con `vLLM`. El repositorio ocupa 7,8 GB en Hugging Face y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer hibrido en `qwen3_5`: prelude de 4 capas, tres bucles de 4 capas ejecutados dos veces (44 capas efectivas) y coda de 16 capas; mezcla Gated DeltaNet (recurrente) y atencion completa; multimodal con codificador de vision y 6 extensiones de tarea |
| Parametros totales | No disponible (el repositorio remite a `Qwen/Qwen3.5-9B` como modelo base, sin recuento verificado de parametros) |
| Parametros activos | No disponible (no se declara que sea un MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (`compressed-tensors`, `W4A16`): dos niveles, datos E2M1 con grupo 16, escala de bloque FP8 E4M3 y escala global FP32; 200 matrices lineales del backbone cuantizadas (3,62 GiB empaquetados); modulo con precision protegida de 1,91 GiB en BF16 (gates DeltaNet `A_log`, `conv1d`, `dt_bias`, `in_proj_a`, `in_proj_b`, `embed_tokens`, `lm_head` y normas) |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (shards del backbone cuantizados y ficheros `vision/model.safetensors`, `readout.safetensors` y `extensions/*/{adapter,heads}.safetensors` verbatim); requiere `custom_code` (`modeling_mobius.py`, `jev/`) |

## Arquitectura y entrenamiento
El backbone es un Loop Transformer: una prelude de 4 capas, tres bucles de 4 capas que se ejecutan dos veces cada uno (44 capas efectivas) y una coda de 16 capas. Emplea un esquema hibrido en el que se alternan capas Gated DeltaNet, con estado recurrente propagado entre pasadas, y capas de atencion completa. La cuantizacion respeta esa estructura: las 200 matrices proyectadas del backbone se comprimen a NVFP4, pero los gates recurrentes (`A_log`, `conv1d`, `dt_bias`, `in_proj_a`, `in_proj_b`) se conservan en BF16 nativo para no degradar la propagacion de estados entre bucles. Las proyecciones hermanas (`gate_proj`/`up_proj`, `q/k/v_proj`, `in_proj_qkv`/`in_proj_z`) comparten escalas globales para facilitar la carga con `compressed-tensors`.

Sobre el backbone se anaden un codificador de vision, una cabeza de lectura (`readout`) y seis extensiones de tarea (`box`, `extract`, `relation`, `span`, `track`, `verify`), con sus adaptadores y cabezas. El material disponible no detalla el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. La reconstruccion de pesos cuantizados se audita con una SQNR media de 20,470 dB (minimo 20,44 dB, equivalente a un RMSE del 9,47 %) medida sobre 826 tensores de salida frente a `vllm-sr/mobius-1-flash@975affae`.

## Capacidades
- Decision multimodal imagen-texto: entrada de imagen y texto orientada a tareas de clasificacion en zero-shot (`zero-shot-classification` como pipeline declarado).
- Localizacion y deteccion de objetos mediante la extension `box`.
- Extraccion estructurada de informacion mediante la extension `extract`.
- Prediccion de relaciones entre entidades mediante la extension `relation`.
- Delimitacion de fragmentos o spans en texto mediante la extension `span`.
- Seguimiento de elementos a lo largo de una secuencia o serie de imagenes mediante la extension `track`.
- Verificacion de hipotesis o de consistencia mediante la extension `verify`.
- Procesamiento de documentos con componentes visuales (el codificador de vision se mantiene en precision nativa).
- Soporte multilingue declarado para ingles, chino y otros idiomas.
- Compatibilidad con `vLLM` a traves del formato `compressed-tensors` `nvfp4-pack-quantized`.

No se declara en la informacion disponible soporte explicito de tool calling, funcionamiento como agente multi-paso, modo de razonamiento extendido ni capacidades de audio.

## Casos de uso
- Clasificacion documental en zero-shot: el modelo puede etiquetar facturas, formularios o correos escaneados combinando el codificador de vision y la cabeza de decision, sin reentrenar por cada categoria nueva.
- Extraccion estructurada de campos (`extract`): util para convertir capturas o PDFs en registros JSON con campos clave en pipelines de digitalizacion.
- Deteccion y localizacion de regiones (`box`): aplicable a inventario visual, inspeccion de producto o localizacion de sellos y firmas en documentos.
- Seguimiento de objetos (`track`): util en analisis de video corto o secuencias de imagenes para conteo y monitorizacion.
- Verificacion automatica de afirmaciones (`verify`): comprobar si una declaracion es consistente con una imagen o un fragmento de texto en procesos de moderacion o auditoria.
- Enlazado de entidades y relaciones (`relation`): construccion de grafos de informacion a partir de texto estructurado o informes.
- Despliegue en borde o en estaciones de trabajo: al ocupar 5,53 GiB el backbone cuantizado, puede ejecutarse en GPU de 12-16 GB para inferencia local en un entorno de oficina o en un dispositivo con GPU de consumo.
- Servicio de clasificacion a bajo coste en `vLLM`: integrable como endpoint compatible con la API de Hugging Face gracias a la marca `endpoints_compatible`.

## Benchmarks y rendimiento
El `model-index` de la model card declara el modelo `mobius-1-flash-NVFP4` sin resultados (`results: []`). No se han publicado resultados de benchmarks en la informacion disponible.

Si se dispone de una metrica de cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR media de reconstruccion de pesos | 20,470 dB (minimo 20,44 dB) |
| RMSE equivalente | 9,47 % |
| Tensores evaluados | 826 |

## Requisitos de hardware
- VRAM para inferencia: el backbone cuantizado ocupa 5,53 GiB y las partes protegidas en BF16 suman 1,91 GiB; el repositorio completo ocupa 7,8 GB. Hay que sumar el coste de activaciones y del codificador de vision en precision nativa, no cuantificado en la informacion disponible.
- GPU objetivo minima segun el autor: una unica GPU de 12-16 GB (RTX 3060 12G, RTX 4060 Ti 16G, RTX 4070).
- GPU de centro de datos: la cuantizacion `W4A16` en NVFP4 usa kernels Marlin / Blackwell; no se detalla rendimiento en A100, H100 u otras arquitecturas.
- Despliegue: soporte de `compressed-tensors` (`nvfp4-pack-quantized`) y `vLLM`; tambien carga con `transformers>=4.51.0` y `safetensors`, con codigo personalizado (`modeling_mobius.py`, `jev/`) preservado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| `IteraCompute/mobius-1-flash-NVFP4` | No disponible (base declarada `Qwen/Qwen3.5-9B`) | No disponible | NVFP4 W4A16, backbone 5,53 GiB | Apache 2.0 | Decision model multimodal con 6 extensiones de tarea |
| `vllm-sr/mobius-1-flash` | No disponible | No disponible | BF16 nativo, backbone 14,78 GiB | Apache 2.0 | Version upstream; requiere ~24 GB de VRAM en una GPU |
| `Qwen/Qwen3.5-9B` | No disponible en la informacion | No disponible | No disponible | No disponible en la informacion | Modelo base declarado; no es un decision model multimodal con extensiones |

Las alternativas de la misma categoria (decision models multimodales con arquitectura de bucle) no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- Solo se cuantizan los shards `model-00001..00004-of-00004.safetensors` del backbone; el codificador de vision, la cabeza de lectura y las seis extensiones permanecen en precision original, de modo que el ahorro de VRAM total es inferior al 62,6 % indicado para el backbone.
- La cuantizacion introduce una perdida medida de SQNR de 20,47 dB (RMSE 9,47 %); el propio autor advierte de que los benchmarks de decision del modelo upstream deben revalidarse en la pila de servicio.
- El repositorio no incluye resultados de benchmarks; no es posible evaluar degradacion de precision frente al modelo BF16 con datos publicados.
- Requiere codigo personalizado (`modeling_mobius.py`, `jev/`) y confianza remota en `transformers`; no es un modelo estandarizado fuera de su runtime.
- La longitud de contexto y el recuento de parametros no se declaran verificados; no deben inferirse del tamano del repositorio.
- Los sesgos y el riesgo de alucinacion del modelo base `Qwen/Qwen3.5-9B` y del modelo upstream no se detallan en la informacion disponible.
- La lista de idiomas declarada es limitada (ingles, chino, multilingue sin listado completo); el rendimiento fuera de esos idiomas no esta documentado.
- La licencia Apache 2.0 permite uso comercial; debe conservarse la atribucion y no se aplican restricciones adicionales conocidas.
- El repositorio registra 0 descargas y 0 me gusta en el momento de la consulta, por lo que no hay evidencia comunitaria de validacion en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/IteraCompute/mobius-1-flash-NVFP4
- Modelo base upstream: https://huggingface.co/vllm-sr/mobius-1-flash
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3.5-9B
- Edicion MXFP4: https://huggingface.co/IteraCompute/mobius-1-flash-MXFP4
- Coleccion de cuantizaciones FP4 y FP8: https://huggingface.co/collections/IteraCompute/nvfp4-mxfp4-and-fp8-open-weight-quantizations-171-models-6b17b7402d966c3919ccd775
- Repositorio `compressed-tensors`: https://github.com/vllm-project/compressed-tensors
- Sitio del autor: https://iteracompute.com/
- Catalogue de modelos: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Notebook de reproduccion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/53_colab_mobius_1_flash_nvfp4_mxfp4.ipynb
