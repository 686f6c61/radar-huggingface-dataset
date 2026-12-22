# ignatlevagin/label-quality-dpo-qwen2.5-1.5b-a-seed42

## Resumen

`label-quality-dpo-qwen2.5-1.5b-a-seed42` es un adaptador LoRA entrenado con DPO (Direct Preference Optimization) sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Lo publica el usuario ignatlevagin como parte del proyecto de investigacion `label-quality-dpo`, cuyo objetivo es estudiar como afecta la seleccion de pares de preferencia a los resultados del entrenamiento DPO, comparando cinco muestras de HelpSteer3 que difieren unicamente en el criterio de seleccion de pares.

El adaptador corresponde a la configuracion "A" (pares arbitrarios) y se entreno sobre 8000 pares del split de entrenamiento de nvidia/HelpSteer3. El modelo base tiene 1.500 millones de parametros, arquitectura transformer decoder-only de Qwen2.5, y el adaptador anade un 0,1 GB de pesos LoRA (rango 16) que se aplican sobre todas las capas lineales.

Su relevancia es metodologica mas que de rendimiento final: sirve como referencia reproducible para evaluar el impacto de la calidad del etiquetado en DPO, con evaluacion publicada mediante win rate contra el modelo base y un test de IFEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct) + adaptador LoRA r=16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso max_length 2048) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (heredados del modelo base Qwen2.5) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Libreria | PEFT |
| Tamano del repo | 0,1 GB |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Dataset de entrenamiento | nvidia/HelpSteer3 (8000 pares) y ignatlevagin/label-quality-dpo-samples (config A) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (rango 16, alpha 32, dropout 0, aplicado a todas las capas lineales) sobre Qwen2.5-1.5B-Instruct, entrenado con DPO usando TRL `DPOTrainer`. Los hiperparametros son: beta 0.1, learning rate 5e-6 con schedule coseno y 10% de warmup, 1 epoca, 500 pasos de 16 pares, max_length 2048, precision bf16 y semilla 42. El modelo de referencia para DPO es el modelo base con el adaptador desactivado.

Los datos son 8000 pares de preferencia extraidos del split de entrenamiento de nvidia/HelpSteer3, seleccionados segun la configuracion "A" del proyecto label-quality-dpo (pares arbitrarios). El objetivo del proyecto es comparar cinco configuraciones de seleccion de pares sobre el mismo conjunto de prompts, de modo que las diferencias en el resultado se atribuyan al criterio de etiquetado. El artefacto de entrenamiento se registro en W&B como `adapter-a:v0`.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Ajuste de preferencias mediante DPO: el adaptador modula el estilo y la calidad de las respuestas respecto al modelo base.
- Razonamiento basico y tareas de instrucciones generales (capacidades del modelo base, no evaluadas especificamente para el adaptador).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre calidad de etiquetado en DPO: el adaptador sirve como una de las cinco condiciones experimentales del proyecto label-quality-dpo, permitiendo comparar el efecto de distintos criterios de seleccion de pares sobre el mismo modelo base y presupuesto de entrenamiento.
- Reproduccion de experimentos de alineacion: con los hiperparametros, semilla y dataset publicados, se puede reproducir el entrenamiento en una GPU consumer y verificar los resultados reportados.
- Evaluacion de win rate con jueces LLM: el adaptador se puede usar como sujeto en pipelines de evaluacion automatica (por ejemplo, comparando respuestas contra el modelo base con un juez como claude-haiku-5-5).
- Prototipado de asistentes conversacionales ligeros: al ser un modelo de 1.5B con adaptador de 0,1 GB, es adecuado para entornos con recursos limitados donde se quiera un ajuste de estilo o preferencias sin desplegar un modelo mayor.
- Analisis de deriva de seguridad tras DPO: el autor advierte que no se evaluo la seguridad, por lo que el adaptador tambien puede usarse para estudiar como DPO modifica las tasas de rechazo y las respuestas dañinas frente al modelo base.
- Docencia y formacion en tecnicas de alineacion: el repositorio del proyecto incluye codigo, reglas y resultados completos, lo que lo hace util como material practico para explicar DPO y LoRA con un caso reproducible.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Intervalo 95% | Modelo base |
|---|---|---|---|
| Win rate vs base (juez claude-haiku-5-5, 200 prompts heldout) | 0.599 | 0.540–0.657 | — |
| Win rate vs base (juez gpt-5.4-mini, solo informativo) | 0.506 | 0.449–0.564 | — |
| IFEval prompt_level_strict_acc (541 prompts) | 0.421 | Diferencia +0.015 (−0.017 a 0.044) | 0.407 |

