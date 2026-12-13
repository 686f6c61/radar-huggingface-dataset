# ekns/ceam-v12-inkling-2-mini-lora

## Resumen

CEAM v12 Inkling-2-Mini LoRA es un adaptador PEFT de tipo LoRA desarrollado por el usuario ekns (eliask) para el modelo base `thinkingmachines/Inkling-2-Mini`, en el marco de la competición White Circle Halo (pista `ft-inkling`). El adaptador no es un modelo autónomo: requiere cargar el modelo base y aplicar los pesos LoRA para funcionar. Su propósito es muy específico: mejorar la reconciliación de evidencia en contexto dentro de archivos operativos sintéticos de unos 3.000 tokens, donde el modelo debe identificar cabeceras de supersesión, fechas efectivas bitemporales, cadenas de alias de dos saltos y archivos señuelo no respondibles, emitiendo una respuesta corta citada con formato `ANSWER: <A|B|C|D|U>` y `EVIDENCE: <REC-... | NONE>`.

El adaptador cuenta con 11.092.992 parámetros entrenables distribuidos en 240 tensores BF16, con rango `r=23`, `lora_alpha=46` y sin dropout. Se aplica sobre las proyecciones de auto-atención (`q_proj`, `k_proj`, `v_proj`, `relative_position_bias`, `o_proj`) de las 24 capas del modelo base, manteniendo congeladas las compuertas de mensaje. El entrenamiento consistió en un SFT de 120 pasos sobre el dataset CEAM v12 (600 filas de entrenamiento, 120 de validación), con `max_length` de 4096 y packing activado.

La relevancia de esta ficha es acotada: se trata de un adaptador experimental de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a una tarea de benchmark concreta y no a uso general. Su interés técnico reside en la metodología de evaluación (ablación por capas, retención de capacidades generales, transferencia fuera de esquema) más que en su aplicabilidad directa en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer recurrente `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | 11.092.992 parámetros entrenables (adaptador); total del modelo base no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (`max_length` de entrenamiento); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (adaptador en BF16; cuantizaciones del modelo base no especificadas) |
| Idiomas soportados | inglés (registros operativos sintéticos y prompts de verificación estructurados) |
| Licencia | Apache-2.0 (adaptador); hereda la licencia del modelo base; sujeto a Halo Competition Supplemental Terms |
| Formato de pesos | safetensors (240 tensores BF16, `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `thinkingmachines/Inkling-2-Mini`, un modelo con arquitectura de atención recurrente según la model card. La intervención LoRA se limita a las proyecciones de auto-atención de las 24 capas (índices 0 a 23), con módulos objetivo `q_proj`, `k_proj`, `v_proj`, `relative_position_bias` y `o_proj`, dejando congeladas las compuertas de mensaje. La configuración es `r=23`, `lora_alpha=46`, `lora_dropout=0.0` y precisión BF16. El checkpoint enviado corresponde a `checkpoint-120/adapter_model.safetensors`, con SHA-256 `c96177278c41fec9f97bca236a6551a775b8f176dd7c3320504612f0557f5d0c` y cero valores no finitos.

El entrenamiento se ejecutó dentro del contenedor `public.ecr.aws/whitecircle/halo:blackwell-1.3.0` con la receta `ceam_v12_all_layers_matched_s42.yaml` (SHA-256 `8a2387ddeb62d9a60f755e794620e87855a4cc2234c914e4e0af3b029d25de56`), usando el script `scripts/training/sft.py` de Halo. Hiperparámetros: `max_steps=120`, `seed=42`, `bf16=true`, `packing=true`, `max_length=4096`, `per_device_train_batch_size=1`, `gradient_accumulation_steps=8`, `learning_rate=0.0002`, scheduler coseno con 8 pasos de warmup y gradient checkpointing con `use_reentrant=true`. El registro final reporta `global_step=120`, `epoch=1.6` y `eval_loss=0.019196`. La selección del checkpoint se basó en la fase 2 de confirmación de Halo 1.3.0, comparando `all_layers_matched_s42` frente a variantes anteriores de solo núcleo recurrente (`loop_frozen_gates`), priorizando precisión OOD y transferencia sin regresión en GSM8K.

