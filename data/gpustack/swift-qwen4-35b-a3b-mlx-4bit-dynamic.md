# gpustack/Swift-Qwen4-35B-A3B-MLX-4bit-dynamic

## Resumen

Swift-Qwen4-35B-A3B-MLX-4bit-dynamic es una cuantizacion dinamica mixta en 4 bits del modelo multimodal Swift-Qwen4-35B-A3B, publicada por gpustack. Se distribuye en formato MLX nativo, pensado para ejecutarse en Apple Silicon, e incluye una torre de vision sin cuantizar en BF16 y un borrador especulativo adicional bajo el directorio `speculator/`.

El modelo resuelve el problema de desplegar un MoE de 35.000 millones de parametros (con aproximadamente 3.000 millones activos segun la nomenclatura A3B) en un ordenador Mac sin GPU dedicada, a traves de cuantizacion de precision mixta (8, 6 y 4 bits segun el modulo) y decodificacion especulativa con el drafter Dflash2. El checkpoint ocupa aproximadamente 30,92 GiB de pesos repartidos en 33 shards.

Es relevante ahora porque combina tres elementos poco frecuentes en un mismo paquete: pipeline de vision-lenguaje, compresion agresiva con precision por modulo y un motor de inferencia propio (Genie) que aprovecha los kernels Metal y la memoria unificada de los chips M de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (`qwen4_moe`) con torre de vision y drafter especulativo Dflash2 |
| Parametros totales | 35.000 millones (nomenclatura del modelo; recuento no verificado) |
| Parametros activos | aproximadamente 3.000 millones (nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine, `group_size = 64`, metodo `rtn`; precision mixta 8/6/4 bits (preset `q4-dynamic`) con vision tower, routers MoE, `A_log`, `dt_bias` y `conv1d` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX (alineados a cabecera de 64 bytes, 33 shards), libreria `mlx` |

## Arquitectura y entrenamiento

La arquitectura es un MoE de tipo `qwen4_moe` con capacidades de vision-lenguaje. La model card no detalla la configuracion exacta de capas ni de expertos, pero si identifica los modulos objeto de cuantizacion: atencion (`in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`, `out_proj`), MLP (`gate_proj`, `up_proj`, `down_proj`), embeddings, `lm_head` y pesos de mezcla de entrada (`input_mix_weight_down`, `input_mix_weight_up`). Los routers de expertos (`mlp.gate`) y los parametros de estado (`A_log`, `dt_bias`, `conv1d`) se mantienen en BF16 para preservar la estabilidad del enrutamiento y de las capas recurrentes.

El proceso de cuantizacion aplica 274 overrides a 8 bits (Q8G64) sobre `lm_head`, `embed_tokens`, `input_mix_weight_*` y proyecciones de atencion sensibles; 252 overrides a 6 bits (Q6G64) sobre proyecciones de atencion y MLP; y 4 bits (Q4G64) en el resto, con `group_size = 64`. La torre de vision completa se conserva en BF16. El modelo base es `ukisai/Swift-Qwen4-35B-A3B`, afinado de forma especifica para esfuerzo de razonamiento `xhigh` y `high`. Se incluye empaquetado el drafter `RadixArk/Qwen4-35B-A3B-Dflash2` en `speculator/` para decodificacion especulativa. No se especifican datos de entrenamiento, numero de tokens ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo extendido (`reasoning_effort` con valores `high` y `xhigh`, etiquetas think en la plantilla de chat).
- Entrada multimodal: pipeline `image-text-to-text`, con torre de vision conservada en BF16.
- Mezcla de expertos con enrutamiento a aproximadamente 3.000 millones de parametros activos por token.
- Decodificacion especulativa integrada mediante el drafter Dflash2 incluido en `speculator/`.
- Servido como API compatible con OpenAI a traves de Genie (`/v1/chat/completions`).
- Degradacion controlada en tareas de razonamiento cuando se usa `reasoning_effort: low` (la model card reporta una caida de 2,02 puntos porcentuales en GPQA-Diamond frente al base en ese modo).
- Idiomas soportados: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: ejecutar un MoE de 35B activando solo ~3B parametros en Macs con memoria unificada amplia (a partir de 64 GB), usando MLX y Genie sin GPU externa.
- Asistente multimodal en escritorio: describir, resumir o razonar sobre imagenes capturadas localmente, manteniendo la torre de vision a precision completa para reducir perdida de calidad visual.
- Analisis de documentos e imagenes con razonamiento largo: aprovechar el modo `xhigh` para tareas de caracter cientifico o de ingenieria donde el razonamiento extendido aporta precision.
- Generacion de codigo en editor local: la model card recomienda temperaturas de 0,6 a 1,0 para codigo y muestra un ejemplo de peticion para implementar una cache LRU en Rust; sirve para autocompletado y refactorizacion en IDE sin conexion.
- Backend de API local compatible con OpenAI: servir el modelo con `genie serve` en `127.0.0.1:8080` y conectar cargares existentes mediante el endpoint `/v1/chat/completions`.
- Desarrollo de agentes offline con decodificacion acelerada: el drafter Dflash2 se carga automaticamente y reduce latencia en generaciones largas, adecuado para bucles de agente con multiples pasos.
- Experimentacion e investigacion: punto de partida reproducible para comparar efecto de la cuantizacion mixta 8/6/4 bits frente al modelo base BF16 en tareas de razonamiento y vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona una diferencia relativa: en GPQA-Diamond, el modo `low` de `Swift-Qwen4-35B-A3B` pierde 2,02 puntos porcentuales frente al base `Qwen4-35B-A3B`.

## Requisitos de hardware

- VRAM equivalente: aproximadamente 30,92 GiB de pesos en 33 shards; en Apple Silicon esta cantidad debe residir en memoria unificada. La model card no desglosa el consumo adicional de KV cache ni de activaciones.
- Entorno objetivo: Apple Silicon Mac con macOS 14.0 o superior (recomendado macOS 26.0+) y Node.js 18+ para instalar Genie.
- GPU recomendadas: no disponible; el checkpoint esta en MLX y no se documenta despliegue en CUDA.
- Cabe en GPU consumer: no aplica en el sentido habitual: no hay soporte documentado para RTX 4090 ni similares; el destino es Macs con memoria unificada de al menos 32 a 64 GB razonablemente.
- Opciones de despliegue: Genie (`genie serve`, `genie start`, `genie generate` con `--model-hf`), con kernels Metal/Metal 4, dimensionado automatico de contexto sobre memoria unificada y cache de prefijo radix sin copia. Otras herramientas MLX no se mencionan.
- Latencia y throughput: no disponibles numericamente; la model card solo indica que Genie carga automaticamente el drafter `speculator/` para decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| gpustack/Swift-Qwen4-35B-A3B-MLX-4bit-dynamic | 35B totales / ~3B activos | no disponible | MLX safetensors 4-bit mixto | Apache 2.0 | Vision tower en BF16, drafter Dflash2 incluido |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | modelo base (sin cuantizar) | Apache 2.0 | Base del que deriva; afinado para `xhigh`/`high` |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / ~3B activos | no disponible | drafter especulativo | Apache 2.0 | Solo borrador de decodificacion especulativa |

No hay datos de benchmarks comparativos publicados en la informacion disponible para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- La cuantizacion a 4 bits en la mayor parte de las proyecciones introduce perdida de precision frente al base BF16; la model card no cuantifica esa perdida.
- El uso de `reasoning_effort: low` degrada el resultado en tareas STEM (GPQA-Diamond: -2,02 pp frente al base); se desaconseja para trabajo cientifico o tecnico.
- Evitar decodificacion greedy (`temperature: 0`) con `xhigh`: puede provocar bucles de razonamiento largos en prompts ambiguos.
- La longitud de contexto no esta documentada, lo que impide planificar cargas de trabajo con ventanas largas.
- Solo se documenta ejecucion en Apple Silicon con Genie; no hay rutas de despliegue en CUDA documentadas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los modelos base (`ukisai/Swift-Qwen4-35B-A3B` y `RadixArk/Qwen4-35B-A3B-Dflash2`), ambas declaradas Apache 2.0 en la model card.
- El recuento de parametros no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el sin comprobar los shards.
- Riesgo de alucinacion y sesgos: no documentados, pero inherentes a un modelo de lenguaje de esta familia; no hay evaluaciones publicadas.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue fuera de los idiomas de entrenamiento del base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: ecosistema de usuarios muy reducido y poco validado.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/Swift-Qwen4-35B-A3B-MLX-4bit-dynamic
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Licencia del base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
- Drafter especulativo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor de inferencia Genie: https://github.com/gpustack/genie
