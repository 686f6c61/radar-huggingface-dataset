# gpustack/Qwen4-35B-A3B-MLX-5bit-dynamic

## Resumen

gpustack/Qwen4-35B-A3B-MLX-5bit-dynamic es una cuantizacion de precision mixta de 5 bits, nativa de MLX, del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollada por el equipo de GPUStack para su ejecucion en Apple Silicon. El checkpoint preserva la torre de vision en BF16 completa e incluye empaquetado un drafter especulativo (RadixArk/Qwen4-35B-A3B-Dflash2) bajo el directorio `speculator/`, lo que permite decodificacion especulativa automatica con el motor Genie.

El modelo base es un transformer MoE (arquitectura `qwen4_moe`) de tipo image-text-to-text, con 55.964.573.296 parametros totales segun los safetensors del repo. La cuantizacion aplica empaquetado afín estandar de MLX (`group_size = 64`, metodo `rtn`) con overrides de precision por modulo: 8 bits para `lm_head`, `embed_tokens`, capas de mezcla de entrada y proyecciones de atencion lineal, 5 bits para el resto de proyecciones, y BF16 para la torre de vision, normas, routers MoE, `A_log`, `dt_bias` y `conv1d`.

Es relevante porque demuestra un patron de cuantizacion selectiva orientado a preservar calidad en los modulos sensibles (embeddings, routers, vision) mientras reduce el peso a aproximadamente 37,39 GiB en 33 shards, un tamano manejable en Macs de gama alta con memoria unificada. La licencia Apache 2.0 del modelo base y del drafter facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`qwen4_moe`), con torre de vision y modulos de atencion lineal (`in_proj_a`, `in_proj_b`, `conv1d`, `A_log`, `dt_bias`) |
| Parametros totales | 55.964.573.296 (segun safetensors del repo) |
| Parametros activos | 35B segun la nomenclatura del modelo base (dato no verificado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine, `group_size = 64`, metodo `rtn`; preset `q5-dynamic` (5 bits base, 8 bits en 526 overrides, BF16 en modulos preservados) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, cabeceras alineadas a 64 bytes, 33 shards, ~37,39 GiB) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base Qwen/Qwen4-35B-A3B, no un modelo entrenado desde cero. La arquitectura subyacente es un transformer de mezcla de expertos (MoE) multimodal, con pipeline `image-text-to-text`. La presencia de modulos `in_proj_a`, `in_proj_b`, `conv1d`, `A_log` y `dt_bias` sugiere componentes de atencion lineal o de estado (SSM) hibridos con la atencion clasica, aunque la model card no detalla la composicion exacta de la arquitectura.

La innovacion principal de esta publicacion es la estrategia de cuantizacion dinamica: se aplican 526 overrides de 8 bits (`Q8G64`) sobre modulos sensibles como `lm_head`, `embed_tokens`, `input_mix_weight_down`, `input_mix_weight_up`, `in_proj_a`, `in_proj_b` y otros 14 tipos de modulo, mientras el resto de proyecciones cuantizadas quedan en 5 bits (`Q5G64`). Se preservan en BF16 la torre de vision, las normas, los routers MoE (`mlp.gate`), `A_log`, `dt_bias` y `conv1d`. Ademas, se empaqueta el drafter especulativo Dflash2, lo que habilita decodificacion especulativa con el motor Genie. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es un LLM MoE de gran escala orientado a tareas de razonamiento general.
- Procesamiento multimodal image-text-to-text: la torre de vision se preserva en BF16, por lo que las capacidades de comprension de imagenes se mantienen intactas tras la cuantizacion.
- Generacion de codigo y matematicas: capacidades propias del modelo base Qwen4, no documentadas de forma especifica en esta model card.
- Decodificacion especulativa: incluye el drafter Dflash2 empaquetado, que Genie carga automaticamente para acelerar la generacion.
- Ejecucion nativa en Apple Silicon: kernels Metal y Metal 4 enrutados por hardware, con gestion automatica de contexto UMA y cache de prefijo radix de copia cero.
- Soporte de tool calling, agentes y multi-step reasoning: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas en la informacion disponible.

