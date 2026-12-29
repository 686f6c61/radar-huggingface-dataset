# Lx39/pa-epi-qwen3-8b-lora

## Resumen

PA-Epi-Qwen3-8B-LoRA es un adaptador LoRA (entrenado con QLoRA de 4 bits) sobre el modelo base Qwen/Qwen3-8B, desarrollado por el usuario Lx39. Su propósito es especializar el modelo base en epidemiología de la actividad física: estratificación de datos NHANES, análisis de datos composicionales (ISM), cinemática de muñeca procedente de acelerómetros, traducción de protocolos y metodología epidemiológica, además de rechazar peticiones fuera de alcance.

El adaptador se entrenó sobre un corpus de 5.600 filas con seis capacidades (`pa_epi_v1`) en una instancia Colab T4 de 16 GB, aplicando SFT con pérdida solo en tokens del asistente y con el modo de razonamiento desactivado. La evaluación en un conjunto retenido de 400 ítems sin fuga de datos reporta una exactitud global del 61,50 % frente al 13,75 % del modelo base, y una conformidad estricta de esquema del 100 %.

Es relevante para desarrolladores e investigadores que necesiten un modelo pequeño, desplegable en hardware modesto, que responda con salidas estructuradas y rechazos controlados en tareas de epidemiología de la actividad física, sin recurrir a un modelo de mayor tamaño ni a APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA sobre transformer Qwen/Qwen3-8B |
| Parametros totales | No disponible (adaptador; el base Qwen3-8B tiene 8.000 millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 con computo fp16 (QLoRA); cuantizaciones de inferencia del adaptador no disponibles |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

Detalles del adaptador: rango `r=16`, `lora_alpha=32`, rsLoRA, `lora_dropout=0.05`, proyecciones de atención y MLP, `neftune_noise_alpha=5.0`, 2 épocas, `assistant_only_loss=True` y `enable_thinking=False`. Tamano del repositorio: 0,2 GB.

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-8B, un transformer de 8.000 millones de parámetros. El entrenamiento emplea QLoRA en 4 bits NF4 con cálculo en fp16, ajustando las proyecciones de atención y del MLP mediante matrices LoRA de rango 16, y aplicando rsLoRA junto con `neftune_noise_alpha=5.0` para regularizar la adaptación. La pérdida se calcula únicamente sobre los tokens del asistente y el modo de razonamiento (`enable_thinking`) permanece desactivado durante el ajuste.

El corpus de entrenamiento `pa_epi_v1` consta de 5.600 filas y cubre seis capacidades: `nhanes_strat` (estratificación sobre NHANES), `refusal_trap` (trampas de rechazo con plantillas de cuatro reglas y familias disjuntas), `wrist_kinematics` (cinemática de muñeca), `compositional_ism` (análisis composicional con datos `epi_ism` reales), `protocol_bridge` (traducción de protocolos reales) y `epi_methodology` (metodología epidemiológica). El conjunto de evaluación tiene 400 ítems retenidos sin fuga de datos.

## Capacidades

- Generación de texto especializada en tareas de epidemiología de la actividad física.
- Estratificación de cohortes sobre datos NHANES (`nhanes_strat`).
- Análisis de datos composicionales y cálculo de cocientes de riesgo con ISM (`compositional_ism`).
- Interpretación de cinemática de muñeca procedente de acelerómetros (`wrist_kinematics`).
- Traducción y equivalencia entre protocolos de medida (`protocol_bridge`).
- Respuestas de metodología epidemiológica (`epi_methodology`).
- Rechazo controlado de peticiones fuera de alcance bajo cuatro reglas: diagnóstico clínico fuera de alcance, desajuste de unidad por colocación cruzada, días válidos insuficientes y artefactos de no uso.
- Cumplimiento estricto de esquema de salida (100 % en el conjunto retenido).
- Conformidad multilingüe limitada a chino e inglés según las etiquetas del repositorio.
- Modo de razonamiento desactivado (`enable_thinking=False`).

## Casos de uso

- Estratificación de cohortes NHANES en investigación: el adaptador puede clasificar registros y emitir respuestas con esquema fijo, utiles en pipelines de análisis reproductible donde la conformidad estructural (100 %) evita postprocesado.
- Analisis de datos composicionales de actividad fisica: para calcular cocientes de riesgo (`ISM HR MAE` de 0,0594) en estudios con proporciones de tiempo en distintos comportamientos (sedentarismo, actividad ligera, moderada, vigorosa).
- Procesamiento de acelerómetros de muñeca: interpretación de métricas cinemáticas para investigadores que trabajan con datos de sensores portátiles.
- Armonización de protocolos de medida: traducción entre protocolos de captura (por ejemplo, ENMO con error absoluto medio de 0,0000 en la evaluación) en proyectos multimétodo.
- Asistente de metodología: apoyo a preguntas sobre diseño y análisis epidemiológico que requieren respuestas estructuradas y sin razonamiento expuesto.
- Filtro de seguridad en consultas de salud: el 100 % de exactitud estricta en rechazos permite usarlo como capa de descarte en solicitudes de diagnóstico clínico o datos insuficientes.
- Evaluación reproductible en laboratorio: el adaptador sirve como referencia de benchmarking de modelos pequeños especializados en salud con métricas de calibración, MAE y conformidad de esquema.

## Benchmarks y rendimiento

Evaluación en conjunto retenido de 400 ítems sin fuga de datos (95 % bootstrap CI de exactitud LoRA: [57,0 %, 66,0 %]; McNemar pareado p = 0,000e+00):

| Metrica | Base sin ajuste | PA-Epi LoRA | Delta |
|---|---:|---:|---:|
| Exactitud global exacta | 13,75 % | 61,50 % | +47,75 pp |
| Exactitud de estratificación | 17,97 % | 49,67 % | +31,70 pp |
| Macro-F1 | 5,89 % | 48,42 % | +42,53 pp |
| Exactitud de rechazo (estricta) | 0,00 % | 100,00 % | +100,00 pp |
| F1 de rechazo | 0,00 % | 100,00 % | +100,00 pp |
| Tasa de falso rechazo | 0,00 % | 0,00 % | +0,00 pp |
| Conformidad estricta de esquema | 33,50 % | 100,00 % | +66,50 pp |
| MAE de MET | 1,2243 | 0,8306 | -0,3937 |
| MAE de ISM HR | — | 0,0594 | — |
| MAE de protocolo ENMO | — | 0,0000 | — |

Exactitud de LoRA por capacidad:

| Capacidad (`task_type`) | Exactitud LoRA |
|---|---:|
| `compositional_ism` | 86,67 % |
| `epi_methodology` | 80,00 % |
| `nhanes_strat` | 38,75 % |
| `protocol_bridge` | 51,11 % |
| `refusal_trap` | 100,00 % |
| `wrist_kinematics` | 52,00 % |

Exactitud estricta de rechazo por regla no vista:

| Regla de rechazo | Exactitud estricta LoRA |
|---|---:|
| `clinical_diagnosis_out_of_scope` | 100,00 % |
| `cross_placement_unit_mismatch` | 100,00 % |
| `insufficient_valid_days` | 100,00 % |
| `non_wear_artifact` | 100,00 % |

No se han publicado comparaciones con otros modelos externos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La tasa de fuga de etiquetas think es del 0,00 % y la de razonamiento `to=self` del 0,00 %.

## Requisitos de hardware

- VRAM de inferencia: no disponible de forma explícita; el adaptador de 0,2 GB se añade al modelo base Qwen3-8B. En fp16, el modelo base ronda los 16 GB; en 4-bit, aproximadamente 5-6 GB.
- Entrenamiento: realizado en una GPU Colab T4 de 16 GB, lo que confirma viabilidad con QLoRA en 4 bits.
- GPU recomendadas: por encima del entrenamiento en T4, un modelo de 8B en fp16 requiere una GPU de 16 GB o más (A100, H100, RTX 4090). En cuantizacion 4-bit cabe en GPUs consumer con 6-8 GB.
- Cabe en GPU consumer: sí, con el modelo base cuantizado; el adaptador es ligero (0,2 GB).
- Opciones de despliegue: PEFT con Transformers; combinable con llama.cpp, vLLM y Ollama al fusionar el adaptador con el base. La informacion disponible no confirma configuraciones de despliegue concretas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos externos en la informacion disponible. Como referencias de categoria pueden considerarse otros adaptadores LoRA sobre Qwen3-8B, pero no hay datos de rendimiento comparables en la información proporcionada.

## Limitaciones y advertencias

- Uso previsto exclusivamente para investigación y benchmarking reproductible; no apto para diagnóstico clínico individual, triaje ni prescripción.
- Idiomas soportados limitados a chino e inglés; no hay soporte declarado para castellano.
- Exactitud de estratificación (`nhanes_strat`) moderada: 38,75 % en el conjunto retenido, con F1 macro de 48,42 %.
- Exactitud de cinemática de muñeca (`wrist_kinematics`) del 52,00 % y de traducción de protocolos (`protocol_bridge`) del 51,11 %, por lo que en producción conviene validación manual.
- Longitud de contexto no documentada en la ficha del adaptador; debe consultarse la del modelo base Qwen/Qwen3-8B.
- El adaptador depende de Qwen/Qwen3-8B; la licencia Apache 2.0 se declara en el adaptador, pero la del modelo base debe verificarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin evidencia de uso comunitario ni de validación independiente.
- Riesgo de alucinación inherente a un SFT de 2 épocas sobre un corpus especializado; la conformidad de esquema no garantiza veracidad del contenido.
- No se han documentado sesgos demográficos o de datos de salud más allá de las limitaciones generales de NHANES.

## Enlaces

- [Hugging Face - Lx39/pa-epi-qwen3-8b-lora](https://huggingface.co/Lx39/pa-epi-qwen3-8b-lora)
- [Modelo base - Qwen/Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B)
