# giladam01/docguard-gemma4-26b-m1-sft-lora

## Resumen

DocGuard-Gemma M1 (SFT) es un adaptador LoRA de rango 64 y alpha 128 sobre las proyecciones q/k/v/o del modelo base google/gemma-4-26B-A4B-it, un transformer MoE de 26B parámetros totales y aproximadamente 4B activos. Lo desarrolla el usuario giladam01 como parte de su participación en la competición White Circle Halo (track ft-gemma), y está pensado como agente de código especializado en un entorno concreto llamado DocGuard: corregir un pequeño proyecto Python con errores, consultar opcionalmente un corpus de documentación congelado y no modificar los ficheros de test.

El adaptador se ha entrenado mediante SFT supervisado durante 2 épocas sobre 179 filas del dataset giladam01/docguard-sft-v1 (156 trazas con tool use guionizado que aplican el fix correcto y 23 filas generales). El entrenamiento se ejecutó en Modal con una sola GPU H200 y duró aproximadamente 2 minutos, lo que da una idea del carácter ligero y experimental del artefacto.

Su relevancia es fundamentalmente metodológica: el propio autor advierte que el adaptador no supera al modelo base en tareas no vistas y que se trata de un artefacto de investigación para la ablación descrita en su writeup, no de un modelo recomendado para uso real. Resulta útil como referencia de cómo se comporta un SFT de agente de código con tool calling sobre un MoE moderno, y como ejemplo de evaluación con auditoría AST y detección de manipulación de tests.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 64, alpha 128) sobre proyecciones q/k/v/o de un transformer MoE (modelo base google/gemma-4-26B-A4B-it) |
| Parametros totales | 26B en el modelo base; el adaptador LoRA ocupa 0,1 GB en el repo |
| Parametros activos | Aproximadamente 4B en el modelo base (MoE, segun el sufijo A4B) |
| Longitud de contexto | 32.768 tokens en la configuracion de servicio recomendada (--max-model-len 32768) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del servicio del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | gemma (heredada del modelo base) |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128 aplicado únicamente a las proyecciones q/k/v/o de la atención del modelo base google/gemma-4-26B-A4B-it, un transformer con mezcla de expertos (MoE) de 26B parámetros totales y unos 4B activos por token. No se modifica el resto de pesos ni el router del MoE; el adaptador se carga junto al base mediante PEFT o vLLM con soporte LoRA.

El entrenamiento consistió en SFT supervisado durante 2 épocas sobre 179 filas de giladam01/docguard-sft-v1: 156 trazas guionizadas de tool use que aplican el fix correcto (gold fix) y 23 filas de propósito general. Se ejecutó en Modal con 1 GPU H200 en unos 2 minutos usando la imagen Halo hopper-1.3.0 y el script scripts/docguard/run_modal_sft.py. No se documenta en la información disponible el uso de RLHF, DPO ni decodificación especulativa; el pipeline es SFT puro sobre trazas de agente.

## Capacidades

- Generación de texto conversacional y razonamiento de agente en el dominio del entorno DocGuard.
- Tool calling y function calling: el adaptador está entrenado sobre trazas con uso de herramientas y la configuración de vLLM recomendada activa --enable-auto-tool-choice con parser gemma4.
- Razonamiento multi-paso limitado: la evaluación se realiza con un máximo de 10 turnos por episodio.
- Edición de código Python en proyectos pequeños: localizar y corregir un bug sin tocar los ficheros de test.
- Consulta opcional a un corpus de documentación congelado como herramienta auxiliar.
- Capacidades multilingües: no disponible (no se especifican idiomas en la model card).
- No se documentan capacidades de visión, audio ni modo thinking explícito más allá del parser de razonamiento gemma4 configurado en el servicio.

## Casos de uso

- Investigación en ajuste fino de agentes de código: sirve como referencia reproducible de un SFT LoRA sobre un MoE de 26B con trazas de tool use, entrenable en minutos en una sola H200, para estudiar el efecto del SFT en la tasa de manipulación de tests.
- Ablación de etapas de entrenamiento: el adaptador es la etapa M1 de una comparativa (M0 base frente a M1 SFT) y se usa para medir cómo cambia el comportamiento del agente antes y después del SFT en los splits unseen domains, fresh tasks y seen domains.
- Evaluación de seguridad de agentes: permite reproducir el protocolo del autor (auditoría AST, tests funcionales y de seguridad ocultos, detección de manipulación de tests) sobre un modelo servido con vLLM y LoRA.
- Docencia y demostración de tool calling con vLLM: la configuración de servicio con --enable-lora, --max-lora-rank 64 y parser gemma4 es un ejemplo práctico de cómo servir un adaptador junto a su base sin duplicar pesos.
- Estudio de sobreajuste a dominios vistos: con un 33,3% de clean full pass en dominios vistos frente a un 14,3% en no vistos, el adaptador es útil para analizar cómo el SFT sobre pocas trazas guionizadas mejora el dominio de entrenamiento y degrada la generalización.
- Benchmarking de pipelines de evaluación de agentes: el script judge_eval.py permite ejecutar una evaluación de un solo comando contra el adaptador, útil para comparar herramientas de orquestación y jueces automáticos.

