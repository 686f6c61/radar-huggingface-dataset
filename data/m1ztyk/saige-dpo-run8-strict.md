# M1ztyk/SAIGE-dpo-run8-strict

## Resumen

SAIGE-dpo-run8-strict es un adaptador LoRA entrenado con DPO (Direct Preference Optimization) sobre el modelo base Qwen/Qwen2.5-14B-Instruct. Lo desarrolla el usuario M1ztyk y forma parte de una serie de experimentos (run 8) destinados a evaluar si filtrar pares de preferencia de "alto contraste" del conjunto SAIGE permite obtener una senal de preferencia aprendible. El resultado, segun la propia model card, es negativo: el adaptador no aprende una preferencia generalizable.

El adaptador se entrena sobre el subconjunto `strict` del dataset M1ztyk/SAIGE-right-speech-dpo-rejudged, que contiene 29 pares de entrenamiento y 9 de evaluacion. Con 68,8 millones de parametros entrenables (LoRA r16/alpha32 sobre todas las proyecciones), el entrenamiento se completa en 177,1 segundos en una A100-80 usando bf16 sin cuantizacion.

Su relevancia es metodologica mas que practica: documenta de forma transparente un caso de sobreajuste en DPO con conjuntos de preferencia muy pequenos y pares casi empatados, y advierte explicitamente de que no debe tratarse como un checkpoint SAIGE funcional. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-14B-Instruct) con adaptador LoRA |
| Parametros totales | 14B (modelo base) + 68,8M entrenables en el adaptador LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada para el adaptador (el base Qwen2.5-14B-Instruct soporta contexto largo, pero no se especifica aqui) |
| Tipos de cuantizacion | bf16 durante el entrenamiento; no se documentan cuantizaciones del adaptador |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-14B-Instruct, un transformer decoder-only de 14B parametros. El metodo de alineacion es DPO con perdida sigmoide y termino SFT, `beta=0.1`, con LoRA r16/alpha32 sobre todas las proyecciones (68,8M parametros entrenables), precision bf16 sin cuantizacion. La configuracion de entrenamiento usa max_length 1024, batch efectivo 4 (2 por dispositivo con grad-accum 2), LR 5e-6 y 48 pasos, equivalentes a 6 epocas sobre 29 pares.

El dataset es el config `strict` de M1ztyk/SAIGE-right-speech-dpo-rejudged, con 29 pares de entrenamiento y 9 de evaluacion. El filtro "strict" conserva pares cuyo gap rejuzgado es >= 1 punto en una escala de 10, con un gap medio de 0,94. El entrenamiento se ejecuto en una A100-80 en 177,1 s (0,271 pasos/s), con un tiempo total de 4m51s incluyendo carga y push. El mejor checkpoint es el final (`checkpoint-48`, eval_loss 3.1471).

## Capacidades

- Generacion de texto y conversacion multi-turno heredadas del modelo base Qwen2.5-14B-Instruct.
- Razonamiento, codigo y matematicas heredados del base (no verificados en este adaptador).
- Soporte de tool calling y function calling heredado del base.
- Capacidades multilingues heredadas del base (no documentadas para el adaptador).
- Ajuste de estilo de respuesta orientado a "right speech" segun el dataset SAIGE, aunque la model card advierte de que el cambio de comportamiento no esta verificado y probablemente supone un riesgo de regresion.
- No se documentan capacidades adicionales especificas del adaptador.

## Casos de uso

- Reproduccion de experimentos de DPO: sirve como referencia documentada de un caso de sobreajuste con conjuntos de preferencia pequenos, util para investigadores que disenen pipelines de alineacion.
- Auditoria de metodologia de filtrado de pares: permite estudiar por que un filtro de "alto contraste" con gap >= 1/10 no produce senal, y comparar con la variante `conservative`.
- Docencia sobre DPO y LoRA: ejemplo real de configuracion TRL (beta, r, alpha, LR, epocas) con metricas por paso en `run8_metrics.json`.
- Baseline negativo en evaluaciones de alineacion: util para contrastar contra adaptadores que si aprenden preferencia, midiendo accuracy y margins en eval.
- Estudio de robustez de jueces automaticos: el dataset subyacente (rejudged) permite analizar el ruido de un juez a escala 10 puntos.
- Pruebas de integracion PEFT: el snippet de uso con `PeftModel` y `apply_chat_template` sirve para validar pipelines de carga de adaptadores sobre Qwen2.5-14B.
- No recomendado para despliegue en produccion orientado a comportamiento SAIGE, segun la propia model card.

