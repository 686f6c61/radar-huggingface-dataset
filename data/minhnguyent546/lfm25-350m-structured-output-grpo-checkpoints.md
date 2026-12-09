# minhnguyent546/lfm25-350m-structured-output-grpo-checkpoints

## Resumen

`lfm25-350m-structured-output-grpo-checkpoints` es un repositorio de checkpoints de entrenamiento con GRPO (Group Relative Policy Optimization) y adaptadores LoRA sobre el modelo base `LiquidAI/LFM2.5-350M`, desarrollado por el usuario de Hugging Face minhnguyent546. No se trata de un modelo independiente, sino de una coleccion de estados de entrenamiento (adaptador, adaptador de referencia, optimizador, scheduler, estado de RNG y estado del trainer) organizados por ejecucion, cuyo objetivo es el ajuste del modelo base para tareas de generacion con salida estructurada.

El repositorio agrupa varias ejecuciones (v2, v3, v3.1 y cuatro pruebas A/B de 200 pasos con distintas configuraciones de datos y de reparto de batch en A100 y GH200) e incluye, en las carpetas A/B, registros de evaluacion de validacion en los pasos 0, 100 y 200 junto con un manifiesto de ejecucion que documenta versiones de modelo, dataset y librerias, configuracion LoRA y argumentos de entrenamiento. Los modelos fusionados (merged) se publican en repositorios separados con el patron `minhnguyent546/lfm25-350m-structured-output-grpo-<run>`.

La relevancia de este repositorio es fundamentalmente metodologica: sirve como material reproducible para estudiar el efecto de variaciones de datos (prompts narrativos frente a control, cualificacion de prompts de entrenamiento) y de semilla sobre el rendimiento en salida estructurada con un modelo pequeno de 350M parametros. No es un artefacto pensado para despliegue directo en produccion, sino para investigacion y reproduccion de experimentos de RLHF/GRPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM2.5-350M; adaptadores LoRA entrenados con TRL y GRPO) |
| Parametros totales | no disponible (el modelo base se denomina 350M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores PEFT); checkpoints TRL completos con optimizador, scheduler y estado del trainer |

## Arquitectura y entrenamiento

El repositorio contiene adaptadores LoRA (libreria `peft`) sobre el modelo base `LiquidAI/LFM2.5-350M`, entrenados mediante GRPO con TRL. Cada carpeta `checkpoint-N/` almacena un checkpoint completo del trainer: el adaptador, un adaptador de referencia en `ref/`, el estado del optimizador, el scheduler, el estado de RNG y el estado del trainer, lo que permite reanudar o auditar el entrenamiento. Las carpetas de las pruebas A/B anaden registros `eval/step_*.jsonl` con evaluacion de validacion en los pasos 0, 100 y 200, y un `run_manifest.json` con versiones de modelo, dataset y librerias, configuracion LoRA y argumentos de entrenamiento.

Las ejecuciones documentadas incluyen: v2, v3 y v3.1 (esta ultima con registros `eval/`), y cuatro pruebas A/B de 200 pasos con semilla 42 o 2 y reparto de batch distinto segun hardware (4 x 32 en A100, 8 x 16 en GH200). Las variables experimentales son los datos de entrenamiento (v3.2 control frente a v3.3 con prompts narrativos, y v3.2 con cualificacion de prompts de entrenamiento). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni detalles de la funcion de recompensa.

## Capacidades

- Ajuste orientado a generacion con salida estructurada (structured output) sobre el modelo base LFM2.5-350M.
- Entrenamiento con GRPO y LoRA, con adaptador de referencia separado para el calculo de recompensas relativas.
- Reproducibilidad experimental: checkpoints completos con estado de optimizador, scheduler y RNG.
- Evaluacion de validacion periodica en las ejecuciones A/B (pasos 0, 100 y 200).
- Las capacidades funcionales heredadas del modelo base (generacion de texto, codigo, tool calling, multilingue) no estan documentadas en la informacion disponible.
- No se documentan modos especiales (thinking, vision, audio) en la informacion disponible.

