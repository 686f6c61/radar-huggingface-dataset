# exalandru/Qwen4-35B-A3B-Dflash2-MLX-6bit

## Resumen

Qwen4-35B-A3B-Dflash2-MLX-6bit es un modelo borrador (drafter) para decodificacion especulativa, cuantizado a 6 bits en formato MLX por el usuario exalandru. No es un modelo generativo autonomo: es un acelerador que propone los siguientes 7 tokens en paralelo para que el modelo objetivo Qwen4-35B-A3B los verifique en una sola pasada y conserve los que acepta. El resultado es exactamente la misma salida que ejecutar Qwen4 solo, pero con mayor velocidad de decodificacion.

El modelo deriva de RadixArk/Qwen4-35B-A3B-Dflash2, un drafter DFlash2 de 395 millones de parametros con 5 capas GQA de ventana deslizante que lee las capas 19, 23, 27, 31 y 35 del modelo objetivo y propone bloques de 8 tokens (un ancla mas 7 propuestas). Este checkpoint concreto aplica cuantizacion afin de 6 bits con group size 64 a las 47 capas lineales, manteniendo los codebooks del selector y las normas en BF16, lo que reduce el peso a 472 MB frente a los 790 MB del original.

Su relevancia es practica: permite acelerar entre 1,3x y 2,9x la inferencia de Qwen4-35B-A3B en Apple Silicon mediante oMLX 0.8.6 o superior, sin alterar la calidad de las respuestas. Esta pensado para entornos locales con hardware Apple, no para servidores GPU tradicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer drafter DFlash2 con 5 capas GQA de ventana deslizante (speculative decoding) |
| Parametros totales | 395.158.784 (395M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo objetivo) |
| Tipos de cuantizacion | Afin 6-bit, group size 64 (capas lineales); BF16 (codebooks, normas y kernels conv) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El drafter es un modelo auxiliar de 395M parametros compuesto por 5 capas de atencion GQA con ventana deslizante. Lee las activaciones de las capas 19, 23, 27, 31 y 35 del modelo objetivo Qwen4-35B-A3B y propone bloques de 8 tokens: un token ancla mas 7 propuestas. Reutiliza los embeddings, la cabeza de salida y el tokenizer del modelo objetivo, por lo que no necesita vocabulario propio. Incluye dos codebooks de selector de candidatos de 248.320 x 256 cada uno, que se mantienen en BF16 y suman 254 MB.

El entrenamiento original lo realizo RadixArk sobre Qwen4-35B-A3B. RadixArk reporta una longitud media de aceptacion de 4,35 tokens por paso de verificacion (T=1,0) y 4,66 en modo greedy, medida sobre GSM8K, MATH-500, AIME 2026, HumanEval, MBPP y MT-Bench en SGLang. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La innovacion tecnica clave es el esquema DFlash2 de decodificacion especulativa por bloques, que permite verificar 8 tokens en una sola pasada del modelo grande.

## Capacidades

- Generacion de tokens especulativos: propone bloques de 8 tokens (ancla mas 7 propuestas) que el modelo objetivo verifica en una pasada.
- Aceleracion de decodificacion: incrementa el throughput del modelo objetivo entre 1,3x y 2,9x segun el tipo de prompt.
- Preservacion exacta de la salida: las respuestas son identicas a las de Qwen4-35B-A3B sin especulacion, ya que el modelo grande valida cada token.
- Compatibilidad con fine-tunes: funciona con las variantes oQ8h, oQ6h, oQ5h y oQ4h (y sus equivalentes oQe) del modelo objetivo, aunque la tasa de aceptacion puede ser menor que la reportada por RadixArk.
- Integracion con oMLX: requiere oMLX 0.8.6 o superior con soporte DFlash2.
- No soporta tool calling, agentes, vision ni audio por si mismo: esas capacidades dependen del modelo objetivo.

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: desplegar Qwen4-35B-A3B en un Mac con oMLX y usar este drafter para reducir la latencia de decodificacion entre un 30% y un 120% segun el prompt, manteniendo la calidad intacta.
- Generacion de codigo interactiva: en tareas de HumanEval o MBPP, donde los prompts son altamente predecibles, la tasa de aceptacion es mayor y las ganancias de velocidad se acercan al extremo alto del rango (hasta 2,9x en matematicas).
- Razonamiento matematico en local: para resolver problemas de GSM8K o MATH-500 en hardware Apple, el drafter acelera la generacion de cadenas de razonamiento largas sin degradar la precision.
- Chat multi-turno de baja latencia: en asistentes conversacionales desplegados con oMLX, el drafter reduce el tiempo hasta el primer token completo y acelera respuestas de 512 tokens o mas.
- Evaluacion comparativa de cuantizaciones: permite medir el impacto del nivel de cuantizacion del drafter (4, 5, 6 u 8 bits) sobre el throughput del objetivo, util para calibrar configuraciones en produccion local.
- Prototipado de pipelines de decodificacion especulativa: sirve como referencia para estudiar el comportamiento de DFlash2 con distintos fine-tunes del modelo base (oQh frente a oQe) y validar tasas de aceptacion.

## Benchmarks y rendimiento

Rendimiento medido en oMLX 0.8.6rc1 sobre Apple Silicon, peticion unica, greedy, 3 prompts (codigo, explicacion, matematicas), media de tok/s de decodificacion sobre 448 tokens, KV cache cuantizada a affine 8-bit y PLE SSD offload activado.

