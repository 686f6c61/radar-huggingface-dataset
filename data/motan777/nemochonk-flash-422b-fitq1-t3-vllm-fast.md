# motan777/NemoChonk-Flash-422B-FITQ1-t3-vllm-fast

## Resumen
Repositorio de receta de ejecución (runtime recipe) publicado por `motan777` para el checkpoint cuantizado FITQ 1.0 `t3` (3,0 bits por peso) del modelo NemoChonk Flash 422B, un modelo de mezcla de expertos (MoE) de 422B parámetros totales y 24B activos en su variante abliterada. **No contiene pesos**: incluye el parche de código fuente de vLLM, el script de arranque, los ajustes de runtime, el constructor de la extensión nativa CUDA, benchmarks y registros de calidad usados en un nodo concreto (`mz32`).

El objetivo declarado es acelerar la inferencia del checkpoint FITQ1 `t3` sobre NVIDIA CMP 170HX 80 GiB (`sm_80`), tarjetas sin P2P útil, mediante un fork de vLLM que incorpora rutas GEMV MXFP8, overlap de all-reduce en memoria de host, recalibración de expertos enrutados y decodificación especulativa MTP con `prompt_lookup`. La configuración medida alcanza 262.144 tokens de contexto con KV cache `fp8_ds_mla` y offload de CPU de 16 GiB.

Es relevante para quien trabaje con hardware HPC antiguo o de minado (CMP 170HX, `sm_80`) y necesite servir un MoE de 422B cuantizado a 3 bits: el repositorio documenta un camino reproducible (parche + build de extensión) y cifras de 134,48 tok/s de decode en media en cuatro prompts, aunque advierte explícitamente de que se trata de una receta no portable, sin lockfile de Python y sin `.so` precompilado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio describe un MoE con expertos enrutados y mecanismo MTP, no la arquitectura completa; el fork base se denomina Mistral5-vLLM) |
| Parametros totales | 422B |
| Parametros activos | 24B (según el identificador del checkpoint de origen, A24B) |
| Longitud de contexto | 262.144 tokens en la configuración probada (`--max-model-len 262144`) |
| Tipos de cuantizacion | FITQ 1.0 `t3` a 3,0 bpw; KV cache en `fp8_ds_mla`; NVFP4 para el draft LM head; rutas MXFP8 GEMV; `per_row` sparse-indexer top-k |
| Idiomas soportados | no disponibles formalmente; los benchmarks incluyen prompts en japonés, inglés, código y JSON |
| Licencia | `other` / `see-readme-license-and-notices` (el repositorio no incluye el texto de la licencia) |
| Formato de pesos | el repositorio no incluye pesos: layout `ml5_fitq_v1` con `fitq_t3/manifest.json`, ficheros `layer_*.bin` y safetensors BF16 en el checkpoint de origen |
| Tipo de contenido | receta de ejecución: patch (`vllm-fast-7d3fb96.patch`, 92 ficheros, 7.055 inserciones), fuentes CUDA `fitq_csrc/`, `serve.sh`, unidad systemd, `bench.py` y `quality/` |
| Hardware de referencia | 2× NVIDIA CMP 170HX 80 GiB (`sm_80`), tensor parallel = 2, sin P2P utilizable |
| Version de runtime | vLLM fork `vllm-fast` commit `7d3fb96`, sobre base `ninjas28/Mistral5-vLLM-CMP170HX` commit `16916ca` |

## Arquitectura y entrenamiento
El repositorio no documenta el entrenamiento del modelo base: no hay número de tokens, composición del dataset ni información sobre RLHF/DPO. Lo que sí describe es la arquitectura de inferencia que explota: un MoE con expertos enrutados (routed experts) cuantizado en formato FITQ 1.0 `t3`, es decir, 3,0 bpw con un formato propio de pesos (`ml5_fitq_v1`) distinto del layout FITQ2 (`fitq_manifest.json` + safetensors particionados). El checkpoint de origen es la variante `Preview-abliterated` publicada por `Modcall`, lo que implica un ajuste de supresión de rechazos sobre el modelo base.

