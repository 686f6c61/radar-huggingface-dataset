# mseo3/klear8b-planswap-pcdpo-h256-fbanc-v1-s80

## Resumen

klear8b-planswap-pcdpo-h256-fbanc-v1-s80 es un ajuste fino del modelo klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, publicado por el usuario mseo3 en Hugging Face. Se trata de un modelo de 8.190 millones de parametros (8,19 B) con licencia Apache 2.0, derivado de la familia Qwen3 segun las etiquetas del repositorio. El entrenamiento aplica una variante de DPO denominada "plan-contrast DPO" (pcdpo), cuyo objetivo es alinear el cuerpo de la respuesta con el plan que lo precede, penalizando respuestas correctas asociadas a un plan de contraste incorrecto.

El modelo resuelve un problema concreto de coherencia plan-respuesta: en lugar de optimizar solo la calidad del texto final, el entrenamiento contrasta la misma respuesta bajo dos planes distintos (elegido frente a rechazado), de modo que el modelo aprenda a condicionar el cuerpo de la respuesta al plan declarado. Es relevante para quienes investigan alineamiento con DPO sobre formatos estructurados de planificacion y para pipelines de agentes que separan una fase de planificacion de una fase de ejecucion.

La informacion publica es escasa: no hay model card extendida, ni idiomas declarados, ni pipeline, ni benchmarks. El repositorio ocupa 16,4 GB con pesos en safetensors en bf16 exacto, y registra 17 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, segun tags); detalles no disponibles |
| Parametros totales | 8.190.735.360 (8,19 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 exacto, fusionado desde FSDP con verl.model_merger) |

## Arquitectura y entrenamiento

El modelo parte de un checkpoint base de la familia Qwen3 con 8,19 B de parametros. No se documentan en la informacion disponible ni la composicion del dataset original, ni el numero de tokens de preentrenamiento, ni si hubo RLHF previo mas alla del ajuste supervisado del modelo base. Lo que si se detalla es la fase final: un entrenamiento DPO con beta 2,0, learning rate constante de 1e-6, normalizacion de la perdida por media (plan_dpo_norm=mean), tokens de respuesta completos (plan_dpo_tokens=response), KL desactivado (KL off), 32 pares por paso y 1 epoca equivalente a 169 pasos.

