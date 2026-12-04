# auditdpo/qwen3-1.7b-audit-dpo

## Resumen

auditdpo/qwen3-1.7b-audit-dpo es un checkpoint de ajuste fino mediante DPO (Direct Preference Optimization) construido sobre Qwen3-1.7B, un modelo transformer denso de 1.720.574.976 parametros desarrollado originalmente por Alibaba Qwen. Lo publica el usuario auditdpo como parte del proyecto de investigacion audit_dpo, alojado en GitHub, cuyo objetivo es auditar el proceso de anotacion de preferencias: el modelo se entrena sobre pares en los que las etiquetas se han invertido cuando tres jueces independientes, entre ellos Llama 3.3 70B, coincidian en preferir la respuesta marcada como rechazada.

El modelo parte del checkpoint SFT auditdpo/qwen3-1.7b-sft (commit 416063e) y aplica una fase de DPO con 60.679 pares del dataset auditdpo/train (config audit_dpo), beta 0,01, learning rate 8e-07, batch efectivo 128 y una perdida media de 0,561405. Es relevante ahora porque documenta de forma reproducible una metodologia para detectar y corregir ruido en datasets de preferencias, un problema conocido en alineamiento, y lo hace sobre un modelo pequeno y con licencia Apache-2.0, lo que facilita su replicacion.

Se trata de un artefacto de investigacion mas que de un modelo de produccion: 27 descargas, sin pipeline declarado y sin model card extendida. Su interes esta en el proceso (auditoria de etiquetas, trazabilidad de commits, logs por par en run/) y no tanto en un salto de capacidades respecto al Qwen3-1.7B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), ajustado con DPO |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el repo contiene pesos safetensors (6,9 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura de base es la de Qwen3-1.7B: un transformer decoder-only denso con 1.720.574.976 parametros. Sobre ese checkpoint se aplica una fase SFT (auditdpo/qwen3-1.7b-sft) y despues una fase DPO con los hiperparametros declarados en la model card: beta 0,01, learning rate 8e-07, batch efectivo 128 y 60.679 pares de preferencia del dataset auditdpo/train (config audit_dpo), con una perdida DPO media de 0,561405 sobre los pares. La semilla usada es 42.

La innovacion metodologica es la auditoria de etiquetas: los pares del dataset tienen sus etiquetas intercambiadas cuando tres jueces, incluido Llama 3.3 70B, prefieren de forma concordante la respuesta originalmente marcada como rechazada. Segun la model card, ningun texto generado por Llama forma parte del corpus de entrenamiento y los pesos siguen siendo los de Qwen3 bajo Apache-2.0; la mencion a Llama se refiere unicamente al uso de esos jueces para reetiquetar. No se detalla la composicion del dataset, el numero de tokens de entrenamiento ni si hubo fases adicionales de RLHF.

## Capacidades

- Generacion de texto y razonamiento general heredados de Qwen3-1.7B.
- Generacion de codigo y resolucion de problemas matematicos basicos, limitada por el tamano de 1,7B parametros.
- Ajuste de preferencias orientado a respuestas mas alineadas con el criterio agregado de tres jueces.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible; depende de las capacidades del checkpoint SFT y de la plantilla de chat de Qwen3.
- Razonamiento multi-paso y uso como agente: no documentado especificamente para este checkpoint.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking explicito): no disponibles; el modelo es solo texto segun los tags.

## Casos de uso

- Investigacion en alineamiento: reproducir el pipeline audit_dpo sobre Qwen3-1.7B para estudiar como afecta la correccion de etiquetas ruidosas a la perdida DPO y al comportamiento final; el repo incluye logs por par en run/.
- Auditoria de datasets de preferencias: usar el modelo como referencia para comparar politicas entrenadas con etiquetas originales frente a etiquetas auditadas y medir el desplazamiento en las respuestas.
- Experimentos academicos de bajo coste: con 1,7B parametros se puede entrenar y evaluar en una sola GPU consumer, lo que permite iterar sobre hiperparametros de DPO (beta, learning rate) sin infraestructura grande.
- Base para ajuste posterior: al estar bajo Apache-2.0 y en safetensors, sirve como punto de partida para SFT o DPO adicionales en dominios concretos con requisitos de licencia permisiva.
- Evaluacion de jueces automaticos: el propio metodo de reetiquetado con tres jueces se puede replicar para validar la fiabilidad de jueces LLM en tareas de preferencia.
- Prototipado de asistentes conversacionales ligeros: para demos internas donde el coste de inferencia importa y no se requiere un modelo grande; conviene validar antes la calidad real frente al Qwen3-1.7B original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en fp16 los 1.720.574.976 parametros ocupan aproximadamente 3,4 GB solo de pesos; con overhead de activaciones y cache KV conviene reservar 5-6 GB. En cuantizacion de 8 bits, unos 2 GB; en 4 bits, alrededor de 1 GB (estimaciones a partir del numero de parametros, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, 3070, 4060, 4070) para fp16; A100 o H100 no son necesarias y solo aportarian throughput.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas.
- Opciones de despliegue: transformers (el snippet de la model card usa AutoModelForCausalLM y AutoTokenizer); vLLM, llama.cpp, Ollama o TGI requeririan conversion o verificacion de compatibilidad, no documentada en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| auditdpo/qwen3-1.7b-audit-dpo | 1,72B | no disponible | Apache-2.0 | DPO con etiquetas auditadas por tres jueces; 27 descargas |
| Qwen3-1.7B (original) | 1,72B | no disponible | Apache-2.0 | Modelo base de referencia; sin la fase de auditoria de preferencias |
| auditdpo/qwen3-1.7b-sft | 1,72B | no disponible | Apache-2.0 | Checkpoint SFT previo del mismo pipeline, sin DPO |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion con muy poca traccion (27 descargas, 0 likes) y sin evaluacion publica de calidad; no hay garantia de que supere al Qwen3-1.7B original en tareas generales.
- El reetiquetado depende del criterio de tres jueces, uno de ellos Llama 3.3 70B; los sesgos de esos jueces pueden transferirse al modelo.
- Riesgo de alucinacion propio de un modelo de 1,7B parametros, especialmente en dominios especializados y contextos largos.
- No se documentan idiomas soportados ni longitud de contexto; no asumir el contexto nativo de Qwen3 sin verificarlo.
- La licencia Apache-2.0 permite uso comercial, pero la model card no ofrece garantias ni soporte; conviene revisar la licencia de Llama 3.3 si se reutiliza el metodo de reetiquetado con ese juez.
- El checkpoint esta atado a commits concretos del SFT y del dataset; cambios en esos artefactos rompen la reproducibilidad.
- No hay informacion sobre sesgos medidos, filtros de seguridad ni evaluaciones de toxicidad.

## Enlaces

- Hugging Face: https://huggingface.co/auditdpo/qwen3-1.7b-audit-dpo
- Checkpoint SFT base: https://huggingface.co/auditdpo/qwen3-1.7b-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/auditdpo/train
- Repositorio del proyecto: https://github.com/IvanDobrovolsky/audit_dpo
- Licencia de Llama 3.3: https://github.com/meta-llama/llama-models/blob/main/models/llama3_3/LICENSE
