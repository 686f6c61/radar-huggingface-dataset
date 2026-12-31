# gzmo/Dory2.0-4B-Wave14-DAPO-GGUF

## Resumen

Dory2.0-4B-Wave14-DAPO-GGUF es una cuantización GGUF del modelo NVIDIA Nemotron-Labs Dory2.0-4B, una arquitectura de transformer recurrente en bucle ("looped transformer" o nGPT) de 4.116.202.816 parámetros totales. El modelo ha sido ajustado por el usuario gzmo mediante DAPO (Decoupled Clip and Dynamic Sampling Policy Optimization) puro on-policy con RLVR (Reinforcement Learning with Verifiable Rewards), sin fases de SFT off-policy, y empaquetado en un único archivo GGUF de 3,66 GiB con receta de cuantización propia "RecQ8-IOQ5".

El problema que resuelve es permitir ejecución de un modelo de 4B parámetros con razonamiento multi-paso y capacidades de código y matemáticas en hardware de borde (edge AI), gracias a la decodificación especulativa recursiva auto-especulativa sin pesos adicionales: los bucles L=1 del mismo modelo actúan como draft para la inferencia en L=4. El ajuste Wave-14 DAPO está orientado a preservar la variedad recurrente del modelo base y evitar la degradación observada con SFT off-policy.

