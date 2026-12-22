# alexLam03/LFM3-1.7B-DFlash2-MLX-6bit

## Resumen

LFM3-1.7B-DFlash2-MLX-6bit es una conversion no oficial a MLX en cuantizacion de 6 bits del modelo borrador (drafter) LiquidAI/LFM3-1.7B-DFlash2, publicado por el usuario alexLam03. No es un modelo autonomo: se trata de un drafter de decodificacion especulativa que propone bloques de 15 tokens que el modelo objetivo LFM3-1.7B verifica despues, reutilizando los embeddings y la cabeza de salida del objetivo. Su proposito es acelerar la inferencia de LFM3-1.7B en Apple silicon sin alterar las respuestas finales, ya que el modelo objetivo valida cada token.

El modelo base pertenece a la familia LFM3 de Liquid AI, etiquetada con arquitectura qwen3 en los metadatos del repositorio. La conversion aplica cuantizacion afin estandar de MLX (`mx.quantize`) a 6 bits con tamano de grupo 64 sobre las capas lineales y los dos codebooks del selector, manteniendo normas y kernels de convolucion en BF16. El repositorio ocupa 0,3 GB y el build de 6 bits pesa 275 MB, lo que lo situa como el punto de equilibrio recomendado por el autor entre fidelidad y tamano frente a las variantes de 8, 5 y 4 bits.

Su relevancia actual es practica: permite desplegar decodificacion especulativa con LFM3-1.7B en equipos Apple con memoria unificada limitada, aunque el soporte de runtime para usar LFM3 como objetivo de decodificacion especulativa todavia esta llegando (mlx-vlm 0.8.6 no lo soporta aun).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta qwen3 en metadatos); drafter de decodificacion especulativa con selector de codebooks |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; el build de 6 bits pesa 275 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits, group size 64 (afin, sin calibracion); normas y kernels de convolucion en BF16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (licencia "other"); limita el uso comercial a empresas con ingresos anuales de 10 millones de dolares o mas |
| Formato de pesos | safetensors (formato MLX, layout mlx-vlm) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa disenado para acompanar a LFM3-1.7B. En lugar de generar tokens de forma autoregresiva uno a uno, propone bloques de 15 tokens candidatos que el modelo objetivo verifica en un unico forward pass; los tokens aceptados mas uno determinan el rendimiento efectivo (tokens por forward pass del objetivo). El drafter comparte los embeddings y la cabeza de salida del modelo objetivo, por lo que no puede generar respuestas por si mismo: un drafter mas pequeno afecta a la velocidad, no a las respuestas del objetivo.

La conversion a MLX modifica respecto al original (revision `2e5428869729d8afd7824b06d88c531d06593a92`): `model.safetensors` cuantiza las capas lineales y los dos codebooks del selector a 6 bits con group size 64, mantiene normas y kernels base de convolucion en BF16 y renombra los tensores al layout de mlx-vlm; `config.json` se reescribe con los parametros de cuantizacion. Se usa redondeo afin estandar de MLX sin calibracion. RoPE emplea pares adyacentes (`rope_is_neox_style: false`), igual que el original. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto como drafter: propone bloques de 15 tokens candidatos para verificacion por LFM3-1.7B.
- Decodificacion especulativa: acelera la inferencia del modelo objetivo manteniendo sus respuestas (el objetivo valida cada token).
- No es un modelo autonomo: no puede usarse sin LFM3-1.7B como objetivo.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (depende del modelo objetivo).
- Capacidades multilingues: no disponible.
- Capacidades especiales: compatibilidad con `load_drafter` de mlx-vlm 0.8.6 como `DFlash2DraftModel`; el modo "thinking" pertenece al modelo objetivo (etiquetas think).

## Casos de uso

- Aceleracion de inferencia local en Apple silicon: usar el drafter junto a LFM3-1.7B para reducir el numero de forward passes del objetivo por token generado, con 6,39 tokens aceptados por forward pass en GSM8K con thinking activado (frente a 1 sin drafter).
- Despliegue en equipos con memoria unificada reducida: el build de 6 bits (275 MB) permite anadir decodificacion especulativa en Macs donde el build BF16 (678 MB) o el de 8 bits (360 MB) resultarian excesivos.
- Evaluacion de decodificacion especulativa en investigacion: permite reproducir y comparar tasas de aceptacion entre cuantizaciones (8, 6, 5 y 4 bits) con el mismo codigo MLX.
- Integracion en pipelines de generacion de texto con mlx-vlm: `load_drafter` carga el drafter como `DFlash2DraftModel`, util para aplicaciones que ya usan mlx-vlm y quieren anadir especulacion.
- Experimentos de cuantizacion de drafters: el autor documenta la metodologia (24 prompts por columna, hasta 256 tokens nuevos, greedy) para medir el impacto de la cuantizacion en la aceptacion.
- Prototipado en entornos de desarrollo con oMLX: existe una pull request abierta para soportar LFM3 como objetivo de decodificacion especulativa en oMLX, aunque este build no ha sido probado con ella.

