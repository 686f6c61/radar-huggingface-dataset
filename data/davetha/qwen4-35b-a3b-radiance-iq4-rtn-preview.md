# davetha/Qwen4-35B-A3B-Radiance-IQ4-RTN-Preview

## Resumen

Qwen4-35B-A3B-Radiance-IQ4-RTN-Preview es una cuantizacion experimental del modelo Qwen4-35B-A3B, publicada por el usuario davetha bajo licencia Apache 2.0. Se trata de un contenedor de prueba temprana ("preview") del formato Radiance IQ4, disenado especificamente para ejecutar un modelo MoE de 35.000 millones de parametros en una unica GPU de 32 GB. El autor lo describe como una compilacion bootstrap: los expertos enrutados se cuantizan con redondeo al mas cercano (round-to-nearest) en lugar de ajuste GPTQ, porque la calibracion inicial no registro estadisticas de los expertos.

El modelo base, Qwen4-35B-A3B, es un transformer de tipo mezcla de expertos (MoE) de la familia Qwen4, aunque la model card no detalla su arquitectura interna, numero de tokens de entrenamiento ni composicion del dataset. La relevancia de esta publicacion radica en que demuestra la viabilidad de servir un MoE de 35B en hardware de consumo (RDNA4 / ROCm), con una ventana de contexto configurable de hasta 200.000 tokens y decodificacion especulativa de 3 tokens.

Esta version concreta no ha sido evaluada con benchmarks y el propio autor advierte que su calidad sera inferior a la version calibrada final (IQ4R-V4), por lo que su interes es principalmente tecnico y experimental, no de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 35.000 millones (según nombre del modelo base) |
| Parametros activos | 3.000 millones (según nombre del modelo base, "A3B") |
| Longitud de contexto | Hasta 200.000 tokens (configuracion de servido; contexto nativo no disponible) |
| Tipos de cuantizacion | IQ4R-V4: expertos en trellis de 4 bits, entradas de tronco mas anchas en trellis de 5 bits, int8 en el resto; tabla n-gram en RAM del host |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Radiance (.rad), con tabla n-gram y embeddings en RAM del host |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE), con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura del identificador. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta publicacion reside en el proceso de cuantizacion Radiance IQ4R-V4: los expertos enrutados se representan con trellis de 4 bits, las entradas de tronco mas anchas usan trellis de 5 bits, y el resto de tensores se cuantizan a int8. La tabla n-gram y los embeddings de tokens residen en RAM del host fijada (pinned), lo que permite liberar VRAM para el modelo y el KV cache. En esta version preview, los expertos se redondearon al mas cercano en lugar de ajustarse con GPTQ, al no haberse registrado estadisticas de expertos en la primera pasada de calibracion. El servido incluye decodificacion especulativa con 3 tokens y KV cache en int8.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, aunque mermadas por la cuantizacion round-to-nearest de los expertos.
- Codigo y matematicas: capacidades propias del modelo base, no verificadas en esta version.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles en la model card.
- Modo thinking: no disponible.
- Vision o audio: no disponible.
- Contexto largo: configuracion de servido con max-model-len de 200.000 tokens y prefix caching de 2.048 MiB.
- Decodificacion especulativa: 3 tokens especulativos por paso.

## Casos de uso

- Evaluacion de cuantizaciones MoE en hardware de consumo: permite a investigadores probar el formato Radiance IQ4R-V4 en una GPU RDNA4 de 32 GB antes de la publicacion de la version calibrada, comparando calidad y rendimiento.
- Servido local de un modelo de 35B en una sola tarjeta: util para desarrolladores que quieren experimentar con un MoE grande sin infraestructura multi-GPU, usando el contenedor Radiance con tp: 1.
- Pruebas de integracion con Radiance: sirve como banco de pruebas para la implementacion de soporte Qwen4 en el PR 801 del repositorio Radiance, validando el pipeline de servido, KV cache int8 y decodificacion especulativa.
- Procesamiento de documentos largos en local: con max-model-len de 200.000 tokens y prefix caching, se puede usar para resumir o consultar corpus extensos en un entorno de escritorio con GPU de 32 GB.
- Desarrollo de prototipos de asistentes conversacionales: con max-num-seqs de 4, adecuado para entornos de baja concurrencia donde se prioriza la privacidad y el coste cero de API.
- Benchmarking comparativo de recetas de cuantizacion: al ser una version bootstrap, permite medir la diferencia de calidad entre round-to-nearest y GPTQ-fitted frente a la futura IQ4R-V4.
- Educacion y experimentacion: util para quienes estudian el impacto de la cuantizacion en modelos MoE sin necesidad de GPUs de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que esta version "not benchmarked yet" y que se espera una calidad ligeramente inferior a la version calibrada.

## Requisitos de hardware

- VRAM estimada: disenado para una unica GPU de 32 GB, con gpu-headroom-mib de 768 MiB reservados.
- GPU recomendadas: tarjetas RDNA4 de 32 GB (entorno ROCm); el autor menciona la comunidad Launch80, centrada en GPUs de consumo y CDNA2.
- Cabe en GPU de consumo: si, en modelos de 32 GB de VRAM (gama RDNA4).
- Memoria del host: aproximadamente 21 GiB libres de RAM fijada (pinned) para tabla n-gram y embeddings, con memlock unlimited.
- Opciones de despliegue: servidor Radiance (contenedor .rad) con soporte Qwen4 del PR 801; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Configuracion de servido: tp: 1, kv-cache-dtype: i8, max-num-seqs: 4, max-model-len: 200000, num-speculative-tokens: 3, prefix-cache-mib: 2048, checkpoint-slots: 0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Radiance-IQ4-RTN-Preview | 35B | 3B | 200k (config.) | IQ4R-V4 con expertos RTN | Apache 2.0 | Preview, sin benchmarks |
| Qwen4-35B-A3B-Radiance-IQ4R-V4 | 35B | 3B | no disponible | IQ4R-V4 con expertos GPTQ | Apache 2.0 | Anunciado, no publicado |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | FP16/BF16 original | Apache 2.0 | Modelo de referencia |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion disponible no incluye alternativas de otros desarrolladores con caracteristicas equiparables.

## Limitaciones y advertencias

- Calidad degradada: los expertos se cuantizaron con redondeo al mas cercano en lugar de GPTQ, por lo que el autor espera calidad inferior a la version calibrada final.
- Sin benchmarks: no hay datos de rendimiento que permitan validar su calidad frente al modelo base.
- Version preview: no es la version final IQ4R-V4; el autor recomienda usar la version calibrada cuando este disponible.
- Dependencia de software: requiere el soporte Qwen4 del PR 801 de Radiance, aun no fusionado; no funciona con servidores estandar como vLLM o llama.cpp.
- Requisitos de memoria del host: necesita unos 21 GiB de RAM fijada con memlock unlimited, lo que limita su uso en equipos con poca RAM.
- Concurrencia baja: max-num-seqs de 4, no apto para cargas de produccion con muchas peticiones simultaneas.
- Idiomas no documentados: la model card no especifica cobertura linguistica.
- Riesgo de alucinacion: inherente al modelo base, agravado por la cuantizacion agresiva de expertos.
- Sesgos: no documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de benchmarks y el estado preview desaconsejan su uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ4-RTN-Preview
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version calibrada anunciada: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4
- Repositorio Radiance: https://codeberg.org/StillDeadcode/radiance
- PR de soporte Qwen4 en Radiance: https://codeberg.org/StillDeadcode/radiance/pulls/801
- Discord Launch80: https://discord.gg/launch80