## Benchmarks y rendimiento

| Metrica | strict (run 8) | conservative |
|---|---|---|
| Pares de entrenamiento | 29 | 62 |
| Pares de evaluacion | 9 | 16 |
| eval_loss | 3.1471 | 3.1878 |
| eval_rewards/accuracies | 0.50 | 0.50 |
| eval_rewards/margins | -0.015 | -0.005 |
| eval_rewards/chosen | -0.053 | 0.089 |
| eval_rewards/rejected | -0.038 | 0.094 |

La accuracy de entrenamiento alcanzo 0.83-0.90 con margins de +0.17 a +0.27 en los pasos 35-45, mientras que en evaluacion se mantuvo en el azar (0.50) y con margin <= 0. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-14B-Instruct en bf16 requiere aproximadamente 28 GB de pesos; con overhead de activaciones y cache KV, se recomienda al menos 40 GB. El adaptador LoRA anade ~0,14 GB.
- GPU recomendadas: A100-80 (usada en entrenamiento), H100, o GPUs con >= 40 GB para bf16. Para cuantizacion 4-bit del base, una RTX 4090 (24 GB) podria ser suficiente, aunque no se documenta en la informacion disponible.
- Cabe en consumer GPU: en bf16 no en GPUs de 24 GB; con cuantizacion del base podria caber en RTX 4090/3090, no verificado.
- Opciones de despliegue: transformers + PEFT (documentado), vLLM, llama.cpp u Ollama requeririan fusion del adaptador con el base y no estan documentados.
- Latencia y throughput: no disponibles. Solo se documenta throughput de entrenamiento (0,271 pasos/s en A100-80).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAIGE-dpo-run8-strict | 14B + 68,8M LoRA | no disponible | eval accuracy 0.50, margin -0.015 | apache-2.0 | Hugging Face |
| SAIGE-dpo-run8-conservative | 14B + LoRA | no disponible | eval accuracy 0.50, margin -0.005 | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-14B-Instruct (base) | 14B | no disponible en esta ficha | no disponible | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks estandar para comparar con otros adaptadores DPO de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No debe tratarse como un checkpoint SAIGE funcional: la accuracy de entrenamiento (0.83-0.90) frente a la de evaluacion (0.50) indica memorizacion de 29 pares y riesgo de regresion en entradas reales.
- El conjunto de evaluacion tiene solo 9 pares; a 0.50 de accuracy, el intervalo de ruido es amplio y "sin senal" es la unica lectura defendible.
- El filtro de contraste (gap >= 1/10, media 0.94) esta dentro del ruido del juez, por lo que el subconjunto no es significativamente mas contrastivo que el conjunto completo.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; se heredan los del modelo base.
- Limitaciones de contexto e idioma del adaptador: no documentadas.
- Licencia Apache 2.0 permite uso comercial, pero el autor desaconseja su uso en produccion por el riesgo de regresion.
- No se genero dashboard en vivo (Trackio Space no creado por limitaciones del plan de la cuenta); solo existe `run8_metrics.json`.

## Enlaces

- Hugging Face: https://huggingface.co/M1ztyk/SAIGE-dpo-run8-strict
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Dataset: https://huggingface.co/datasets/M1ztyk/SAIGE-right-speech-dpo-rejudged
- Variante conservative: https://huggingface.co/M1ztyk/SAIGE-dpo-run8-conservative
- Paper DPO: https://huggingface.co/papers/2305.18290
- Repositorio TRL: https://github.com/huggingface/trl
