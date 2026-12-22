# ignatlevagin/label-quality-dpo-qwen2.5-1.5b-d-seed42

## Resumen

`label-quality-dpo-qwen2.5-1.5b-d-seed42` es un adaptador LoRA entrenado con DPO (Direct Preference Optimization) sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Lo publica el usuario ignatlevagin como parte del proyecto de investigacion `label-quality-dpo`, cuyo objetivo es estudiar como afecta la calidad de las etiquetas de anotadores humanos en el entrenamiento por preferencias. El adaptador se ha entrenado sobre 8000 pares del split de entrenamiento de nvidia/HelpSteer3, seleccionados por un juez LLM (claude-haiku-5-5) que eligio en ambos ordenes la respuesta del anotador.

El interes del modelo es metodologico: no busca ser un asistente generalista de alto rendimiento, sino servir como artefacto reproducible (seed 42, hiperparametros documentados, codigo publico) para comparar estrategias de seleccion de pares en DPO. Al ser un adaptador PEFT sobre un modelo de 1.5B parametros, ocupa apenas 0.1 GB en disco y puede cargarse en GPU consumer con facilidad, lo que lo hace util para experimentos academicos y validaciones rapidas de pipelines de alineamiento.

El modelo hereda del base Qwen2.5-1.5B-Instruct la arquitectura transformer decoder-only y su contexto de 32K tokens. La evaluacion publicada se limita a una win rate de 0.579 frente al base con claude-haiku-5-5 como juez y un 0.431 en IFEval prompt-level strict accuracy, sin evaluacion de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | ~1.5B (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens (heredada del base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la model card; el base admite bf16/fp16 y cuantizacion GGUF/AWQ/INT8/INT4 al combinarse con el adaptador |
| Idiomas soportados | no disponible en la model card (el base Qwen2.5 soporta multiples idiomas, no documentado aqui) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft (TRL DPOTrainer) |
| Tamano del repo | ~0.1 GB |
| LoRA | r=16, alpha=32, dropout=0, todas las capas lineales |
| Dataset de entrenamiento | 8000 pares de nvidia/HelpSteer3 (config D de ignatlevagin/label-quality-dpo-samples) |
| Hiperparametros DPO | beta=0.1, lr=5e-6, cosine con 10% warmup, 1 epoca, 500 pasos de 16 pares, max_length=2048, bf16, seed 42 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de la familia Qwen2.5 con atencion causal estandar, RoPE y capas lineales densas. El entrenamiento se realizo con `DPOTrainer` de TRL usando PEFT: LoRA con rango 16, alpha 32, dropout 0 sobre todas las capas lineales. La referencia para DPO es el modelo base con el adaptador desactivado. Se entreno durante 1 epoca, 500 pasos de 16 pares (8000 pares en total), con longitud maxima de 2048 tokens, precision bf16 y semilla 42.

Los datos provienen de la configuracion D del dataset `ignatlevagin/label-quality-dpo-samples`, que a su vez filtra pares de nvidia/HelpSteer3 (split de entrenamiento). El criterio de seleccion de la config D es que un juez LLM (claude-haiku-5-5) elija en ambos ordenes la respuesta del anotador humano, lo que produce pares de mayor calidad percibida por el juez. El proyecto compara cinco configuraciones (A-E) que difieren solo en el criterio de seleccion de pares, para aislar el efecto de la calidad de las etiquetas en DPO. Como innovacion metodologica, el adaptador sirve como punto de comparacion reproducible; no introduce cambios arquitectonicos propios.

## Capacidades

- Generacion de texto conversacional en formato chat (heredada de Qwen2.5-1.5B-Instruct).
- Razonamiento basico y respuesta a instrucciones de un solo turno y multi-turno.
- Generacion de codigo y matematicas basicas (capacidades del base, no re-evaluadas tras DPO).
- Soporte de tool calling / function calling segun el formato de Qwen2.5 (no verificado tras el ajuste).
- Capacidad multilingue heredada del base (la model card no documenta idiomas).
- Sin modo thinking explicito, sin vision, sin audio.
- El ajuste DPO modula el estilo de respuesta hacia las preferencias del juez claude-haiku-5-5; no anade capacidades nuevas.

## Casos de uso

- Investigacion academica sobre alineamiento: el adaptador permite reproducir el experimento de la config D (seed 42, hiperparametros fijados) y compararlo con las configs A-C y E del proyecto para medir el impacto de la calidad de etiquetas en DPO. Es adecuado por su trazabilidad completa (codigo, datos, W&B artifact `adapter-d:v0`).
- Validacion de pipelines DPO en produccion: sirve como caso de prueba ligero (1.5B, 0.1 GB) para verificar que un pipeline de entrenamiento PEFT+TRL funciona de extremo a extremo antes de escalar a modelos mayores.
- Experimentos de evaluacion con LLM-as-a-judge: el propio proyecto usa claude-haiku-5-5 y gpt-5.4-mini como jueces; el adaptador es un sujeto de prueba para estudiar sesgos de jueces (el autor advierte que la win rate de 0.579 puede estar inflada porque el mismo modelo que selecciono los pares actua como juez).
- Prototipado de asistentes conversacionales en entornos con VRAM limitada: al cargar sobre Qwen2.5-1.5B-Instruct en bf16 o cuantizado, cabe en GPUs de 8-12 GB y permite iterar prompts y formatos de chat sin coste elevado.
- Estudio de degradacion o mejora en IFEval: el modelo reporta 0.431 en `prompt_level_strict_acc` (541 prompts) frente a 0.407 del base, con intervalo de confianza que incluye el cero, lo que lo hace util como caso de estudio de cambios marginales tras DPO.
- Base para ablaciones de hiperparametros DPO: al estar documentados beta, lr, rango LoRA y seed, se puede reentrenar con variaciones controladas y comparar contra este checkpoint como linea base.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Intervalo 95% | Referencia |
|---|---|---|---|
| Win rate vs base (claude-haiku-5-5, juez principal) | 0.579 | 0.520–0.637 | 200 prompts heldout de HelpSteer3 validation |
| Win rate vs base (gpt-5.4-mini, juez secundario) | 0.443 | 0.385–0.502 | Juez que fallo la comprobacion contra etiquetas humanas; solo informativo |
| IFEval prompt_level_strict_acc | 0.431 | diferencia 0.024 (−0.009 a 0.057) | 541 prompts; base 0.407 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La evaluacion de seguridad no se realizo.

## Requisitos de hardware

- VRAM estimada: ~3-4 GB en bf16 para el base 1.5B mas el adaptador LoRA (que anade decenas de MB); ~1-2 GB si se cuantiza a 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente; tambien A100/H100 para lotes grandes o evaluaciones masivas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 8 GB o mas en bf16, y en GPUs de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers + peft (uso documentado en la model card), vLLM (fusionando el adaptador con `merge_and_unload`), llama.cpp/Ollama tras conversion a GGUF del modelo fusionado, TGI con soporte LoRA.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano (1.5B) se esperan decenas de tokens por segundo en GPUs consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| label-quality-dpo-qwen2.5-1.5b-d-seed42 | ~1.5B (+LoRA) | 32K | Apache 2.0 | Adaptador DPO experimental, win rate 0.579 vs base con juez claude-haiku-5-5 |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32K | Apache 2.0 | Modelo base; IFEval 0.407; referencia del adaptador |
| Adaptadores de las configs A-C y E del proyecto label-quality-dpo | ~1.5B (+LoRA) | 32K | Apache 2.0 | Mismo base y pipeline, distinto criterio de seleccion de pares; resultados en el repo del proyecto |
| Modelos 1.5B alineados con DPO/RM de otras familias (p. ej. variantes de SmolLM2 o Phi-1.5 ajustadas) | ~1.3-1.5B | variable | variable | No disponibles datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La win rate de 0.579 frente al base puede estar inflada: el mismo modelo (claude-haiku-5-5) que selecciono los pares de la config D actua como juez principal. El juez secundario (gpt-5.4-mini), que fallo la validacion contra etiquetas humanas, da 0.443, por debajo del 0.5.
- El intervalo de confianza de la win rate (0.520–0.637) roza el 0.5 en el limite inferior; la mejora no es concluyente.
- En IFEval la diferencia frente al base (0.024) tiene un intervalo que incluye el cero (−0.009 a 0.057), por lo que no se puede afirmar mejora en seguimiento de instrucciones.
- No se evaluo seguridad: se desconoce como el DPO ha modificado las tasas de rechazo o las respuestas daninas respecto al base.
- Sesgos: no documentados; al heredar el base Qwen2.5-1.5B-Instruct y ajustarse sobre HelpSteer3 (dataset en ingles), es probable sesgo hacia el ingles y hacia el estilo de los anotadores de HelpSteer3, pero no hay analisis publicado.
- Riesgo de alucinacion: no evaluado especificamente; el modelo es de 1.5B, con la tasa de alucinacion esperable en ese tamano.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es un artefacto de investigacion sin garantias de calidad para produccion.
- El adaptador requiere cargar el base Qwen2.5-1.5B-Instruct por separado; no es un modelo autonomo.
- Las etiquetas de la model card no incluyen idiomas soportados ni datos de cuantizacion; cualquier uso multilingue o cuantizado debe validarse empiricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ignatlevagin/label-quality-dpo-qwen2.5-1.5b-d-seed42
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio del proyecto: https://github.com/ignatl/label-quality-dpo
- Resultados del proyecto: https://github.com/ignatl/label-quality-dpo#results
- Dataset de pares: https://huggingface.co/datasets/ignatlevagin/label-quality-dpo-samples
- Dataset original: https://huggingface.co/datasets/nvidia/HelpSteer3