Las innovaciones técnicas destacables de la receta son de runtime y no de modelo: portado de los expertos enrutados FITQ1 `t3` al fork `sm_80`; all-reduce en BF16 mediante memoria de host compartida para tarjetas sin acceso peer-to-peer (incluida la gestión del tamaño de copia en joint-MoE); rutas GEMV MXFP8 con ajuste para lotes pequeños; stream lateral y solapamiento de los expertos enrutados con el resto del cálculo; solapamiento de prefill y all-reduce con DBO (que mejora sobre todo el prefill, no el decode); host head gather (reportado con un 3 % más de pasos de decode por segundo); decodificación especulativa con Multi-Token Prediction `k=2`, draft LM head cuantizado en NVFP4 y reducción local de argmax; y, por último, `prompt_lookup` sobre MTP para peticiones que repiten su propio texto. Además, la extensión nativa CUDA debe compilarse localmente con `scripts/patch_fitq_csrc_relu2.py`, que aplica un parche idempotente de ReLU² y ancho variable de MoE antes de generar `_fitq_C.so` para arquitectura 8.0.

## Capacidades
- Generación de texto en proceso de solo texto (`--language-model-only`): la configuración medida no activa otras modalidades.
- Razonamiento y generación de código cubiertos por el harness de benchmarks, con prompts específicos de código y de salida JSON estructurada.
- Multilingüismo parcial verificado en la práctica: los benchmarks incluyen un prompt en japonés además de inglés.
- Decodificación especulativa MTP con `k=2` y `prompt_lookup`, orientada a cargas con prefijos o texto repetido.
- Atención con contexto largo (262.144 tokens) mediante KV cache `fp8_ds_mla` con offload de CPU.
- Ejecución en tensor parallel = 2 sobre GPUs sin P2P.
- Soporte de tool calling, function calling, agentes y modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso
- Servir un MoE de 422B en hardware `sm_80` de gama HPC antigua: el repositorio nace exactamente de este escenario, con dos CMP 170HX de 80 GiB y tensor parallel = 2, y documenta el parche y el build de la extensión necesarios para que los expertos FITQ1 `t3` funcionen en esas tarjetas.
- Procedimientos largos con contexto extenso (hasta 262.144 tokens): la combinación de KV `fp8_ds_mla` con 3,15 GB en GPU y 16 GiB de offload en CPU permite mantener conversaciones o documentos muy largos en dos tarjetas de 80 GiB, algo relevante para análisis de repositorios o expedientes extensos.
- Generación de código y de JSON en pipelines automatizados: los benchmarks con prompts de código (133,22 tok/s) y JSON (162,16 tok/s) son las cargas con mejor rendimiento, lo que encaja con tareas de salida estructurada repetitiva donde la decodificación especulativa rinde mejor.
- Inferencia batch de bajo paralelismo: la configuración usa `--max-num-seqs 8` y `--max-num-batched-tokens 2048`, un perfil adecuado para servicios de pocas peticiones concurrentes con requisitos fuertes de contexto.
- Reproducción de una receta de optimización: el parche, `bench.py`, `bench.jsonl` y la unidad systemd permiten reconstruir el entorno y comparar tiempos de decode/prefill con una línea base histórica (de 75,85 a 134,48 tok/s medios, aunque con cambios acumulados).
- Evaluación de calidad del checkpoint cuantizado antes de desplegarlo: el directorio `quality/` incluye un harness de GSM8K y dos ficheros de resultados históricos para comprobar la degradación introducida por la cuantización a 3,0 bpw.
- Despliegue en contenedores o nodos gestionados por systemd en hosts concretos: la unidad `nemochonk-flash.service` y `systemd-tune.conf` sirven de referencia para el arranque persistente, siempre reeditando rutas y flags específicos de cada máquina.

## Benchmarks y rendimiento
Resultados end-to-end de la ejecución etiquetada `current-20261227` (mediana de tres semillas por prompt):

| Prompt | Decode tok/s | Decode steps/s | Tokens/step |
|---|---:|---:|---:|
| Japonés | 119,79 | 69,68 | 1,72 |
| Inglés | 122,75 | 68,96 | 1,79 |
| Código | 133,22 | 68,89 | 1,94 |
| JSON | 162,16 | 69,17 | 2,34 |
| Media | 134,48 | no disponible | no disponible |

| Prefill tokens | Prefill tok/s |
|---:|---:|
| 6.418 | 2.647 |
| 22.815 | 2.655 |

Referencia histórica: el registro previo `abl-256k` del 24 de diciembre de 2026 dio una media de 133,65 tok/s y prefill de 2.590 / 2.674 tok/s. No se publican resultados de MMLU, HumanEval ni otras pruebas académicas en la información disponible; solo se menciona que existe un harness de GSM8K con dos ficheros de resultados sin datos en la ficha.

