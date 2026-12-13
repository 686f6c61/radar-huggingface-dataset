# Modusnsus/laya-nli-conflict-v8

## Resumen

laya-nli-conflict-v8 es un checkpoint de clasificación de texto (inferencia de lenguaje natural, NLI) desarrollado por el usuario Modusnsus y publicado en Hugging Face. Se trata de un fine-tuning del modelo base convaiinnovations/laya-multilingual, con 321.908.998 parámetros totales y pesos en safetensors de precisión bf16, orientado a la detección de conflictos de memoria entre pares de frases (memory-conflict NLI). El modelo está etiquetado como "system-one" y "typed-decisions", lo que sugiere una arquitectura de decisión tipada de un solo paso, sin cadena de razonamiento explícita.

La relevancia de este checkpoint es limitada y de carácter documental: el propio autor lo declara explícitamente como un archivo de investigación (research archive) de la ronda 8 que no superó las puertas de aceptación de su ronda y nunca fue entregado como modelo de producción. El modelo de producción vigente es laya-nli-conflict-v12, publicado el 7 de octubre de 2026, que sustituyó a la versión v4. Este v8 se subió el 2 de octubre de 2026 como respaldo de procedencia mientras la ronda 11 esperaba cuota de GPU en Kaggle.

El checkpoint se entrenó sobre el dataset nyu-mll/multi_nli y se evaluó con métricas de accuracy y ECE (expected calibration error). Su valor práctico es escaso para uso en producción, pero resulta útil como referencia de trazabilidad del proceso de desarrollo de la familia laya-nli-conflict y como ejemplo de calibración y evaluación de modelos de clasificación NLI con protocolos de compuertas estrictas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tuning de convaiinnovations/laya-multilingual); encoder de referencia jhu-clsp/mmBERT-base; bf16 |
| Parametros totales | 321.908.998 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, SHA256 bcd1b158…174088) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning supervisado del checkpoint convaiinnovations/laya-multilingual, con pesos en bf16 y un encoder de referencia jhu-clsp/mmBERT-base según el archivo rl_agent_config.json. La tarea es clasificación de texto NLI orientada a conflictos de memoria: determinar si un par de frases presenta un conflicto de atributos sobre el mismo sujeto. La configuración declara τ(noul) = 1.1240 y no_rl = true, es decir, no se aplicó aprendizaje por refuerzo en esta ronda.

El entrenamiento de la ronda 8 (29 de septiembre de 2026) añadió 120 filas de tipo "same-subject compatible attribute ⇒ false" sobre el corpus de la ronda 7, con los bloques previos conservados byte a byte: 80 filas de pet_attr (40 de pet_name B2 con misma forma y literales intercambiados, más 40 pet_benign) y 40 de doctor_attr. Se ejecutó en el kernel de GPU de Kaggle daphnelaurent/laya-nli-conflict-ce v4 sobre el dataset daphnelaurent/nli-conflict-pairs v13. El resultado principal fue una respuesta dosis-respuesta confirmada en B2: la métrica pasó de 0.8985 a 0.7491 (−15 puntos porcentuales), el único cambio diagnóstico grande, lo que indica que la atribución de mecanismo de la ronda 7 iba en la dirección correcta pero la dosis de +40 ejemplos de misma forma fue insuficiente para cruzar el umbral de 0.5.

## Capacidades

- Clasificación de pares de frases para NLI con foco en conflictos de memoria (memory-conflict).
- Decisión tipada de un solo paso (system-one, typed-decisions), sin razonamiento multi-paso.
- Detección de conflictos de atributos sobre el mismo sujeto (por ejemplo, atributos de mascotas o de doctores en el corpus de entrenamiento).
- Calibración de probabilidades medida con ECE (val_ece 0.0319 sobre 1000 pares de validación).
- Capacidad de abstención conformal: en la validación s2 la tasa de abstención fue del 35,4 %, con una captura de 42/54 (77,8 %).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- Capacidades especiales: no dispone de modo thinking, visión ni audio.

## Casos de uso

