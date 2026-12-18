# avran-ai/Qwen4-35B-A3B-abliterated-DFlash2

## Resumen

Qwen4-35B-A3B-abliterated-DFlash2 es un modelo borrador (drafter) de decodificacion especulativa DFlash2, publicado por avran-ai y entrenado sobre trayectorias on-policy del modelo objetivo huihui-ai/Huihui-Qwen4-35B-A3B-abliterated. No es un modelo generativo autonomo: su funcion es acelerar la inferencia del modelo objetivo reutilizando sus embeddings, LM head, tokenizador y plantilla de chat.

El checkpoint tiene 395.158.784 parametros (aproximadamente 0,4B), lo que lo situa en la categoria de drafters ligeros que se ejecutan junto a un modelo MoE de 35B con 3B activos. Se distribuye en tres formatos: GGUF Q4_K_M (240 MB), GGUF BF16 (801 MB) y safetensors BF16 (790 MB), bajo licencia Apache 2.0.

Su relevancia es practica: segun las mediciones del autor en una AMD Radeon 8060S (Strix Halo), el drafter mejora el throughput de decodificacion entre un 7% y un 36% frente a los drafters stock de incoai y RadixArk, manteniendo identidad byte a byte con la decodificacion greedy del modelo objetivo en 108 de 108 pruebas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 drafter (5 capas, atencion causal, ventana deslizante de 2.048 tokens, estados ocultos `hc_mixed` de las capas [19, 23, 27, 31, 35] del objetivo) |
| Parametros totales | 395.158.784 (aproximadamente 0,4B) |
| Parametros activos | no disponible (no es MoE; el modelo objetivo si es MoE 35B-A3B) |
| Longitud de contexto | Entrenado en 4k-16k; medido hasta 16.384 tokens; el ejemplo de despliegue usa `--context 65536` |
| Tipos de cuantizacion | Q4_K_M (GGUF), BF16 (GGUF y safetensors); `gufo` acepta Q4_K y Q6_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF (Q4_K_M y BF16) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa DFlash2 con cinco capas y atencion causal sobre una ventana deslizante de 2.048 tokens. No dispone de embeddings ni de LM head propios: reutiliza los del modelo objetivo huihui-ai/Huihui-Qwen4-35B-A3B-abliterated, por lo que ambos checkpoints deben descargarse y desplegarse conjuntamente. La extraccion de caracteristicas se realiza sobre los estados ocultos `hc_mixed` de las capas 19, 23, 27, 31 y 35 del objetivo.

El entrenamiento parte de un warm start con el drafter Apache 2.0 incoai/Qwen4-35B-A3B-DFlash2 (revision c5a9152602aa9af9165e518f1df3aa09688217fe) y utiliza 3.200 secuencias unicas on-policy del modelo Huihui: 1.781 de contexto largo (4k-16k, 55,7%) y 1.419 cortas estratificadas. Se ejecutaron 300 pasos (3 epocas, batch 32, hasta 64 anchors por secuencia) con autocast BF16 y maestros FP32, AdamW con lr de 1,5e-4 a 1,5e-5 en coseno, EMA 0,99, perdida hard-label LK, cross-entropy con selector top-16 y D-PACE con alpha 0,5. Se selecciono el checkpoint EMA-300. La hoja de ruta para v2.0 incluye destilacion soft-KL top-16 del objetivo y mas datos conversacionales multi-turno con modo thinking activado.

## Capacidades

- Decodificacion especulativa: propone bloques de tokens que el modelo objetivo verifica, acelerando la generacion sin alterar la salida greedy.
- Identidad con la decodificacion greedy del objetivo: 108 de 108 coincidencias byte a byte en las pruebas del autor.
- Anchura adaptativa de borrador: el controlador de `gufo` propone entre 3,0 y 4,1 tokens por ronda con temperatura 0,6-0,7, top_p 0,8 y thinking desactivado; baja a 2,1-2,9 con temperatura 1,0, top_p 0,95 y thinking activado.
- Compatibilidad con contextos cortos y largos: entrenado en 4k-16k y medido hasta 16.384 tokens.
- Integracion con motores de inferencia: GGUF para `gufo` y safetensors BF16 para SGLang, vLLM, CUDA y ROCm.
- No realiza generacion autonoma, tool calling, razonamiento ni capacidades multilingues por si mismo; hereda el comportamiento del modelo objetivo.

