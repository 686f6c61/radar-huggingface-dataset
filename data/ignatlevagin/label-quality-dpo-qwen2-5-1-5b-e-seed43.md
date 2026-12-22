# ignatlevagin/label-quality-dpo-qwen2.5-1.5b-e-seed43

## Resumen

`label-quality-dpo-qwen2.5-1.5b-e-seed43` es un adaptador LoRA entrenado mediante DPO (Direct Preference Optimization) sobre el modelo base Qwen2.5-1.5B-Instruct, publicado por el usuario ignatlevagin. Forma parte del proyecto de investigacion `label-quality-dpo`, cuyo objetivo es medir como afecta la calidad del etiquetado de los pares de preferencia al resultado final del entrenamiento con DPO. En concreto, este adaptador corresponde a la muestra "E", construida a partir de 8000 pares del split de entrenamiento de nvidia/HelpSteer3 filtrados con un criterio de consenso entre tres modelos de recompensa.

El modelo no es un modelo fundacional nuevo, sino un ajuste fino parametrizado eficiente (PEFT) que se carga sobre Qwen2.5-1.5B-Instruct. Su relevancia es metodologica: permite comparar, con el mismo presupuesto de entrenamiento y la misma semilla, el efecto de distintas estrategias de seleccion de datos de preferencia. El repositorio ocupa 0,1 GB y contiene unicamente los pesos del adaptador en formato safetensors, no los pesos completos del modelo base.

