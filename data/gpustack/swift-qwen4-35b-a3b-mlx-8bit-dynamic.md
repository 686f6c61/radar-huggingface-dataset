# gpustack/Swift-Qwen4-35B-A3B-MLX-8bit-dynamic

## Resumen

Swift-Qwen4-35B-A3B-MLX-8bit-dynamic es una cuantización dinamica mixta de 8 bits, nativa para MLX, del modelo multimodal ukisai/Swift-Qwen4-35B-A3B (arquitectura qwen4_moe), publicada por gpustack. Su proposito es ejecutar en Apple Silicon un MoE multimodal de gran tamano manteniendo intactos los modulos criticos: torre de vision en BF16, routers MoE, normalizaciones, capas recurrentes (A_log, dt_bias, conv1d) y proyecciones de entrada. Ademas, incluye bajo `speculator/` el drafter RadixArk/Qwen4-35B-A3B-Dflash2 para decodificacion especulativa.

La cuantizacion emplea empaquetado affine de MLX con `group_size = 64` y metodo `rtn`, con sobreescrituras de precision por modulo (112 overrides BF16) y safetensors alineados a cabeceras de 64 bytes. El repositorio pesa 61,7 GB y contiene 33 shards; los pesos cuantizados ocupan aproximadamente 56,69 GiB. La licencia es Apache 2.0, tanto para el modelo objetivo como para el drafter.

Es relevante porque permite desplegar un modelo MoE multimodal de 35B parametros totales y 3B activos en Macs con memoria unificada, combinando cuantizacion selectiva con decodificacion especulativa, un patron poco comun en el ecosistema Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe multimodal (torre de vision + MoE de lenguaje) |
| Parametros totales | 35B (segun denominacion del modelo base; recuento sin verificar) |
| Parametros activos | 3B (segun denominacion del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit dynamic affine (group_size=64, rtn), con overrides BF16 por modulo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 33 shards, ~56,69 GiB cuantizados |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura qwen4_moe en su variante multimodal, con una torre de vision y un tronco de lenguaje MoE. La cuantizacion de gpustack preserva en BF16 `lm_head`, `embed_tokens`, `in_proj_a`, `in_proj_b`, `shared_expert_gate`, `index_qk_proj`, la torre de vision completa, las normalizaciones, los routers MoE (`mlp.gate`), `A_log`, `dt_bias` y las `conv1d`. El resto de proyecciones se empaquetan en 8 bits (`Q8G64`). El sufijo `index_qk_proj` y la presencia de `A_log`/`dt_bias`/`conv1d` sugieren componentes de atencion indexada y capas recurrentes o hibridas en el tronco, aunque no hay documentacion detallada en la informacion disponible.

El checkpoint integra bajo `speculator/` el modelo RadixArk/Qwen4-35B-A3B-Dflash2 como drafter de decodificacion especulativa, que Genie carga automaticamente. El modelo base typea un ajuste especifico para razonamiento de esfuerzo `xhigh`/`high`; la model card indica una caida de 2,02 puntos en GPQA-Diamond respecto al Qwen4-35B-A3B base cuando se usa `low`. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato multi-turno.
- Comprension imagen-texto: el pipeline declarado es `image-text-to-text` y la torre de vision se conserva en BF16.
- Razonamiento configurable mediante `reasoning_effort` (`high`, `xhigh`), con etiquetas think en la plantilla de chat.
- Razonamiento multi-paso orientado a tareas STEM, segun las recomendaciones de la model card.
- Generacion de codigo, con parametros de muestreo recomendados (`temperature: 0.6-1.0`, `top_p: 0.95`, `top_k: 20`).
- Decodificacion especulativa integrada mediante el drafter Dflash2 incluido en `speculator/`.
- Ejecucion nativa en Apple Silicon a traves de MLX y del motor Genie, con cache de prefijos radix y dimensionado automatico de contexto UMA.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de razonamiento STEM local en Mac: con `reasoning_effort: xhigh` y muestreo no greedy, el modelo esta ajustado para tareas de ciencia y matematicas donde el modo `low` degrada el rendimiento.
- Analisis de documentos con imagenes en escritorio: al conservar la torre de vision en BF16 y exponer un pipeline imagen-texto, permite procesar capturas, diagramas o paginas escaneadas junto con texto en una estacion Apple Silicon.
- Generacion de codigo asistida en entorno local: la model card recomienda temperaturas de 0,6 a 1,0 para codigo; Genie expone una API compatible con `/v1/chat/completions` para integrarlo en editores o scripts.
- Servicio de inferencia personal o de equipo pequeno: `genie serve` y `genie start` levantan un endpoint HTTP local con gestion de proceso y logs, adecuado para uso interno sin GPU dedicada.
- Prototipado de agentes multimodales con decodificacion especulativa: el drafter Dflash2 se carga automaticamente, lo que reduce la latencia de generacion en cargas interactivas.
- Evaluacion comparativa de cuantizacion selectiva: util para investigadores que quieran medir el impacto de cuantizar solo proyecciones secundarias manteniendo routers y vision en BF16 frente a cuantizaciones uniformes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible, salvo la referencia cualitativa a GPQA-Diamond: el ajuste `low` cae 2,02 puntos porcentuales respecto al Qwen4-35B-A3B base. No hay tablas con MMLU, HumanEval, GSM8K ni otros valores numericos.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos cuantizados ocupan aproximadamente 56,69 GiB (61,7 GB de repositorio), por lo que se necesita un Mac con al menos 64 GB de memoria unificada; con 128 GB o mas queda margen para contexto, cache KV y el drafter.
- GPU recomendadas: Apple Silicon (M-series). La model card exige macOS 14.0 o superior, con macOS 26.0+ recomendado, y Node.js 18+ para instalar Genie.
- GPU NVIDIA o consumer dedicadas: no soportadas por este checkpoint, que es MLX nativo para Metal.
- Opciones de despliegue: Genie (recomendado, binario unico con kernels Metal/Metal 4, cache de prefijos radix y carga automatica del speculator); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpustack/Swift-Qwen4-35B-A3B-MLX-8bit-dynamic | 35B totales / 3B activos | no disponible | MLX safetensors 8-bit dynamic | Apache 2.0 | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B / 3B | no disponible | pesos sin cuantizar | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter) | no disponible | no disponible | drafter especulativo | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento para establecer comparaciones numericas con alternativas.

## Limitaciones y advertencias

- El recuento de parametros esta sin verificar; el tamano de 35B/3B procede de la denominacion del modelo base.
- La cuantizacion a 8 bits introduce perdida de precision en las proyecciones cuantizadas; solo los modulos listados permanecen en BF16.
- Evitar `reasoning_effort: low` en tareas STEM o cientificas dificiles: la model card reporta una caida de 2,02 puntos en GPQA-Diamond.
- Evitar decodificacion greedy (`temperature: 0`) con `xhigh`, que puede provocar bucles largos de razonamiento en prompts ambiguos.
- Requiere hardware Apple Silicon con macOS 14.0+ y una cantidad de memoria unificada elevada (64 GB como minimo practico); no es desplegable en GPU NVIDIA.
- Riesgo de alucinacion inherente a modelos de lenguaje; no hay evaluaciones de seguridad publicadas en la informacion disponible.
- Sesgos conocidos y cobertura idiomatica: no disponibles.
- Licencia Apache 2.0 permite uso comercial con atribucion y cumplimiento de sus condiciones; el repositorio no incluye avisos adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/Swift-Qwen4-35B-A3B-MLX-8bit-dynamic
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Genie: https://github.com/gpustack/genie
- Licencia original: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