## Casos de uso

- Aceleracion de servidores de inferencia con `gufo`: desplegar el drafter Q4_K_M junto al objetivo Qwen4-35B-A3B-UD-Q4_K_XL-I4R128 con `--speculative dflash2` y `--context 65536` para aumentar el throughput de decodificacion en produccion.
- Asistentes conversacionales de baja latencia: con thinking desactivado y temperatura 0,6-0,7, el drafter alcanza 155,22 tok/s medianos en el suite corto, un 30,39% mas que el drafter incoai, lo que reduce el tiempo hasta el primer token completo en chat multi-turno.
- Procesamiento de documentos largos: en el rango 8k-16k el modelo mantiene 116,77 tok/s medianos (+6,92% frente a incoai), adecuado para resumen y extraccion sobre contratos o informes extensos.
- Despliegue en hardware de consumo o APU: el drafter Q4_K_M ocupa 240 MB y cabe junto al objetivo en una Radeon 8060S con 128 GB de memoria unificada, permitiendo inferencia local de un MoE de 35B con aceleracion especulativa.
- Pipelines de generacion de codigo con salida determinista: la identidad byte a byte en modo greedy garantiza que la aceleracion no introduce variabilidad en tareas de evaluacion o CI/CD.
- Re-cuantizacion y experimentacion: el GGUF BF16 (801 MB) sirve para generar variantes Q4_K o Q6_K y para probar cargadores futuros compatibles con BF16.
- Investigacion sobre decodificacion especulativa: el codigo de entrenamiento (avran-ai/dflash2-trainer) y los datos de entrenamiento documentados permiten reproducir y extender el metodo a otros modelos objetivo.

## Benchmarks y rendimiento

Mediciones del autor con objetivo Huihui Qwen4-35B-A3B-abliterated I4R128 en AMD Radeon 8060S (Strix Halo), drafter Q4_K_M, `GUFO_DFLASH2_BASE_SCALE=0.95`, `GUFO_DFLASH2_ROW_SCALE=0.50`, sesion unica. Baseline: drafters stock incoai/Qwen4-35B-A3B-DFlash2 y RadixArk/Qwen4-35B-A3B-Dflash2.

| Suite / profundidad | v1.0 | incoai | RadixArk | vs incoai | vs RadixArk |
|---|---:|---:|---:|---:|---:|
| Suite corto (50 prompts, 100 req/brazo) | 154,95 | 125,98 | 113,97 | +22,99% | +35,96% |
| Corto, thinking ON (30 req/brazo) | 154,57 | 131,97 | 118,77 | +17,13% | +30,14% |
| Corto, thinking OFF (70 req/brazo) | 155,22 | 119,05 | 110,66 | +30,39% | +40,27% |
| Suite largo 8k-16k agrupado (30 prompts, 60 req/brazo) | 116,77 | 109,21 | 106,90 | +6,92% | +9,24% |
| 8k-12k (30 req/brazo) | 119,62 | 115,54 | 109,71 | +3,53% | +9,03% |
| 12k-16k (30 req/brazo) | 112,31 | 105,91 | 106,67 | +6,04% | +5,28% |

Barrido controlado de 3 rondas alternadas (`speed.py`, tok/s en decodificacion en caliente, media +/- desviacion):

| Profundidad | Sin drafter | v1.0 | incoai | RadixArk | Precision v1.0 | v1.0 vs sin drafter |
|---|---:|---:|---:|---:|---:|---:|
| 512 | 60,53 | 126,29 +/- 0,17 | 122,94 +/- 0,22 | 126,72 +/- 0,07 | 65,53% | 2,09x |
| 4.096 | 58,01 | 114,82 +/- 0,07 | 114,92 +/- 0,17 | 110,45 +/- 0,06 | 57,90% | 1,98x |
| 16.384 | 57,82 | 101,87 +/- 0,14 | 100,19 +/- 0,13 | 97,20 +/- 0,19 | 57,04% | 1,76x |

