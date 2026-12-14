# ashish-soni08/gptoss-medcalc-sft1-merged

## Resumen

gptoss-medcalc-sft1-merged es un ajuste fino por supervisión (SFT) del modelo gpt-oss-20b de OpenAI, desarrollado por el usuario ashish-soni08 para la competición White Circle Halo (pista de post-entrenamiento `ft-gpt-oss`). El modelo está especializado en resolver preguntas de calculadoras clínicas a partir de notas de pacientes siguiendo el formato de MedCalc-Bench: seleccionar la fórmula o regla de puntuación correcta, extraer los valores relevantes, calcular y terminar con una línea `ANSWER: <valor>`.

Se trata de un ajuste LoRA (r 64, aplicado a atención y expertos) entrenado en una única H200 durante 203 pasos (unos 15 minutos) y posteriormente fusionado con los pesos base mediante el script `merge_peft_adapters.py` de Halo. El modelo base es la versión BF16 de gpt-oss-20b distribuida por unsloth, una arquitectura MoE con capacidades de razonamiento en el canal de análisis del formato harmony.

La relevancia de este checkpoint es acotada: el propio autor lo marca como una versión anterior y remite a `gptoss-medcalc-sft2-tools-merged`, que mantiene la misma puntuación en MedCalc pero conserva mejor el uso de herramientas (BFCL simple cae de 83,0 a 74,0 en este modelo). Es un ejemplo útil de especialización médica mediante SFT sobre un modelo abierto, con resultados medidos de forma rigurosa sobre el conjunto de test verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (gpt-oss-20b), ajuste LoRA fusionado |
| Parametros totales | no disponible (el autor no verifica el recuento; el repo pesa 41,9 GB en BF16) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluación usa 8.192 tokens nuevos de generación) |
| Tipos de cuantizacion | no disponible (pesos en BF16; el base MXFP4 de OpenAI se menciona solo como referencia) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado) |

## Arquitectura y entrenamiento

El modelo parte de gpt-oss-20b, un transformer con mezcla de expertos (MoE) que emplea el formato de conversación harmony, con canales separados para análisis y respuesta final. El ajuste se realizó con LoRA de rango 64 sobre las capas de atención y los expertos, manteniendo los attention sinks activos y congelados durante el entrenamiento mediante `flex_attention`, de modo que la política entrenada coincide con la que sirve vLLM en producción.

El conjunto de datos de entrenamiento, `ashish-soni08/gptoss-medcalc-sft`, contiene 3.306 filas: 2.723 trazas correctas generadas por Qwen4-35B-A3B sobre los ítems de entrenamiento de MedCalc-Bench Verified (con el razonamiento en el canal de análisis de harmony) más 583 filas de auto-replay de gpt-oss-20b. No se menciona uso de RLHF ni DPO; es SFT puro sobre trazas de un profesor. El entrenamiento se ejecutó en una sola H200 durante 203 pasos, aproximadamente 15 minutos.

## Capacidades

- Generación de texto conversacional con canal de razonamiento (formato harmony).
- Resolución de preguntas de calculadoras clínicas: selección de fórmula o regla de puntuación, extracción de valores de notas de paciente y cálculo con salida en el formato `ANSWER: <valor>`.
- Razonamiento multi-paso dentro del canal de análisis (configuración de esfuerzo medio evaluada).
- Cumplimiento de instrucciones: 83,7 en IFEval strict.
- Razonamiento general y matemáticas preservados en gran medida: MMLU-Pro 68,8 y GSM8K 94,5.
- Uso de herramientas (tool calling): degradado respecto al base; BFCL simple baja de 83,0 a 74,0. El autor recomienda el checkpoint sft2 para conservar esta capacidad.
- Capacidades multilingües: no disponible.

## Casos de uso

- Extracción estructurada de cálculos clínicos a partir de notas: el modelo recibe una nota de paciente y una pregunta de calculadora, identifica la fórmula adecuada y devuelve el valor numérico final, lo que permite automatizar la verificación de índices como scores de riesgo o aclaramientos.
- Investigación en post-entrenamiento médico: sirve como referencia reproducible de un pipeline SFT con LoRA sobre gpt-oss-20b, con receta y evaluación de un solo comando en `packages/medcalc_gptoss/`.
- Generación de datos sintéticos de razonamiento clínico: las trazas del canal de análisis pueden emplearse como material de destilación o para ampliar conjuntos de entrenamiento en tareas de cálculo médico.
- Evaluación comparativa de modelos en MedCalc-Bench: su puntuación verificada (72,8 frente a 50,4 del base) lo convierte en una línea base útil para medir especialización frente a modelos generalistas.
- Prototipado de asistentes de documentación clínica en entornos de investigación, siempre con revisión humana y sin uso clínico directo.
- Estudio de olvido catastrófico: permite analizar cómo un ajuste especializado afecta a capacidades generales (MMLU-Pro y GSM8K apenas cambian; tool calling sí se degrada).