| Configuracion | oQ8e | oQ8h | oQ6e | oQ6h | oQ4e | oQ4h |
|---|---:|---:|---:|---:|---:|---:|
| Sin especulacion | 97 (1,0x) | 64 (1,0x) | 90 (1,0x) | 81 (1,0x) | 109 (1,0x) | 85 (1,0x) |
| MTP integrado | 130 (1,35x) | 99 (1,55x) | 122 (1,35x) | 112 (1,4x) | 157 (1,45x) | 129 (1,5x) |
| DFlash, drafter BF16 | 151 (1,55x) | 117 (1,8x) | 145 (1,6x) | 140 (1,7x) | 179 (1,65x) | 156 (1,8x) |
| DFlash, drafter 8-bit | 155 (1,6x) | 132 (2,1x) | 154 (1,7x) | 148 (1,8x) | 177 (1,6x) | 157 (1,85x) |
| DFlash, drafter 6-bit | 158 (1,6x) | 139 (2,2x) | 166 (1,85x) | 139 (1,7x) | 176 (1,6x) | 154 (1,8x) |
| DFlash, drafter 5-bit | 163 (1,7x) | 140 (2,2x) | 165 (1,8x) | 134 (1,65x) | 178 (1,65x) | 157 (1,85x) |
| DFlash, drafter 4-bit | 162 (1,65x) | 143 (2,2x) | 169 (1,85x) | 135 (1,65x) | 175 (1,6x) | 158 (1,85x) |

Las ganancias dependen del prompt: desde aproximadamente 1,3x en prosa hasta 2,9x en matematicas. Las diferencias entre niveles de cuantizacion del drafter estan dentro del ruido entre ejecuciones. RadixArk reporta una longitud media de aceptacion de 4,35 tokens por paso de verificacion (4,66 en greedy) sobre GSM8K, MATH-500, AIME 2026, HumanEval, MBPP y MT-Bench.

## Requisitos de hardware

- VRAM o memoria unificada: el drafter ocupa 472 MB en disco y se carga en memoria unificada junto al modelo objetivo; no requiere VRAM dedicada en el sentido de GPU discreta.
- Hardware recomendado: Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra) con oMLX 0.8.6 o superior. No es compatible con CUDA ni con GPUs NVIDIA de forma nativa.
- Memoria total: debe sumarse a la del modelo objetivo Qwen4-35B-A3B (varios GB segun la cuantizacion oQe u oQh elegida); el drafter anade menos de 0,5 GB.
- Despliegue: exclusivamente mediante oMLX (libreria mlx). No soporta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: segun la tabla de benchmarks, entre 130 y 180 tok/s en decodificacion con DFlash activado, frente a 64-109 tok/s sin especulacion, dependiendo del objetivo y del nivel de cuantizacion.
- Configuracion requerida: desactivar MTP en el modelo objetivo (oMLX ejecuta un solo metodo de especulacion a la vez), activar DFlash y desactivar la cuantizacion del drafter (ya viene cuantizado).

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Dflash2-MLX-6bit (este) | 395M | Drafter DFlash2 | 6-bit affine, group 64 | no disponible | MLX / oMLX |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 395M | Drafter DFlash2 | BF16 | no disponible | SGLang (original) |
| MTP integrado en Qwen4-35B-A3B | no disponible | Multi-token prediction | integrado en el objetivo | no disponible | oMLX |
| Drafters de 4 y 5 bits del mismo autor | 395M | Drafter DFlash2 | 4-bit y 5-bit affine | no disponible | MLX / oMLX |

El drafter en BF16 original ofrece ganancias de 1,55x a 1,8x, mientras que esta version de 6 bits alcanza de 1,6x a 2,2x con un peso un 40% menor (472 MB frente a 790 MB). Frente al MTP integrado del modelo objetivo (1,35x-1,55x), DFlash2 con drafter de 6 bits mejora el throughput en la mayoria de configuraciones. Los drafters de 4 y 5 bits del mismo autor ofrecen resultados practicamente equivalentes dentro del ruido de ejecucion.

## Limitaciones y advertencias

- No es un modelo autonomo: no puede generar texto por si solo, requiere siempre el modelo objetivo Qwen4-35B-A3B y oMLX 0.8.6 o superior.
- Licencia no disponible: no se puede confirmar si permite uso comercial; debe verificarse antes de desplegarlo en produccion.
- Idiomas no especificados: las capacidades multilingues dependen exclusivamente del modelo objetivo.
- Compatibilidad limitada a Apple Silicon y MLX: no funciona en GPUs NVIDIA, AMD ni en entornos CUDA.
- Tasa de aceptacion variable con fine-tunes: el drafter se entreno sobre Qwen4-35B-A3B original; con variantes uncensored como las oQh la aceptacion puede ser inferior a las cifras de RadixArk.
- Incompatibilidad con MTP: oMLX solo ejecuta un metodo de especulacion a la vez, por lo que hay que desactivar MTP en el objetivo.
- Diferencias entre niveles de cuantizacion no significativas: los resultados de 4, 5, 6 y 8 bits estan dentro del ruido entre ejecuciones, por lo que no debe esperarse una mejora medible al cambiar de nivel.
- Riesgo de alucinacion: el drafter no genera contenido propio, pero las respuestas finales heredan los sesgos y alucinaciones del modelo objetivo.
- Mediciones limitadas: los benchmarks se obtuvieron con una sola ejecucion por configuracion y 3 prompts, por lo que la varianza puede ser alta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exalandru/Qwen4-35B-A3B-Dflash2-MLX-6bit
- Modelo base original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo oQ6h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Modelo objetivo oQ8h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
- Modelo objetivo oQ5h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5h-mtp
- Modelo objetivo oQ4h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Repositorio oMLX: https://github.com/jundot/omlx