## Casos de uso

- Inferencia local en Mac de gama alta: el checkpoint de ~37,39 GiB cabe en Macs con 64 GB o mas de memoria unificada, permitiendo ejecutar un modelo MoE de 35B activos sin GPU dedicada, usando Genie como servidor local.
- Asistente multimodal de escritorio: al preservar la torre de vision en BF16, permite analizar capturas de pantalla, diagramas o documentos escaneados en flujos de trabajo locales sin enviar datos a la nube.
- Generacion de codigo asistida en local: el modelo base Qwen4 esta orientado a tareas de programacion; con Genie se puede servir como backend de un IDE o CLI de asistencia con latencia reducida gracias al drafter especulativo.
- Prototipado de agentes con contexto largo: la cache de prefijo radix de copia cero de Genie reduce el coste de reutilizar prompts largos en conversaciones multi-turno o pipelines de agentes.
- Servicio de inferencia privado en un solo binario: Genie permite arrancar el modelo en segundo plano (`genie start`), consultar estado y logs, y exponer un endpoint local para integraciones internas con requisitos de confidencialidad.
- Evaluacion de estrategias de cuantizacion: el patron `q5-dynamic` con overrides por modulo sirve como referencia para investigadores que quieran medir el impacto de la precision mixta en modelos MoE multimodales.
- Despliegue en entornos sin conectividad: al ser un checkpoint autocontenido con drafter incluido, es adecuado para escenarios de borde o air-gapped donde no se puede depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 37,39 GiB de pesos en 33 shards; se necesita memoria adicional para cache KV, contexto y overhead del runtime. En la practica, se recomienda un Mac con 64 GB de memoria unificada o superior.
- GPU recomendadas: Apple Silicon exclusivamente (MLX). No es compatible con CUDA ni con GPUs NVIDIA/AMD.
- Cabe en consumer GPU: no aplica; esta disenado para Apple Silicon, no para GPUs discretas.
- Opciones de despliegue: Genie (recomendado, motor de un solo binario con kernels Metal/Metal 4, carga automatica del drafter y cache de prefijo radix); al ser formato MLX, tambien es consumible por `mlx-vlm` y el ecosistema MLX.
- Requisitos de software: macOS 14.0+ (recomendado macOS 26.0+) y Node.js 18+ para instalar Genie via npm.
- Latencia y throughput: no disponibles; dependen del chip Apple Silicon concreto y del uso de decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| gpustack/Qwen4-35B-A3B-MLX-5bit-dynamic | 55,96B totales | no disponible | safetensors MLX (5-bit dinamico) | apache-2.0 | Apple Silicon (MLX) |
| Qwen/Qwen4-35B-A3B (base) | 35B activos (nomenclatura) | no disponible | safetensors BF16 | apache-2.0 | Multiples |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | apache-2.0 | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 5 bits puede degradar la calidad en tareas de razonamiento o generacion de codigo respecto al modelo base en BF16; no se han publicado evaluaciones que cuantifiquen esta perdida.
- El checkpoint esta atado al ecosistema MLX y a Apple Silicon; no es portable a CUDA, ROCm ni a GPUs discretas convencionales.
- El drafter especulativo empaquetado debe cargarse con un runtime compatible (Genie lo hace automaticamente); otros runtimes pueden ignorarlo o requerir configuracion manual.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.
- Idiomas soportados no documentados; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- Longitud de contexto no documentada; el ajuste automatico de contexto UMA de Genie depende de la memoria disponible, lo que puede limitar ventanas largas en maquinas con menos RAM.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del modelo base y del drafter originales para usos comerciales concretos.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/Qwen4-35B-A3B-MLX-5bit-dynamic
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter especulativo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio de Genie: https://github.com/gpustack/genie
