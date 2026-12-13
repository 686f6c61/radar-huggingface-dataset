# HerrHruby/LOrE-MidT-9B

## Resumen

LOrE-MidT-9B es un ajuste fino supervisado (SFT) del modelo Qwen3.5-9B desarrollado por HerrHruby, resultado de la fase de midtraining del proyecto LOrE (*Learning to Orchestrate Exploration*). No es un modelo conversacional de propósito general: es un componente especializado que ejecuta razonamiento como rondas de exploración coordinada, desempeñando tres roles distintos (orquestador, ejecutor y redactor de respuesta final) dentro de un harness específico.

El modelo hereda la arquitectura `Qwen3_5ForConditionalGeneration` del base, con 9.409.813.744 parámetros totales y un repositorio de 18,8 GB en safetensors. Incorpora tokens especiales dedicados (`<direction>`, `<summary>`) para estructurar la comunicación entre orquestador y ejecutores, y se entrenó durante 6 épocas sobre el dataset `HerrHruby/LOrE-MidT-Data`.

Su relevancia radica en que sirve como punto de partida para LOrE-RL-9B y, en el despliegue principal, actúa como ejecutor congelado junto a ese modelo como orquestador. La licencia Apache-2.0, heredada del base, facilita su uso comercial, aunque su aplicabilidad está restringida al ecosistema LOrE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con torre de visión heredada, no entrenada) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con transformers y vLLM) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer de ~9,4 mil millones de parámetros con torre de visión que aquí se hereda intacta y no se entrena; el harness de inferencia lo sirve en modo solo texto mediante `--language-model-only`. La innovación principal no reside en la arquitectura sino en el paradigma de entrenamiento: LOrE estructura el razonamiento en rondas donde un orquestador mantiene el contexto acumulado y propone bloques `<direction>` complementarios, mientras ejecutores paralelos investigan cada dirección y devuelven un `<summary>` compacto. Al finalizar, el orquestador redacta una respuesta independiente a partir de los hallazgos acumulados.

El entrenamiento consistió en SFT sobre `HerrHruby/LOrE-MidT-Data` durante 6 épocas, siendo este el checkpoint final. No se menciona RLHF ni DPO en esta fase (el refinamiento por RL corresponde a LOrE-RL-9B). Los tokens `<direction>`, `</direction>`, `<summary>` y `</summary>` se incorporaron como tokens únicos. El checkpoint no incluye cabeza MTP; para decodificación especulativa el harness puede tomar prestado el drafter MTP del modelo base.

## Capacidades

- Razonamiento por exploración coordinada: genera bloques `<direction>` y `<summary>` estructurados para orquestar y resumir líneas de investigación paralelas.
- Triple rol: puede actuar como orquestador, como ejecutor y como redactor de respuesta final.
- Generación de texto y razonamiento multi-paso dentro del harness LOrE.
- Compatibilidad con transformers y vLLM para despliegue.
- Soporte de decodificación especulativa mediante el drafter MTP del modelo base (no incluido en el checkpoint).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible; el razonamiento se articula mediante los bloques de exploración propios de LOrE.

## Casos de uso

