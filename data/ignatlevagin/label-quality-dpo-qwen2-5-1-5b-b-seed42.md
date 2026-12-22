# ignatlevagin/label-quality-dpo-qwen2.5-1.5b-b-seed42

## Resumen

`label-quality-dpo-qwen2.5-1.5b-b-seed42` es un adaptador LoRA entrenado con DPO (Direct Preference Optimization) sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Lo publica el usuario de Hugging Face ignatlevagin como parte del proyecto de investigacion label-quality-dpo, cuyo objetivo es medir como afecta la seleccion de pares de preferencia (en concreto, la calidad o el consenso de las etiquetas de los anotadores) al resultado del entrenamiento con DPO.

El adaptador corresponde a la variante "B" del proyecto: se entreno unicamente con pares de HelpSteer3 en los que todos los anotadores asignaron la misma puntuacion. Se trata, por tanto, de un experimento controlado de investigacion sobre datos de preferencia, no de un modelo orientado a produccion. Su relevancia es metodologica: permite comparar cinco muestras de datos que solo difieren en el criterio de seleccion de pares, manteniendo constante el modelo base, el algoritmo y los hiperparametros.

El adaptador ocupa aproximadamente 0,1 GB en el repositorio, se distribuye en formato safetensors con PEFT y requiere cargar el modelo base Qwen2.5-1.5B-Instruct para su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptador LoRA |
| Parametros totales | No disponible (el adaptador LoRA es de rango 16 sobre todas las capas lineales; el modelo base tiene 1.500 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso max_length 2048) |
| Tipos de cuantizacion | No disponible (el adaptador se entrena en bf16; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros. El entrenamiento se realizo con DPO mediante TRL `DPOTrainer`, con LoRA de rango 16, alpha 32, dropout 0 y aplicado a todas las capas lineales. El modelo de referencia es el modelo base con el adaptador desactivado. Los hiperparametros fueron beta 0,1, learning rate 5e-6 con scheduler coseno y 10 % de warmup, 1 epoca, 500 pasos de 16 pares, max_length 2048, precision bf16 y semilla 42.

Los datos provienen de la configuracion `B` del dataset ignatlevagin/label-quality-dpo-samples: 8000 pares extraidos del split de entrenamiento de nvidia/HelpSteer3, seleccionados porque todos los anotadores coincidieron en la puntuacion. El proyecto compara DPO sobre cinco muestras de HelpSteer3 que solo difieren en el criterio de seleccion de pares, lo que convierte a este adaptador en una pieza de un estudio controlado sobre calidad de etiquetas en datos de preferencia.

## Capacidades

- Generacion de texto conversacional en el dominio del modelo base Qwen2.5-1.5B-Instruct.
- Ajuste de preferencias mediante DPO: el adaptador modula el estilo y las respuestas del modelo base segun los pares de HelpSteer3.
- Razonamiento, codigo y matematicas heredados del modelo base (no evaluados especificamente para el adaptador).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para el adaptador; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Investigacion sobre calidad de datos de preferencia: el adaptador sirve para reproducir el experimento B del proyecto label-quality-dpo y comparar su efecto frente a las otras cuatro muestras de seleccion de pares, manteniendo constantes modelo base e hiperparametros.
- Estudio de sensibilidad al ruido de etiquetas en DPO: al entrenarse solo con pares de consenso unanime, permite medir cuanto cambia la win rate frente al modelo base respecto a muestras con etiquetas mas ruidosas.
- Evaluacion de pipelines de anotacion: los resultados de win rate y de IFEval del adaptador pueden usarse como referencia para decidir si merece la pena filtrar por consenso de anotadores antes de entrenar.
- Reproduccion de experimentos academicos: el adaptador, junto con la semilla 42 y los hiperparametros documentados, permite replicar el entrenamiento en entornos de investigacion con recursos limitados (un solo adaptador de 0,1 GB sobre un modelo de 1,5B).
- Prototipado de ajuste fino con LoRA y TRL: el repositorio sirve como ejemplo practico de configuracion de `DPOTrainer` con PEFT y de evaluacion con win rate mediante jueces LLM.
- Analisis de alineacion y refusal: aunque la model card advierte de que la seguridad no se evaluo, el adaptador puede usarse en estudios exploratorios para comparar respuestas del modelo base con y sin el ajuste DPO.

## Benchmarks y rendimiento

| Metrica | Resultado | Intervalo 95 % | Referencia |
|---|---|---|---|
| Win rate frente al modelo base (juez claude-haiku-5-5, 200 prompts de validacion de HelpSteer3) | 0,540 | 0,481–0,599 | Modelo base |
| Win rate frente al modelo base (juez gpt-5.4-mini) | 0,515 | 0,459–0,573 | Modelo base (el juez fallo la comprobacion contra etiquetas humanas y solo se reporta) |
| IFEval `prompt_level_strict_acc` (541 prompts) | 0,414 | Diferencia 0,007 (−0,022 a 0,037) | Modelo base: 0,407 |

La evaluacion se realizo sobre 200 prompts de validacion de HelpSteer3 no presentes en entrenamiento, juzgando cada par en ambos ordenes y contando los empates como 0,5. Los intervalos son bootstrap al 95 % sobre prompts.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa aproximadamente 0,1 GB; el modelo base Qwen2.5-1.5B-Instruct en bf16 requiere alrededor de 3 GB de VRAM, y en cuantizacion de 4 bits alrededor de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes. El modelo cabe en GPU de consumo.
- Opciones de despliegue: carga mediante PEFT y Transformers (segun el ejemplo de la model card); para inferencia optimizada puede combinarse el adaptador con el modelo base y servirse con vLLM, TGI o llama.cpp tras fusionar o convertir los pesos.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| label-quality-dpo-qwen2.5-1.5b-b-seed42 | 1,5B (base) + LoRA r16 | No disponible | Win rate 0,540 frente al base; IFEval 0,414 | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen/Qwen2.5-1.5B-Instruct (modelo base) | 1,5B | No disponible en la informacion proporcionada | IFEval 0,407 | Apache 2.0 | Hugging Face |
| Otras muestras del proyecto label-quality-dpo (A, C, D, E) | 1,5B (base) + LoRA r16 | No disponible | Resultados en el repositorio del proyecto | Apache 2.0 | Hugging Face / GitHub |

## Limitaciones y advertencias

- Es un adaptador de investigacion, no un modelo listo para produccion: su proposito es comparar criterios de seleccion de pares de preferencia.
- La win rate frente al modelo base (0,540) tiene un intervalo de confianza que incluye el 0,5, por lo que la mejora no es concluyente estadisticamente.
- La seguridad no se evaluo: se desconoce como el DPO ha modificado las tasas de rechazo o las respuestas daninas respecto al modelo base.
- El juez gpt-5.4-mini fallo la comprobacion contra etiquetas humanas, por lo que su resultado (0,515) solo se reporta como referencia y no debe interpretarse como validacion.
- El modelo base tiene 1,5B parametros, lo que limita su capacidad en tareas complejas de razonamiento, codigo y matematicas en comparacion con modelos de mayor tamano.
- Los idiomas soportados no estan documentados en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero las limitaciones tecnicas y la falta de evaluacion de seguridad desaconsejan su despliegue directo en produccion.
- El adaptador requiere cargar el modelo base Qwen2.5-1.5B-Instruct; no es un modelo autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/ignatlevagin/label-quality-dpo-qwen2.5-1.5b-b-seed42
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de muestras: https://huggingface.co/datasets/ignatlevagin/label-quality-dpo-samples
- Dataset HelpSteer3: https://huggingface.co/datasets/nvidia/HelpSteer3
- Repositorio del proyecto: https://github.com/ignatl/label-quality-dpo
- Resultados del proyecto: https://github.com/ignatl/label-quality-dpo#results
