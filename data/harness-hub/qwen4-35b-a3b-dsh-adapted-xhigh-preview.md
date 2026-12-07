# harness-hub/Qwen4-35B-A3B-dsh-adapted-xhigh-preview

## Resumen

Qwen4-35B-A3B-dsh-adapted-xhigh-preview es un adaptador LoRA sobre el modelo base Qwen/Qwen4-35B-A3B, desarrollado por harness-hub y entrenado mediante aprendizaje por refuerzo con TRL (concretamente GRPO asincrono, segun las etiquetas del repositorio) para funcionar como el modelo subyacente de DeepSeek Harness (`dsh`) en un esfuerzo de razonamiento `xhigh`. Se trata de una version preliminar (preview) publicada el 7 de diciembre de 2026 bajo licencia Apache 2.0, distribuida como pesos PEFT en formato safetensors.

El objetivo del adaptador es reducir el coste computacional en tareas de agentes: bajo `dsh` con esfuerzo `xhigh`, genera aproximadamente un 41 % menos de tokens de salida en SWE-bench Pro y un 44 % menos en Terminal-Bench 2.1, sin una degradacion estadisticamente significativa en la precision segun los intervalos de confianza publicados. Esto lo hace relevante para despliegues de agentes de codificacion donde el coste por token y la latencia importan, aunque con la advertencia de que el modelo base a esfuerzo `low` o `high` puede ser una alternativa mas sencilla.

El modelo hereda la arquitectura y el tamano del base Qwen4-35B-A3B (35 000 millones de parametros totales, con parametros activos tipo MoE, aunque el numero exacto de activos no se detalla en la informacion disponible), y esta pensado especificamente para su uso con el harness `dsh` en modo de razonamiento extendido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 35 000 millones (modelo base); el adaptador LoRA anade un numero no disponible de parametros |
| Parametros activos | no disponible (modelo base tipo A3B, valor exacto no confirmado en la informacion) |
| Longitud de contexto | 262 144 tokens (256k) en la evaluacion |
| Tipos de cuantizacion | no disponible (el adaptador se sirve como LoRA en runtime; el base admite las cuantizaciones de vLLM) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); el base en safetensors |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35 000 millones de parametros totales. El adaptador en si es un LoRA de rango maximo 32 (segun el comando de servicio con `--max-lora-rank 32`) entrenado con TRL mediante GRPO asincrono (`async-grpo`), una variante de aprendizaje por refuerzo con preferencias que optimiza recompensas en entornos de agente. El entrenamiento busca que el modelo complete tareas de agente con menos pasos y menos tokens de salida bajo el harness DeepSeek Harness en esfuerzo `xhigh`.

La innovacion principal no esta en la arquitectura sino en el objetivo de eficiencia: reducir el trabajo por tarea resuelta. Segun la model card, en las tareas que ambos modelos resuelven, el adaptador reduce las llamadas a herramientas de 87,6 a 70,1 (0,77x) en SWE-bench Pro y de 39,3 a 29,5 (0,75x) en Terminal-Bench 2.1, y los tokens de salida de 65,3k a 42,0k (0,59x) y de 51,3k a 30,0k (0,56x) respectivamente. No se detalla la composicion del dataset de entrenamiento ni el numero de tokens utilizados.

## Capacidades

- Generacion de texto y razonamiento extendido en modo thinking (esfuerzo `xhigh`).
- Ejecucion de tareas de agente multi-paso con uso de herramientas (tool calling) bajo el harness `dsh`.
- Resolucion de problemas de ingenieria de software (SWE-bench Pro) y tareas de terminal (Terminal-Bench 2.1).
- Integracion con parsers de tool calling `qwen3_xml` y de razonamiento `qwen3` en vLLM.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Agentes de codificacion autonomos: el adaptador permite que un agente basado en `dsh` resuelva issues de repositorios reales con menos llamadas a herramientas y menos tokens, reduciendo el coste por tarea en pipelines de integracion continua.
- Automatizacion de tareas de terminal: adecuado para agentes que ejecutan comandos, inspeccionan sistemas y corrigen errores en entornos sandbox, gracias a su entrenamiento especifico en Terminal-Bench 2.1.
- Reduccion de coste en produccion de agentes: al generar entre un 41 % y un 44 % menos de tokens de salida en las tareas evaluadas, disminuye el gasto en inferencia en despliegues con vLLM y LoRA en runtime.
- Evaluacion comparativa de harnesses: util como referencia para medir el impacto de un adaptador RL frente al modelo base en el mismo harness y configuracion.
- Investigacion en RL para agentes: sirve como ejemplo reproducible de entrenamiento GRPO asincrono con TRL sobre un modelo MoE de 35B para tareas de agente.
- Despliegue con contexto largo: con 256k tokens de contexto, puede gestionar conversaciones o sesiones de agente prolongadas que acumulan historial de herramientas y razonamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card (dsh 0.2.2-rc.1, esfuerzo `xhigh`, temperatura 1.0, contexto 256k, hasta 64k tokens de salida por llamada, 100 pasos, 3 ejecuciones por tarea, intervalos de confianza al 95 %):

