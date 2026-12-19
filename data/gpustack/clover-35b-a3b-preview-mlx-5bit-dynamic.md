# gpustack/Clover-35B-A3B-Preview-MLX-5bit-dynamic

## Resumen

Clover-35B-A3B-Preview-MLX-5bit-dynamic es una cuantizacion dinamica en precision mixta de 5 bits, nativa de MLX, del modelo Diffuspace/Clover-35B-A3B-Preview (arquitectura `clover_moe`). La publica gpustack, orientada al ecosistema de inferencia local en Apple Silicon, y esta pensada para ejecutarse con Genie, el motor de inferencia de un solo binario de gpustack que enruta kernels entre Metal y Metal 4.

El checkpoint ocupa aproximadamente 23,07 GiB de pesos repartidos en 28 shards safetensors alineados a cabeceras de 64 bytes, con empaquetado `affine` estandar de MLX (`group_size = 64`, metodo `rtn`) y sobrescrituras de precision por modulo declaradas en `config.json`. Los modulos criticos (`lm_head`, `embed_tokens`, `in_proj_qkv`, `in_proj_z`, `out_proj`, `down_proj` y otros seis tipos) se mantienen en 8 bits, mientras que el resto de proyecciones cuantizadas usa 5 bits; normas, routers MoE y parametros de `BD-GDN` se conservan en BF16.

Su relevancia radica en que permite ejecutar un modelo MoE de ~35B parametros totales con ~3B activos (segun la nomenclatura A3B) en Macs con memoria unificada, reduciendo el peso de los pesos respecto al checkpoint original en BF16 sin degradar las capas mas sensibles. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`clover_moe`), con modulos `BD-GDN` |
| Parametros totales | ~35B (segun nomenclatura del modelo base; no verificado) |
| Parametros activos | ~3B (segun nomenclatura A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine, precision mixta 5/8 bits, `group_size = 64`, metodo `rtn`; pesos preservados en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 28 shards, ~23,07 GiB |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE (`clover_moe`) con routers por capa (`mlp.gate`, `shared_expert_gate`) y modulos denominados `BD-GDN`, que incluyen pesos de convolucion (`conv_right_weight`, `conv1d`), parametros `A_log`, `dt_bias`, `in_proj_a`/`in_proj_b` y pesos `bd_softmax_*`. La presencia de estos parametros sugiere componentes de tipo SSM o atencion lineal hibridos junto con la atencion clasica, aunque la model card no detalla la arquitectura completa ni los datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO).

Esta ficha describe la cuantizacion, no el entrenamiento. El proceso de cuantizacion aplica empaquetado `affine` de MLX con `group_size = 64` y cuantizacion por redondeo al mas cercano (`rtn`), con 252 sobrescrituras de precision en `config.json` que elevan a 8 bits los modulos mas sensibles a la cuantizacion y conservan en BF16 las normas, los routers MoE y los parametros de `BD-GDN`. Los tensores se almacenan en safetensors alineados a cabeceras de 64 bytes, sin claves de relleno virtual.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo (el ejemplo de la model card es una funcion Fibonacci en Python).
- Arquitectura MoE con activacion dispersa: solo una fraccion de los expertos se activa por token.
- Componentes `BD-GDN` que apuntan a mecanismos de estado recurrente o atencion lineal, potencialmente utiles para contexto largo.
- Soporte de cuantizacion mixta con precisiones por modulo, lo que permite mantener calidad en capas criticas.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Inferencia local en Mac Apple Silicon: el checkpoint esta disenado para Genie y MLX, de modo que un Mac con memoria unificada suficiente puede servir el modelo sin GPU dedicada, usando kernels Metal/Metal 4 enrutados por hardware.
- Asistente de codigo en el portatil: con ~23 GiB de pesos y activacion dispersa de ~3B parametros, es viable generar funciones, tests y refactorizaciones en local con latencia interactiva.
- Prototipado de agentes conversacionales: el tag `conversational` y la ventana de contexto (no disponible) permiten construir chatbots multi-turno para pruebas internas antes de escalar a infraestructura.
- Evaluacion de tecnicas de cuantizacion: al ser una cuantizacion 5-bit dinamica con precision mixta, sirve como referencia para comparar calidad frente al modelo base BF16 en tareas de generacion y codigo.
- Servicio HTTP local con Genie: `genie serve` expone un endpoint que puede consumirse desde aplicaciones locales o scripts de automatizacion sin salir del equipo.
- Educacion e investigacion: permite estudiar el comportamiento de un MoE de ~35B en hardware de consumo, con la posibilidad de inspeccionar routers y capas preservadas en BF16.
- Generacion de texto por lotes en pipelines offline: `genie generate` permite ejecuciones one-shot para tareas de resumen, redaccion o generacion de datos sinteticos en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~23,07 GiB solo para pesos; con cache KV y overhead de runtime, se recomienda al menos 32 GB de memoria unificada en Apple Silicon, y 48-64 GB para contextos largos o concurrencia.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada; el checkpoint es MLX y no esta pensado para CUDA.
- Cabe en consumer GPU: si, en Macs con 32 GB o mas de memoria unificada (M1/M2/M3/M4 Pro, Max o Ultra). No es compatible directamente con GPUs NVIDIA/AMD por el formato MLX.
- Opciones de despliegue: Genie (`genie serve`, `genie start`, `genie generate`), biblioteca MLX de Apple; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card menciona cache de prefijos radix de copia cero y dimensionado automatico de contexto UMA en Genie, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpustack/Clover-35B-A3B-Preview-MLX-5bit-dynamic | ~35B totales / ~3B activos (no verificado) | no disponible | MLX safetensors 5/8-bit | apache-2.0 | Hugging Face, via Genie |
| Diffuspace/Clover-35B-A3B-Preview (base) | ~35B totales / ~3B activos (no verificado) | no disponible | safetensors BF16 | apache-2.0 | Hugging Face |
| Otros MoE cuantizados para Apple Silicon | no disponible | no disponible | MLX | variable | Hugging Face |

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 5 bits introduce perdida de precision frente al modelo base BF16; aunque las capas criticas se elevan a 8 bits, no hay evaluaciones publicadas que cuantifiquen la degradacion.
- El checkpoint esta atado a MLX y a Apple Silicon; no es portable a CUDA ni a motores como vLLM o llama.cpp sin reconversion.
- No se documentan idiomas soportados; el comportamiento multilingue es desconocido.
- No hay datos de sesgos, alucinacion ni evaluaciones de seguridad.
- La longitud de contexto no esta disponible, lo que dificulta planificar casos de uso con ventanas largas.
- El modelo base es una version "Preview"; puede cambiar o retirarse.
- El recuento de parametros (~35B/A3B) proviene de la nomenclatura y no ha sido verificado; no debe usarse para inferir VRAM exacta.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de Genie por separado.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/Clover-35B-A3B-Preview-MLX-5bit-dynamic
- Modelo base: https://huggingface.co/Diffuspace/Clover-35B-A3B-Preview
- Genie (motor de inferencia): https://github.com/gpustack/genie