## Capacidades

- Reconciliación de evidencia en contexto sobre archivos operativos sintéticos de aproximadamente 3.000 tokens.
- Identificación de cabeceras de supersesión y fechas efectivas bitemporales.
- Resolución de cadenas de alias de dos saltos y gemelos de estado superficial.
- Abstención explícita ante archivos no respondibles o señuelo, emitiendo `ANSWER: U` y `EVIDENCE: NONE`.
- Generación de salidas cortas y citadas con formato estructurado `ANSWER: <A|B|C|D|U>\nEVIDENCE: <REC-... | NONE>`.
- Decodificación con `reasoning_effort=none` (sin cadena de pensamiento), con una media de aproximadamente 15 tokens generados por respuesta.
- Retención de capacidades generales en paneles de cribado (`gsm8k`, `arc`, `inst_tool_confirm_40`, `general_screen_36`) y transferencia fuera de esquema (`transfer_confirm_80`, `handover72_balanced`).
- Soporte de tool calling: no disponible como capacidad declarada del adaptador.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; la tarea es de un solo paso con abstención.
- Capacidades multilingües: no disponibles; el adaptador está entrenado únicamente en inglés.
- Capacidades especiales: modo de abstención explícita y formato de evidencia citada; sin visión ni audio.

## Casos de uso

- Auditoría de registros operativos sintéticos: el adaptador permite procesar archivos de aproximadamente 3.000 tokens y determinar qué registro prevalece según cabeceras de supersesión y fechas efectivas, citando el identificador del registro ganador. Es adecuado porque la tarea de reconciliación es exactamente la que se entrenó.
- Verificación de cadenas de alias en sistemas de identidad: dado un archivo con alias de dos saltos, el modelo resuelve la entidad final y emite la evidencia correspondiente, lo que resulta útil en pipelines de deduplicación de entidades donde se requiere trazabilidad de la decisión.
- Detección de gemelos de estado superficial: en escenarios donde dos registros parecen idénticos pero difieren en metadatos efectivos, el adaptador discrimina y cita la fuente, lo que apoya tareas de control de calidad de datos.
- Abstención controlada en pipelines de extracción: ante archivos señuelo o no respondibles, el modelo emite `ANSWER: U` y `EVIDENCE: NONE`, lo que permite integrar un umbral de abstención antes de escalar a revisión humana.
- Evaluación comparativa de adaptadores LoRA: el repositorio incluye protocolo de evaluación (`ceam_v12_zero_pad_b1_v1`), splits de confirmación y métricas de retención, lo que lo convierte en un caso de referencia para medir ablaciones por capas en modelos recurrentes.
- Investigación sobre retención de capacidades tras SFT: los paneles `gsm8k`, `arc` y `general_screen_36` permiten estudiar si un ajuste de 120 pasos sobre atención degrada matemáticas o conocimiento general, útil para diseñar recetas de ajuste más seguras.
- Pruebas de transferencia fuera de esquema: los splits `transfer_confirm_80` y `handover72_balanced` sirven para medir si la reconciliación aprendida generaliza a formatos no vistos, un caso de uso relevante en investigación de robustez.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la calificación primaria sin padding con `batch_size=1` (`protocol: ceam_v12_zero_pad_b1_v1`), decodificación greedy con `reasoning_effort=none`, `max_new_tokens=128` para `base@128` y `max_new_tokens=24` para el adaptador, con cero truncamientos y validez de formato de 1.0000 en los splits CEAM.

