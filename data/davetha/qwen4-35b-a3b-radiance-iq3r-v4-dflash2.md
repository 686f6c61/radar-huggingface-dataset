# davetha/Qwen4-35B-A3B-Radiance-IQ3R-V4-DFlash2

## Resumen

Qwen4-35B-A3B-Radiance-IQ3R-V4-DFlash2 es una cuantización empaquetada del modelo MoE Qwen/Qwen4-35B-A3B (35.000 millones de parámetros totales, aproximadamente 3.000 millones activos por token), publicada por el usuario davetha. El paquete combina una cuantización propietaria denominada IQ3R-V4 con el drafter de difusión por bloques Qwen4-35B-A3B-Dflash2 de RadixArk, pensado para acelerar la inferencia mediante decodificación especulativa.

El objetivo del autor es ofrecer el modelo completo, incluido el tower de visión, dentro de un contenedor Radiance 2.5.0 que quepa en una única GPU de 32 GB, con configuración de servicio a 200K de contexto, KV cache en int8 y ventana adaptativa de DFlash2. El formato está orientado a hardware AMD ROCm/RDNA4, según indican las etiquetas del repositorio.

Su relevancia radica en la combinación de tres técnicas poco habituales: cuantización trellis calibrada con Hessians del modelo original, decodificación especulativa con drafter de difusión por bloques y un runtime específico (Radiance) para GPUs de consumo. El repositorio ocupa 38,8 GB y no registra descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (atención + SSM, según referencias a `attn_qg` y `ssm_inz` en la model card) |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | 3B (según nombre A3B del modelo base) |
| Longitud de contexto | 200K (configuración de servicio incluida) |
| Tipos de cuantizacion | IQ3R-V4: expertos enrutados GPTQ-fitted 3-bit trellis (fwht128-rotated, act order); entradas trellis del trunk 5-bit; resto int8 rotado; mixers de hyper-connection y tabla n-gram en E4M3; linears del drafter en int8 rotado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedor Radiance `.rad` (requiere Radiance 2.5.0 o superior) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos. La model card de esta cuantización menciona componentes de atención y de SSM (`attn_qg`, `ssm_inz`), lo que sugiere una arquitectura híbrida, aunque la model card no detalla la proporción de capas de cada tipo ni la composición del dataset de entrenamiento original.

La cuantización IQ3R-V4 aplica GPTQ-fitted 3-bit trellis a los expertos enrutados, con rotación fwht128 y orden de activaciones, y calibración sobre los Hessians del modelo original. Las entradas trellis del trunk se mantienen en 5-bit, el resto de pesos en int8 rotado, y los mixers de hyper-connection y la tabla n-gram en E4M3. El tower de visión se conserva. Sobre esta base se incorpora el drafter DFlash2 de RadixArk, un modelo de difusión por bloques para decodificación especulativa, con sus linears también en int8 rotado y una ventana adaptativa configurada en el YAML de servicio.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen4-35B-A3B.
- Capacidad multimodal de visión, ya que el tower de visión se conserva en la cuantización.
- Decodificación especulativa integrada mediante el drafter DFlash2, que acelera la generación al proponer bloques de tokens.
- Soporte de contexto largo (200K) con KV cache en int8.
- Capacidades de tool calling, agentes y multilingüismo: no disponibles explícitamente en la información proporcionada; dependen del modelo base.
- Ejecución en GPU AMD mediante ROCm/RDNA4, según las etiquetas del repositorio.

## Casos de uso

- Servicio local en una GPU de 32 GB: el contenedor Radiance está diseñado para ejecutar el modelo completo (incluido el tower de visión) en una única tarjeta de 32 GB con 200K de contexto, lo que permite despliegues on-premise sin clúster.
- Procesamiento de documentos largos: la ventana de 200K con KV cache en int8 permite resumir, analizar o extraer información de contratos, informes o expedientes completos en una sola pasada.
- Asistentes con visión: al conservarse el tower de visión, el modelo puede describir imágenes, extraer texto de capturas o responder preguntas sobre diagramas dentro del mismo pipeline de texto.
- Generación acelerada en tiempo real: el drafter DFlash2 con ventana adaptativa reduce la latencia en tareas de generación larga, útil en chat interactivo o autocompletado.
- Evaluación de cuantizaciones para investigación: los ficheros `.recipe` incluidos permiten reproducir el proceso de cuantización y comparar el impacto de IQ3R-V4 frente a otras precisiones.
- Despliegue en entornos con hardware AMD: el stack ROCm/RDNA4 y el runtime Radiance ofrecen una alternativa a las pilas CUDA habituales para equipos con GPUs AMD.
- Experimentación con decodificación especulativa: el contenedor integra base y drafter en un solo paquete, lo que facilita medir el speedup de DFlash2 sobre el modelo cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados de velocidad y sanity checks están pendientes de medición y se añadirán más adelante.

## Requisitos de hardware

- VRAM estimada: el contenedor está dimensionado para una GPU de 32 GB; el repositorio ocupa 38,8 GB en disco, pero la configuración de servicio (KV int8, ventana adaptativa DFlash2) apunta a un ajuste en 32 GB de VRAM.
- GPU recomendadas: tarjetas AMD con soporte ROCm/RDNA4 (el autor menciona CDNA2 y GPUs de consumo en su comunidad). No se especifican modelos concretos de NVIDIA.
- GPU de consumo: sí, el objetivo declarado es una única tarjeta de 32 GB; no se indica compatibilidad con tarjetas de 24 GB o menos.
- Opciones de despliegue: exclusivamente Radiance 2.5.0 o superior, mediante contenedor Docker `stilldeadcode/radiance:2.5.0` con los dispositivos `/dev/kfd` y `/dev/dri`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; pendientes de medición según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Radiance-IQ3R-V4-DFlash2 | 35B totales / 3B activos | 200K | IQ3R-V4 (3-bit trellis + int8) | Apache 2.0 | Radiance 2.5.0 (ROCm/RDNA4) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Pesos originales | Apache 2.0 | Cualquiera compatible con el base |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | Drafter para decodificación especulativa | no disponible | No especificado |

La comparativa con alternativas de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3-bit en los expertos enrutados introduce pérdida de precisión frente al modelo base; no hay benchmarks publicados que cuantifiquen esa degradación.
- El formato `.rad` es propietario de Radiance y requiere la versión 2.5.0 o superior; no es portable a vLLM, llama.cpp u otros runtimes sin reconversión.
- El despliegue está orientado a ROCm/RDNA4; no se documenta soporte para CUDA ni para GPUs NVIDIA.
- Estado del repositorio: cero descargas y resultados de velocidad y sanity pendientes, lo que indica un artefacto reciente y poco validado por la comunidad.
- La model card no detalla idiomas soportados, sesgos conocidos ni comportamiento en tool calling o agentes; estas capacidades dependen del modelo base y no están verificadas en esta cuantización.
- Riesgo de alucinación: no disponible en la información proporcionada.
- La licencia Apache 2.0 del repositorio aplica al artefacto publicado; conviene verificar las condiciones del modelo base y del drafter de RadixArk antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ3R-V4-DFlash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Comunidad Launch80 (Discord): https://discord.gg/launch80
