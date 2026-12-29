# hwanchang00/Inkling-2-Mini-1226-SkillGym-2487-3ep

## Resumen
Inkling-2-Mini-1226-SkillGym-2487-3ep es un adaptador LoRA de tipo attention-only publicado por el usuario hwanchang00 sobre el modelo base thinkingmachines/Inkling-2-Mini. No es un modelo completo, sino un conjunto de pesos PEFT (el repositorio ocupa 0,2 GB) que se carga junto a los pesos y el tokenizador originales del modelo base. Se ha entrenado durante tres épocas mediante supervisión de ajuste fino (SFT) sobre la configuración SkillGym del dataset hwanchang00/skill_use_sft_matched_2487_1226, que contiene 2.487 trayectorias por época generadas con el arnés mini-swe-agent.

El adaptador está orientado a habilidades de agente: uso de herramientas, razonamiento multi-paso y ejecución de tareas en entornos tipo SkillGym. La arquitectura del base es un transformer con bucles recurrentes; el adaptador se aplica a los módulos de atención de sus 24 capas y reutiliza los parámetros en cada pasada recurrente, lo que lo hace interesante para quien quiera especializar un modelo agéntico sin reentrenar el backbone.

Su relevancia radica en que documenta de forma poco habitual un receta de ajuste con secuencias muy largas (hasta 262.144 tokens, sin truncamiento), entrenamiento con FSDP2 en 8 × H200 durante 7 h 10 min, y un export fusionado de 25.006.080 parámetros entrenables en 336 tensores BF16. Es un caso práctico de cómo adaptar un modelo agéntico de contexto largo con LoRA de rango 64 y vLLM como servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer con bucles recurrentes; atencion en 24 capas |
| Parametros totales | 25.006.080 parametros entrenables en el adaptador (el modelo base no se detalla en la informacion disponible) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens (sin truncamiento en entrenamiento) |
| Tipos de cuantizacion | No disponible; el adaptador se exporta en BF16 y se sirve con el base en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 336 tensores; `adapter_model.safetensors`), configuracion PEFT (`adapter_config.json`); checkpoints intermedios en tar.zst |

## Arquitectura y entrenamiento
El adaptador se entrena con LoRA de rango 64, alpha 128 y dropout 0, aplicado a las proyecciones de atención `*.attn.qkvr` y `*.attn.wo_ud`. Dado que el transformer base es recurrente y reutiliza los parámetros del adaptador en cada pasada, el export fusiona la actualización `qkvr` en seis proyecciones con factores de entrada compartidos; junto con `wo_ud` dan siete módulos objetivo LoRA en cada una de las 24 capas. El archivo exportado contiene 336 tensores BF16 y el recuento de parámetros incluye los factores de entrada repetidos. Los parámetros entrenables totales son 25.006.080.

Se usaron 2.487 trayectorias por época (109.097.701 tokens de entrada y 55.300.424 tokens supervisados de asistente por época), con longitudes p50/p90/máx de 38.834/74.675/229.807 tokens; todas caben en 262.144 tokens. El chat template oficial de Inkling renderizó cada conversación con definiciones de herramienta y effort de razonamiento 0,9; solo los tramos de asistente contribuyeron a la pérdida. Se empleó batch packing de 8 packs por actualización y 424 packs THD precomputados por época con alineación de 64 tokens. El optimizador fue Fused AdamW (betas 0,9 y 0,95, epsilon 1e-8, weight decay 0), LR máximo 5e-5 con 8 pasos de warmup y decaimiento coseno, clipping global 1,0, precisión BF16 con pesos maestros FP32 y semilla 1234. Framework: NeMo AutoModel con FSDP2 y atención Triton, ejecutado en 8 × H200 (CP8, EP8, TP1) con checkpointing de activaciones en 7 h 10 min. Pérdida media por época: 0,42461, 0,41491 y 0,41327 (último update de la época 3: 0,41339). El export final corresponde a la época 3, paso 159.

## Capacidades
- Generación de texto condicionada por el modelo base Inkling-2-Mini, con el chat template oficial.
- Uso de herramientas (tool use) y function calling, reforzado mediante SFT sobre trayectorias del arnés mini-swe-agent.
- Comportamiento de agente con razonamiento multi-paso en el entorno SkillGym.
- Secuencias de contexto largo: el adaptador se entrenó con entradas de hasta 262.144 tokens sin truncamiento.
- Effort de razonamiento configurable a nivel de chat template (entrenado con valor 0,9).
- Parsing de herramientas y de razonamiento en vLLM mediante `--tool-call-parser inkling` y `--reasoning-parser inkling`.
- Multilingüismo: no disponible en la información proporcionada.
- Visión y audio: deshabilitados por configuración en el ejemplo de servicio (`--limit-mm-per-prompt '{"image":0}'`); el adaptador es solo de texto.

