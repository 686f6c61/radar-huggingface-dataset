# ignatlevagin/label-quality-dpo-qwen2.5-1.5b-c-seed42

## Resumen

`label-quality-dpo-qwen2.5-1.5b-c-seed42` es un adaptador LoRA entrenado con DPO sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario ignatlevagin como parte del proyecto de investigacion label-quality-dpo. El adaptador se ha entrenado sobre la configuracion C de un conjunto de 8.000 pares extraidos del split de entrenamiento de nvidia/HelpSteer3, en el que un 30% de las etiquetas (2.400 pares) fueron invertidas deliberadamente.

El proposito del modelo no es su uso en produccion, sino servir como control experimental dentro de un estudio que compara el efecto del DPO sobre cinco muestras de HelpSteer3 que difieren unicamente en el criterio de seleccion de pares. El adaptador tiene 0,1 GB de tamano, se distribuye en formato PEFT/safetensors y hereda la licencia Apache 2.0 del modelo base. Su relevancia es metodologica: permite evaluar cuanto afecta la calidad de las etiquetas al resultado del DPO en un modelo de 1.500 millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB; el modelo base tiene 1.500 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (max_length de entrenamiento: 2048) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion estandar de Qwen2.5) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32, sin dropout, aplicado a todas las capas lineales del transformer Qwen2.5-1.5B-Instruct. El entrenamiento se realizo con TRL DPOTrainer usando beta 0,1, tasa de aprendizaje 5e-6 con scheduler coseno y 10% de warmup, una epoca, 500 pasos de 16 pares, longitud maxima de 2048 tokens, precision bf16 y semilla 42. El modelo de referencia para el DPO es el modelo base con el adaptador desactivado.

Los datos provienen de la configuracion C del dataset ignatlevagin/label-quality-dpo-samples: 8.000 pares del split de entrenamiento de nvidia/HelpSteer3, de los cuales 2.400 (30%) tienen chosen y rejected intercambiados de forma intencionada. El adaptador se ha disenado como control negativo del experimento label-quality-dpo, cuyo objetivo es medir la sensibilidad del DPO a la calidad de las etiquetas de preferencia.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas del modelo base (no se detallan idiomas en la model card).
- Razonamiento y generacion de codigo heredados de Qwen2.5-1.5B-Instruct.
- Soporte de tool calling y function calling heredado del modelo base.
- Capacidad de seguir instrucciones en formato chat (pipeline text-generation, conversational).
- No incluye vision, audio ni modo thinking.
- El adaptador esta pensado como control experimental; su comportamiento tras el DPO con etiquetas parcialmente invertidas no esta caracterizado.

## Casos de uso

- Estudio metodologico de calidad de etiquetas: el adaptador sirve como control negativo para cuantificar cuanto degrada el DPO el rendimiento cuando un 30% de las preferencias estan invertidas, comparando su win rate (0,530) frente a la muestra A sin inversiones.
- Reproduccion de experimentos de investigacion: permite replicar el pipeline de DPO con TRL y PEFT sobre HelpSteer3 con la semilla 42 y la configuracion C documentada en el repositorio GitHub del proyecto.
- Evaluacion de robustez de DPO: util para medir la sensibilidad del algoritmo a ruido en las etiquetas en modelos de 1.500 millones de parametros, con intervalos bootstrap al 95% sobre 200 prompts de validacion.
- Analisis de win rate con LLM-as-judge: el adaptador se ha evaluado con claude-haiku-5-5 y gpt-5.4-mini como jueces, lo que permite estudiar la fiabilidad de los jueces automaticos frente a etiquetas humanas.
- Comparacion de configuraciones de muestreo: al compartir modelo base y hiperparametros con las otras cuatro muestras del proyecto, permite aislar el efecto de la seleccion de pares.
- Validacion de pipelines de evaluacion IFEval: se ha medido prompt_level_strict_acc sobre 541 prompts (0,409 frente a 0,407 del modelo base), util para calibrar metricas de instruction following en adaptadores DPO.

## Benchmarks y rendimiento

| Metrica | Resultado | Intervalo 95% | Referencia |
|---|---|---|---|
| Win rate vs. base (juez claude-haiku-5-5) | 0,530 | 0,475–0,584 | 200 prompts de validacion HelpSteer3 |
| Win rate vs. base (juez gpt-5.4-mini) | 0,468 | 0,412–0,521 | Juez que fallo la comprobacion contra etiquetas humanas |
| IFEval prompt_level_strict_acc | 0,409 | Diferencia 0,002 (−0,024 a 0,026) | Modelo base: 0,407 (541 prompts) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; el modelo base Qwen2.5-1.5B-Instruct en bf16 requiere aproximadamente 3 GB de VRAM.
- Cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 y similares con 6 GB o mas de VRAM en bf16, y en GPUs con 4 GB en cuantizacion de 4 bits.
- GPUs de datacenter recomendadas para evaluacion a escala: A100, H100, L40S.
- Despliegue mediante transformers + PEFT (carga del adaptador sobre el modelo base), vLLM con soporte LoRA, o fusion del adaptador y conversion a GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Naturaleza |
|---|---|---|---|---|
| label-quality-dpo-qwen2.5-1.5b-c-seed42 | Adaptador LoRA sobre 1,5B | No disponible (entrenamiento a 2048) | Apache 2.0 | Adaptador DPO de control experimental |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (modelo base) | Apache 2.0 | Modelo instructivo base |
| Otras muestras del proyecto label-quality-dpo (A, B, D, E) | Adaptador LoRA sobre 1,5B | No disponible | Apache 2.0 | Adaptadores DPO con distinta seleccion de pares |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El autor indica explicitamente que el adaptador es un control experimental y no esta destinado a uso real.
- Un 30% de las etiquetas de preferencia estan invertidas de forma deliberada, por lo que el comportamiento del modelo puede degradarse en tareas de alineacion.
- No se ha evaluado la seguridad: se desconoce como ha cambiado el DPO las tasas de rechazo o las respuestas daninas respecto al modelo base.
- El juez gpt-5.4-mini fallo la comprobacion contra etiquetas humanas, por lo que su win rate (0,468) solo se reporta a titulo informativo.
- El win rate con el juez principal (0,530) tiene un intervalo de confianza que incluye el 0,5, por lo que la mejora frente al modelo base no es concluyente.
- No se detallan los idiomas soportados en la model card; las capacidades multilingues dependen del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el proposito declarado del adaptador es exclusivamente de investigacion.
- No hay informacion sobre sesgos conocidos ni sobre riesgos de alucinacion especificos tras el DPO.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ignatlevagin/label-quality-dpo-qwen2.5-1.5b-c-seed42
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio del proyecto: https://github.com/ignatl/label-quality-dpo
- Resultados completos: https://github.com/ignatl/label-quality-dpo#results
- Dataset de muestras: https://huggingface.co/datasets/ignatlevagin/label-quality-dpo-samples
- Dataset HelpSteer3: https://huggingface.co/datasets/nvidia/HelpSteer3