## Benchmarks y rendimiento

Tokens producidos por forward pass del objetivo (aceptados + 1); sin drafter es 1. Entre parentesis, variacion frente a BF16. Medido con codigo MLX propio del autor: 24 prompts por columna, hasta 256 tokens nuevos, greedy, objetivo LFM3-1.7B-MLX-8bit. Simula la verificacion de una sola cadena de drafts sobre las respuestas del objetivo; Liquid AI verifica un arbol de tokens, por lo que sus cifras publicadas no son directamente comparables. Con tan pocos prompts, las diferencias del 1-3% deben tratarse como aproximadas.

| Build | Tamano | GSM8K, thinking on | GSM8K, thinking off | IFEval, thinking off |
|---|---:|---:|---:|---:|
| BF16 original | 678 MB | 6,40 | 4,92 | 2,68 |
| 8-bit | 360 MB | 6,42 (+0,3%) | 4,94 (+0,5%) | 2,69 (+0,3%) |
| **6-bit** | 275 MB | 6,39 (-0,2%) | 4,95 (+0,7%) | 2,69 (+0,3%) |
| 5-bit | 233 MB | 6,26 (-2,2%) | 4,92 (+0,0%) | 2,67 (-0,6%) |
| 4-bit | 191 MB | 6,13 (-4,3%) | 4,69 (-4,7%) | 2,63 (-1,9%) |

La velocidad (tokens por segundo en Apple silicon) no se ha medido todavia segun la model card.

## Requisitos de hardware

- VRAM/memoria: el build pesa 275 MB; debe sumarse la memoria del modelo objetivo LFM3-1.7B (no disponible en la informacion proporcionada).
- GPU recomendadas: Apple silicon (MLX); el autor menciona chips Apple M4 como caso de menos computo, para los que Liquid AI ofrece el drafter DSpark como alternativa.
- Cabe en GPU consumer: si, en equipos Apple con memoria unificada; no se dispone de datos para GPU NVIDIA u otras.
- Opciones de despliegue: mlx-vlm 0.8.6 (`load_drafter`, como `DFlash2DraftModel`); oMLX mediante pull request abierta (no probado con este build); vLLM, llama.cpp, Ollama y TGI no son compatibles con este formato MLX.
- Latencia y throughput: no medidos todavia; la model card indica que se actualizara con tokens por segundo en Apple silicon.

## Comparativa con modelos similares

| Modelo | Tamano | Aceptacion GSM8K thinking on | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| LFM3-1.7B-DFlash2-MLX-6bit (este) | 275 MB | 6,39 | LFM Open License v1.0 | MLX, via alexLam03 |
| LFM3-1.7B-DFlash2-MLX-8bit | 360 MB | 6,42 | LFM Open License v1.0 | MLX, via alexLam03 |
| LFM3-1.7B-DFlash2-MLX-4bit | 191 MB | 6,13 | LFM Open License v1.0 | MLX, via alexLam03 |
| LFM3-1.7B-DSpark-MLX-6bit | no disponible | no disponible | LFM Open License v1.0 | MLX, via alexLam03; drafter alternativo para menos computo (M4) |

Frente a DFlash2 en 8 bits, el build de 6 bits reduce el tamano un 24% con una perdida de aceptacion del 0,2% en GSM8K con thinking; frente a 4 bits, gana un 4,3% de aceptacion a costa de 84 MB mas. El DSpark es la alternativa de Liquid AI para dispositivos con menos computo, pero no hay datos de aceptacion en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere LFM3-1.7B como objetivo y no puede generar respuestas por si mismo.
- El soporte de runtime para usar LFM3 como objetivo de decodificacion especulativa esta todavia llegando: mlx-vlm 0.8.6 no lo soporta y la pull request de oMLX no ha sido probada con este build.
- Conversion no oficial, no realizada ni avalada por Liquid AI.
- Licencia LFM Open License v1.0: restringe el uso comercial a empresas con ingresos anuales de 10 millones de dolares o mas.
- Las cifras de aceptacion provienen de 24 prompts por columna con codigo propio del autor y no son comparables con las publicadas por Liquid AI (que verifica un arbol de tokens); diferencias del 1-3% son aproximadas.
- La cuantizacion a 6 bits reduce la aceptacion un 0,2% en GSM8K con thinking frente a BF16; en 4 bits la perdida llega al 4,3%.
- No hay datos de velocidad, contexto, idiomas ni sesgos; el riesgo de alucinacion depende del modelo objetivo, no del drafter.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-6bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2
- Modelo objetivo: https://huggingface.co/LiquidAI/LFM3-1.7B
- Objetivo en MLX 8-bit: https://huggingface.co/LiquidAI/LFM3-1.7B-MLX-8bit
- Build 8-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-8bit
- Build 5-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-5bit
- Build 4-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-4bit
- DSpark 8-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DSpark-MLX-8bit
- DSpark 6-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DSpark-MLX-6bit
- DSpark 4-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DSpark-MLX-4bit
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Pull request de oMLX: https://github.com/jundot/omlx/pull/6872
