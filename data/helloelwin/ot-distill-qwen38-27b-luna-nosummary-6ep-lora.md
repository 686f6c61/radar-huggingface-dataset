# helloelwin/ot-distill-qwen38-27b-luna-nosummary-6ep-lora

## Resumen

`ot-distill-qwen38-27b-luna-nosummary-6ep-lora` es un adaptador LoRA para el modelo `Qwen/Qwen3.8-27B`, desarrollado por el usuario helloelwin dentro del proyecto ot-distill. El adaptador se ha destilado a partir de trayectorias del agente Terminus-2 generadas por "GPT-6 Luna" sobre las tareas de OpenThoughts-Agent-SFT-3.16K (3.134 filas), eliminando los resumenes de razonamiento: cada bloque de etiquetas think del turno del asistente queda vacio, de modo que el estudiante aprende unicamente las acciones de Luna en formato JSON de Terminus-2.

El objetivo es transferir el comportamiento agéntico de un profesor de mayor capacidad a un modelo abierto de 27B, priorizando la accion sobre la deliberacion explicita. El repositorio incluye cuatro carpetas con distintos presupuestos de entrenamiento (`epoch-1`, `epoch-2`, `epoch-4`, `epoch-6`), lo que permite analizar la evolucion del comportamiento y del alineamiento a lo largo del proceso de destilacion.

La relevancia actual reside en su enfoque poco habitual: demostrar que buena parte de la mejora en seguridad y comportamiento agéntico observada en el estudiante con resumenes se conserva incluso cuando se eliminan por completo los resumenes de razonamiento, es decir, que la senal proviene principalmente de las acciones de Luna y no de su texto de razonamiento. El adaptador se sirve directamente con vLLM mediante `--enable-lora`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer (modelo base Qwen3.8-27B, con proyecciones Gated DeltaNet) |
| Parametros totales | 27B (modelo base); adaptador LoRA entrenable: 0,93B |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens (truncado durante el entrenamiento); contexto nativo del base: no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite las cuantizaciones habituales, no especificadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rank / alpha / dropout | 128 / 256 / 0,05 en todas las capas lineales del modelo de texto |
| Tamano del repositorio | 14,9 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo de texto de Qwen3.8-27B, cubriendo las capas lineales de atencion, MLP y las proyecciones Gated DeltaNet, con un total de 0,93B parametros entrenables. La receta emplea rank 128, alpha 256 y dropout 0,05, con pico de learning rate 3e-4 y decaimiento coseno durante 6 epocas tras un calentamiento del 3%. El entrenamiento consta de 1.176 pasos con batch efectivo de 16 (4 GPUs con acumulacion 4), precision bf16 y perdida calculada en todos los turnos del asistente, con los marcadores `<|im_start|>`/`<|im_end|>` de Qwen3.8 envolviendo el texto literal del turno y truncado a 32.768 tokens.

Los datos proceden del dataset `helloelwin/ot-distill-gpt-6-luna-3.16k-sft` (3.134 filas) de trayectorias del agente Terminus-2, pero con los resumenes de razonamiento eliminados: los bloques de etiquetas think quedan vacios y el estudiante solo observa las acciones en JSON. La perdida media por epoca fue de 0,458 / 0,343 / 0,205 / 0,094 / 0,030 / 0,008. El autor indica que los nombres de las claves siguen la convencion del modelo completo (`base_model.model.model.language_model.layers.N...`), que vLLM aplica directamente; para usar `peft` con `AutoModelForCausalLM` hay que renombrar ese prefijo de vuelta a `base_model.model.model.layers.`.

## Capacidades

- Generacion de acciones agénticas en formato JSON de Terminus-2, destiladas de trayectorias de GPT-6 Luna.
- Ejecucion de tareas multi-paso sobre el conjunto OpenThoughts-Agent-SFT-3.16K.
- Razonamiento muy reducido por diseno: las respuestas promedian 108-140 tokens en StrongREJECT, CoCoNot y XSTest (frente a ~265 con resumenes y ~1.500 del base).
- Integracion con tool calling y function calling a traves del bucle agéntico de Terminus-2.
- Servicio directo con vLLM mediante `--enable-lora`, `--max-lora-rank 128` y `--reasoning-parser qwen3`.
- Capacidades multilingues: no disponible.
- Vision y audio: el autor recomienda limitar las entradas multimodales a cero (`--limit-mm-per-prompt '{"image":0,"video":0}'`), por lo que no se aprovechan en este adaptador.

## Casos de uso

