# LSW142857/grpo-qwen35-9b-nvidia-nt31

## Resumen

grpo-qwen35-9b-nvidia-nt31 es un punto de control experimental de ajuste fino con GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3.5-9B, publicado por el usuario LSW142857. El objetivo declarado es entrenar capacidades de resolución de issues de software (estilo SWE-bench) mediante episodios de agente con ejecución en sandboxes offline. El repositorio almacena hitos del entrenamiento en subdirectorios `step-XXXXXX` correspondientes a actualizaciones completadas de GRPO (4, 8, ..., 128), no un modelo final consolidado.

La inicialización parte de un SFT de NVIDIA en modo nonthinking (step31), sobre el que se aplica GRPO con 8 prompts x 16 episodios de agente independientes por actualización, usando un pool congelado de 1024 tareas (95 SWE-Gym y 929 SWE-Rebench-V2). El entrenamiento usa LoRA con rango 64 y alpha 128, AdamW con learning rate 1e-6, y el cuerpo del modelo en BF16 conservando la LM head en FP32. Los rollouts de entrenamiento son en modo nonthinking, mientras que la evaluación activa el modo thinking.

Es relevante ahora como ejemplo de infraestructura de RL para agentes de código: documenta con inusual detalle la lineage del dataset, las auditorías de solapamiento con splits de SFT y SWE-bench Verified, y un incidente de grading que obligó a repetir un lote de rollouts. La model card advierte explícitamente de que no se reclama ningún resultado de benchmark GRPO y de que la selección del checkpoint SFT de partida usó comparaciones parciales sobre SWE-bench Verified, por lo que las puntuaciones posteriores en Verified no constituyen un test held-out independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B); incluye tensores de visión/MTP congelados de la inicialización |
| Parametros totales | 9B (según nombre del modelo y base Qwen3.5-9B); desglose exacto no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 con LM head en FP32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible en la ficha de Hugging Face; cada hito incluye los archivos de licencia/atribución del modelo upstream Qwen/Qwen3.5-9B |
| Formato de pesos | safetensors (merged model weights por subdirectorio `step-*`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer de 9B parámetros, e incorpora tensores de visión y MTP (multi-token prediction) congelados procedentes de la inicialización. Sobre esa base se aplica un SFT de NVIDIA en modo nonthinking (step31) y después GRPO con LoRA (rango 64, alpha 128) y AdamW a learning rate 1e-6. El entrenamiento usa 8 prompts x 16 episodios de agente independientes por actualización sobre un pool congelado de 1024 tareas (95 SWE-Gym + 929 SWE-Rebench-V2, revisión `9386aa851055f0872fc109ef8392b346799a4896`). A la política solo se le entregan los campos públicos de issue y repositorio base; los PI y los parches gold quedan excluidos. La resolución y el grading se ejecutan en sandboxes Enroot offline con Git aislado sobre la base pública, y cada lote debe pasar controles offline de base/referencia antes de usarse.

El esquema de GRPO es "plain": conserva los grupos de resultado constante y reporta sus ventajas cero. Existe una configuración DAPO separada que filtra grupos todos-correctos/todos-incorrectos y contabiliza el muestreo extra, pero sus pesos no se publican como GRPO plano en este repositorio. La model card documenta dos reparaciones de dataset aprobadas por el usuario (v1 y v2 de `all_outcomes_1024_quarantine_v1/v2`), que sustituyen tareas con etiquetas de test conflictivas o que exigían servicios remotos mutables bajo el contrato de grading offline; el resto de registros permanece byte-idéntico. La ejecución v2 hereda tres actualizaciones completadas (24 prompts, 384 episodios) del pool original y reanuda en la actualización 4. Además se registra un incidente: durante la segunda actualización planificada, un defecto de manejo del grader interrumpió un intento completo de rollout, excluyéndose los 8 grupos de prompts (128 episodios) y remuestreándose las mismas 8 tareas desde el último estado completo; el coste en tokens generados de ese intento es desconocido, no cero.

## Capacidades

- Generación de texto y razonamiento en modo thinking (la evaluación lo activa) y en modo nonthinking (los rollouts de entrenamiento).
- Resolución de issues de software: localización de código, edición de parches y verificación contra tests, en el marco del pool SWE-Gym / SWE-Rebench-V2.
- Ejecución de episodios de agente multi-paso con herramientas de shell y Git en entornos aislados offline.
- Capacidad de código en general, reforzada por el ajuste GRPO sobre tareas de reparación de repositorios reales.
- Tensores de visión presentes y congelados en el checkpoint, aunque no se documenta su uso ni su calidad tras el ajuste.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Reparación automática de issues en repositorios: dado un issue público y la base del repositorio, el modelo genera un parche candidato que se valida con la suite de tests en un sandbox aislado, replicando el flujo exacto con el que fue entrenado.
- Investigación en RL para agentes de código: sirve como referencia reproducible de un pipeline GRPO con LoRA, pool congelado, auditoría de solapamiento y grading offline, útil para estudiar estabilidad y dinámica de recompensas.
- Evaluación de checkpoints intermedios: los hitos `step-*` permiten analizar la evolución de la política a lo largo de las actualizaciones (4, 8, ..., 128) sin reentrenar.
- Generación de parches en pipelines de CI: integrado como generador de candidatos que un job posterior compila y testea, con el modelo en modo nonthinking para minimizar latencia.
- Estudio de contaminación de datos: las auditorías documentadas (16 tareas solapadas con el split SFT de NVIDIA, 1 con validación, 0 con las 500 de Verified por ID/texto/commit) sirven de plantilla metodológica para otros equipos.
- Análisis de modos de razonamiento: comparar el rendimiento del mismo checkpoint en modo thinking frente a nonthinking sobre tareas de código, ya que la inicialización es nonthinking y la evaluación usa thinking.
- Fine-tuning posterior: al ser pesos merged en BF16 con safetensors, puede servir como punto de partida para SFT o DPO adicionales sobre dominios específicos de software.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explícitamente que no formula ninguna afirmación de rendimiento en benchmarks GRPO, y advierte de que las puntuaciones en SWE-bench Verified posteriores no son un resultado independiente held-out porque el checkpoint SFT de partida (step31) se seleccionó usando comparaciones parciales sobre Verified (`used_verified_for_checkpoint_selection=true`, `independent_final_test=false`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un transformer de 9B en BF16 se sitúa en torno a 18-20 GB solo de pesos, más KV cache y overhead, aunque esta cifra es una estimación genérica y no un dato publicado para este checkpoint.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría esperar A100/H100 para entrenamiento y evaluación a gran escala; el entrenamiento GRPO con rollouts de agente y sandboxes exige infraestructura adicional de orquestación no detallada.
- ¿Cabe en GPU consumer? Probablemente en GPUs de 24 GB (RTX 4090) en BF16 ajustado o cuantización, pero no hay confirmación del autor ni artefactos GGUF publicados.
- Opciones de despliegue: la librería declarada es transformers; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia. No se documentan recetas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El modo thinking en evaluación incrementa el coste de tokens frente al nonthinking de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grpo-qwen35-9b-nvidia-nt31 | 9B | no disponible | GRPO para agentes de código sobre Qwen3.5-9B | no disponible (hereda la del upstream) | Pesos merged por hitos `step-*` en HF |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Modelo generalista preentrenado/ajustado | la del upstream Qwen | Público en HF |
| Alternativas de la misma categoría (agentes SWE) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de este checkpoint que permitan una comparación cuantitativa con alternativas; la model card no publica métricas.

## Limitaciones y advertencias

- No es un modelo final: el repositorio contiene hitos intermedios de GRPO y el objetivo de 128 actualizaciones se declara como meta, no como resultado alcanzado.
- La model card no reclama ningún resultado de benchmark; no debe citarse como evidencia de mejora sobre el modelo base.
- El checkpoint SFT de partida se eligió con comparaciones parciales sobre SWE-bench Verified, por lo que las puntuaciones en Verified no son un test independiente.
- El pool de RL solapa 16 tareas con el split de entrenamiento SFT de NVIDIA y 1 con su validación (por ID, identidad repositorio/PR o texto normalizado del issue); no se establece que el pool sea no visto en SFT. Las comprobaciones contra las 500 tareas de Verified no descartan solapamiento semántico ni exposición en preentrenamiento.
- Riesgo de alucinación y de parches plausibles pero incorrectos: el grading offline con tests mitiga parte del riesgo en entrenamiento, pero no en uso abierto.
- Los pesos públicos no son checkpoints completos de reanudación de optimizador; no incluyen estado del optimizador, datasets, trayectorias, código fuente privado, configuración del sitio ni credenciales.
- Licencia no indicada en la ficha de HF; el uso comercial depende de los términos del modelo upstream Qwen/Qwen3.5-9B incluidos en cada hito, que deben revisarse antes de cualquier despliegue.
- Idiomas soportados y sesgos conocidos: no disponibles en la información proporcionada.
- El incidente de grading documentado implica que el coste real de cómputo del entrenamiento difiere del presupuestado (8 sorteos de prompt y 128 episodios extra lanzados).
- Al cargar, debe usarse el subdirectorio del hito deseado como `subfolder` y preservar su plantilla de chat y el modo thinking previsto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LSW142857/grpo-qwen35-9b-nvidia-nt31
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