El dataset de preferencias consta de 5.427 pares construidos por "plan swap": para una misma respuesta y verificada por un juez, se empareja el plan que realmente la precede (elegido) contra un plan de contraste (rechazado). La perdida se restringe al span de los primeros 256 tokens del cuerpo tras la cabecera de plan (train_pcdpo_h256.parquet). El entrenamiento se ejecuto sobre 4 GPU H200 con el framework mopdRL (commit 8d0c8da5, script train_plan_format_grpo.sh con replay de agente de respuesta fija) y los pesos se fusionaron a HF en CPU con verl.model_merger, verificados mediante MANIFEST.md5.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen3 de 8 B; sin evaluacion publicada en este checkpoint.
- Planificacion estructurada: el ajuste entrena explicitamente la coherencia entre una cabecera de plan y el cuerpo de la respuesta que la sigue.
- Seguimiento de instrucciones condicionado al plan: el objetivo DPO penaliza cuerpos correctos bajo planes de contraste, lo que deberia reforzar la adherencia al plan declarado.
- Codigo y matematicas: presumibles por herencia del base Qwen3, pero no verificadas en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el pipeline de entrenamiento usa replay de agente, lo que sugiere uso previsto en entornos de agente, aunque no se documentan capacidades concretas.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Agentes con fase de planificacion separada: el modelo esta entrenado para que el cuerpo de la respuesta sea coherente con el plan declarado, por lo que encaja en arquitecturas plan-then-act donde se valida primero el plan y despues la ejecucion.
- Investigacion en alineamiento DPO: sirve como checkpoint de referencia para reproducir el esquema plan-contrast DPO con beta 2,0 y perdida restringida a los primeros 256 tokens del cuerpo.
- Evaluacion de coherencia plan-respuesta: util para medir si un modelo mantiene la respuesta alineada con el plan cuando se le presenta un plan de contraste, un escenario de test que el propio entrenamiento modela.
- Generacion de codigo guiada por plan: en pipelines que primero emiten un plan de implementacion y despues el codigo, el ajuste favorece que el codigo respete el plan previo.
- Fine-tuning posterior sobre tareas de formato: al estar en bf16 exacto y licencia Apache 2.0, es un punto de partida razonable para SFT adicional en dominios con estructura de plan.
- Despliegue en inferencia local o servida: con 8,19 B de parametros y pesos safetensors, se puede servir con vLLM o TGI en una unica GPU de 24-48 GB en bf16, o cuantizado para GPUs de consumo.
- Reproduccion de experimentos: el repositorio incluye MANIFEST.md5 y referencia al commit del framework, lo que facilita auditar la integridad de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 24 GB o mas para contexto corto.
- VRAM estimada cuantizado a 8 bits: en torno a 8-9 GB de pesos; a 4 bits, en torno a 4-5 GB, mas cache KV. No se publican variantes GGUF oficiales, por lo que la cuantizacion requeriria conversion propia.
- GPU recomendadas: H200 (usadas en el entrenamiento), H100, A100 80 GB para servicio en bf16 con contexto largo; A100 40 GB o L40S para contexto moderado.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con contexto limitado, y en RTX 3090/4080 con cuantizacion.
- Opciones de despliegue: vLLM y TGI para safetensors en bf16; llama.cpp u Ollama tras conversion a GGUF; el autor cita verl para la fusion de pesos, no para inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| klear8b-planswap-pcdpo-h256-fbanc-v1-s80 | 8,19 B | no disponible | Apache 2.0 | Ajuste DPO plan-contrast sobre base Qwen3; sin benchmarks publicados |
| Qwen3 8B (base de referencia) | ~8 B | no disponible en esta ficha | Apache 2.0 | Modelo original de la familia; referencia natural para comparar el efecto del ajuste |
| Modelos DPO genericos de 7-8 B | 7-8 B | variable | variable | Ajustes DPO estandar sobre respuesta completa; este checkpoint restringe la perdida al span del cuerpo tras el plan |

La comparacion cuantitativa no es posible porque no hay benchmarks publicados para este checkpoint ni datos de contexto e idiomas en la informacion disponible.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de mejora frente al modelo base en tareas estandar.
- Model card minima: no se documentan idiomas, contexto, datos de preentrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion: inherente a los modelos de 8 B; el ajuste DPO no lo mitiga y podria reforzar respuestas coherentes con planes incorrectos si el plan de contraste es plausible.
- Sesgos: no evaluados ni documentados; se heredan los del modelo base y los del juez que verifico las respuestas del dataset de pares.
- Especializacion estrecha: el entrenamiento se centra en coherencia plan-cuerpo con perdida limitada a 256 tokens; el comportamiento mas alla de ese span no esta optimizado por este ajuste.
- Repositorio de investigacion: 17 descargas y 0 likes, sin pipeline declarado; no hay garantia de mantenimiento ni de soporte.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las obligaciones de atribucion y las condiciones del modelo base.
- Integridad de pesos: el autor publica MANIFEST.md5; conviene verificar los md5 antes de desplegar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-h256-fbanc-v1-s80
- Modelo base: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Dataset de pares (privado, referencia del autor): mseo3/klear8b-planfmt-revmask-sft, ruta data/plan_swap_points_v1/pcdpo_v1 en el commit @19ca293d
- Framework de entrenamiento citado: mopdRL, commit 8d0c8da5 (script train_plan_format_grpo.sh)
- Herramienta de fusion de pesos citada: verl.model_merger (proyecto verl)
