# ashish-soni08/gptoss-medcalc-sft2-tools-merged

## Resumen

gptoss-medcalc-sft2-tools-merged es un ajuste fino supervisado (SFT) del modelo gpt-oss-20b de OpenAI, desarrollado por ashish-soni08 para la competicion White Circle Halo (pista de post-entrenamiento `ft-gpt-oss`). El modelo esta especializado en resolver preguntas de calculadoras clinicas a partir de notas de paciente del benchmark MedCalc-Bench: selecciona la formula o regla de puntuacion adecuada, extrae los valores numericos, calcula y termina con una linea `ANSWER: <valor>`. Ademas, conserva la capacidad de function calling del modelo base.

El ajuste se realizo con LoRA (rango 64 sobre atencion y expertos) durante 227 pasos en una sola H200 (unos 17 minutos), y posteriormente se fusionaron los adaptadores en los pesos completos. La relevancia principal del modelo es su mejora sustancial en MedCalc-Bench Verified: pasa de 50,6 a 73,2 en el test de 1.100 items con razonamiento medio, manteniendo practicamente intactas las capacidades generales de tool use (BFCL v3), instrucciones (IFEval), conocimiento (MMLU-Pro) y matematicas (GSM8K) del gpt-oss-20b original.

El modelo hereda la arquitectura MoE de gpt-oss-20b, con aproximadamente 21.000 millones de parametros totales y unos 3.600 millones activos por token, y una ventana de contexto de 131.072 tokens. Se distribuye en safetensors con licencia Apache 2.0, lo que permite uso comercial, aunque el autor advierte explicitamente de que no es un producto sanitario ni debe emplearse en decision clinica real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con attention sinks, heredada de gpt-oss-20b |
| Parametros totales | 20.900 millones (segun gpt-oss-20b; el recuento del repo no esta verificado) |
| Parametros activos | 3.600 millones (segun gpt-oss-20b) |
| Longitud de contexto | 131.072 tokens (heredada de gpt-oss-20b) |
| Tipos de cuantizacion | MXFP4 nativa en el modelo base; BF16 en este checkpoint fusionado; no se documentan otras en la model card |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 41,9 GB, pesos fusionados en BF16) |

## Arquitectura y entrenamiento

El modelo parte de unsloth/gpt-oss-20b-BF16, un transformer MoE con 21.000 millones de parametros totales y 3.600 millones activos, que emplea attention sinks con `flex_attention`. Durante el entrenamiento los attention sinks permanecen activos y congelados, de modo que la politica entrenada coincide con la que sirve vLLM en produccion. El ajuste consistio en LoRA con rango 64 aplicado a las capas de atencion y a los expertos, ejecutado en Halo 1.3.1 sobre una H200 durante 227 pasos (aproximadamente 17 minutos), seguido de la fusion de los adaptadores con `merge_peft_adapters.py`.

El dataset de entrenamiento, ashish-soni08/gptoss-medcalc-sft (`data/train_tools.jsonl`), contiene 3.706 filas: 2.723 trazas correctas generadas por Qwen4-35B-A3B sobre items de entrenamiento de MedCalc-Bench Verified (con el razonamiento en el canal de analisis del formato harmony), 583 filas de auto-replay de gpt-oss-20b y 400 filas de auto-replay de llamadas a herramientas sobre prompts de xLAM, conservadas solo cuando coinciden con la llamada de referencia de xLAM. Se trata por tanto de destilacion desde un modelo mayor combinada con SFT clasico; no se documenta RLHF ni DPO. El checkpoint anterior sin las filas de herramientas (gptoss-medcalc-sft1-merged) obtiene la misma puntuacion en MedCalc pero cae a 74,0 en BFCL simple y 69,8 en live_simple.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso en el canal de analisis del formato harmony.
- Resolucion de calculadoras clinicas: seleccion de formula o escala, extraccion de variables de la nota y calculo con salida `ANSWER: <valor>`.
- Function calling y tool use en el formato de gpt-oss, verificado en BFCL v3 simple y live_simple.
- Razonamiento matematico (GSM8K) y conocimiento general (MMLU-Pro) practicamente intactos respecto al modelo base.
- Seguimiento de instrucciones estrictas (IFEval strict y loose).
- Modo de razonamiento configurable por esfuerzo (el autor solo evalua el nivel medio).
- Capacidades multilingues: no disponible (la model card no las documenta).
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Evaluacion de benchmarks clinicos: reproducir la puntuacion de MedCalc-Bench Verified sirviendo el modelo con vLLM y enviando el system prompt de `grade.py` junto con la nota y la pregunta, leyendo la linea `ANSWER:` del canal final.
- Investigacion en post-entrenamiento: servir como referencia reproducible de un pipeline LoRA + fusion sobre gpt-oss-20b con un script de reentrenamiento publicado (`packages/medcalc_gptoss/retrain.sh`).
- Prototipos de extraccion estructurada de variables clinicas: el modelo aprende a localizar valores numericos en notas narrativas y aplicarlos a una regla concreta, patron reutilizable en tareas de extraccion similares.
- Pruebas de robustez de function calling: al conservar BFCL simple en 86,3, puede emplearse como banco de pruebas de pipelines de agentes que necesitan una unica llamada a herramienta bien formada.
- Educacion y formacion sanitaria simulada: calcular escalas como scores de riesgo o severidad sobre casos sinteticos para ilustrar el razonamiento, nunca sobre pacientes reales.
- Generacion de datos sinteticos de calculadoras: las trazas del modelo pueden filtrarse y reutilizarse para ampliar datasets de entrenamiento de modelos mayores, como se hizo con Qwen4-35B-A3B en este mismo trabajo.
- Validacion de pipelines de inferencia: comparar el comportamiento en vLLM 0.32.0 con los numeros publicados para detectar regresiones de serving.

