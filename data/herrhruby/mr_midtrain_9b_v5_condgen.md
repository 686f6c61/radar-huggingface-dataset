# HerrHruby/MR_midtrain_9B_v5_condgen

## Resumen

LOrE-MidT-9B (publicado en el Hub como `HerrHruby/MR_midtrain_9B_v5_condgen`) es un ajuste fino supervisado de Qwen3.5-9B desarrollado por el autor HerrHruby dentro del proyecto LOrE (*Learning to Orchestrate Exploration*). El modelo no es un asistente conversacional general: está entrenado para ejecutar un protocolo de razonamiento en rondas en el que un "orquestador" propone bloques `<direction>` complementarios, varios "ejecutores" en paralelo investigan cada dirección y devuelven un `<summary>` compacto, y finalmente el orquestador redacta una respuesta final a partir de los hallazgos acumulados. El mismo checkpoint desempeña los tres papeles (orquestador, ejecutor y redactor de la respuesta final).

Técnicamente es un transformer denso de 9.409.813.744 parámetros (~9,4 mil millones), heredado de Qwen3.5-9B con la torre de visión intacta pero no entrenada, y con cuatro tokens especiales dedicados (`<direction>`, `</direction>`, `<summary>`, `</summary>`) añadidos como tokens únicos. Se entrenó durante 6 épocas sobre el dataset `HerrHruby/LOrE-MidT-Data` y sirve como punto de partida del modelo posterior `LOrE-RL-9B`, para el que actúa como ejecutor congelado.