- Ejecutor congelado en pipelines LOrE: el caso de uso principal documentado. Se despliega junto a LOrE-RL-9B como orquestador, recibiendo cada `<direction>` y devolviendo un `<summary>` compacto, lo que permite paralelizar la exploración en varias GPU (por ejemplo, 4 GPU para cada modelo con tensor parallelism 4).
- Investigación sobre razonamiento multi-agente: sirve como base reproducible para estudiar cómo la orquestación de exploración afecta a la calidad del razonamiento, al ser el punto de partida del modelo RL de la misma familia.
- Experimentación académica con SFT especializado: útil para comparar el efecto del midtraining frente al refinamiento por RL dentro de la misma arquitectura base.
- Generación de resúmenes estructurados de exploración: el formato `<summary>` puede aprovecharse en sistemas que necesiten condensar hallazgos parciales de múltiples hilos de investigación.
- Base para ajustes posteriores: al ser el checkpoint de partida de LOrE-RL-9B, es el punto natural para quien quiera replicar o extender la fase de RL.
- Evaluación de decodificación especulativa: permite probar el uso del drafter MTP del modelo base sobre un checkpoint sin cabeza MTP propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 9,4 mil millones de parámetros en safetensors, el repo ocupa 18,8 GB, lo que orienta sobre el peso en precisión de 16 bits (los requisitos exactos por cuantización no se documentan).
- GPU recomendadas: el ejemplo oficial del harness usa 8 GPU repartidas en dos grupos de 4 (tensor parallelism 4 para el orquestador y 4 para el ejecutor), lo que sugiere GPUs de datacenter tipo A100/H100 para el despliegue dual completo.
- Cabe en GPU de consumo: no confirmado en la información disponible; un modelo de 9,4B en 16 bits excede los 16 GB de una RTX 4090, por lo que requeriría cuantización, no documentada aquí.
- Opciones de despliegue: transformers y vLLM; el harness oficial está en `IanYHWu/LOrE` (directorio `inference/`), con el script `inference.lore.run_dual`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuración de muestreo indicada es temperatura 1.0 y top-p 1.0.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Etapa | Roles | Licencia |
|---|---|---|---|---|---|
| LOrE-MidT-9B | Qwen3.5-9B | 9,4B | SFT (midtraining) | orquestador, ejecutor, respuesta final | Apache-2.0 |
| LOrE-RL-9B | LOrE-MidT-9B | 9,4B (heredado) | RL | orquestador, respuesta final | no disponible |
| LOrE-MidT-27B | Qwen3.6-27B | no disponible | SFT (midtraining) | orquestador, ejecutor, respuesta final | no disponible |
| LOrE-RL-27B | LOrE-MidT-27B | no disponible | RL | orquestador, respuesta final | no disponible |

La comparación con modelos de propósito general del mismo tamaño (por ejemplo, el propio Qwen3.5-9B) no está documentada en términos de rendimiento; la diferencia clave es que LOrE-MidT-9B está especializado en el protocolo de exploración y no funciona como chat general.

## Limitaciones y advertencias

- No es un modelo de chat general: está diseñado para ejecutarse dentro del harness LOrE con los prompts con los que fue entrenado; su uso fuera de ese contexto degradará los resultados.
- La torre de visión no se entrenó; debe servirse en modo solo texto (`--language-model-only`).
- El bloque `<attribution>` que puede aparecer en la respuesta final corresponde a un experimento obsoleto y debe ignorarse; no afecta al rendimiento.
- No incluye cabeza MTP propia; la decodificación especulativa depende de tomar prestado el drafter del modelo base.
- Sesgos conocidos: no disponibles en la información proporcionada; al heredar el base, es plausible que arrastre sus sesgos, pero no se documenta.
- Riesgo de alucinación: no cuantificado; el paradigma de exploración busca mitigarlo, pero no hay datos publicados.
- Longitud de contexto e idiomas soportados no documentados, lo que limita la planificación de despliegues multilingües o de contexto largo.
- Licencia Apache-2.0 permite uso comercial, pero la utilidad práctica está condicionada al ecosistema LOrE y a su harness.
- Con solo 120 descargas y 0 likes, la comunidad de validación es muy reducida; conviene tratar los resultados como preliminares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HerrHruby/LOrE-MidT-9B
- Paper: https://arxiv.org/pdf/2612.13552
- Repositorio de código e inferencia: https://github.com/IanYHWu/LOrE
- Dataset de midtraining: https://huggingface.co/datasets/HerrHruby/LOrE-MidT-Data
- Dataset de problemas RL: https://huggingface.co/datasets/HerrHruby/LOrE-RL-Data
- Buffer de warm-start RL: https://huggingface.co/datasets/HerrHruby/LOrE-RL-Buffer
- Modelo RL de la familia: https://huggingface.co/HerrHruby/LOrE-RL-9B
- Modelo de 27B (midtraining): https://huggingface.co/HerrHruby/LOrE-MidT-27B
- Modelo de 27B (RL): https://huggingface.co/HerrHruby/LOrE-RL-27B