No se han publicado resultados de benchmarks de calidad del modelo objetivo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; las cifras anteriores miden exclusivamente velocidad de decodificacion especulativa.

## Requisitos de hardware

- VRAM adicional del drafter: 240 MB en Q4_K_M, 801 MB en GGUF BF16 y 790 MB en safetensors BF16, sumados a los requisitos del modelo objetivo de 35B (aproximadamente 20-22 GB en Q4_K_M).
- GPU recomendadas: el autor midio en AMD Radeon 8060S (Strix Halo, gfx1151, ROCm 10.1) con objetivo I4R128. Para el objetivo completo se recomienda GPU con 24 GB o mas de VRAM (RTX 4090, A100 40/80 GB, H100); el drafter en si cabe en cualquier GPU consumer.
- Cabe en GPU consumer: si, el drafter Q4_K_M (240 MB) cabe en cualquier GPU; el conjunto objetivo mas drafter requiere al menos 24 GB en cuantizacion Q4_K_M o memoria unificada de 32 GB o mas en APU.
- Opciones de despliegue: `gufo serve llm --speculative dflash2` con GGUF; safetensors BF16 para SGLang, vLLM, CUDA y ROCm.
- Latencia y throughput: 154,95 tok/s medianos en suite corto y 116,77 tok/s en 8k-16k segun las mediciones del autor en Radeon 8060S. No se han medido throughput en CUDA, SGLang ni vLLM.
- Variables de entorno recomendadas: `GUFO_DFLASH2_BASE_SCALE=0.95` y `GUFO_DFLASH2_ROW_SCALE=0.50`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (suite corto) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| avran-ai/Qwen4-35B-A3B-abliterated-DFlash2 (este) | 0,4B | 4k-16k entrenado; 65k en ejemplo | 154,95 tok/s | Apache 2.0 | GGUF Q4_K_M/BF16, safetensors |
| incoai/Qwen4-35B-A3B-DFlash2 | no disponible | no disponible | 125,98 tok/s | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | 113,97 tok/s | no disponible | Hugging Face |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated (objetivo) | 35B totales, 3B activos | no disponible | no aplica (sin drafter: 60,53 tok/s a 512) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Requiere el modelo objetivo huihui-ai/Huihui-Qwen4-35B-A3B-abliterated: no funciona de forma autonoma y no aporta embeddings, LM head, tokenizador ni plantilla de chat propios.
- Rendimiento no medido en CUDA, SGLang ni vLLM: todas las cifras provienen de `gufo` sobre ROCm en una Radeon 8060S.
- Contexto medido solo hasta 16.384 tokens; por encima de ese rango el comportamiento no esta validado, aunque la ventana deslizante de DFlash2 es de 2.048 tokens.
- En el suite largo `heldout_long_30`, los cuatro drafters probados coincidieron en 27 de 30 hashes greedy; v1.0 coincidio con incoai y RadixArk en 28 de 30 cada uno, y ese suite no incluyo brazo sin drafter.
- Calibracion de muestreo: con temperatura 1,0, top_p 0,95 y thinking activado la anchura adaptativa cae a 2,1-2,9 tokens por ronda, reduciendo la aceleracion en prosa de alta entropia.
- El modelo objetivo es una version "abliterated", lo que implica la eliminacion de mecanismos de rechazo; no se han publicado evaluaciones de seguridad ni de sesgos para este checkpoint.
- La model card no documenta idiomas soportados ni evaluaciones de calidad (MMLU, HumanEval, GSM8K) del objetivo.
- Licencia Apache 2.0 permite uso comercial, pero el uso del modelo objetivo abliterated requiere evaluacion propia de riesgos antes de desplegarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/avran-ai/Qwen4-35B-A3B-abliterated-DFlash2
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Codigo de entrenamiento: https://github.com/avran-ai/dflash2-trainer
- Drafter stock incoai: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Drafter stock RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