| Benchmark | Qwen4-35B-A3B | Adaptador | Diferencia (puntos) [IC 95 %] |
|---|---|---|---|
| SWE-bench Pro (hard 51), avg@3 | 76,7 % | 76,0 % | −0,7 [−11,3, +10,0] |
| SWE-bench Pro (hard 51), pass@3 | 92,0 % | 86,0 % | −6,0 [−14,0, +2,0] |
| Terminal-Bench 2.1, avg@3 | 74,3 % | 67,8 % | −6,5 [−16,1, +2,7] |
| Terminal-Bench 2.1, pass@3 | 88,5 % | 82,4 % | −6,1 [−13,8, +1,5] |

Trabajo por tarea resuelta (base → adaptador):

| Metrica | SWE-bench Pro | Terminal-Bench 2.1 |
|---|---|---|
| Tareas que ambos resuelven | 42 | 68 |
| Llamadas a herramientas | 87,6 → 70,1 (0,77x) | 39,3 → 29,5 (0,75x) |
| Tokens de salida | 65,3k → 42,0k (0,59x) | 51,3k → 30,0k (0,56x) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica para el adaptador; el modelo base de 35B en precision completa requiere del orden de 70 GB o mas, y en cuantizacion de 4 bits aproximadamente 20-25 GB (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: no disponibles en la informacion; por tamano del base, se esperan A100 80 GB, H100 o configuraciones multi-GPU para precision completa.
- Compatibilidad con GPU de consumo: no confirmada; un modelo de 35B en 4 bits podria caber en GPUs de 24 GB, pero no hay datos publicados.
- Despliegue: vLLM 0.34.1rc1.dev212 con `--enable-lora --max-lora-rank 32`, parsers `qwen3_xml` y `qwen3`, y `--max-model-len 262144`. Otras opciones (llama.cpp, Ollama, TGI) no estan documentadas para este adaptador.
- Latencia y throughput: no disponibles; la model card solo reporta reduccion de tokens y llamadas, no tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B (MoE) | 256k | Apache 2.0 | Sin adaptador; a esfuerzo `low`/`high` puede igualar precision con menos tokens segun la model card |
| Qwen4-35B-A3B-dsh-adapted-xhigh-preview | 35B + LoRA | 256k | Apache 2.0 | Menos tokens y llamadas bajo `dsh` a `xhigh`, con precision similar dentro del ruido |
| Alternativas de otros adaptadores de harness | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

## Limitaciones y advertencias

- Es una version preview; el autor advierte que el modelo base a esfuerzo `low` o `high` puede ser mejor opcion si solo se busca reducir tokens.
- Solo se ha evaluado a esfuerzo `xhigh`; otros niveles de esfuerzo no fueron evaluados.
- Las diferencias de precision no son estadisticamente significativas, pero los intervalos son amplios y no equivalen a "igual rendimiento".
- La model card contiene avisos TODO sobre licencia del modelo base, datos de entrenamiento y verificaciones de contaminacion no completadas.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue.
- Restricciones de licencia: Apache 2.0, pero se debe verificar la licencia del modelo base Qwen4-35B-A3B para uso comercial.
- El despliegue requiere una version nightly concreta de vLLM y ajustes de tokenizer/chat template que la propia model card deja pendientes de documentar.

## Enlaces

- Hugging Face: https://huggingface.co/harness-hub/Qwen4-35B-A3B-dsh-adapted-xhigh-preview
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- DeepSeek Harness (npm): https://www.npmjs.com/package/@deepseek-ai/dsh
- Dataset Terminal-Bench 2.1: https://huggingface.co/datasets/harborframework/terminal-bench-2.1
