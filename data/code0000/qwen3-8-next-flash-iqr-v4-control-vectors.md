# Code0000/qwen3.8-next-flash-iqr-v4-control-vectors

## Resumen

Este repositorio no contiene un modelo de lenguaje completo, sino un paquete de vectores de control (control vectors) para el modelo base StillDeadcode/qwen3.8-next-flash-iqr-v4, un transformer MoE de la familia Qwen3.8. Lo publica el usuario Code0000 bajo licencia Apache 2.0 y su función es modificar el comportamiento del modelo base mediante activation steering, sin reentrenar los pesos. El bundle se denomina CAST v3 y está diseñado para el runtime Radiance (PR #932), que aplica las intervenciones sobre las activaciones internas durante la inferencia.

El paquete incluye ocho expertos de dominio, tres puertas (gates) por token y un mecanismo de salida temprana de la fase de razonamiento con etiquetas think. Su relevancia práctica es que permite ajustar estilo, disciplina de formato y uso de herramientas en un modelo ya cuantizado, transfiriéndose entre cuantizaciones IQ4R, IQ5R, IQ8R y BF16 del mismo modelo base. El autor advierte que la evaluación se limita a subconjuntos reducidos (n=25 por dominio) y que pueden existir regresiones no detectadas en otras tareas.

El modelo base declara 48 capas, hidden_dim de 2560 y arquitectura de cuatro flujos (hc=4), pero los parámetros totales reportados en safetensors (829.440) corresponden al artefacto de vectores, no al modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de control (activation steering) sobre transformer MoE; runtime Radiance CAST v3 |
| Parametros totales | 829.440 (artefacto de vectores); modelo base no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Compatible con IQ4R, IQ5R, IQ8R y BF16 del modelo base; el bundle se distribuye en GGUF |
| Idiomas soportados | no disponible (el modelo base no declara idiomas en la informacion proporcionada) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (control-vector.gguf) mas fichero de configuracion JSON |

## Arquitectura y entrenamiento

El bundle aplica steering sobre una banda de seis capas (16 a 21) del modelo base, con normalizacion por capa de la norma del estado oculto. En la capa 16 se sitúa un router con ocho rutas (anti_overthink, security_audit, didactic_explainer, structured_format, source_grounded, deep_reasoning, math_formal, shell_devops_cli) que obtuvo un Macro-F1 de 0,8708 y una tasa de acierto de ruta del 84,2 % en validacion. Además hay tres gates por token: loop_brake (PID con fuga), cjk_guard y code_syntax_guard, pensados para frenar bucles, fugas de caracteres CJK y errores de sintaxis en código.

La fase de razonamiento se modula con anti_overthink en modo aditivo, con salida temprana de la fase think a partir de 192 tokens y un mecanismo Zero-KV sensible al esfuerzo. La fase de respuesta usa geodesic_cosine_clamp con objetivos de coseno calibrados por capa. El guard OOD está desactivado intencionadamente (ood_rank 0, ood_max_dist 0.0) para evitar abstenciones falsas en arquitecturas de cuatro flujos. No se documentan datos de entrenamiento, número de tokens ni uso de RLHF o DPO; el método es de intervención post-hoc sobre activaciones, no de ajuste fino.

## Capacidades

- Ajuste de estilo anti-slop: reduce respuestas vacías o genéricas (WildBench de 0,3532 a 0,9418).
- Razonamiento científico de posgrado: mejora en GPQA de 0,52 a 0,80 con un 26,5 % menos de tokens.
- Seguimiento de instrucciones y formato estructurado: IFEval de 0,68 a 0,82.
- Tool calling y function calling: BFCL de 0,68 a 0,72, con la ruta shell_devops_cli para tareas de CLI y DevOps.
- Control de verbosidad: Short-QA sin inflación de longitud (tasa de blowup del 0,0 %).
- Modos especializados por ruta: explicación didáctica, auditoría de seguridad, razonamiento profundo y matemáticas formales.
- Salvaguardas por token: freno de bucles, guardia CJK y guardia de sintaxis de código.
- Salida temprana del modo de razonamiento mediante etiquetas think y umbral de 192 tokens.

## Casos de uso

- Atención al cliente automatizada: la ruta didactic_explainer y el clamp de coseno mantienen respuestas claras y concisas, con el gate loop_brake evitando respuestas circulares en conversaciones multi-turno.
- Generación de código en producción: el gate code_syntax_guard y la ruta shell_devops_cli reducen errores de sintaxis y mejoran la calidad de scripts de despliegue en pipelines de CI/CD.
- Asistentes con tool calling: la mejora en BFCL permite integrar el modelo en agentes que invocan APIs, con la ruta structured_format forzando salidas JSON válidas.
- Auditoría de seguridad de código: la ruta security_audit orienta el modelo a revisar vulnerabilidades con un sesgo hacia el análisis y la cita de fuentes.
- Razonamiento científico y técnico: la mejora en GPQA y la ruta deep_reasoning lo hacen adecuado para asistencia en investigación, con menor consumo de tokens que el modelo sin steering.
- Despliegue en local con cuantización: al ser independiente de la cuantización, el bundle se aplica sobre IQ4R en GPUs de consumo para prototipos y pruebas.
- Control de formato en documentación: la ruta source_grounded y el clamp de estilo reducen el relleno en resúmenes técnicos y fichas de producto.

## Benchmarks y rendimiento

Evaluación con 150 prompts reservados (n=25 por dominio), 0 errores, comparando modelo con y sin steering:

| Dominio (n=25) | Stock | Steered | Delta | Tokens stock | Tokens steered | Delta tokens |
|---|---:|---:|---:|---:|---:|---:|
| WildBench (estilo) | 0,3532 | 0,9418 | +58,86 pp | 3.466,7 | 3.256,7 | -6,1 % |
| GPQA (ciencia) | 0,5200 | 0,8000 | +28,00 pp | 2.870,9 | 2.108,6 | -26,5 % |
| IFEval (instrucciones) | 0,6800 | 0,8200 | +14,00 pp | 1.436,4 | 1.232,6 | -14,2 % |
| BFCL (tool calling) | 0,6800 | 0,7200 | +4,00 pp | 282,5 | 325,6 | +15,2 % |
| SimpleQA (hechos) | 0,2000 | 0,2000 | +0,00 pp | 1.354,9 | 1.209,5 | -10,7 % |
| Short-QA (control) | 1,0000 | 1,0000 | +0,00 pp | 37,8 | 38,0 | +0,5 % |
| Media macro (150 prompts) | 0,5722 | 0,7470 | +17,48 pp | 1.574,9 | 1.361,8 | -13,5 % |

Tasas adicionales: slop en WildBench 0,0 %, fuga CJK 0,0 %, degeneración 0,0 % y blowup de verbosidad en Short-QA 0,0 %. No hay comparación con modelos alternativos en la información disponible.

## Requisitos de hardware

- VRAM: depende del modelo base cuantizado; el bundle de vectores ocupa menos de 1 MB (repo de 0,0 GB) y no añade requisitos significativos.
- GPU recomendadas: las que soporten el modelo base en Radiance; no se especifican en la información disponible.
- GPU de consumo: viable si el modelo base cabe en IQ4R o IQ5R en la GPU del usuario; no se detalla el umbral exacto.
- Despliegue: requiere el runtime Radiance con CAST v3 (PR #932); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el steering reduce tokens generados entre un 6 % y un 26 % en varios dominios, lo que puede reducir el tiempo total de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Este bundle (CAST v3) | Vectores de control | 829.440 | no disponible | Apache 2.0 | Requiere Radiance; transferible entre cuantizaciones |
| Modelo base qwen3.8-next-flash-iqr-v4 | MoE | no disponible | no disponible | no disponible | Sin steering; referencia de comparación |
| Alternativas de steering (p. ej. repeng, CAA) | Vectores de control | variable | no disponible | variable | No se dispone de datos comparativos en la información |

No se dispone de benchmarks comparativos con otros bundles de control en la información proporcionada.

## Limitaciones y advertencias

- Evaluación limitada: solo 25 prompts por dominio; pueden existir regresiones no detectadas en otros benchmarks o cargas de trabajo.
- Dependencia del runtime: requiere Radiance CAST v3 (PR #932); no funciona en vLLM, llama.cpp u otros motores sin adaptación.
- SimpleQA sin mejora: la precisión factual se mantiene en 0,20, por lo que el riesgo de alucinación persiste.
- Guard OOD desactivado: en arquitecturas hc=4 no hay abstención por fuera de distribución, lo que puede producir respuestas inseguras en entradas atípicas.
- Idiomas no declarados: no hay información sobre cobertura multilingüe; el gate cjk_guard sugiere problemas con caracteres CJK.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones propias no indicadas.
- Sin datos de sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad más allá del control Short-QA.

## Enlaces

- Hugging Face: https://huggingface.co/Code0000/qwen3.8-next-flash-iqr-v4-control-vectors
- Modelo base: https://huggingface.co/StillDeadcode/qwen3.8-next-flash-iqr-v4
- PR de Radiance CAST v3: https://codeberg.org/StillDeadcode/radiance/pulls/932
- Métricas completas: benchmark_summary.json (incluido en el repositorio)