Su relevancia es acotada pero clara: documenta una receta reproducible de "midtrain" para razonamiento multi-agente orquestado, con paper, código y harness de inferencia públicos, y se distribuye bajo licencia Apache-2.0. No obstante, el propio autor advierte de que está pensado para ejecutarse dentro del harness LOrE con los prompts de entrenamiento, no como chat general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer denso con torre de visión heredada, no entrenada) |
| Parametros totales | 9.409.813.744 (~9,4 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (el campo `languages` del Hub esta vacio; se asume herencia de Qwen3.5-9B, sin confirmar) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`; tamano del repo 18,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B` y conserva la clase `Qwen3_5ForConditionalGeneration`. La torre de visión se hereda sin cambios y no recibió entrenamiento, por lo que el autor recomienda servir el modelo en modo solo texto (el harness pasa `--language-model-only`). El checkpoint no incluye cabeza MTP (multi-token prediction); para decodificación especulativa el harness puede tomar prestado el drafter MTP del modelo base.

El entrenamiento es un ajuste fino supervisado (SFT) de 6 épocas sobre `HerrHruby/LOrE-MidT-Data`, denominado "midtrain" en la nomenclatura del proyecto. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO (el modelo posterior `LOrE-RL-9B` sí corresponde a una fase de RL separada). La innovación principal no es arquitectónica sino de protocolo: se añaden cuatro tokens especiales (`<direction>`, `</direction>`, `<summary>`, `</summary>`) como tokens únicos para estructurar rondas de exploración coordinada entre orquestador y ejecutores. También se añadieron tokens de `<attribution>...</attribution>`, pero el autor indica que ese experimento está deprecado y debe ignorarse.

## Capacidades

- Razonamiento estructurado en rondas: genera bloques `<direction>` para delegar direcciones de exploración y `<summary>` para condensar hallazgos.
- Orquestación multi-rol: puede actuar como orquestador (acumula contexto, propone direcciones complementarias), como ejecutor (investiga una dirección) y como redactor de la respuesta final.
- Razonamiento multi-paso con acumulación de contexto entre rondas de exploración.
- Generación de texto y respuesta final independiente a partir de los resúmenes acumulados.
- Etiquetas think heredadas del modelo base (modo de razonamiento), según la model card.
- Capacidad multimodal heredada de Qwen3.5-9B (torre de visión presente en los pesos), pero no entrenada en este ajuste y desaconsejada por el autor para uso productivo.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponibles explícitamente en la información proporcionada.

## Casos de uso

- Investigación reproducible en razonamiento orquestado: ejecutar el harness `inference.lore.run_dual` con `LOrE-RL-9B` como orquestador y este checkpoint como ejecutor congelado para reproducir los experimentos del paper.
- Búsqueda y síntesis de múltiples hipótesis en paralelo: el modelo puede generar varias direcciones de exploración complementarias en una misma ronda, lo que resulta útil para tareas de análisis donde conviene cubrir varios enfoques antes de concluir.
- Evaluación de pipelines de "exploración dirigida": servir el modelo con vLLM y medir cómo escala el número de direcciones por capa (`--max-directions-per-layer`) frente a la calidad de la respuesta final.
- Generación de resúmenes compactos de evidencia: el rol de ejecutor produce `<summary>` breves a partir de un `<direction>`, aprovechable en pipelines que necesiten condensar fuentes antes de redactar.
- Base para ajuste posterior con RL: al ser el punto de partida de `LOrE-RL-9B`, sirve como inicialización para experimentos propios de refuerzo sobre el protocolo LOrE.
- Redacción de respuestas finales trazables: el rol de respuesta final construye el texto a partir de los hallazgos acumulados, útil en escenarios donde se quiere una conclusión derivada explícitamente de varias ramas de análisis.
- Docencia y análisis de protocolos de agentes: por su tamaño de 9,4 B y licencia Apache-2.0, es un caso manejable para estudiar cómo se estructura la comunicación orquestador-ejecutor con tokens especiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 18-19 GB solo para pesos, más overhead de contexto y KV cache; en la práctica se recomienda una GPU de 24 GB o más para una instancia.
- VRAM estimada en cuantización de 8 bits: del orden de 10-11 GB de pesos (más overhead), apta para GPUs de 16-24 GB. En 4 bits, del orden de 5-6 GB de pesos, aunque el autor no publica cuantizaciones oficiales.
- GPUs recomendadas: el ejemplo oficial del harness usa 4 GPUs por modelo con tensor parallelism (`--mr-tp 4`, `--e-tp 4`), lo que sugiere A100/H100 de 40-80 GB en el despliegue de referencia; para una sola instancia en BF16 basta una A100 40 GB, H100 o L40S.
- Compatibilidad con GPU de consumo: sí es viable en RTX 4090 (24 GB) en BF16 con contexto moderado, o en GPUs de 16 GB con cuantización de 8 bits; no se documenta soporte oficial en llama.cpp/Ollama.
- Opciones de despliegue: `transformers` y `vLLM` (indicados en la model card); el harness oficial es `IanYHWu/LOrE` (`inference/`). Para decodificación especulativa puede usarse el drafter MTP de Qwen3.5-9B.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LOrE-MidT-9B (este) | ~9,4 B | No disponible | Sin benchmarks publicados | Apache-2.0 | Hugging Face, 125 descargas |
| Qwen/Qwen3.5-9B (base) | ~9 B | No disponible | No disponible en la informacion | Apache-2.0 (heredada) | Hugging Face |
| LOrE-RL-9B | ~9,4 B (base LOrE-MidT-9B) | No disponible | Sin benchmarks publicados | Apache-2.0 | Hugging Face |
| LOrE-MidT-27B | ~27 B (base Qwen3.6-27B) | No disponible | Sin benchmarks publicados | Apache-2.0 | Hugging Face |

La comparación directa más pertinente es con su modelo base Qwen3.5-9B: mismo tamaño y licencia, pero LOrE-MidT-9B está especializado en el protocolo de orquestación y no en chat general. Frente a `LOrE-RL-9B`, la diferencia es la etapa de entrenamiento (SFT frente a RL) y el conjunto de roles que cubre (tres frente a orquestador y respuesta final).

## Limitaciones y advertencias

- No es un modelo de chat general: el autor indica explícitamente que debe ejecutarse dentro del harness LOrE con los prompts de entrenamiento.
- La torre de visión está presente pero no entrenada; el uso multimodal no está soportado en la práctica y se recomienda servir en modo solo texto.
- No incluye cabeza MTP propia; la decodificación especulativa depende de tomar prestado el drafter del modelo base.
- Los bloques `<attribution>...</attribution>` provienen de un experimento deprecado y deben ignorarse; versiones futuras entrenadas con los datasets enlazados no los generarán.
- Riesgo de alucinación: no se documenta evaluación específica; al ser un ajuste SFT sobre un protocolo de exploración, la fidelidad de los resúmenes de los ejecutores no está cuantificada en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada; se heredan en la medida en que lo haga Qwen3.5-9B.
- Idiomas soportados: no confirmados; el campo de idiomas del Hub está vacío.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B.
- Advertencia de producción: el modelo tiene 125 descargas y 0 likes en el Hub, sin benchmarks publicados; debe tratarse como un artefacto de investigación, no como un modelo validado para despliegue.
- La configuración de muestreo recomendada es temperature 1.0 y top-p 1.0 (valores por defecto del harness), lo que implica alta variabilidad en las salidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HerrHruby/MR_midtrain_9B_v5_condgen
- Modelo en Hugging Face (nombre de la model card): https://huggingface.co/HerrHruby/LOrE-MidT-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo posterior (RL): https://huggingface.co/HerrHruby/LOrE-RL-9B
- Modelo hermano 27B: https://huggingface.co/HerrHruby/LOrE-MidT-27B
- Modelo RL 27B: https://huggingface.co/HerrHruby/LOrE-RL-27B
- Dataset de midtraining: https://huggingface.co/datasets/HerrHruby/LOrE-MidT-Data
- Dataset de problemas RL: https://huggingface.co/datasets/HerrHruby/LOrE-RL-Data
- Buffer de warm-start RL: https://huggingface.co/datasets/HerrHruby/LOrE-RL-Buffer
- Paper: https://arxiv.org/pdf/2612.13552 (https://arxiv.org/abs/2612.13552)
- Codigo y harness: https://github.com/IanYHWu/LOrE