## Casos de uso

- Reproduccion de experimentos de GRPO: reanudar el entrenamiento desde cualquier checkpoint gracias a que se conservan optimizador, scheduler y estado de RNG, util para verificar resultados publicados.
- Investigacion sobre salida estructurada: usar las ejecuciones v2, v3 y v3.1 para estudiar como evoluciona la conformidad con esquemas JSON o formatos fijos a lo largo del entrenamiento.
- Comparacion de estrategias de datos: las pruebas A/B (v3.2 control frente a v3.3 con prompts narrativos) permiten aislar el efecto de la formulacion de los prompts sobre el rendimiento.
- Auditoria de hiperparametros: el `run_manifest.json` de cada carpeta A/B documenta configuracion LoRA y argumentos de entrenamiento, lo que facilita la trazabilidad en publicaciones y revisiones.
- Ajuste fino de modelos pequenos en hardware modesto: al tratarse de LoRA sobre un modelo de 350M, es viable experimentar en una unica GPU, incluidas GPUs de consumo.
- Punto de partida para adaptaciones propias: los adaptadores y los modelos fusionados publicados en repositorios separados permiten partir de una politica ya entrenada con GRPO en lugar de entrenar desde cero.
- Docencia y formacion: el repositorio ilustra de forma completa el ciclo de vida de un entrenamiento TRL con GRPO, incluidos checkpoints intermedios y evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de evaluacion son los registros `eval/step_*.jsonl` de las carpetas A/B (validacion en los pasos 0, 100 y 200), cuyo contenido numerico no se detalla en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo base (350M parametros), la inferencia en precision completa o cuantizada cabe previsiblemente en GPUs de consumo, aunque no se confirma en la informacion disponible.
- GPU empleadas en el entrenamiento documentado: A100 (reparto de batch 4 x 32) y GH200 (reparto 8 x 16), segun las carpetas A/B.
- GPU de consumo: probablemente viable para el ajuste LoRA de un modelo de 350M, aunque no se aportan cifras concretas.
- Opciones de despliegue: los adaptadores son compatibles con `peft`; para los modelos fusionados publicados por separado se puede considerar vLLM, llama.cpp, Ollama o TGI, sin confirmacion en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lfm25-350m-structured-output-grpo-checkpoints (este) | 350M (base) | no disponible | Checkpoints GRPO + LoRA para salida estructurada | no disponible | Hugging Face |
| LiquidAI/LFM2.5-350M (modelo base) | 350M | no disponible | Modelo base preentrenado | no disponible | Hugging Face |
| Modelos fusionados `minhnguyent546/lfm25-350m-structured-output-grpo-<run>` | 350M | no disponible | Adaptadores fusionados listos para inferencia | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo listo para inferencia directa: contiene checkpoints de entrenamiento con adaptadores LoRA, no pesos fusionados; para uso practico deben emplearse los repositorios de modelos fusionados.
- Licencia no especificada: la ausencia de licencia explicita impide asumir permisos de uso comercial; debe consultarse el repositorio del modelo base y el del autor.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingue.
- Sin datos de benchmarks: no hay evidencia publicada del rendimiento final en tareas de salida estructurada ni de la tasa de conformidad con esquemas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje pequenos; no se documentan mitigaciones.
- Sesgos: no documentados en la informacion disponible.
- Contexto: la longitud de contexto del modelo base no se detalla, lo que limita la planificacion de casos con entradas largas.
- Naturaleza experimental: las ejecuciones A/B son de solo 200 pasos, por lo que las conclusiones sobre las variantes de datos deben tratarse como preliminares.
- Fechas del repositorio: creado y actualizado el 2026-12-09, con 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/minhnguyent546/lfm25-350m-structured-output-grpo-checkpoints
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Modelos fusionados (patron de nombre): https://huggingface.co/minhnguyent546/lfm25-350m-structured-output-grpo-v2 (y equivalentes para v3, v3.1, etc.)
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL: https://github.com/huggingface/trl
