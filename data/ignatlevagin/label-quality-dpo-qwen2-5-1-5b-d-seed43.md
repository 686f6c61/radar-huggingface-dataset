# ignatlevagin/label-quality-dpo-qwen2.5-1.5b-d-seed43

## Resumen

`label-quality-dpo-qwen2.5-1.5b-d-seed43` es un adaptador LoRA entrenado con DPO sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Lo publica el usuario ignatlevagin como parte del proyecto de investigacion `label-quality-dpo`, cuyo objetivo es medir como afecta la calidad de las etiquetas (pares preferidos/rechazados) al resultado del ajuste por preferencias. En concreto, este adaptador corresponde a la muestra D: solo se incluyen pares en los que un juez LLM (claude-haiku-5-5) elige la respuesta del anotador humano en ambos ordenes de presentacion.

El modelo no es un modelo fundacional nuevo, sino un experimento reproducible de alineamiento sobre una base pequena (1,5B parametros) con licencia Apache 2.0. Su relevancia es metodologica: permite comparar cinco estrategias de seleccion de pares manteniendo constante el modelo base, los hiperparametros y el dataset de origen (nvidia/HelpSteer3). El repositorio ocupa 0,1 GB y contiene unicamente los pesos del adaptador en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre capas lineales |
| Parametros totales | 1,5B (modelo base) mas adaptador LoRA (r=16, alpha=32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso max_length 2048) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5B parametros. El ajuste se realiza con DPO (Direct Preference Optimization) mediante LoRA con rango 16, alpha 32, dropout 0 y aplicado a todas las capas lineales. El modelo de referencia es el modelo base con el adaptador desactivado.

Los datos provienen de la configuracion `D` del dataset `ignatlevagin/label-quality-dpo-samples`: 8000 pares extraidos del split de entrenamiento de nvidia/HelpSteer3, filtrados para conservar solo aquellos en los que el juez claude-haiku-5-5 selecciona la respuesta del anotador en ambos ordenes. Hiperparametros: beta 0.1, learning rate 5e-6 con scheduler coseno y 10% de warmup, 1 epoca, 500 pasos de 16 pares, max_length 2048, precision bf16 y semilla 43. Entrenado con TRL `DPOTrainer`; artefacto de W&B `adapter-d-lr5e-06-seed43:v0`.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Ajuste de preferencias orientado a mejorar la calidad de las respuestas segun las etiquetas de HelpSteer3.
- Razonamiento basico, codigo y matematicas: capacidades del modelo base, no evaluadas especificamente en este adaptador.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para este adaptador (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion en alineamiento: replicar el experimento comparando las cinco muestras (A-E) del proyecto para estudiar el efecto de la calidad de etiquetas en DPO.
- Evaluacion de jueces LLM: usar este adaptador como referencia para medir sesgos de jueces automaticos como claude-haiku-5-5 o gpt-5.4-mini.
- Prototipado de asistentes conversacionales ligeros: el modelo base de 1,5B cabe en GPU de consumo y permite iterar rapidamente en entornos de desarrollo.
- Generacion de respuestas en dominios de HelpSteer3 (soporte al cliente, asistencia general): el adaptador ajusta el estilo hacia las preferencias de los anotadores.
- Fine-tuning educativo: ejemplo reproducible de pipeline TRL + PEFT + DPO con hiperparametros documentados y semilla fija.
- Analisis de robustez de metricas: comparar win rates con distintos jueces para detectar sobreestimacion cuando el juez coincide con el filtro de seleccion.
- Base para experimentos de destilacion o cuantizacion: al ser un adaptador LoRA pequeno, es facil de combinar con tecnicas de despliegue en llama.cpp u Ollama sobre el modelo base.

## Benchmarks y rendimiento

| Metrica | Resultado | Intervalo 95% |
|---|---|---|
| Win rate vs base (juez claude-haiku-5-5) | 0.571 | 0.511-0.630 |
| Win rate vs base (juez gpt-5.4-mini, no valido contra etiquetas humanas) | 0.495 | 0.435-0.554 |
| IFEval prompt_level_strict_acc (541 prompts) | no ejecutado para esta semilla | - |

Evaluacion sobre 200 prompts de validacion de HelpSteer3 no presentes en entrenamiento, juzgados en ambos ordenes con empates contando 0,5. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en bf16/fp16 para el modelo base de 1,5B, mas el pequeno adaptador LoRA; alrededor de 1-2 GB en cuantizacion 4-bit.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12GB, RTX 4070, RTX 4090) es suficiente; tambien A100/H100 para despliegues por lotes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM en fp16, o 2 GB en 4-bit.
- Opciones de despliegue: transformers + peft (metodo oficial), vLLM (fusionando el adaptador), llama.cpp u Ollama tras convertir el modelo fusionado a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| label-quality-dpo-qwen2.5-1.5b-d-seed43 | 1,5B + LoRA | no disponible | apache-2.0 | Adaptador DPO experimental sobre Qwen2.5-1.5B-Instruct |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | no disponible | apache-2.0 | Modelo base oficial, sin ajuste DPO |
| Otras muestras del proyecto (A-E) | 1,5B + LoRA | no disponible | apache-2.0 | Mismo base e hiperparametros, distinta seleccion de pares |

No se dispone de datos comparativos con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El juez claude-haiku-5-5 se uso tanto para filtrar los pares como para evaluar el resultado, por lo que su win rate (0.571) puede estar sobreestimado.
- El juez alternativo gpt-5.4-mini fallo la comprobacion contra etiquetas humanas y su resultado (0.495) solo se reporta a titulo informativo.
- No se ha evaluado la seguridad: se desconoce como el DPO ha modificado las tasas de rechazo o las respuestas daninas respecto al modelo base.
- El intervalo de confianza del win rate (0.511-0.630) incluye valores cercanos a 0.5, por lo que la mejora no es concluyente.
- IFEval no se ejecuto para esta semilla.
- El modelo es un adaptador LoRA: no puede usarse de forma autonoma sin cargar el modelo base Qwen/Qwen2.5-1.5B-Instruct.
- Licencia Apache 2.0 permite uso comercial, pero el autor no garantiza idoneidad para produccion.
- Capacidades multilingues y de contexto no documentadas para este adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ignatlevagin/label-quality-dpo-qwen2.5-1.5b-d-seed43
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio del proyecto: https://github.com/ignatl/label-quality-dpo
- Resultados completos: https://github.com/ignatl/label-quality-dpo#results
- Dataset de muestras: https://huggingface.co/datasets/ignatlevagin/label-quality-dpo-samples
- Dataset original: https://huggingface.co/datasets/nvidia/HelpSteer3
