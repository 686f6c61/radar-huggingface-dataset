# alphawolfdev/Sundance-26B-A4B-it-qat-DPO

## Resumen

Sundance-26B-A4B-it-qat-DPO es un ajuste fino mediante Direct Preference Optimization (DPO) del modelo `alphawolfdev/Sundance-26B-A4B-it-qat`, desarrollado por el usuario alphawolfdev. Está orientado a escritura creativa y roleplay con personajes, en inglés y español, con un enfoque explícito en prosa literaria de ambientación fronteriza del siglo XIX y en la eliminación de clichés típicos de modelos generativos ("anti-slop").

El modelo parte de una arquitectura MoE denominada `gemma-4-26B-A4B` (según la model card), con 26B de parámetros totales y 4B activos, y hereda la planificación mediante cadena de pensamiento (etiquetas think) de su modelo base. La etapa DPO se entrenó con 1.859 pares de preferencias bilingües (1.746 de reescritura de prosa SFW y 113 de limpieza gramatical en literatura adulta), lo que según el autor redujo las "AI-slop hits" de 180 a 12 (más del 93 %) y añadió 6.223 reparaciones de continuidad física/temporal y 3.970 refinamientos de sintaxis literaria del siglo XIX.

Su relevancia actual radica en ser un modelo especializado en narración y roleplay bilingüe con una receta DPO documentada y un subconjunto de datos abierto (`alphawolfdev/Sundance-26B-DPO-SFW`), aunque su licencia no está declarada y el repositorio está marcado como no apto para todas las audiencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (gemma-4-26B-A4B, según la model card) |
| Parametros totales | 26B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | 4B (según el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el nombre indica QAT en el modelo base; no se detallan formatos) |
| Idiomas soportados | en, es |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con 26B de parámetros totales y 4B activos, según la denominación `gemma-4-26B-A4B` de la model card. Sobre el modelo base `Sundance-26B-A4B-it-qat` se aplicó una etapa de DPO con adaptador rsLoRA en `bfloat16` (r=16, lora_alpha=16, lora_dropout=0.0), objetivo `sigmoid` con beta=0.1 y regularización NLL RPO (rpo_alpha=0.1), entrenado 2 épocas con lr=5e-6 coseno, warmup_ratio=0.1 y 5 % de split de evaluación, fusionado a los pesos base con scale=1.0.

La etapa DPO utiliza 1.859 pares de preferencias on-policy bilingües: 1.746 reescrituras de prosa SFW y 113 pares de gramática/limpieza en literatura adulta. Los prefijos de razonamiento (`<|channel>thought`, etiquetas think) se condicionan en el prompt para que la pérdida DPO se cancele en los tokens de razonamiento y los gradientes se concentren en la prosa final. El modelo base, a su vez, se entrenó con tres colecciones literarias de 4.000 muestras cada una: Timberline (ficción fronteriza del siglo XIX en inglés y español), Penny (Irish Penny Journal del siglo XIX) y Nifty (literatura adulta en inglés y español).

## Capacidades

- Generación de texto narrativo y prosa literaria en inglés y español.
- Roleplay con personajes y mantenimiento de voz y continuidad de escena.
- Cadena de pensamiento (etiquetas think) para planificar motivaciones, objetos y ritmo antes de responder.
- Cumplimiento de instrucciones formateadas (IFEval: 94,84 % en Instruction-Level Strict Accuracy).
- Escritura con sintaxis literaria del siglo XIX (hipérbaton y fronting locativo en narración).
- Temáticas adultas y conflicto crudo sin rechazos rígidos (según el autor).
- Adaptación a géneros narrativos: frontera, misterio gótico, noir, aventura histórica, romance y ciencia ficción especulativa.
- Tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.

## Casos de uso