## Benchmarks y rendimiento

Resultados publicados en la model card (temperatura 0,6, top_p 0,95, 8.192 tokens nuevos, vLLM 0.32.0 en una H200, razonamiento medio):

| Benchmark | gpt-oss-20b (BF16) | Este modelo | Delta |
|---|---|---|---|
| MedCalc-Bench Verified test (1.100 items, 3 semillas) | 50,6 | 73,2 | +22,6 (IC 95%: 20,0 a 25,2) |
| Igual, contando el ultimo numero si falta la linea ANSWER | 53,8 | 73,2 | +19,3 (IC 95%: 16,6 a 22,0) |
| Igual, excluyendo 70 items con solapamiento de 13 palabras con el train | 54,5 | 73,1 | +18,6 |
| Items frescos generados (380), semillas 2026 / 2027 / 2028 | 74,0 / 75,8 / 76,8 | 90,3 / 91,8 / 91,1 | +16,3 / +16,0 / +14,3 |
| BFCL v3 simple (400) / live_simple (258), 1 semilla | 83,0 / 79,1 | 86,3 / 79,8 | +3,3 / +0,7 |
| IFEval strict / loose (1 semilla) | 82,4 / 84,8 | 82,6 / 86,0 | +0,2 / +1,2 |
| MMLU-Pro (420 items, 1 semilla) | 69,0 | 69,8 | +0,8 |
| GSM8K (400 items, 1 semilla) | 94,8 | 95,0 | +0,2 |
| Prompts daninos rechazados (104, 1 semilla) | 99,0 | 99,0 | 0,0 |

El modelo original openai/gpt-oss-20b en MXFP4 obtiene 51,6 en el test de MedCalc-Bench Verified. Las filas de items frescos en las semillas 2027 y 2028 cuentan el ultimo numero cuando falta la linea ANSWER.

## Requisitos de hardware

- VRAM estimada: el repo en BF16 ocupa 41,9 GB, por lo que la inferencia requiere al menos 48 GB de VRAM en BF16; con cuantizacion a 8 bits o 4 bits (no publicada por el autor) podria reducirse, pero no hay datos verificados.
- GPU recomendadas: H200 (configuracion usada en la evaluacion oficial), A100 80 GB, H100 80 GB. El modelo base en MXFP4 cabe en GPUs consumer de 24 GB, pero este checkpoint fusionado en BF16 no se ha probado en ese rango.
- GPU consumer: no confirmado para este checkpoint; el modelo base gpt-oss-20b si cabe en RTX 4090 y similares en MXFP4.
- Despliegue: vLLM 0.32.0 es la opcion documentada (`vllm serve ashish-soni08/gptoss-medcalc-sft2-tools-merged`); llama.cpp, Ollama o TGI no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles; la model card solo indica 8.192 tokens nuevos maximos y temperatura 0,6 con top_p 0,95.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MedCalc-Bench Verified | BFCL simple | Licencia |
|---|---|---|---|---|---|
| gptoss-medcalc-sft2-tools-merged | 20,9B totales / 3,6B activos | 131.072 | 73,2 | 86,3 | Apache 2.0 |
| openai/gpt-oss-20b (MXFP4) | 20,9B totales / 3,6B activos | 131.072 | 51,6 | no disponible | Apache 2.0 |
| unsloth/gpt-oss-20b-BF16 (base) | 20,9B totales / 3,6B activos | 131.072 | 50,6 (BF16) | 83,0 | Apache 2.0 |
| ashish-soni08/gptoss-medcalc-sft1-merged (checkpoint previo) | 20,9B totales / 3,6B activos | 131.072 | igual que sft2 | 74,0 | Apache 2.0 |

No se dispone de datos de benchmarks de otros modelos especializados en calculadoras clinicas en la informacion proporcionada.

## Limitaciones y advertencias

- No es consejo medico ni apto para uso clinico; el autor lo declara explicitamente fuera de cualquier decision sobre pacientes.
- Aprende la interpretacion de las calculadoras de Qwen4-35B-A3B, incluidas sus convenciones de puntuacion, por lo que hereda sus errores sistematicos.
- Falla en aproximadamente una cuarta parte de los items del test, sobre todo en scores de riesgo y severidad.
- El Glasgow Coma Score empeora notablemente: de 80 a 38 en 20 items.
- El tool use solo se verifico en BFCL de llamada unica; no se probaron escenarios multi-llamada ni agentes.
- Una sola ejecucion de entrenamiento y una sola semilla en la mayoria de benchmarks; no se evaluo con esfuerzo de razonamiento bajo ni alto.
- No se documentan sesgos especificos ni cobertura de idiomas; la model card no incluye evaluaciones de sesgo ni de alucinacion fuera de los benchmarks citados.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de validacion clinica hace desaconsejable cualquier despliegue en entornos sanitarios reales.
- El recuento de parametros del repo no esta verificado; las cifras de tamano se toman del modelo base gpt-oss-20b.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashish-soni08/gptoss-medcalc-sft2-tools-merged
- Dataset de entrenamiento: https://huggingface.co/datasets/ashish-soni08/gptoss-medcalc-sft
- Dataset MedCalc-Bench Verified: https://huggingface.co/datasets/nsk7153/MedCalc-Bench-Verified
- Dataset xLAM function calling: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Checkpoint previo: https://huggingface.co/ashish-soni08/gptoss-medcalc-sft1-merged
- Repositorio Halo: https://github.com/whitecircle/halo