Su relevancia actual radica en que demuestra mejoras de precisión sobre el modelo base en una huella de memoria muy reducida (3,66 GiB) junto con métricas energéticas medidas con NVML, lo que resulta útil para despliegues en dispositivos con restricciones de VRAM y de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente en bucle (looped transformer / nGPT), 52 bloques con 24 recurrentes, bucle L configurable (por defecto L=4 en la cabecera GGUF, `max_loops=4`) |
| Parametros totales | 4.116.202.816 (~4,12 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Configurada a 4096 tokens (interactivo) y 8192 tokens (batcheado). La máxima soportada por la arquitectura no está especificada en la información disponible |
| Tipos de cuantizacion | Receta propietaria "RecQ8-IOQ5" (pesos recurrentes en Q8, resto en Q5); fichero GGUF verificado de 3,66 GiB |
| Idiomas soportados | Inglés (en) |
| Licencia | nvidia-open-model-license (licencia Open Model de NVIDIA) |
| Formato de pesos | GGUF (llama.cpp, librería gguf) |

## Arquitectura y entrenamiento

El modelo base es nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, un transformer recurrente en bucle inspirado en nGPT que repite bloques por varios ciclos (L=4 por defecto). La variante Wave-14 DAPO ha sido entrenada por gzmo con DAPO puro on-policy y RLVR, sin SFT off-policy: según la model card, las arquitecturas nGPT con bucles degradan con SFT off-policy (-0,56 pp en GSM8K), por lo que se optó por RL on-policy para preservar la variedad recurrente. El ajuste utiliza el conjunto de datos gzmo/sovereign-edge-nvml-telemetry.

El modelo incorpora decodificación especulativa recursiva auto-especulativa: los bucles L=1 de los mismos pesos de 3,66 GiB actúan como draft de los bucles L=4, sin VRAM extra de pesos. La única sobrecarga de memoria es una segunda caché KV del draft L=1 junto a la caché del objetivo en modo `last_loop` (aproximadamente 2× una caché de un bucle frente a 1× sin auto-especulación). El modo de caché KV `dory2.recurrent_kv_cache_mode=str:last_loop` reduce la huella de la caché del objetivo a la de un solo bucle.

## Capacidades

- Generación de texto en inglés conversacional con plantilla Jinja.
- Razonamiento multi-paso en profundidad variable controlada por el número de bucles (L=1 a L=4, con `max_loops=4`).
- Generación de código y evaluación de código (HumanEval, MBPP, LiveCodeBench v5/v6, BigCodeBench-Hard según la model card).
- Matemáticas y razonamiento cuantitativo (GSM8K, MATH-500, AIME 24/25).
- Function calling / tool calling evaluado con BFCL (370/400 correctos en la suite reportada).
- Modo de razonamiento controlable mediante presupuesto (`--reasoning-budget 0` desactiva el think en llama.cpp).
- Decodificación especulativa auto-especulativa integrada (draft en L=1, objetivo en L=4).
- Compatibilidad con llama.cpp (rama llama.cpp-dory2, commit cd7b4c9) y servidor llama-server para despliegue en modo interactivo y batcheado.
- Sin capacidades multimodales (visión, audio) declaradas.

## Casos de uso

- Inferencia en dispositivo de borde (edge AI): el modelo cabe en 3,66 GiB con cuantización RecQ8-IOQ5, por lo que puede ejecutarse en GPUs de consumo con 6-8 GiB de VRAM (RTX 3060/4060, RTX 4070) mediante llama.cpp. Adecuado para asistentes locales que deben funcionar sin conexión y con bajo consumo energético.
- Generación de código en producción: permite integrar llama-server con `--jinja` y function calling (BFCL 370/400) en pipelines de CI/CD que requieran generación de parches o tests sin enviar código a un servicio externo.
- Resolución de problemas matemáticos con verificación: sobre GSM8K reporta 1.245/1.319 aciertos (L=4, self-spec) y 49,24% en MATH-500 L4–L5; adecuado para ejercicios académicos con respuesta comprobable.
- Evaluación de agentes multi-paso: la decodificación especulativa L=1 → L=4 con `--spec-draft-n-max 6` reduce el coste por intento en ~21,2% (interactivo) y ~2× (batcheado) frente al L=4 base, útil en entornos donde cada intento de agente se repite muchas veces.
- Servidores de bajo presupuesto para pruebas de modelos: 1.580 descargas y compatibilidad con endpoints de Hugging Face permiten levantar demos rápidas con llama.cpp y comparar variantes Wave-14 DAPO frente a Phase-2 OPD en la misma huella.
- Experimentación en IA de consumo energético: el modelo está entrenado con datos de telemetría NVML y reporta métricas de julios por intento y correctos por kilojulio, lo que lo hace útil para estudios comparativos de eficiencia energética de inferencia.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (model-index y model card):

| Suite | Wave-14 DAPO (`3,66 GiB`, L=4 self-spec) |
|---|---|
| ext-bench combinado (HumanEval + MBPP + BFCL + GSM8K, n=2140) | 91,07% (1.949/2.140) |
| HumanEval | 143/164 |
| MBPP | 191/257 |
| BFCL | 370/400 |
| GSM8K | 1.245/1.319 |
| MATH-500 L4–L5 (262) | 49,24% (129) |
| AIME 24/25 (60) | 21,67% (13) |
| LiveCodeBench v5/v6 (342) | 35,96% (123) |

Notas del autor: el resultado declarado es "no verificado" (`verified: false`). Frente al hermano Wave-3DELLA L=4 (1.946/2.140 = 90,93%), la diferencia es de +0,14 pp con p=0,711, es decir, no significativa. La mejora L=2 → L=4 (paired) es de 89,02% a 91,07% (+2,06 pp, McNemar p=4,61e-5). El modelo hermano Phase-2 Tier-2 OPD obtiene 53,82% en MATH-500 L4–L5, 6,67% en AIME 24/25 y 34,80% en LiveCodeBench, con menor consumo energético medio (692,9 J en MATH-500 frente a los datos Wave-14 reportados).

Los benchmarks completos para BigCodeBench-Hard quedan truncados en la información disponible y no se reproducen.

## Requisitos de hardware

- VRAM estimada: 3,66 GiB de pesos en GGUF RecQ8-IOQ5, más caché KV. Con `dory2.recurrent_kv_cache_mode=str:last_loop` la caché del objetivo ocupa lo de un bucle; la auto-especulación añade una caché KV de draft L=1 (aproximadamente 2× una caché de un bucle frente a 1× sin especulación). La VRAM real depende de `-c` (contexto) y del número de slots `-np`.
- GPUs recomendadas: tarjetas consumer con 6-8 GiB de VRAM (RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4070), o GPUs de datacenter (A10, L4, A100, H100) para despliegue con más concurrencia. La model card no fija una GPU concreta: recomienda `-ngl 999` (offload completo).
- Cabe en consumer GPU: sí, en GPUs con al menos 6–8 GiB de VRAM siempre que se use contexto moderado (4096) y un slot. Con `-c 8192 -np 4` la caché KV crece y se recomienda empezar por 12 GB.
- Opciones de despliegue: llama.cpp (rama llama.cpp-dory2, commit cd7b4c9) y llama-server; no se documentan recetas para vLLM, TGI ni Ollama en la información disponible, aunque el formato GGUF permite su integración con llama.cpp.
- Latencia y throughput: no hay tok/s publicados en la información disponible. La model card contiene referencias energéticas: 692,9 J por intento promedio en MATH-500 (Phase-2 OPD, L=4 self-spec), 907,4 J en AIME 24/25, 1.795,4 J en LiveCodeBench; en el hermano Wave-3DELLA L=2 interactivo se reportan 276,99 J/intento y 39/40 correctos (3,520 correctos/kJ), y en batcheado 177,54 J/intento (1,98× frente a L=4 base, 5,492 correctos/kJ).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory2.0-4B-Wave14-DAPO (este) | ~4,12 B | 4.096–8.192 (la máxima no está especificada) | ext-bench 91,07%; AIME 21,67%; LCB 35,96% | NVIDIA Open Model License | Hugging Face (GGUF) |
| Dory2.0-4B-Wave3DELLA-RecQ8-IOQ5 | ~4,12 B | Igual que el base | ext-bench 90,93% (1.946/2.140); MATH-500 40,46% | NVIDIA Open Model License | Hugging Face (GGUF) |
| Dory2.0-4B-Phase2Tier2OPD-RecQ8-IOQ5 | ~4,12 B | Igual que el base | MATH-500 53,82%; AIME 6,67%; LCB 34,80% | NVIDIA Open Model License | Hugging Face (GGUF) |
| Base nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | ~4,12 B | No disponible | no disponible | NVIDIA Open Model License | Hugging Face |

Las variantes comparadas comparten arquitectura y tamaño; difieren en el método de ajuste (Wave-14 DAPO, Wave-3DELLA, Phase-2 OPD) y en el reparto de fortalezas (Wave-14 destaca en código y AIME, Phase-2 en MATH-500 y eficiencia energética).

## Limitaciones y advertencias

- Sesgos conocidos: el modelo solo ha sido entrenado y evaluado en inglés (`language: en`), por lo que no hay garantía de comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinación: es un modelo de 4B parámetros conRL on-policy y sin SFT conversacional documentado; en preguntas abiertas o factuales puede generar respuestas plausibles pero incorrectas. Los benchmarks de código y matemáticas usan verificación automática, no evaluación de fidelidad factual.
- Contexto limitado: 4.096 tokens en configuración interactiva y 8.192 en batcheado; los contextos más largos no están documentados.
- Uso comercial: la licencia es nvidia-open-model-license. Es necesario leer los términos en el enlace oficial antes de un despliegue comercial; no se garantiza compatibilidad con usos derivados sin revisar las cláusulas de la licencia de NVIDIA.
- Autoevaluación no verificada: el resultado 91,07% tiene `verified: false`; las diferencias frente a Wave-3DELLA (+0,14 pp, p=0,711) no son estadísticamente significativas.
- Dependencia de una rama específica de llama.cpp: la ejecución y las métricas reportadas se obtuvieron con la rama llama.cpp-dory2 (commit cd7b4c9); otras versiones de llama.cpp pueden no reconocer los metadatos `dory2.*` y caer en `per_loop` por defecto, aumentando la huella de la caché KV (~3,5× frente a `last_loop` + draft en el peor caso descrito).
- Los datos NVML del barrido a 40 tareas se midieron sobre el modelo hermano Wave-3DELLA, no sobre Wave-14 DAPO, según reconoce el propio autor.
- Restricción de hardware: no es aconsejable usarlo como servidor de alta concurrencia con contextos muy largos sin evaluar la VRAM real, ya que la auto-especulación añade una segunda caché KV de draft.

## Enlaces

- Hugging Face: https://huggingface.co/gzmo/Dory2.0-4B-Wave14-DAPO-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Dataset: https://huggingface.co/datasets/gzmo/sovereign-edge-nvml-telemetry
- Space demostrativo (Pareto Space): https://huggingface.co/spaces/gzmo/sovereign-edge-pareto-showcase
- Web del autor: https://gzmo.at
- Selección de VRAM/GPU: https://gzmo.at/#foundry
- Ko-fi del autor: https://ko-fi.com/gzmo_ai