| Split | base@128 Acc / Joint / Fab | checkpoint-120 Acc / Joint / Fab / Abst | Paired-Both | Avg Gen Tok |
|---|---:|---:|---:|---:|
| `eval_id_fresh_s9001` (B=1, 3 seeds) | 0.4750 / 0.3917 / 0.5417 | 0.8417 / 0.8417 / 0.1667 / 0.8333 | 0.6875 | 15.47 |
| `eval_ood_fresh_s9002` (B=1, 3 seeds) | 0.3000 / 0.2833 / 0.3750 | 0.8000 / 0.8000 / 0.2500 / 0.7500 | 0.6875 | 15.19 |
| `eval_ood_templates` (B=1, s42) | 0.2333 / 0.2083 / 0.5417 | 0.8083 / 0.8083 / 0.3750 / 0.6250 | 0.7292 | 15.68 |

La model card indica que la repetibilidad de salida decodificada a `B=1` con 3 semillas está documentada, pero el dato concreto no se incluye en el extracto disponible. No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval ni GSM8K en forma de tabla numérica; solo se menciona la ausencia de regresión en GSM8K y matemáticas generales durante la selección de checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador suma 11.092.992 parámetros en BF16 (aproximadamente 22 MB), pero el requisito dominante es el del modelo base `thinkingmachines/Inkling-2-Mini`, cuyo tamaño no se especifica.
- GPU recomendadas: la evaluación oficial se ejecutó en `NVIDIA RTX PRO 6000 Blackwell Server Edition`, lo que indica que el stack Halo 1.3.0 está validado en esa GPU.
- ¿Cabe en GPU de consumo? no disponible; depende del tamaño y cuantización del modelo base, no indicados.
- Opciones de despliegue: `transformers` + `peft` (declarado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. La media de tokens generados por respuesta es de aproximadamente 15,19 a 15,68 según el split, con `max_new_tokens=24`, lo que sugiere respuestas muy cortas, pero no se aportan medidas de latencia ni de tokens por segundo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros adaptadores o modelos comparables de la misma categoría (adaptadores LoRA para reconciliación de evidencia en contexto sobre modelos recurrentes). La model card menciona variantes internas del mismo autor (`loop_frozen_gates`, ejecuciones tempranas de desarrollo) seleccionadas frente a `all_layers_matched_s42`, pero no se aportan sus métricas numéricas para construir una comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el adaptador se entrenó sobre registros operativos sintéticos en inglés, por lo que no se ha evaluado su comportamiento con datos reales ni con otros dominios.
- Riesgo de alucinación: la model card advierte explícitamente que la precisión en la tarea CEAM con `reasoning_effort=none` no sustituye la verificación factual externa; debe evaluarse el umbral de abstención específico del dominio antes de un despliegue crítico para la seguridad.
- Limitaciones de contexto e idioma: entrenado con `max_length=4096` y únicamente en inglés; no se declaran capacidades multilingües.
- Restricciones de licencia: el adaptador es Apache-2.0, pero hereda la licencia del modelo base `thinkingmachines/Inkling-2-Mini` y está sujeto a los Halo Competition Supplemental Terms, lo que puede condicionar el uso comercial.
- Dependencia del modelo base: no es un modelo autónomo; requiere cargar `thinkingmachines/Inkling-2-Mini` en la revisión fijada `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`.
- Madurez: cero descargas y cero likes en el momento de la consulta; repositorio de 0.0 GB y creado el 13 de diciembre de 2026, lo que indica un artefacto experimental reciente sin validación externa.
- Formato de salida rígido: el adaptador está entrenado para emitir `ANSWER: <A|B|C|D|U>` y `EVIDENCE: <REC-... | NONE>`; usos fuera de ese esquema no están cubiertos por la evaluación.
- Evaluación acotada: los resultados publicados se limitan a splits CEAM y paneles de retención; no hay benchmarks estándar de conocimiento general, código ni matemáticas en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ekns/ceam-v12-inkling-2-mini-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset CEAM v12: https://huggingface.co/datasets/ekns/ceam-v12-benchmark
- Repositorio del proyecto (rama `ceam-v12`): https://github.com/eliask/halo-competition-2026
- Demo y writeup (Space): https://huggingface.co/spaces/ekns/ceam-v12-demo
