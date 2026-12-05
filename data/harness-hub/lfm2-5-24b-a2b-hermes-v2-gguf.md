# harness-hub/LFM2.5-24B-A2B-hermes-v2-GGUF

## Resumen

LFM2.5-24B-A2B-hermes-v2-GGUF es la version en formato GGUF de un adaptador LoRA (denominado Harbor · Hermes) para el modelo base LiquidAI/LFM2.5-24B-A2B, un transformer de tipo Mixture of Experts (MoE) desarrollado por Liquid AI. El adaptador ha sido entrenado mediante aprendizaje por refuerzo dentro del entorno Hermes Agent de Nous Research y esta publicado por el usuario harness-hub. Su proposito es mejorar la eficiencia en el uso de herramientas (tool calling) en tareas de agentes, reduciendo el numero de llamadas a herramientas sin degradar la tasa de exito en la resolucion de tareas.

El artefacto publicado no contiene los pesos completos del modelo, sino unicamente el adaptador LoRA en precision F16 (fichero `LFM2.5-24B-A2B-harbor-hermes-lora-F16.gguf`), que debe aplicarse sobre una cuantizacion GGUF del modelo base. Segun la model card, el adaptador resuelve tareas con una frecuencia similar al modelo base, pero con un 13% menos de llamadas a herramientas en las tareas que ambos resuelven. El modelo base se distribuye bajo licencia LFM1.0 (Liquid Foundation Model), con restricciones de uso comercial.

La relevancia de esta publicacion radica en su enfoque practico: demuestra como el ajuste fino mediante RL sobre un modelo MoE de 24B parametros totales puede optimizar el comportamiento agentico en inferencia local con llama.cpp, reduciendo costes de computo y latencia asociados a las llamadas de herramientas. Sin embargo, el adaptador no ha sido re-evaluado en formato GGUF, por lo que su rendimiento en llama.cpp puede diferir del reportado en BF16 con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre transformer; adaptador LoRA sobre LFM2.5-24B-A2B |
| Parametros totales | 24B (modelo base); el adaptador LoRA no anade parametros al recuento total del modelo fusionado |
| Parametros activos | A2B (aproximadamente 2B activos, segun la nomenclatura del modelo base) |
| Longitud de contexto | 65.536 tokens (segun el comando de ejemplo de la model card; Hermes requiere al menos 64.000) |
| Tipos de cuantizacion | El adaptador se distribuye en F16; el modelo base en GGUF (Q8_0 recomendado por el autor) |
| Idiomas soportados | no disponible |
| Licencia | LFM1.0 (license_name: lfm1.0; license: other) |
| Formato de pesos | GGUF (adaptador LoRA); el base en safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo base LFM2.5-24B-A2B es un transformer con arquitectura Mixture of Experts (MoE) de 24B parametros totales y aproximadamente 2B parametros activos por token (denominacion A2B). El adaptador Harbor · Hermes es un LoRA entrenado mediante aprendizaje por refuerzo (RL) dentro del entorno Hermes Agent de Nous Research, con el objetivo de optimizar el comportamiento en tareas de agente: seleccion de herramientas, planificacion multi-paso y ejecucion eficiente de llamadas. El entrenamiento se realizo sobre los pesos en BF16 del modelo base.

La innovacion principal del adaptador es la reduccion del 13% en llamadas a herramientas en las tareas que el modelo resuelve, manteniendo una tasa de exito comparable a la del modelo base. Esto se traduce en menor latencia y menor coste por tarea en despliegues agenticos. La conversion a GGUF se realizo con `convert_lora_to_gguf.py` de llama.cpp en precision F16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni la metodologia RL especifica (tipo de recompensa, algoritmo) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base LFM2.5-24B-A2B.
- Tool calling / function calling optimizado: el adaptador esta especificamente entrenado para reducir el numero de llamadas a herramientas manteniendo la tasa de exito.
- Razonamiento agentico multi-paso: disenado para su uso dentro de Hermes Agent, con soporte para planificacion y ejecucion de tareas complejas.
- Ejecucion local: compatible con llama.cpp mediante `llama serve`, con soporte de adaptadores LoRA.
- Capacidades multilingues: no disponible (no se especifican idiomas en la model card).
- Capacidades de vision o audio: no disponible.
- Modo de razonamiento explicito (thinking mode): no disponible.