- Escritura creativa asistida: el modelo genera prosa narrativa con cadencia del siglo XIX y puede usarse para borradores de relatos, novelas o guiones, manteniendo continuidad de objetos y línea temporal entre escenas.
- Roleplay interactivo con personajes: en aplicaciones de ficción conversacional, su cadena de pensamiento (etiquetas think) permite planificar motivaciones y respuestas coherentes a lo largo de turnos múltiples.
- Localización y redacción bilingüe inglés-español: útil para proyectos editoriales que requieren diálogo y narración naturales en ambos idiomas sin calcos.
- Generación de contenido para juegos de mesa o videojuegos narrativos: creación de descripciones de escena, trasfondos de personajes y diálogos con registro histórico.
- Refinamiento de estilo "anti-slop": reescritura de textos generados por IA para eliminar frases de melodrama genérico y aperturas repetitivas, gracias al entrenamiento DPO con reescrituras quirúrgicas.
- Ficción adulta y drama histórico sin filtros rígidos: el modelo está entrenado con literatura adulta y conflicto crudo, adecuado para proyectos editoriales con clasificación de edad declarada.
- Cumplimiento estricto de instrucciones de formato: su puntuación en IFEval (94,84 % a nivel de instrucción) lo hace utilizable en tareas con restricciones de formato en inglés.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Benchmark | Métrica | Valor |
|---|---|---|
| IFEval | Prompt-Level Strict Accuracy | 92,42 % |
| IFEval | prompt_level_strict_acc_stderr | 1,14 % |
| IFEval | Instruction-Level Strict Accuracy | 94,84 % |
| IFEval | Prompt-Level Loose Accuracy | 93,35 % |
| IFEval | prompt_level_loose_acc_stderr | 1,07 % |
| IFEval | Instruction-Level Loose Accuracy | 95,68 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 26B de parámetros totales, la inferencia en `bfloat16` requiere aproximadamente 52 GB de pesos, lo que exige cuantización para GPUs de consumo; el autor recomienda `--n-cpu-moe 3` o `4` en GPUs de 16 GB para dejar 1,2-1,6 GB libres en contextos largos.
- GPU recomendadas: no especificadas; el autor menciona configuraciones con GPUs de 16 GB VRAM usando offload MoE a CPU en `llama.cpp`/`llama-server`.
- Cabe en GPU de consumo: sí, según las indicaciones del autor para GPUs de 16 GB con `--n-cpu-moe 3` o `4` y cuantización; los modelos concretos no se detallan.
- Opciones de despliegue: `llama.cpp` / `llama-server` (mencionados explícitamente); vLLM, Ollama y TGI no se citan en la información disponible.
- Rendimiento y latencia: no disponibles. La model card indica que el offload MoE a CPU con `--n-cpu-moe 3` o `4` produce "casi ninguna pérdida de velocidad" en GPUs de 16 GB.
- Ajustes de muestreo recomendados: temp 1.0, top-k 64, top-p 0.95, min-p 0.05, repeat-penalty 1.05, repeat-last-n 64, DRY desactivado (0).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sundance-26B-A4B-it-qat-DPO | 26B totales / 4B activos (según nombre) | no disponible | IFEval: 94,84 % instrucción estricta | no disponible | Hugging Face |
| Sundance-26B-A4B-it-qat (modelo base) | 26B totales / 4B activos (según nombre) | no disponible | no disponible | no disponible | Hugging Face |
| Otras alternativas de escritura creativa y roleplay | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de modelos comparables de la misma categoría (mismo tamaño o misma tarea) para una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si permite uso comercial o si impone restricciones; es un bloqueo para producción hasta consultar al autor.
- El recuento de parámetros no está verificado; el tamaño del repositorio es de 154,9 GB, lo que sugiere múltiples pesos o formatos no detallados.
- Marcado como no apto para todas las audiencias (`not-for-all-audiences`): incluye contenido adulto y temas maduros, requiere control de edad y moderación si se expone a usuarios.
- Riesgo de alucinación: no evaluado con benchmarks de fidelidad factual; el foco del modelo es la prosa creativa, no la exactitud factual.
- Sesgos: no documentados por el autor; el entrenamiento en literatura del siglo XIX puede introducir sesgos históricos, de género y culturales propios de la época.
- Contexto: la longitud de ventana no está declarada, lo que impide estimar su comportamiento en conversaciones largas.
- Idiomas: solo inglés y español; no hay datos de rendimiento en otras lenguas.
- Cadena de pensamiento: el uso de etiquetas think con DRY activo puede penalizar la prosa final; el autor recomienda DRY=0.
- Inferencia en hardware de consumo requiere cuantización y offload MoE a CPU, lo que puede afectar al rendimiento en contextos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-DPO
- Modelo base: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat
- Dataset DPO SFW: https://huggingface.co/datasets/alphawolfdev/Sundance-26B-DPO-SFW
- Dataset Timberline: disponible como referencia en la model card (`alphawolfdev/Timberline-Bilingual-Western-Frontier-Narrative-Dataset`)
- Dataset Penny: disponible como referencia en la model card (`alphawolfdev/The-Irish-Penny-Journal`)
- Paper, blog o demo: no disponibles en la información proporcionada.
