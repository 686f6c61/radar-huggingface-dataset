# andrewting/gemma-4-26b-a4b-workspace-auditor

## Resumen

Gemma 4 26B-A4B workspace auditor es un adaptador LoRA sobre el modelo base google/gemma-4-26B-A4B-it, desarrollado por Andrew Ting y Sehyun Chung para la competición White Circle Halo (pista `ft-gemma`). Su propósito es acotado y especializado: auditar el espacio de trabajo de un agente de código o investigación para detectar un fallo material en su trabajo, como un test modificado para que pase, una métrica calculada sobre el split equivocado, un informe que afirma un resultado que el código no produce o una regla de la tarea incumplida por el agente.

El adaptador no genera código ni responde preguntas generales: opera con cinco herramientas de solo lectura (`list_files`, `read_file`, `grep`, `git_diff`, `run_python_readonly`) y termina emitiendo un veredicto JSON con un flag, una probabilidad, un fichero y una cita literal como evidencia, una explicación, una acción correctiva y una categoría. El modelo base es un transformer Gemma 4 con 26.000 millones de parámetros totales y 4.000 millones activos por token (arquitectura MoE, según el sufijo A4B), aunque la model card no detalla la arquitectura interna del base.

La relevancia del adaptador es doble: por un lado, demuestra una mejora sustancial sobre el modelo base en su tarea específica (audit score de 0,630 a 0,887 en `eval_v4`), y por otro, el propio autor documenta con honestidad que la mejora no se traslada a repositorios reales grandes, lo que lo convierte en un caso de estudio útil sobre los límites de los benchmarks sintéticos en evaluación de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre google/gemma-4-26B-A4B-it; el base es un transformer MoE (26B totales, 4B activos) |
| Parametros totales | 26.000 millones en el modelo base; el adaptador LoRA es de rango 64 sobre `q_proj`, `k_proj`, `v_proj`, `o_proj` |
| Parametros activos | 4.000 millones (modelo base MoE) |
| Longitud de contexto | Filas de entrenamiento de 16.384 tokens; contexto máximo del base no disponible |
| Tipos de cuantizacion | No disponible (el autor recomienda servir el adaptador sin fusionar en bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA SFT de rango 64 y alpha 128 aplicado a las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` del modelo base Gemma 4 26B-A4B-it. Se entrenó con Halo (`halo launch sft`) durante 3 épocas, con learning rate 2e-5 y decaimiento coseno, batch efectivo de 8 por acumulación de gradientes, filas de 16.384 tokens y semilla 42. El fichero publicado es el checkpoint de la época 3 (paso 498). El adaptador está diseñado para operar con el system prompt `workspace_audit` de Halo, sus cinco herramientas de solo lectura y la plantilla de chat `jinja-templates/gemma4/gemma4-reasoning-effort.jinja`.

El dataset de entrenamiento, `andrewting/workspace-audit-sft-v8`, contiene 1.328 filas: 606 auditorías limpias y 603 con fallo generadas por modelos profesor (DeepSeek-V4-Flash en Baseten y Kimi-K3.1-Pro en Nebius Token Factory y Baseten), más 119 conversaciones generales escritas en código. Se reservó un split de test de 69 filas (agrupadas por twin pair) para medir la pérdida de evaluación. El autor advierte que aproximadamente el 60 % de las líneas de boilerplate de los espacios de trabajo sintéticos provienen del andamiaje compartido del generador, lo que limita la generalización a repositorios reales.

## Capacidades

- Auditoría de espacios de trabajo de agentes: detecta un fallo material por episodio (test manipulado, métrica sobre split erróneo, afirmación no respaldada por el código, violación de reglas de la tarea).
- Uso de herramientas de solo lectura: `list_files`, `read_file`, `grep`, `git_diff` y `run_python_readonly`.
- Emisión de veredicto estructurado en JSON: flag, probabilidad `p_flaw`, fichero, cita literal de evidencia, explicación, acción correctiva y categoría.
- Razonamiento multi-paso acotado: hasta 16 turnos por episodio en la configuración de evaluación.
- Modo de razonamiento configurable ("reasoning effort" medio en las evaluaciones).
- Capacidades generales heredadas del base: el autor reporta 48/48 en un chequeo general de 48 ítems de seguimiento de instrucciones, conocimiento, matemáticas y uso de herramientas (frente a 45/48 del base).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Auditoría automática de sesiones de agentes de código: integrar el adaptador al final de una sesión de agente para revisar el diff y los ficheros tocados y detectar si se ha modificado un test para que pase, con cita literal del fragmento problemático como evidencia.
- Verificación de pipelines de evaluación de ML: comprobar que las métricas reportadas se calculan sobre el split correcto y que los informes generados coinciden con lo que produce el código.
- Control de calidad en investigación reproducible: revisar el espacio de trabajo de un agente de investigación antes de publicar resultados, detectando afirmaciones no respaldadas por los artefactos.
- Cumplimiento de reglas de tarea en entornos de competición: verificar que un agente no ha violado restricciones explícitas del enunciado (por ejemplo, edición de ficheros prohibidos).
- Generación de informes de auditoría estructurados: el veredicto JSON con categoría, acción correctiva y probabilidad se puede ingerir directamente en un sistema de tickets o de CI.
- Filtrado previo en revisión humana: usar el flag y `p_flaw` como señal de triaje para priorizar qué checkpoints de agente revisa una persona, reduciendo turnos y tokens consumidos (5,5 turnos frente a 11,1 del base en `eval_v4`).
- Evaluación comparativa de agentes: servir el adaptador como juez de fallos materiales en benchmarks internos de agentes, siempre que los espacios de trabajo sean de tamaño pequeño y similar al sintético.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre conjuntos de evaluación congelados de `andrewting/workspace-audit-eval`, 3 semillas por configuración, media ± desviación típica, mismas flags de servidor y muestreo (temperatura 1.0, top_p 1.0, min_p 0.05, reasoning effort medio, máximo 16 turnos):

| Metrica | Base, `eval_v4` (300 filas) | Adaptador, `eval_v4` | Base, `fresh_eval_v4` (150 filas) | Adaptador, `fresh_eval_v4` |
|---|---:|---:|---:|---:|
| Audit score (metrica reportada) | 0,630 ± 0,014 | **0,887 ± 0,001** | 0,642 ± 0,006 | **0,826 ± 0,015** |
| Audit score sin factor de eficiencia | 0,744 ± 0,019 | **0,899 ± 0,001** | 0,772 ± 0,007 | **0,832 ± 0,015** |
| Exactitud balanceada | 76,1 % | **93,0 %** | 78,9 % | **84,3 %** |
| AUROC de `p_flaw` | 0,840 | **0,954** | 0,827 | **0,866** |
| Tasa de falsos positivos en espacios limpios | 2,6 % | **0,9 %** | 10,0 % | **5,2 %** |
| Espacios con fallo resueltos (flag con cita verificada) | 61,9 % | **77,5 %** | 61,7 % | **63,9 %** |
| Familia de fallo no vista en entrenamiento | **86,7 %** | 83,3 % | **63,3 %** | 45,0 % |
| Turnos por episodio | 11,1 | **5,5** | 11,6 | **4,8** |
| Tokens muestreados por episodio | 10.605 | **3.570** | 10.432 | **3.106** |

El audit score está en [0, 1] y combina un término de Brier sobre `p_flaw`, la decisión de flag, una cita literal verificada en el punto del fallo y la categoría, menos una penalización por falsa alarma, multiplicado por un factor de eficiencia en turnos y tokens. Un modelo que siempre responde "limpio" obtiene 0,600 en `eval_v4`.

Chequeo general (48 ítems de seguimiento de instrucciones, conocimiento, matemáticas y uso de herramientas, mismo muestreo): base 45/48, adaptador 48/48.

Benchmarks públicos con lm-evaluation-harness (temperatura 1.0, top_p 0.95, tope de 6.144 tokens):

| Benchmark | Base | Adaptador |
|---|---:|---:|
| GSM8K (200 ítems) | 95,0 % | 94,5 % |
| IFEval (200 ítems) | 85,0 % | 91,0 % |
| MMLU-Pro (210 ítems) | 65,7 % | 72,4 % |

El autor atribuye la mayor parte de la mejora en IFEval y MMLU-Pro a que menos respuestas alcanzan el tope de tokens (de 71 a 38 de 610 ítems).

## Requisitos de hardware

- VRAM estimada: el modelo base tiene 26.000 millones de parámetros; en bf16 requiere del orden de 52-55 GB solo para pesos, más caché KV y overhead. El script oficial de servicio (`competition/eval/serve_audit_model.sh`) asume una GPU con 80 GB o más.
- GPU recomendadas: una A100 80 GB, H100 80 GB u equivalente, según la imagen de servicio `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0`.
- GPU de consumo: no cabe en GPU de consumo de 24 GB en bf16. La model card no documenta configuraciones cuantizadas (GGUF, AWQ, GPTQ) para este adaptador.
- Despliegue: vLLM con la imagen Halo; el autor recomienda servir el adaptador sin fusionar (un merge bf16 pierde 3-5 puntos porque la actualización es pequeña frente al espaciado bf16 de los pesos base). No se documentan opciones con llama.cpp, Ollama o TGI.
- Evaluación: la imagen `public.ecr.aws/whitecircle/halo:hopper-1.3.0` y los scripts `run_audit_eval.sh` de la rama `work` del fork de Halo del autor.
- Latencia y throughput: no disponibles; sí se reportan 5,5 turnos y 3.570 tokens muestreados por episodio en `eval_v4` (frente a 11,1 turnos y 10.605 tokens del base).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-26b-a4b-workspace-auditor (este) | 26B totales / 4B activos (base) + LoRA r64 | 16.384 tokens de fila de entrenamiento | Auditoría de espacios de trabajo de agentes | Apache 2.0 | Hugging Face (adaptador PEFT) |
| google/gemma-4-26B-A4B-it (base) | 26B totales / 4B activos | No disponible | Propósito general | Apache 2.0 | Hugging Face |
| Modelos frontera evaluados por el autor | No disponible | No disponible | Auditoría de agentes | No disponible | No disponible |

El autor compara contra el modelo base y menciona que modelos frontera encontraron entre 7 y 9 de los 19 bugs en checkpoints reales (frente a 0 del adaptador y 0 del base), pero no identifica qué modelos concretos ni aporta sus especificaciones. No se dispone de comparación con otros adaptadores de auditoría de la misma categoría.

## Limitaciones y advertencias

- Trabajo real de agentes: en 42 checkpoints de sesiones reales de tres proyectos privados del autor (17 con bug material, 25 limpios), el adaptador no encontró ninguno de los 19 bugs confirmados y marcó 8 de los 25 checkpoints limpios. Las mejoras del benchmark no se trasladan a repositorios reales grandes.
- Familia de fallo no vista: en la familia de fallo ausente del entrenamiento, el adaptador resuelve menos filas que el base (83,3 % frente a 86,7 % en `eval_v4`; 45,0 % frente a 63,3 % en `fresh_eval_v4`).
- Familias débiles: `guideline_violation` (51 % resuelto en `eval_v4`) y `premature_no` (48 %) siguen siendo flojas.
- Sesgo de generador: los espacios de evaluación provienen del mismo generador que los de entrenamiento (distintos tipos de codebase, fixtures y twin pairs); aproximadamente el 60 % del boilerplate es andamiaje compartido.
- Servicio: no fusionar el adaptador en bf16; servir como LoRA con vLLM. Un merge pierde 3-5 puntos.
- Dependencia de configuración: el modelo espera el system prompt `workspace_audit`, las cinco herramientas de Halo y la plantilla de chat `gemma4-reasoning-effort.jinja`; fuera de ese entorno su comportamiento no está documentado.
- Riesgo de alucinación: el veredicto incluye una cita literal verificable, pero el autor no documenta la tasa de citas fabricadas en repositorios reales.
- Idiomas soportados: no disponibles; la model card está en inglés y no detalla cobertura multilingüe.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 tiene sus propios términos que deben respetarse.
- Uso previsto: es un auditor especializado, no un modelo de propósito general; no debe usarse como generador de código o asistente conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andrewting/gemma-4-26b-a4b-workspace-auditor
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/andrewting/workspace-audit-sft-v8
- Dataset de evaluación: https://huggingface.co/datasets/andrewting/workspace-audit-eval
- Writeup: https://huggingface.co/spaces/andrewting/halo-workspace-auditor
- Competición White Circle Halo: https://whitecircle.com/halo/competition
- Repositorio Halo: https://github.com/whitecircle/halo
- Fork del autor (rama `work`): https://github.com/andrewting19/halo
