# gpustack/Qwen4-35B-A3B-MLX-8bit-dynamic

## Resumen

Qwen4-35B-A3B-MLX-8bit-dynamic es una cuantizacion de 8 bits en precision mixta (preset `q8-dynamic`) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el equipo de gpustack para su ejecucion nativa en Apple Silicon mediante el framework MLX. El modelo conserva la torre de vision completa en BF16 y aplica empaquetado afín estandar de MLX (`group_size = 64`, metodo `rtn`) al resto de proyecciones, con overrides de precision por modulo definidos en `config.json`. El checkpoint ocupa aproximadamente 56,69 GiB repartidos en 33 shards.

El modelo base es un MoE de tipo `qwen4_moe` con 55.964.573.296 parametros totales segun los safetensors del repositorio, aunque la nomenclatura "35B-A3B" sugiere 35 mil millones de parametros totales y 3 mil millones activos por token; esta discrepancia no queda aclarada en la informacion disponible. La variante incorpora ademas un drafter especulativo empaquetado bajo `speculator/`, correspondiente a RadixArk/Qwen4-35B-A3B-Dflash2, que permite decodificacion especulativa.

La relevancia de esta publicacion radica en que ofrece un checkpoint listo para produccion en Macs con chip Apple Silicon, con licencia Apache 2.0, soporte multimodal image-text-to-text y un motor de inferencia recomendado (Genie) que enruta kernels Metal/Metal 4 y gestiona automaticamente el drafter. Es una opcion practica para desarrolladores que quieren ejecutar un MoE multimodal de gran tamano en hardware de consumo Apple sin depender de GPUs NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`qwen4_moe`) con torre de vision |
| Parametros totales | 55.964.573.296 (segun safetensors del repo) |
| Parametros activos | no disponible (la nomenclatura "A3B" sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit dynamic (preset `q8-dynamic`), affine `group_size = 64`, metodo `rtn`, mixed-precision con overrides por modulo; vision tower y routers en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 33 shards, ~56,69 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con capacidades multimodales image-text-to-text. La arquitectura incluye modulos especificos de tipo `in_proj_a`, `in_proj_b`, `shared_expert_gate`, `index_qk_proj`, `A_log`, `dt_bias` y `conv1d`, lo que sugiere la presencia de componentes de atencion lineal o hibridos tipo SSM/DeltaNet junto con la atencion estandar, aunque la model card no detalla la composicion exacta de las capas. La torre de vision se mantiene integra en BF16.

Esta publicacion concreta no entrena el modelo: es una cuantizacion post-entrenamiento. Aplica precision mixta con empaquetado afín de MLX en 8 bits para las proyecciones cuantizables, mantiene en BF16 el `lm_head`, `embed_tokens`, `in_proj_a`, `in_proj_b`, `shared_expert_gate`, `index_qk_proj`, las normas, los routers MoE (`mlp.gate`), `A_log`, `dt_bias` y `conv1d`, y conserva sin tocar la torre de vision. Ademas empaqueta bajo `speculator/` el drafter RadixArk/Qwen4-35B-A3B-Dflash2 para decodificacion especulativa, lo que acelera la generacion al permitir que un modelo pequeno proponga tokens que el modelo grande verifica en paralelo. No se dispone de informacion sobre el dataset de entrenamiento original, numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento general sobre el modelo base Qwen4.
- Procesamiento multimodal image-text-to-text: entrada de imagenes junto con texto gracias a la torre de vision preservada en BF16.
- Decodificacion especulativa integrada mediante el drafter Dflash2 empaquetado en `speculator/`.
- Ejecucion nativa en Apple Silicon mediante MLX y el motor Genie.
- Soporte de cache de prefijo radix con zero-copy en Genie (mencionado en la model card).
- Capacidades de codigo y matematicas: no confirmadas explicitamente en la informacion disponible, aunque son esperables en un modelo Qwen4.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Asistente multimodal local en Mac: el modelo acepta imagenes y texto, por lo que puede usarse para describir capturas, analizar diagramas o responder preguntas sobre documentos escaneados ejecutandose integramente en un Mac con Apple Silicon mediante Genie.
- Generacion de codigo en estaciones de trabajo Apple: con 8 bits y decodificacion especulativa, es viable integrarlo en editores o CLIs locales para autocompletado y refactorizacion sin enviar codigo a la nube.
- Prototipado de agentes con privacidad: al ejecutarse en local, permite construir pipelines de razonamiento multi-paso sobre datos sensibles sin salida a internet, siempre que se validen las capacidades de tool calling del modelo base.
- Servicio de inferencia en equipo de desarrollo: `genie serve` expone un endpoint HTTP que puede actuar como backend de aplicaciones internas con contexto gestionado automaticamente por el motor.
- Analisis de documentos con imagenes: la torre de vision en BF16 permite extraer informacion de tablas, graficos y capturas dentro de flujos de extraccion de datos.
- Experimentacion en investigacion de cuantizacion: el checkpoint sirve como referencia de cuantizacion dinamica de 8 bits con precision mixta para comparar calidad frente al modelo BF16 original.
- Demos y evaluaciones offline: al caber en un unico equipo Apple de gama alta, facilita reproducir evaluaciones sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el repo pesa ~56,69 GiB en pesos, por lo que se necesita un Mac con al menos 64 GB de memoria unificada; con 96 GB o 128 GB hay margen para contexto y cache KV.
- GPU recomendadas: chips Apple Silicon de gama alta (M2 Ultra, M3 Ultra, M4 Max con 64 GB o mas). No esta pensado para GPUs NVIDIA ni CUDA.
- Cabe en consumer GPU: no aplica; esta orientado a Apple Silicon. En GPUs de consumo NVIDIA requeriria conversion a otro formato (GGUF, etc.), no incluida en este repo.
- Opciones de despliegue: Genie (recomendado, `genie serve`, `genie start`, `genie generate`), con soporte nativo de MLX y carga automatica del drafter. Otras opciones MLX como `mlx-lm`/`mlx-vlm` no se mencionan explicitamente en la model card.
- Requisitos de software: macOS 14.0+ (recomendado macOS 26.0+), Node.js 18+ para instalar Genie via npm.
- Latencia y throughput: no disponibles. La decodificacion especulativa con Dflash2 deberia mejorar el throughput respecto a la generacion autoregresiva estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| gpustack/Qwen4-35B-A3B-MLX-8bit-dynamic | 55,96B totales (activos no disponible) | no disponible | 8-bit dynamic MLX | Apache 2.0 | Apple Silicon (MLX) |
| Qwen/Qwen4-35B-A3B (base) | 35B segun nomenclatura | no disponible | BF16 | Apache 2.0 | Multiples |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | Apache 2.0 | Multiples (drafter) |

La comparativa con alternativas de otros fabricantes no esta disponible en la informacion proporcionada. Frente al modelo base, esta variante reduce el peso a ~56,69 GiB y anade el drafter especulativo, a costa de una posible perdida de calidad por la cuantizacion de 8 bits.

## Limitaciones y advertencias

- La cuantizacion de 8 bits puede introducir degradacion de calidad respecto al modelo BF16 original, especialmente en tareas de razonamiento complejo o generacion de codigo largo.
- Existe una discrepancia entre el nombre "35B" y los 55,96 mil millones de parametros reportados por los safetensors; conviene verificar la arquitectura real antes de dimensionar el hardware.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos generativos; no hay datos de evaluacion especificos para esta cuantizacion.
- Limitaciones de idioma y contexto no documentadas.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base y del drafter por separado.
- Requiere hardware Apple Silicon con memoria unificada elevada; no es portable a CUDA sin conversion adicional.
- El motor recomendado (Genie) es un binario de terceros; su madurez y soporte a largo plazo deben evaluarse antes de produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/Qwen4-35B-A3B-MLX-8bit-dynamic
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter especulativo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Genie: https://github.com/gpustack/genie