## Casos de uso
- Ejecución de tareas agénticas en entornos tipo SWE: el adaptador se entrenó con trayectorias de mini-swe-agent y contexto hasta 262.144 tokens, lo que permite recorrer repositorios y ficheros grandes sin truncar dentro de una misma sesión.
- Asistentes con tool calling en producción: integrado en vLLM con `--enable-auto-tool-choice` y el parser de herramientas de Inkling, el adaptador puede atender peticiones que seleccionen el modelo `inkling-skillgym-ep3` para tareas que requieran invocar herramientas.
- Automatización de pipelines de desarrollo: los agentes basados en este adaptador pueden intercalar lecturas de fichero, ejecuciones y ediciones en tareas de varios pasos, aprovechando que solo se supervisaron los turnos de asistente.
- Fine-tuning reproducible en laboratorio: el repositorio publica `train_config.json`, YAML saneado y checkpoints de las épocas 1 y 2 con sumas SHA-256, útil para comparar el efecto de la receta entre épocas en un mismo modelo base.
- Investigación sobre LoRA en transformers recurrentes: los 336 tensores exportados y la fusión de `qkvr` en seis proyecciones con factores compartidos sirven para estudiar cómo se propaga un adaptador a través de pasadas recurrentes.
- Evaluación de robustez a contexto largo: las longitudes p90 de 74.675 tokens y máximo de 229.807 permiten medir degradación de comportamiento agéntico a medida que crece el contexto.
- Despliegue con múltiples adaptadores LoRA: vLLM permite cargar varios adaptadores (`--max-loras`, `--max-lora-rank 64`) sobre el mismo base, de modo que se puede alternar entre las épocas 1, 2 y 3 para comparativas en línea.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pérdida de entrenamiento por época (0,42461 / 0,41491 / 0,41327 de media sobre las actualizaciones) y pérdida del primer update (0,46310).

## Requisitos de hardware
- El adaptador pesa 0,2 GB, pero la inferencia exige cargar el modelo base completo thinkingmachines/Inkling-2-Mini en BF16; el requisito dominante es el del base, no el del adaptador.
- Entrenamiento documentado: 8 × H200 con CP8, EP8 y TP1, FSDP2, checkpointing de activaciones y atención Triton, en 7 h 10 min.
- VRAM de inferencia para el base: no disponible en la información proporcionada.
- GPU recomendadas: H200 (usada en entrenamiento) y GPUs de datacenter compatibles con BF16 y vLLM; recomendaciones concretas para inferencia no disponibles.
- Encaje en GPU de consumo: no disponible; la longitud de contexto de hasta 262.144 tokens hace inviable en la práctica el contexto máximo en GPUs de consumo.
- Opciones de despliegue: vLLM 0.35.0 (build con soporte de Inkling 2 Mini), con `--enable-lora --max-loras 1 --max-lora-rank 64 --lora-modules inkling-skillgym-ep3=./inkling-skillgym`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-1226-SkillGym-2487-3ep | 25.006.080 entrenables (LoRA) sobre base de tamaño no disponible | 262.144 | Apache 2.0 | Repo HF, 0 descargas, PEFT |
| thinkingmachines/Inkling-2-Mini (base) | No disponible en la informacion proporcionada | 262.144 (segun longitud usada en entrenamiento) | No disponible en la informacion proporcionada (ver model card del base) | Repo HF, revisión fijada `5703cc202c340ac1bfcaa761345d5fd4cfc1d21c` |
| SkillGym época 1 (checkpoints/epoch1.tar.zst) | Mismo adaptador, paso 53 | 262.144 | Apache 2.0 | Incluido en este repositorio |
| SkillGym época 2 (checkpoints/epoch2.tar.zst) | Mismo adaptador, paso 106 | 262.144 | Apache 2.0 | Incluido en este repositorio |

No se dispone de datos de benchmarks ni de modelos comparables de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias
- Es un adaptador LoRA, no un modelo autónomo: no puede usarse sin cargar los pesos y el tokenizador de thinkingmachines/Inkling-2-Mini en la revisión fijada `5703cc202c340ac1bfcaa761345d5fd4cfc1d21c`.
- Especialización estrecha: entrenado sobre una única configuración (SkillGym) del dataset y con un solo arnés (mini-swe-agent); fuera de ese dominio puede degradar capacidades del base.
- Sin resultados de benchmarks ni evaluaciones de calidad publicadas; solo se reporta pérdida de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes y se creó el 29 de diciembre de 2026: no hay evidencia de uso en producción ni validación externa.
- El recuento de 25.006.080 parámetros incluye factores de entrada repetidos por los bucles recurrentes; no debe compararse directamente con adaptadores LoRA estándar.
- Entrenado con effort de razonamiento fijado a 0,9; otros valores pueden comportarse de forma distinta a la distribuida.
- La liquidación del chat template y de las herramientas proviene del base; los cambios en ese template pueden afectar al comportamiento del adaptador.
- Multimodalidad desactivada en el ejemplo de servicio (`image: 0`); no hay información sobre uso con entradas de imagen.
- Idiomas soportados no declarados: no hay garantía de calidad multilingüe.
- Licencia Apache 2.0 en el adaptador; las condiciones y restricciones del base deben consultarse en la model card de Inkling-2-Mini.
- El dataset de entrenamiento permanece privado, lo que limita la auditabilidad y la reproducibilidad completa de la receta.
- Riesgo de alucinación y sesgos: no cuantificado en la información proporcionada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hwanchang00/Inkling-2-Mini-1226-SkillGym-2487-3ep
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revisión fijada del base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/5703cc202c340ac1bfcaa761345d5fd4cfc1d21c
- Dataset de entrenamiento: https://huggingface.co/datasets/hwanchang00/skill_use_sft_matched_2487_1226
- Framework NeMo AutoModel: https://github.com/NVIDIA-NeMo/Automodel/tree/74edbde1728f525e1c9339216034f70555565ceb
- Licencia Apache 2.0 del adaptador: https://huggingface.co/hwanchang00/Inkling-2-Mini-1226-SkillGym-2487-3ep/blob/main/LICENSE
- Ficheros de configuración de entrenamiento: `train_config.json` y `automodel_run_config.yaml` en la raíz del repositorio
- Checkpoints intermedios y sumas: `checkpoints/epoch1.tar.zst`, `checkpoints/epoch2.tar.zst`, `checkpoints/SHA256SUMS`