## Casos de uso

- Agentes autonomos de analisis de datos: el adaptador permite ejecutar consultas sobre ficheros CSV y generar respuestas (como en el ejemplo de la model card: "Which region had the highest revenue growth in sales.csv?") con menos llamadas a herramientas, reduciendo latencia y coste en pipelines de analisis repetitivos.
- Automatizacion de tareas con Hermes Agent: integracion directa con el entorno Hermes mediante configuracion de endpoint compatible con OpenAI (`base_url: http://localhost:8080/v1`), adecuado para flujos de trabajo que requieren al menos 64.000 tokens de contexto.
- Despliegue local en estaciones de trabajo: al ejecutarse sobre llama.cpp con cuantizacion Q8_0, permite inferencia en hardware sin GPU dedicada de datacenter, con contexto de 65.536 tokens.
- Optimizacion de costes en tool calling: en produccion, la reduccion del 13% en llamadas a herramientas disminuye el consumo de APIs externas y el tiempo de ejecucion en tareas que involucran multiples servicios.
- Prototipado de agentes con RL: util como referencia para investigadores que quieran replicar el pipeline de entrenamiento RL sobre modelos MoE con adaptadores LoRA.
- Evaluacion comparativa de adaptadores: sirve como punto de comparacion frente al modelo base para medir el impacto del entrenamiento RL en eficiencia de herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta que el adaptador resuelve tareas con una frecuencia similar al modelo base, con un 13% menos de llamadas a herramientas en las tareas que ambos resuelven. Estos resultados provienen de la evaluacion del adaptador original en BF16 con vLLM, no de la version GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Para un modelo MoE de 24B parametros totales en Q8_0, se estima un requisito en torno a 24-26 GB de VRAM, aunque esta cifra no esta confirmada en la informacion proporcionada.
- GPU recomendadas: no disponible. Por tamano, se requeririan GPU con al menos 24 GB de VRAM (RTX 4090, A100 40GB, H100) para Q8_0; cuantizaciones menores podrian caber en GPUs consumer de 16 GB.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) con Q8_0; en GPUs de 16 GB requeriria cuantizaciones mas agresivas (no confirmado).
- Opciones de despliegue: llama.cpp (`llama serve` con `--lora`), compatible con el ecosistema GGUF; Hermes Agent como cliente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B-hermes-v2-GGUF (este) | 24B totales / ~2B activos | 65.536 | LFM1.0 | GGUF (LoRA) | Adaptador RL para eficiencia en tool calling |
| LFM2.5-24B-A2B (base) | 24B totales / ~2B activos | no disponible | LFM1.0 | safetensors, GGUF | Modelo base sin adaptador |
| LFM2.5-24B-A2B-hermes-v2 (adaptador original) | 24B totales / ~2B activos | no disponible | LFM1.0 | PEFT (BF16) | Version sin convertir a GGUF, evaluada con vLLM |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no ha sido re-evaluado en formato GGUF: las puntuaciones de la model card original provienen de vLLM en BF16, y una base cuantizada puede alterar los resultados.
- La licencia LFM1.0 puede imponer restricciones al uso comercial; es necesario revisar los terminos en el enlace oficial antes de desplegar en produccion.
- Riesgo de alucinacion inherente al modelo base, no mitigado por el adaptador.
- Idiomas soportados no especificados; el rendimiento multilingue es incierto.
- El adaptador requiere el modelo base en GGUF y llama.cpp con soporte de LoRA; no es un modelo autonomo.
- La reduccion del 13% en llamadas a herramientas solo aplica a las tareas que el modelo resuelve; en tareas no resueltas el comportamiento puede no mejorar.
- Sesgos conocidos: no disponible.
- El contexto minimo requerido por Hermes Agent es de 64.000 tokens, lo que limita su uso en entornos con menor ventana.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/harness-hub/LFM2.5-24B-A2B-hermes-v2-GGUF
- Adaptador original: https://huggingface.co/harness-hub/LFM2.5-24B-A2B-hermes-v2
- Modelo base LiquidAI: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- GGUF del modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-GGUF
- Licencia LFM1.0: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B/blob/main/LICENSE
- Repositorio Hermes Agent: https://github.com/NousResearch/hermes-agent
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
