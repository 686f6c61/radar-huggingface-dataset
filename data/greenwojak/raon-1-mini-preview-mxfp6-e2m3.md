# GreenWojak/Raon-1-mini-preview-MXFP6-E2M3

## Resumen

Raon-1-mini-preview-MXFP6-E2M3 es una cuantizacion no oficial del modelo KRAFTON/Raon-1-mini-preview, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por KRAFTON AI. Esta version concreta, publicada por el usuario GreenWojak, convierte los pesos de los expertos enrutados del formato MXFP8 original a MXFP6 E2M3 empaquetado, reduciendo el tamano del checkpoint de 32,7 GB a 26,3 GB. El objetivo declarado es permitir la ejecucion del modelo en una unica GPU AMD RDNA 4 con 32 GB de memoria, concretamente la Radeon AI PRO R9700 (gfx1201).

El modelo base cuenta con 23.168.093.922 parametros totales segun los safetensors del repositorio. Al tratarse de una arquitectura MoE, solo una fraccion de esos parametros se activa por token, lo que permite un rendimiento de inferencia mas propio de un modelo denso de menor tamano. La cuantizacion afecta exclusivamente a los pesos de los expertos; el resto de tensores (BF16, FP32) se mantienen en su dtype original.

La relevancia de este checkpoint es fundamentalmente practica: demuestra un flujo de trabajo para desplegar un MoE de ~23B en hardware de consumo profesional AMD mediante formatos de cuantizacion de bloque (block quantization) y kernels especificos para RDNA 4. No obstante, no es una release oficial de KRAFTON y requiere un loader modificado, por lo que su adopcion en produccion exige validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer (detalles no disponibles) |
| Parametros totales | 23.168.093.922 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP6 E2M3 empaquetado (expertos enrutados); BF16/FP32 en el resto de tensores |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dense-*.safetensors y expert-*.safetensors), formato compressed-tensors `mxfp6-pack-quantized` |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts, segun indican los tags del repositorio (`moe`) y la presencia de tensores `model.layers.*.moe.experts.*.{gate,up,down}_proj`. No se dispone de informacion sobre el numero de expertos, el numero de expertos activos por token, la dimension oculta ni la composicion del dataset de entrenamiento en la informacion proporcionada. Tampoco se detalla si hubo fases de RLHF, DPO u otro tipo de ajuste posterior.

La innovacion tecnica de este checkpoint es el formato de cuantizacion de los expertos enrutados: cada fila de pesos almacena codigos de 6 bits empaquetados, con cuatro codigos consecutivos comprimidos en tres bytes en orden little-endian (LSB primero). El bit 5 de cada codigo representa el signo (formato E2M3: 2 bits de exponente, 3 de mantisa). Junto a cada tensor de pesos se almacena un tensor `weight_scale_inv` con un byte de escala E8M0 por cada 32 pesos, donde el valor de escala es `2 ** (byte - 127)`. Este esquema de cuantizacion por bloques de 32 pesos con escala compartida es caracteristico de los formatos MX (Microscaling) del consorcio OCP. El `config.json` sustituye la `quantization_config` MXFP8 original por una clave `raon_packed_experts` con `format: MXFP6_E2M3`, `block_size: 32`, `layout: lsb_first` y `version: 1`.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, si bien no se documentan en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware AMD RDNA 4 de consumo profesional: el caso de uso principal es ejecutar un MoE de ~23B en una Radeon AI PRO R9700 de 32 GB, aprovechando los kernels ROCm del repositorio rdna4-mxfp6a8 y el wheel precompilado para gfx1201.
- Experimentacion con cuantizacion MXFP6: util para investigadores que quieran evaluar la perdida de calidad de MXFP6 E2M3 frente a MXFP8 en un MoE real, aunque la model card no incluye evaluacion comparativa.
- Desarrollo de loaders y kernels personalizados: sirve como referencia para implementar el formato `mxfp6-pack-quantized` en vLLM u otros motores, ya que Transformers y el fork oficial de vLLM no cargan este formato sin modificaciones.
- Prototipado de asistentes conversacionales en local: al ser un modelo de chat con licencia Apache 2.0, puede usarse para prototipos de atencion al cliente o asistentes internos en entornos con GPUs AMD, siempre que se valide la calidad tras la cuantizacion.
- Investigacion sobre eficiencia de memoria en MoE: permite medir el ahorro de VRAM (de 32,7 GB a 26,3 GB) y su impacto en throughput y latencia en un unico dispositivo.
- Evaluacion de portabilidad de formatos: caso de estudio para equipos que necesiten migrar checkpoints entre formatos de cuantizacion (MXFP8 a MXFP6) manteniendo el resto de tensores en BF16/FP32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no incluye una evaluacion de calidad frente al modelo original.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 26,3 GB en disco; en inferencia se necesita espacio adicional para el cache KV y activaciones, por lo que se recomienda un dispositivo con al menos 32 GB de memoria.
- GPU objetivo declarada: AMD Radeon AI PRO R9700 (32 GB, RDNA 4, gfx1201).
- Compatibilidad con GPUs NVIDIA: no documentada; los kernels proporcionados son especificos para ROCm y RDNA 4.
- Cabe en GPU de consumo: si, en la R9700 de 32 GB; no se documenta compatibilidad con GPUs de 24 GB o menos.
- Opciones de despliegue: fork de vLLM de KRAFTON parcheado con el loader de GreenWojaKK/rdna4-mxfp6a8 (wheel ROCm para gfx1201 en la release v0.1.0). Transformers y el vLLM oficial no cargan este formato sin cambios.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Raon-1-mini-preview-MXFP6-E2M3 | 23,17B | no disponible | MXFP6 E2M3 (expertos) | Apache 2.0 | Requiere loader y kernels RDNA 4 personalizados |
| KRAFTON/Raon-1-mini-preview (original) | 23,17B | no disponible | MXFP8 (expertos) | Apache 2.0 | 32,7 GB; release oficial |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- No es una release oficial de KRAFTON; la responsabilidad de la cuantizacion recae en el autor del checkpoint.
- No se ha publicado evaluacion de calidad frente al modelo original: la conversion de MXFP8 a MXFP6 altera los valores de los pesos y puede degradar el rendimiento.
- Requiere un loader modificado y kernels especificos para RDNA 4; no funciona con Transformers ni con vLLM estandar sin parches.
- El nombre `weight_scale_inv` es enganoso: almacena la escala, no su inversa, lo que puede inducir a error en implementaciones propias.
- Compatibilidad de hardware muy restringida: los kernels documentados son para gfx1201 (RDNA 4); no se garantiza funcionamiento en otras GPUs AMD ni en NVIDIA.
- Idiomas soportados no declarados; riesgo de comportamiento deficiente en castellano u otros idiomas no verificados.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en esta ficha.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero KRAFTON y sus licenciantes conservan la propiedad de su propiedad intelectual, segun la model card original.
- Uso en produccion desaconsejado sin una validacion exhaustiva previa de calidad, latencia y estabilidad del stack ROCm.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GreenWojak/Raon-1-mini-preview-MXFP6-E2M3
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini-preview
- KRAFTON AI: https://krafton.ai/en/
- Repositorio del loader y kernels: https://github.com/GreenWojaKK/rdna4-mxfp6a8
- Release v0.1.0 (wheel ROCm gfx1201): https://github.com/GreenWojaKK/rdna4-mxfp6a8/releases/tag/v0.1.0