## Requisitos de hardware
- VRAM: 2× NVIDIA CMP 170HX de 80 GiB en la configuración probada, con `--max-model-len 262144`. El KV cache consume 3,15 GB en GPU con offload nativo de 16 GiB en CPU. No se reporta el reparto de VRAM por pesos ni un cálculo para otras cuantizaciones.
- Sustitución de all-reduce: las tarjetas CMP 170HX no tienen P2P útil, por lo que la receta usa rutas de host all-reduce y host head gather.
- Compilación local obligatoria: hay que construir `_fitq_C.so` con CUDA para `--arch 8.0`; no se incluye binario precompilado.
- Compatibilidad: la receta está fijada a `sm_80`; no hay datos para Ampere consumer, Ada, Hopper ni Blackwell.
- Opciones de despliegue: el fork de vLLM `vllm-fast` (commit `7d3fb96`) es la única ruta documentada. No se mencionan llama.cpp, Ollama, TGI ni otros servidores; tampoco hay lockfile de dependencias de Python, solo "las dependencias documentadas por el fork base".
- Latencia y throughput: decode medio de 134,48 tok/s (~69 pasos/s con 1,72–2,34 tokens por paso) y prefill de 2.647–2.655 tok/s en prompts de 6.418 y 22.815 tokens.
- Batching: `--max-num-seqs 8`, `--max-num-batched-tokens 2048`; prefill DBO con umbral 1.024 y decode con umbral 1.000.000.

## Comparativa con modelos similares
No se dispone de datos comparativos publicados en la información proporcionada para establecer una tabla frente a alternativas equivalentes. Los únicos puntos de referencia explícitos son el propio checkpoint de origen (`Modcall/NemoChonk-Flash-422B-A24B-Preview-abliterated-FITQ-t3`) y la receta original de FITQ (`ToyBox456/vllm-ml5-fitq`), cuya configuración no se detalla.

| Elemento | Este repositorio | Checkpoint de origen | Receta original FITQ |
|---|---|---|---|
| Contenido | Parche, scripts y logs (sin pesos) | Pesos FITQ 1.0 `t3` (3,0 bpw) | Receta vLLM ml5-fitq |
| Formato | `vllm-fast` + `_fitq_C.so` | `ml5_fitq_v1` (`layer_*.bin` + BF16) | no disponible |
| Hardware | 2× CMP 170HX 80 GiB | no disponible | no disponible |
| Licencia | `other` (ver readme) | no disponible | no disponible |
| Rendimiento | 134,48 tok/s decode medios | no disponible | no disponible |

## Limitaciones y advertencias
- El repositorio no contiene los pesos del modelo; sin el checkpoint de origen no hay nada que servir.
- Licencia `other` con aviso `see-readme-license-and-notices`: no se incluye el texto legal completo, por lo que el uso comercial dista de estar claro y requiere revisar el README y las condiciones del checkpoint base.
- El checkpoint es una variante "abliterated", lo que implica supresión de rechazos: riesgo elevado de respuestas fuera de política y sesgos no evaluados.
- Riesgo de alucinación no documentado; no hay evaluaciones publicadas de factualidad ni de seguridad.
- No se reportan capacidades multimodales activas: el proceso medido se ejecutó con `--language-model-only`.
- La receta está acoplada a un único nodo: `serve.sh` tiene rutas codificadas, `NF_HOST=100.76.109.103` es la dirección Tailscale de `mz32` y las unidades systemd son referencias, no valores por defecto portables.
- No hay lockfile de Python ni binario precompilado de `_fitq_C.so`: la reproducibilidad depende de reconstruir la extensión con la cadena de herramientas CUDA y PyTorch adecuada.
- Las cifras de rendimiento provienen de una sola ejecución "a ojo" end-to-end, no de un benchmark estadístico completo; el propio autor advierte que la serie histórica de `bench.jsonl` mezcla cambios de modelo, MTP y runtime, por lo que no constituye una ablación controlada por cambio.
- La verificación del parche consistió en reconstruir el árbol de fuentes sin build nuevo ni prueba de runtime adicional.
- La cuantización a 3,0 bpw introduce una degradación de calidad que debería medirse con el harness de GSM8K antes de producción; los resultados existen en `quality/` pero no se detallan en la ficha.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/motan777/NemoChonk-Flash-422B-FITQ1-t3-vllm-fast
- Checkpoint de origen: https://huggingface.co/Modcall/NemoChonk-Flash-422B-A24B-Preview-abliterated-FITQ-t3
- Fork base de vLLM: https://github.com/ninjas28/Mistral5-vLLM-CMP170HX
- Commit base del parche: https://github.com/ninjas28/Mistral5-vLLM-CMP170HX/commit/16916ca8d880553d3fa46e40715654c1b6d2f2c3
- Receta FITQ original: https://github.com/ToyBox456/vllm-ml5-fitq