## Benchmarks y rendimiento

Resultados publicados por el autor (razonamiento medio, 3 semillas salvo indicación; temperatura 0,6, top_p 0,95, 8.192 tokens nuevos, vLLM 0.32.0 en una H200):

| Benchmark | gpt-oss-20b (BF16) | Este modelo |
|---|---|---|
| MedCalc-Bench Verified test (1.100) | 50,4 | 72,8 |
| Igual, contando el último número si falta la línea ANSWER | 53,4 | 72,9 (+19,5; IC 95% 16,9 a 22,0) |
| Igual, sin los 70 ítems con solapamiento de 13 palabras con el train | 54,0 | 72,9 |
| Ítems nuevos generados (380) | 73,3 | 89,7 |
| IFEval strict (1 semilla) | 82,4 | 83,7 |
| MMLU-Pro, 420 ítems (1 semilla) | 69,0 | 68,8 |
| GSM8K, 400 ítems (1 semilla) | 94,8 | 94,5 |

El modelo base de OpenAI `openai/gpt-oss-20b` en MXFP4 obtiene 51,6 en el test de MedCalc-Bench. El autor advierte de que tres calculadoras empeoran tras el ajuste: Glasgow Coma Score, APACHE II y QTc Hodges (20 ítems cada una).

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio en BF16 ocupa 41,9 GB, por lo que la inferencia en BF16 requiere al menos ese orden de memoria.
- GPU recomendadas: el autor valida con una H200; por tamaño, cabría esperar GPUs de 80 GB (A100, H100) para BF16 sin cuantizar.
- GPU de consumo: no confirmado; con cuantización a 4 bits podría intentarse en GPUs de 24 GB, pero el autor no publica pesos cuantizados ni pruebas al respecto.
- Despliegue: vLLM es la opción documentada (`vllm serve ashish-soni08/gptoss-medcalc-sft1-merged`); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica que el entrenamiento de 203 pasos tardó unos 15 minutos en una H200.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MedCalc-Bench Verified | Licencia | Notas |
|---|---|---|---|---|---|
| gptoss-medcalc-sft1-merged | no disponible (base 20b) | no disponible | 72,8 | Apache 2.0 | Este modelo; tool calling degradado |
| gptoss-medcalc-sft2-tools-merged | no disponible (base 20b) | no disponible | misma puntuación MedCalc | Apache 2.0 | Checkpoint recomendado por el autor; conserva BFCL |
| openai/gpt-oss-20b (MXFP4) | 20b (nominal) | no disponible | 51,6 | Apache 2.0 | Base sin ajustar |
| gpt-oss-20b BF16 (unsloth) | 20b (nominal) | no disponible | 50,4 | Apache 2.0 | Base del ajuste |

## Limitaciones y advertencias

- No es consejo médico ni apto para uso clínico; el autor lo declara explícitamente.
- Aprende la interpretación de las calculadoras de Qwen4-35B-A3B, incluidas sus convenciones de puntuación, y sigue fallando en aproximadamente una cuarta parte de los ítems de test, sobre todo en scores de riesgo y gravedad.
- Tres calculadoras empeoran respecto al base: Glasgow Coma Score, APACHE II y QTc Hodges.
- Pérdida de capacidad de tool calling: BFCL simple cae de 83,0 a 74,0; para uso con herramientas debe preferirse sft2-tools-merged.
- Entrenamiento con una sola ejecución y una sola semilla; no se probó con esfuerzo de razonamiento bajo o alto tras el ajuste.
- Riesgo de alucinación en la extracción de valores de notas y en la selección de fórmula, inherente a la tarea.
- Idiomas soportados no documentados; la evaluación se realizó únicamente en inglés.
- Sesgos conocidos: no documentados por el autor.
- Licencia Apache 2.0 permite uso comercial, pero las advertencias clínicas desaconsejan cualquier aplicación médica real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashish-soni08/gptoss-medcalc-sft1-merged
- Checkpoint recomendado: https://huggingface.co/ashish-soni08/gptoss-medcalc-sft2-tools-merged
- Dataset de entrenamiento: https://huggingface.co/datasets/ashish-soni08/gptoss-medcalc-sft
- Dataset de evaluación: https://huggingface.co/datasets/nsk7153/MedCalc-Bench-Verified
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Halo (herramienta de entrenamiento): https://github.com/whitecircle/halo