Notas: el win rate se calcula sobre 200 prompts heldout de validacion de HelpSteer3 que no aparecen en entrenamiento; cada par se juzga en ambos ordenes y los empates cuentan como 0.5. El juez gpt-5.4-mini fallo la comprobacion contra etiquetas humanas y se reporta solo a titulo informativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia, un modelo de 1.5B en bf16 requiere aproximadamente 3 GB de pesos mas overhead de activaciones y KV cache.
- GPU recomendadas: no especificadas por el autor. Por tamano, el modelo cabe en GPU consumer de gama media (por ejemplo, RTX 3060 12 GB o superiores).
- Cabe en GPU consumer: si, por el tamano del modelo base (1.5B) y del adaptador (0,1 GB).
- Opciones de despliegue: el autor documenta uso con `transformers` y `peft`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| label-quality-dpo-qwen2.5-1.5b-a-seed42 | 1.5B + LoRA r16 | No disponible | Apache 2.0 | Adaptador DPO sobre Qwen2.5-1.5B-Instruct, config A |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | No disponible | Apache 2.0 | Modelo base; win rate de referencia 0.5 frente al adaptador |
| Otras configuraciones del proyecto label-quality-dpo | 1.5B + LoRA r16 | No disponible | Apache 2.0 | Cuatro muestras adicionales de HelpSteer3 con distinto criterio de seleccion de pares; resultados en el repositorio del proyecto |

No se dispone de datos de benchmarks de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Seguridad no evaluada: el autor indica explicitamente que no se sabe como el DPO ha modificado las tasas de rechazo o las respuestas dañinas respecto al modelo base.
- El juez principal (claude-haiku-5-5) reporta un win rate de 0.599 con intervalo 0.540–0.657, por lo que la mejora sobre el base es moderada y con incertidumbre apreciable.
- El segundo juez (gpt-5.4-mini) fallo la comprobacion contra etiquetas humanas y su resultado (0.506) no es fiable.
- IFEval muestra una diferencia de +0.015 con intervalo que incluye el cero (−0.017 a 0.044): no hay evidencia clara de mejora en seguimiento de instrucciones.
- El adaptador esta entrenado para una unica configuracion experimental (config A, pares arbitrarios) con semilla 42; no se reportan intervalos de variabilidad entre semillas.
- Idiomas soportados no disponibles en la informacion proporcionada; dependen del modelo base.
- Longitud de contexto no disponible en la informacion proporcionada; el entrenamiento uso max_length 2048.
- Al ser un adaptador PEFT, requiere cargar el modelo base Qwen2.5-1.5B-Instruct ademas de los pesos LoRA.
- Uso comercial permitido por la licencia Apache 2.0, sujeta a las condiciones del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/ignatlevagin/label-quality-dpo-qwen2.5-1.5b-a-seed42
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de muestras: https://huggingface.co/datasets/ignatlevagin/label-quality-dpo-samples
- Dataset HelpSteer3: https://huggingface.co/datasets/nvidia/HelpSteer3
- Repositorio del proyecto: https://github.com/ignatl/label-quality-dpo
- Resultados completos: https://github.com/ignatl/label-quality-dpo#results
