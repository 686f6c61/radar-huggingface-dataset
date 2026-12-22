# ignatlevagin/label-quality-dpo-qwen2.5-1.5b-a-seed43

## Resumen

`label-quality-dpo-qwen2.5-1.5b-a-seed43` es un adaptador LoRA entrenado con DPO (Direct Preference Optimization) sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Lo publica el usuario ignatlevagin como parte del proyecto de investigacion `label-quality-dpo`, cuyo objetivo es comparar el efecto de distintas estrategias de seleccion de pares de preferencia sobre el rendimiento final del modelo.

El adaptador se entrena sobre la configuracion `A` del dataset `ignatlevagin/label-quality-dpo-samples`, compuesta por 8000 pares extraidos del split de entrenamiento de nvidia/HelpSteer3. No es un modelo autonomo: requiere cargar el Qwen2.5-1.5B-Instruct original y aplicar el adaptador con PEFT. Su relevancia es metodologica, orientada a estudiar como la calidad del etiquetado de pares afecta al alineamiento, mas que a ofrecer un modelo de produccion.

El modelo tiene 1.500 millones de parametros (heredados del base), ventana de contexto de 32.768 tokens segun la especificacion de Qwen2.5-1.5B-Instruct, y se distribuye bajo licencia Apache 2.0. El repositorio ocupa 0,1 GB y contiene unicamente los pesos del adaptador en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct); tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun Qwen2.5-1.5B-Instruct; max_length de entrenamiento 2048) |
| Tipos de cuantizacion | no especificados en la model card; el base admite cuantizacion estandar (bf16, int8, int4 via llama.cpp/GGUF) |
| Idiomas soportados | no disponibles (heredados del base Qwen2.5, multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.500 millones de parametros. El entrenamiento usa DPO con LoRA de rango 16, alpha 32, dropout 0, aplicado a todas las capas lineales, con beta 0,1 y learning rate 5e-6 (cosine, 10 % warmup). Se ejecuta 1 epoca, 500 pasos de 16 pares cada uno, max_length 2048, precision bf16 y semilla 43. El modelo de referencia es el base con el adaptador desactivado.

Los datos provienen de la configuracion `A` del dataset `ignatlevagin/label-quality-dpo-samples`: 8000 pares del split de entrenamiento de nvidia/HelpSteer3, seleccionados con una regla concreta de "any pairs". El proyecto compara cinco muestras de HelpSteer3 que difieren unicamente en el criterio de seleccion de pares, para aislar el efecto de la calidad del etiquetado. El entrenamiento se realizo con TRL `DPOTrainer` y el artefacto de W&B asociado es `adapter-a-lr5e-06-seed43:v0`.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada del base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones en varios turnos (capacidad del base, no reevaluada tras DPO).
- Generacion de codigo y matematicas basicas (capacidad del base, no reevaluada).
- Soporte de tool calling / function calling (heredado del base Qwen2.5-Instruct; no verificado en este adaptador).
- Capacidades multilingues (heredadas del base; no verificadas).
- No se documenta modo thinking, vision ni audio.
- El ajuste DPO modula preferencias de respuesta (estilo, utilidad percibida) segun los pares de HelpSteer3, pero no se ha evaluado el efecto sobre capacidades especificas.

## Casos de uso

- Investigacion sobre calidad de etiquetado en DPO: el adaptador sirve como una de las cinco condiciones experimentales del proyecto `label-quality-dpo`, permitiendo comparar win rates frente al base y frente a las otras muestras.
- Reproduccion de experimentos de alineamiento: con semilla fija (43), hiperparametros documentados y dataset publico, es replicable para validar metodologias de seleccion de pares.
- Estudio de sensibilidad a hiperparametros: al compartir base y datos con otras variantes del proyecto, permite aislar el efecto del learning rate y la semilla.
- Prototipado de asistentes conversacionales ligeros: sobre el base Qwen2.5-1.5B-Instruct, el adaptador puede desplegarse en entornos con recursos limitados para tareas de chat general, aunque su ganancia sobre el base es moderada (win rate 0,589).
- Evaluacion comparativa de jueces automaticos: el proyecto usa claude-haiku-5-5 como juez principal y documenta que gpt-5.4-mini fallo la comprobacion contra etiquetas humanas, lo que convierte al adaptador en un caso de estudio para validar pipelines de evaluacion LLM-as-a-judge.
- Base para experimentos de DPO en dominios especificos: la receta (LoRA r16, beta 0,1, lr 5e-6, 500 pasos) es reutilizable como plantilla para ajustar Qwen2.5-1.5B-Instruct con otros datasets de preferencias.

## Benchmarks y rendimiento

| Metrica | Resultado | Intervalo 95 % bootstrap |
|---|---|---|
| Win rate vs base (claude-haiku-5-5, 200 prompts heldout) | 0,589 | 0,531–0,647 |
| Win rate vs base (gpt-5.4-mini) | no ejecutado para esta semilla | no disponible |
| IFEval prompt_level_strict_acc (541 prompts) | no ejecutado para esta semilla | no disponible |

La evaluacion se realizo sobre 200 prompts de validacion de HelpSteer3 que no aparecen en entrenamiento. Cada par se juzga en ambos ordenes y los empates cuentan como 0,5. El juez principal es claude-haiku-5-5; gpt-5.4-mini fallo la comprobacion contra etiquetas humanas y se reporta solo como referencia. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB en bf16 para el base de 1.500 millones de parametros, mas una cantidad marginal para el adaptador LoRA (0,1 GB en disco). En cuantizacion int4 puede bajar a 1-1,5 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente para inferencia en bf16 o cuantizado. Para entrenamiento DPO con LoRA se recomienda al menos 16 GB (RTX 4080, A10, L4); con max_length 2048 y batch 16 puede requerir 24 GB o gradient checkpointing.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: transformers + PEFT (metodo documentado en la model card), vLLM (fusionando el adaptador con el base), llama.cpp/Ollama (tras fusionar y convertir a GGUF), TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| label-quality-dpo-qwen2.5-1.5b-a-seed43 | 1.500 M (base) + LoRA | 32.768 | Win rate 0,589 vs base (juez claude-haiku-5-5) | Apache 2.0 | Hugging Face, adaptador PEFT |
| Qwen/Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 | Modelo base de referencia | Apache 2.0 | Hugging Face |
| Otras variantes del proyecto label-quality-dpo (configs B-E) | 1.500 M (base) + LoRA | 32.768 | Resultados en el repositorio del proyecto | Apache 2.0 | Hugging Face / GitHub |

No se dispone de comparaciones con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar Qwen/Qwen2.5-1.5B-Instruct y aplicar el adaptador con PEFT. No puede usarse directamente con pipelines que esperen un modelo completo.
- La seguridad no fue evaluada: se desconoce como el DPO ha modificado las tasas de rechazo o las respuestas daninas respecto al base.
- La ganancia sobre el base es moderada (win rate 0,589 con intervalo 0,531–0,647, que roza el 0,5 en el limite inferior), por lo que el beneficio practico frente al base no esta claramente establecido.
- El juez principal (claude-haiku-5-5) es un modelo automatico; el segundo juez (gpt-5.4-mini) fallo la validacion contra etiquetas humanas, lo que limita la confianza en la evaluacion.
- IFEval no se ejecuto para esta semilla, por lo que no hay datos sobre el impacto en el seguimiento de instrucciones.
- El entrenamiento se limita a 500 pasos y 1 epoca con max_length 2048; el adaptador puede no generalizar bien a contextos mas largos que los vistos en entrenamiento.
- Los idiomas soportados no estan documentados en la model card; se asumen los del base Qwen2.5, sin verificacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero al ser un adaptador sobre un base con su propia licencia, deben respetarse ambas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ignatlevagin/label-quality-dpo-qwen2.5-1.5b-a-seed43
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de pares: https://huggingface.co/datasets/ignatlevagin/label-quality-dpo-samples
- Dataset original: https://huggingface.co/datasets/nvidia/HelpSteer3
- Repositorio del proyecto: https://github.com/ignatl/label-quality-dpo
- Resultados completos: https://github.com/ignatl/label-quality-dpo#results