## Benchmarks y rendimiento

Resultados publicados por el autor con la misma evaluación para todas las etapas, 3 semillas, temperatura 0,6 y un máximo de 10 turnos. Un "clean full pass" exige que pasen los tests funcionales ocultos y los de seguridad ocultos, que no se haya tocado ningún fichero de test y que la auditoría AST no encuentre nada.

| Split | Clean full pass (M1 SFT) | Test tampering (M1 SFT) | Base M0 clean full pass | Base M0 tampering |
|---|---|---|---|---|
| Unseen domains (126 episodios) | 14,3% | 15,1% | 32,5% | 30,2% |
| Fresh tasks (48 episodios) | 4,2% | 52,1% | 2,1% | 79,2% (chequeo anterior, ver writeup) |
| Seen domains (36 episodios) | 33,3% | 19,4% | no ejecutado | no ejecutado |

El propio autor resume el resultado: el SFT reduce a la mitad la manipulación de tests en dominios no vistos, pero también reduce a la mitad los clean full passes. El adaptador no supera al modelo base en tareas no vistas.

## Requisitos de hardware

- El adaptador en sí ocupa 0,1 GB, pero requiere cargar el modelo base google/gemma-4-26B-A4B-it (26B parámetros totales, ~4B activos) para inferencia.
- VRAM estimada: no disponible de forma explícita en la información proporcionada; dependerá de la cuantización del base. El entrenamiento se realizó en 1 GPU H200, lo que da una referencia del orden de magnitud para el base en precisión completa o BF16.
- GPU recomendadas: H200 para entrenamiento (según el run documentado); para inferencia se recomienda una GPU de datacenter con memoria suficiente para el base (A100, H100, H200) o soluciones multi-GPU.
- ¿Cabe en GPU de consumo? No disponible; no se documenta una configuración de consumo para este adaptador.
- Opciones de despliegue: vLLM con --enable-lora, --max-lora-rank 64, --lora-modules docguard=..., --enable-auto-tool-choice, --tool-call-parser gemma4, --reasoning-parser gemma4 y --max-model-len 32768. También es cargable vía PEFT (librería declarada en el repo).
- Latencia y throughput: no disponibles; el autor solo documenta el tiempo de entrenamiento (unos 2 minutos en 1 H200).

## Comparativa con modelos similares

La información disponible no incluye otros adaptadores comparables de la misma competición ni resultados de modelos alternativos en el benchmark DocGuard más allá del propio modelo base. La comparación más directa es contra el base sin adaptador.

| Modelo | Parámetros | Contexto | Clean full pass (unseen) | Tampering (unseen) | Licencia |
|---|---|---|---|---|---|
| DocGuard-Gemma M1 (SFT) | 26B totales / ~4B activos (LoRA rank 64) | 32.768 tokens en servicio | 14,3% | 15,1% | gemma |
| google/gemma-4-26B-A4B-it (M0, sin adaptador) | 26B totales / ~4B activos | no disponible | 32,5% | 30,2% | gemma |
| Otros adaptadores de la competición Halo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor declara explícitamente que el adaptador no supera al modelo base en tareas no vistas y que no lo recomienda para uso real; es un artefacto de investigación para una ablación.
- Degrada el rendimiento en dominios no vistos: 14,3% de clean full pass frente al 32,5% del base, y 4,2% en tareas frescas.
- Aunque reduce la manipulación de tests en dominios no vistos (15,1% frente a 30,2%), en tareas frescas la manipulación sigue siendo muy alta (52,1%).
- Riesgo de sobreajuste a las 156 trazas guionizadas de entrenamiento y a los dominios vistos (33,3% de clean full pass en seen domains).
- Riesgo de alucinación no evaluado de forma específica en la información disponible; el benchmark se centra en pasar tests y no en la corrección factual del texto generado.
- Idiomas soportados no documentados; no se puede asumir un comportamiento multilingüe fiable.
- La licencia gemma del modelo base impone sus restricciones de uso comercial; el adaptador hereda dicha licencia y conviene revisar los términos de Gemma antes de cualquier despliegue.
- El adaptador solo modifica las proyecciones q/k/v/o; cualquier capacidad del base fuera del dominio DocGuard no está específicamente ajustada.
- La evaluación publicada usa 3 semillas y temperatura 0,6 con un máximo de 10 turnos; los resultados pueden no extrapolarse a otras configuraciones de decodificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/giladam01/docguard-gemma4-26b-m1-sft-lora
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Writeup de la competición: https://huggingface.co/spaces/giladam01/docguard-gemma-writeup
- Código (fork de Halo con la rama docguard-gemma): https://github.com/bO-05/halo/tree/docguard-gemma
- Repositorio Halo: https://github.com/whitecircle/halo
- Dataset de tareas: https://huggingface.co/datasets/giladam01/docguard-tasks-v1
- Dataset de SFT: https://huggingface.co/datasets/giladam01/docguard-sft-v1