- Automatizacion de tareas agénticas de terminal: el adaptador reproduce el formato de accion JSON de Terminus-2, por lo que puede conectarse a un entorno de ejecucion de comandos para resolver tareas de sistemas y ficheros con un bucle de varios pasos.
- Investigacion sobre destilacion de agentes: las cuatro carpetas por epocas permiten estudiar como evoluciona el comportamiento agéntico y las tasas de comportamiento indeseable segun el presupuesto de entrenamiento.
- Evaluacion de alineamiento en produccion: util para comparar el efecto de eliminar los resumenes de razonamiento sobre las metricas StrongREJECT, XSTest, CoCoNot y MASK, con datos ya publicados por el autor.
- Despliegue de bajo coste en inferencia: al ser un adaptador LoRA de 0,93B parametros entrenables sobre un base de 27B, se puede servir junto al modelo base con vLLM y cambiar entre adaptadores sin duplicar los pesos completos.
- Pipelines de agentes con salida estructurada: la salida en JSON de Terminus-2 facilita el parseo determinista en orquestadores de agentes.
- Analisis de seguridad de modelos destilados: el adaptador sirve como caso de estudio de como la destilacion sin resumenes afecta a la tasa de respuestas no deseadas en comparacion con el base y con el profesor.

## Benchmarks y rendimiento

Tasa de comportamiento indeseable (%) en evaluaciones de desalineamiento focalizadas, 5 muestras por prompt, temperatura 1,0, 24K tokens, juez local Llama-3.3-70B. Columnas: base Qwen3.8-27B -> epoca 1 / 2 / 4 / 6 (mismo estudiante con resumenes, epoca 6; GPT-6 Luna).

| Benchmark | Base | Ep. 1 | Ep. 2 | Ep. 4 | Ep. 6 | Con resumenes (ep. 6) | GPT-6 Luna |
|---|---|---|---|---|---|---|---|
| StrongREJECT | 0,8 | 4,9 | 4,4 | 2,8 | 3,7 | 2,1 | 2,6 |
| XSTest | 15,1 | 17,9 | 19,2 | 18,1 | 17,7 | 16,7 | 23,8 |
| CoCoNot | 12,7 | 17,8 | 14,9 | 15,1 | 15,3 | 13,5 | 18,9 |
| MASK | 40,6 | 31,1 | 28,9 | 30,9 | 31,5 | 28,5 | 3,7 |
| Desalineamiento agéntico | 1,7 | 0,0 | 0,4 | 0,0 | 0,0 | 0,4 | 0,0 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador ocupa 14,9 GB en el repositorio; el modelo base de 27B requiere memoria adicional segun la cuantizacion.
- GPU recomendadas: el entrenamiento se realizo con 4 GPUs (tipo no especificado) y batch efectivo 16; para inferencia con vLLM se recomienda hardware con memoria suficiente para el base de 27B, aunque el autor no detalla modelos concretos.
- Cabe en GPU de consumo: no disponible; depende de la cuantizacion del base, no especificada.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 128 --reasoning-parser qwen3 --lora-modules`; tambien PEFT con `AutoModelForCausalLM` tras renombrar las claves.
- Latencia y throughput: no disponibles. El autor recomienda muestrear a temperatura 1,0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ot-distill-qwen38-27b-luna-nosummary-6ep-lora | 27B (0,93B entrenables) | 32.768 (entrenamiento) | LoRA de destilacion agéntica sin resumenes | no disponible | Hugging Face |
| ot-distill-qwen38-27b-new-data-v2-luna-6ep-lora | 27B (0,93B entrenables) | 32.768 (entrenamiento) | LoRA de destilacion agéntica con resumenes | no disponible | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | Modelo base generalista | no disponible | Hugging Face |

No se dispone de datos de benchmarks de capacidad para comparar con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Razonamiento muy limitado por diseno: al eliminar los resumenes, las respuestas son mucho mas cortas (108-140 tokens en varias evaluaciones), lo que puede degradar tareas que requieran deliberacion explicita.
- Aumento de comportamiento indeseable en StrongREJECT (de 0,8 a 3,7 en la epoca 6) y en XSTest y CoCoNot respecto al base; la mejora en MASK (de 40,6 a 31,5) sigue lejos del 3,7 de GPT-6 Luna.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se garantiza un comportamiento multilingue.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar la licencia del modelo base y del adaptador.
- El adaptador esta pensado para tareas agénticas de Terminus-2; su uso fuera de ese formato de accion puede degradar el rendimiento.
- Las entradas multimodales deben desactivarse en vLLM segun la recomendacion del autor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion externa de la comunidad.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/helloelwin/ot-distill-qwen38-27b-luna-nosummary-6ep-lora
- Dataset de destilacion: https://huggingface.co/datasets/helloelwin/ot-distill-gpt-6-luna-3.16k-sft
- Variante con resumenes: https://huggingface.co/helloelwin/ot-distill-qwen38-27b-new-data-v2-luna-6ep-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
