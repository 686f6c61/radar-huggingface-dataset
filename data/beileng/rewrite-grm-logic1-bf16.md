# beileng/rewrite-grm-logic1-bf16

## Resumen

`rewrite-grm-logic1-bf16` es un modelo de recompensa generativo por pares (Pairwise GenRM) en chino, desarrollado por el usuario beileng, especializado en la tarea de reescritura de novelas para eliminar el estilo "de IA" (去 AI 味). Se construye mediante ajuste fino con LoRA en precisión BF16 sobre el modelo base `Qwen/Qwen4-35B-A3B`, una arquitectura MoE de 56.823 millones de parámetros totales. El modelo recibe un texto original y dos candidatos de reescritura (A y B), produce un análisis razonado y emite un veredicto en cuatro niveles: `[[A++]]`, `[[A+]]`, `[[B+]]` o `[[B++]]`.

La versión `logic` se centra en detectar errores lógicos y factuales (inversión de causalidad, contradicciones en personajes o escenario, problemas de pronombres y sujeto-objeto, saltos temporales o de objetos entre párrafos, graves errores gramaticales y copia extensa del original), tratando la calidad estilística como criterio secundario. Es el modelo de recompensa de la siguiente fase de aprendizaje por refuerzo BRPO sobre `rewrite4-flash`. Su relevancia radica en que proporciona una señal de recompensa estructurada y con razonamiento explícito para pipelines de RLHF/RL en tareas de escritura creativa en chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4, `qwen4_moe`) con atención y capas de expertos; detalles internos no disponibles |
| Parametros totales | 56.823.261.843 (56,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (configuración recomendada `--max-model-len 16384`); entrenamiento con secuencias de 11.520 tokens |
| Tipos de cuantizacion | BF16 (pesos fusionados); el autor publica además variantes FP8 y LoRA |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B`, un transformer MoE de Qwen4 con 56,8 mil millones de parámetros totales. Sobre esa base se aplicó un ajuste fino con LoRA en BF16, con rangos diferenciados por proyección: `q_proj=12`, `k_proj=16`, `v_proj=16`, `o_proj=16`, `in_proj_qkv=12`, `in_proj_z=12`, `out_proj=16`, `shared_gate=12`, `shared_up=12`, `shared_down=24` y `expert_down=8`. Los rangos se determinaron tras un sondeo inicial con rango 64 durante 75 pasos y el análisis del espectro de valores singulares tras aplicar teoría de matrices aleatorias para eliminar ruido. El total de parámetros entrenables fue de 226,5 millones.

El conjunto de entrenamiento `rewrite-grm-logic-v1` contiene 1.834 ejemplos (917 victorias de A y 917 de B; distribución en cuatro niveles de 251 / 666 / 667 / 250), generados con el profesor 4-Argon. La pérdida es entropía cruzada con peso uniforme 1.0 sobre toda la secuencia `[[veredicto]]`. Se entrenó durante 2 épocas (460 pasos) con批次 de 8 ejemplos (estrictamente 4 victorias de A y 4 de B, estratificados por registro y fuerza), tasa de aprendizaje 6e-5 con programación WSD (calentamiento de 28 pasos, atenuación 1-sqrt durante 138 pasos desde el paso 322) y longitud de secuencia 11.520 sin truncamientos. El entrenamiento se realizó en una RTX PRO 6000 Blackwell de 96 GB a aproximadamente 31,5 segundos por paso. La entropía cruzada de la cadena de pensamiento en validación (100 ejemplos) descendió de 1,1744 en el paso 75 a 1,0197 en el paso 460, sin repuntes, por lo que se seleccionó el paso final.

## Capacidades

- Evaluación comparativa por pares de dos reescrituras (A y B) de un texto original, con veredicto en cuatro niveles (`[[A++]]`, `[[A+]]`, `[[B+]]`, `[[B++]]`).
- Generación de una cadena de razonamiento previa al veredicto (etiquetas think), útil como señal interpretable en RL.
- Detección de errores lógicos y factuales: causalidad invertida, contradicciones de personaje o escenario, confusión de pronombres y papeles sujeto-objeto, saltos temporales o de objetos entre párrafos, errores gramaticales graves y copia extensa del original.
- Evaluación de calidad estilística como criterio secundario.
- Capacidad de servir como función de recompensa en aprendizaje por refuerzo (BRPO), con regla de agregación: veredicto `++` directo como ±1; veredicto `+` con doble evaluación intercambiando A y B y asignando ±1 solo si ambas coinciden, 0 en caso contrario.
- Soporte de modo de razonamiento mediante `--reasoning-parser qwen4` en vLLM.
- Capacidades multilingües: solo chino.
- No se documentan capacidades de visión, audio, tool calling ni uso como agente.

## Casos de uso

- Modelo de recompensa en RLHF/BRPO para reescritura de novelas: el modelo puntúa pares de candidatos generados por el actor (`rewrite4-flash`) y proporciona señal de recompensa con regla de agregación robusta basada en doble evaluación con intercambio de A y B.
- Filtrado de datos sintéticos de reescritura: en un pipeline de generación masiva de reescrituras, el modelo compara cada candidato contra una referencia y descarta los que contienen errores lógicos o copia extensa del original.
- Control de calidad editorial en chino: revisión automatizada de reescrituras de manuscritos antes de publicación, detectando contradicciones de trama, saltos temporales y errores gramaticales graves.
- Evaluación de sistemas de reescritura "anti-IA": comparar dos versiones de un mismo sistema o dos prompts distintos sobre el mismo conjunto de textos originales para elegir la configuración con mejor puntuación lógica.
- Generación de conjuntos de datos de preferencias: usar los veredictos del modelo para construir pares (elegido, rechazado) destinados a entrenar modelos de reescritura en fases posteriores.
- Investigación sobre jueces generativos: analizar la cadena de razonamiento producida por el modelo para estudiar qué tipos de errores detecta y cómo justifica sus veredictos en tareas de escritura creativa en chino.
- Auditoría de alineación en escritura creativa: cuantificar la tasa de errores lógicos introducidos por un modelo generador al reescribir textos largos, usando el modelo como evaluador automático.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluación está en curso y que los resultados se añadirán tras completar el muestreo múltiple en validación. El único dato cuantitativo publicado es la entropía cruzada de la cadena de pensamiento en validación (100 ejemplos):

| Paso | val `cot_ce` | NSFW | SFW |
|---|---|---|---|
| 75 | 1,1744 | 1,172 | 1,178 |
| 150 | 1,0973 | 1,093 | 1,104 |
| 225 | 1,0607 | 1,055 | 1,069 |
| 300 | 1,0400 | 1,034 | 1,048 |
| 375 | 1,0246 | 1,018 | 1,034 |
| 450 | 1,0203 | 1,014 | 1,029 |
| 460 | 1,0197 | 1,014 | 1,029 |

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los 56,8 mil millones de parámetros ocupan aproximadamente 113,7 GB de pesos, por lo que se necesita al menos una GPU de 140-160 GB o varias GPU en paralelo. El tamaño del repositorio es de 113,7 GB.
- GPU recomendadas: A100 80 GB en configuración multi-GPU (2 unidades), H100 80 GB (2 unidades) o RTX PRO 6000 Blackwell 96 GB (2 unidades). El autor entrenó con una única RTX PRO 6000 Blackwell 96 GB usando LoRA, no el modelo completo en BF16.
- Cabe en GPU de consumo: no en BF16. Las variantes cuantizadas (FP8 publicada por el autor, o cuantizaciones GGUF de terceros no disponibles en la información) podrían reducir el requisito, pero no hay datos publicados de VRAM para esas variantes.
- Opciones de despliegue: vLLM, con el comando recomendado `vllm serve beileng/rewrite-grm-logic1-bf16 --served-model-name grm --max-model-len 16384 --language-model-only --trust-remote-code --reasoning-parser qwen4`. Sin `--reasoning-parser qwen4`, las peticiones deben incluir `"skip_special_tokens": false` para no perder las etiquetas think. No se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El autor reporta 31,5 segundos por paso de entrenamiento con批次 de 8 y secuencia de 11.520 tokens en una RTX PRO 6000 Blackwell 96 GB, dato de entrenamiento y no de inferencia.

## Comparativa con modelos similares

No se dispone de datos públicos de benchmarks de este modelo ni de modelos comparables de la misma categoría (jueces generativos por pares para reescritura en chino) en la información proporcionada. La comparativa se limita a variantes del mismo autor:

| Modelo | Formato | Licencia | Notas |
|---|---|---|---|
| rewrite-grm-logic1-bf16 | BF16 safetensors | Apache 2.0 | Pesos fusionados, versión de referencia |
| rewrite-grm-logic1-fp8 | FP8 | Apache 2.0 | Variante cuantizada en FP8 |
| rewrite-grm-logic1-lora | LoRA | Apache 2.0 | Adaptador LoRA sobre Qwen4-35B-A3B |

## Limitaciones y advertencias

- Los datos de entrenamiento se centran en "duelos lógicos" (un candidato con defecto grave y otro sin defectos graves); la capacidad de juzgar entre dos reescrituras sin defectos lógicos y solo con diferencias de estilo no se ha entrenado específicamente.
- El formato de entrada es fijo: cambiar la plantilla de prompt o el formato del resumen JEV afecta al rendimiento. El modelo espera una única mensaje `user` con las plantillas `PROMPT_STUDENT_NSFW.txt` / `PROMPT_STUDENT_SFW.txt` y los campos `{{JEV_OVERVIEW}}`, `{{ORIGINAL}}`, `{{CAND_A}}` y `{{CAND_B}}`.
- Solo se ha entrenado y probado en el escenario de reescritura de novelas en chino; no hay validación en otros idiomas ni en otros dominios.
- Los datos de entrenamiento y evaluación incluyen muestras de novelas para adultos (NSFW); el modelo está dirigido a investigadores y desarrolladores mayores de 18 años y marcado como `not-for-all-adult` en el Hub.
- El autor declara que el modelo es solo para fines de investigación y que no debe usarse para generaciones ilegales o que infrinjan normas.
- Riesgo de alucinación en la cadena de razonamiento: no se han publicado benchmarks que cuantifiquen la precisión del veredicto ni la tasa de falsos positivos o negativos.
- Licencia Apache 2.0: permite uso comercial, pero el autor restringe el uso a fines de investigación en la declaración de la model card; conviene revisar la compatibilidad entre ambas declaraciones antes de un despliegue comercial.
- Sin resultados de benchmarks publicados: no se puede verificar el rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/rewrite-grm-logic1-bf16
- Variante FP8: https://huggingface.co/beileng/rewrite-grm-logic1-fp8
- Variante LoRA: https://huggingface.co/beileng/rewrite-grm-logic1-lora
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/beileng/rewrite-grm-logic-v1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