Al tratarse de un experimento de investigacion con 0 descargas y 0 likes en el momento de la consulta, debe considerarse un artefacto reproducible para estudio, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) con adaptador LoRA |
| Parametros totales | 1,5B en el modelo base; el adaptador LoRA ocupa 0,1 GB en disco |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens durante el entrenamiento (max_length); la del modelo base no se especifica en la informacion disponible |
| Tipos de cuantizacion | no disponible (el adaptador se publica en bf16/safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible en la model card |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5B parametros. El entrenamiento usa LoRA con rango 16, alpha 32, dropout 0 y aplicado a todas las capas lineales. Se optimiza con DPO (beta 0,1) usando TRL `DPOTrainer`, con learning rate 5e-6, scheduler coseno con 10% de warmup, 1 epoca, 500 pasos de 16 pares, longitud maxima 2048, precision bf16 y semilla 43. El modelo de referencia es el modelo base con el adaptador desactivado.

Los datos provienen de la configuracion `E` del dataset `ignatlevagin/label-quality-dpo-samples`: 8000 pares extraidos del split de entrenamiento de nvidia/HelpSteer3, seleccionados con la regla de que como maximo uno de tres modelos de recompensa (GRM-Llama3.2-3B, Tulu 3 8B RM y Skywork-Reward-Llama-3.1-8B-v0.2) vote en contra del par. La innovacion principal no es arquitectonica sino experimental: el proyecto compara cinco muestras de HelpSteer3 que difieren solo en el criterio de seleccion de pares, manteniendo constantes hiperparametros y semilla.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada de Qwen2.5-1.5B-Instruct.
- Ajuste de preferencias orientado a mejorar la calidad de las respuestas segun el criterio de los anotadores de HelpSteer3.
- Capacidad de razonamiento y codigo limitada por el tamano del modelo base (1,5B parametros).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para este adaptador (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible en la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre calidad de datos de preferencia: el adaptador sirve para reproducir el experimento de la muestra E y comparar su win rate frente a las otras cuatro muestras del proyecto.
- Estudio de sensibilidad al ruido de etiquetas en DPO: al filtrar pares con desacuerdo entre reward models, permite analizar cuanto influye el ruido de etiquetas en el ajuste de preferencias.
- Evaluacion de modelos de recompensa como filtros: los resultados de este adaptador ayudan a medir la utilidad de usar ensembles de reward models (GRM, Tulu RM, Skywork) para curar datasets de DPO.
- Prototipado de asistentes conversacionales ligeros: sobre el modelo base, el adaptador puede desplegarse en entornos con recursos limitados para tareas de chat de baja complejidad, aunque sin garantias de seguridad evaluadas.
- Generacion de respuestas en dominios acotados: util como punto de partida para experimentos de alineacion en un modelo de 1,5B antes de escalar a modelos mayores.
- Docencia y formacion en RLHF/DPO: el repositorio incluye codigo, reglas y resultados completos, lo que lo hace adecuado como ejemplo reproducible de un pipeline DPO con LoRA y TRL.
- Comparacion de jueces automaticos: el proyecto reporta win rates con dos jueces (claude-haiku-5-5 y gpt-5.4-mini), lo que permite estudiar la fiabilidad de evaluadores LLM frente a etiquetas humanas.

## Benchmarks y rendimiento

Win rate frente al modelo base sobre 200 prompts de validacion de HelpSteer3 no presentes en entrenamiento. Cada par se juzga en ambos ordenes y los empates cuentan como 0,5. Los intervalos son intervalos bootstrap al 95% sobre prompts.

| Metrica | Resultado | Intervalo 95% |
|---|---|---|
| Win rate vs base (juez claude-haiku-5-5) | 0,603 | 0,545–0,662 |
| Win rate vs base (juez gpt-5.4-mini, fallo la comprobacion contra etiquetas humanas) | 0,521 | 0,460–0,583 |
| IFEval `prompt_level_strict_acc` (541 prompts) | no ejecutado para esta semilla | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa 0,1 GB; el modelo base de 1,5B en bf16 requiere aproximadamente 3 GB de VRAM, y en cuantizacion de 4 bits alrededor de 1 GB. No se dispone de cifras oficiales en la informacion proporcionada.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente para el modelo base en bf16; para cuantizacion 4-bit basta con GPUs de 2-4 GB.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con suficiente memoria unificada.
- Opciones de despliegue: el adaptador se carga con PEFT (`PeftModel.from_pretrained`) sobre el modelo base en transformers. Para inferencia optimizada puede convertirse o combinarse con el base y servirse con vLLM, TGI, llama.cpp u Ollama, aunque la model card solo documenta el uso con PEFT y transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| label-quality-dpo-qwen2.5-1.5b-e-seed43 | 1,5B (base) + LoRA | 2048 en entrenamiento | apache-2.0 | Hugging Face (0 descargas) | Adaptador de investigacion, sin evaluacion de seguridad |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | no disponible en esta ficha | apache-2.0 | Hugging Face | Modelo base; el adaptador se evalua contra el |
| Adaptadores de las otras muestras del proyecto label-quality-dpo | 1,5B (base) + LoRA | 2048 en entrenamiento | apache-2.0 | GitHub/Hugging Face del proyecto | Mismo pipeline, distinto criterio de seleccion de pares |
| Modelos DPO de 1,5B de la familia Qwen2.5 | 1,5B | variable | variable | Hugging Face | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- La seguridad no fue evaluada: no se sabe como el DPO ha modificado las tasas de rechazo ni las respuestas daninas respecto al modelo base.
- El juez principal (claude-haiku-5-5) da un win rate de 0,603 con un intervalo que incluye valores cercanos a 0,545, por lo que la mejora frente al base es moderada y con incertidumbre.
- El segundo juez (gpt-5.4-mini) fallo la comprobacion contra etiquetas humanas y solo se reporta como referencia; no debe usarse como evidencia principal.
- IFEval no se ejecuto para esta semilla, por lo que no hay medicion de adherencia a instrucciones.
- El adaptador requiere cargar el modelo base Qwen2.5-1.5B-Instruct; no es un modelo autonomo.
- El contexto de entrenamiento se limita a 2048 tokens; el comportamiento mas alla de esa longitud no esta documentado.
- Los idiomas soportados no se especifican en la model card.
- Al ser un artefacto de investigacion con 0 descargas y 0 likes, no hay evidencia de uso en produccion ni de validacion independiente.
- La licencia apache-2.0 permite uso comercial, pero las limitaciones de seguridad no evaluadas desaconsejan su despliegue en produccion sin auditoria adicional.

## Enlaces

- Hugging Face: https://huggingface.co/ignatlevagin/label-quality-dpo-qwen2.5-1.5b-e-seed43
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Proyecto label-quality-dpo (codigo, reglas y resultados): https://github.com/ignatl/label-quality-dpo
- Resultados completos del proyecto: https://github.com/ignatl/label-quality-dpo#results
- Dataset de pares: https://huggingface.co/datasets/ignatlevagin/label-quality-dpo-samples
- Dataset original: https://huggingface.co/datasets/nvidia/HelpSteer3