- Trazabilidad de investigación: conservar el checkpoint como referencia de procedencia de la ronda 8 de la familia laya-nli-conflict, útil para auditar la evolución de las compuertas de aceptación entre versiones.
- Estudio de calibración: emplear el volcado de probabilidades val_probs.json y la métrica val_ece 0.0319 para analizar técnicas de calibración en clasificadores NLI de tamaño medio.
- Análisis de abstención conformal: reproducir el protocolo de abstención con la tasa del 35,4 % para estudiar el equilibrio entre cobertura y precisión en sistemas de decisión tipada.
- Evaluación de dosis-respuesta en datos sintéticos: usar el experimento B2 (0.8985 → 0.7491) como caso de estudio de cómo pequeños incrementos de datos de misma forma afectan al rendimiento.
- Docencia y experimentación: servir como punto de partida para fine-tunings educativos sobre NLI con el dataset nyu-mll/multi_nli y presupuesto de GPU reducido (entrenamiento en Kaggle).
- Referencia negativa en pipelines de selección de modelos: comparar candidatos frente a este checkpoint fallido para validar que un modelo nuevo supera las puertas que v8 no superó.

## Benchmarks y rendimiento

| Metrica | Valor | Estado |
|---|---|---|
| val_accuracy (main val, 1000 pares) | 0.896 | pasa (err 104) |
| val_ece (main val, 1000 pares) | 0.0319 | no disponible como compuerta |
| val_soft | 7 | falla (filas holdout degree/barber que cambian entre ejecuciones) |
| polarity val_soft | +6 | falla |
| conformal s2 abstain | 35,4 % | falla (0,4 pp por encima del límite del 35 %) |
| conformal s2 capture | 42/54 = 77,8 % | fuerte |
| B2 dose-response | 0.8985 → 0.7491 | confirmado (−15 pp) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 321,9 M de parámetros en bf16, el peso ocupa aproximadamente 0,64 GB; la VRAM total con activaciones y overhead de runtime se estima en torno a 1-2 GB, aunque no se dispone de una cifra oficial.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM debería bastar; el entrenamiento se realizó en kernels de Kaggle, lo que sugiere GPUs tipo T4 o P100.
- Cabe en GPU consumer: sí, previsiblemente en GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: transformers (librería declarada), con posibilidad de exportación a ONNX o GGUF no documentada; vLLM, llama.cpp, Ollama y TGI no están confirmados para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| laya-nli-conflict-v8 | 321,9 M | no disponible | apache-2.0 | archivo de investigación, no entregado |
| slow-stack/laya-nli-conflict-v12 | no disponible | no disponible | no disponible | modelo de producción vigente (7-10-2026) |
| convaiinnovations/laya-multilingual | no disponible | no disponible | no disponible | modelo base del que deriva v8 |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que este checkpoint no es un modelo entregado: falló las compuertas de aceptación de su ronda y no debe usarse en producción.
- El modelo de producción vigente es slow-stack/laya-nli-conflict-v12; usar v8 en su lugar supone emplear una versión obsoleta y no validada.
- La compuerta val_soft falló por filas holdout de degree/barber que cambian entre ejecuciones (varianza de entrenamiento), lo que indica inestabilidad en ciertos subconjuntos.
- La compuerta de polaridad val_soft falló con +6.
- La abstención conformal s2 quedó en 35,4 %, 0,4 puntos por encima del límite del 35 %, por lo que no cumple el criterio de aceptación.
- La respuesta dosis-respuesta B2 no cruzó el umbral de 0,5, lo que sugiere que el mecanismo atribuido no está plenamente corregido.
- Riesgo de alucinación: no aplica en sentido generativo por ser un clasificador, pero sí existe riesgo de clasificaciones erróneas en pares fuera de la distribución del corpus de entrenamiento.
- Sesgos conocidos: no disponibles; el corpus se limita a dominios concretos (mascotas y doctores) y a nyu-mll/multi_nli.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingüe pese al nombre del modelo base.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el estado de archivo de investigación desaconseja cualquier despliegue en producción.
- El archivo checkpoint_latest/ no se subió intencionadamente, por lo que no existe un checkpoint intermedio de recuperación.

## Enlaces

- Hugging Face: https://huggingface.co/Modusnsus/laya-nli-conflict-v8
- Modelo de producción vigente: https://huggingface.co/slow-stack/laya-nli-conflict-v12
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Manifiesto SHA256: https://github.com/modusensus/laya/blob/main/kaggle_eval/archive_sha256_manifest.txt
- Registro de ronda y tabla de compuertas: https://github.com/modusensus/laya/blob/main/kaggle_eval/HANDOFF_NLI_V8.md
- Dataset de entrenamiento: https://huggingface.co/datasets/daphnelaurent/nli-conflict-pairs
- Dataset de evaluación: https://huggingface.co/datasets/nyu-mll/multi_nli
