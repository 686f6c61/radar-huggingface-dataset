# mseo3/klear8b-planswap-pcdpo-r1big-v1-s25

## Resumen

klear8b-planswap-pcdpo-r1big-v1-s25 es un ajuste fino de 8.190.735.360 parametros desarrollado por el usuario mseo3, derivado del modelo base mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, que a su vez parte de la familia Qwen3 (segun los tags del repositorio). El modelo se ha entrenado con una variante de DPO denominada "plan-contrast DPO" (pcdpo), cuyo objetivo es que el modelo aprenda a producir un cuerpo de respuesta coherente con el plan que lo precede, penalizando respuestas identicas colocadas bajo un plan de contraste incorrecto.

La innovacion principal es el planteamiento del par de preferencia: en lugar de comparar dos respuestas distintas, se mantiene fija la respuesta elegida (y) y se empareja con el mismo cuerpo bajo un plan de contraste como rechazado. Esto entrena al modelo para condicionar la generacion al plan declarado, no solo a la calidad superficial del texto. El entrenamiento se realizo en 169 pasos (una epoca) con 5.427 pares, beta 2.0 y tasa de aprendizaje constante de 1e-6.

Es un modelo de investigacion, con 20 descargas y sin likes en el momento de la consulta, orientado a experimentacion con formatos de planificacion y alineamiento. No dispone de model card extendida, benchmarks publicados ni pipeline declarado, por lo que su evaluacion practica requiere pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags del repositorio) |
| Parametros totales | 8.190.735.360 (8,19 mil millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16 exacto, fusionado con verl.model_merger) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino sobre un checkpoint de 8,19 mil millones de parametros de la familia Qwen3. El entrenamiento parte de mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, que actua simultaneamente como inicializacion y como modelo de referencia. Se emplea una variante de DPO llamada plan-contrast DPO (pcdpo), en la que el span de perdida cubre el cuerpo completo de la respuesta mas su marcador de fin.

Los pares de preferencia se construyen manteniendo fijo el cuerpo de respuesta verificado por un juez (y) y variando unicamente el plan que lo precede: el plan correcto es la opcion elegida y un plan de contraste es la rechazada. Se usaron 5.427 pares procedentes del dataset privado mseo3/klear8b-planfmt-revmask-sft (ruta data/plan_swap_points_v1/pcdpo_v1, commit @19ca293d). Hiperparametros: beta 2.0, learning rate constante de 1e-6, normalizacion plan_dpo_norm=mean, plan_dpo_tokens=response, KL desactivado, 32 pares por paso y una epoca (169 pasos). El codigo corresponde a mopdRL 8d0c8da5 (train_plan_format_grpo.sh con replay de agente de respuesta fija) y el entrenamiento se ejecuto en 4x H200 (brewster). Los pesos se fusionaron de FSDP a formato Hugging Face en CPU con verl.model_merger, en bf16 exacto, y se publica un MANIFEST.md5 con el md5 de cada fichero.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Qwen3 de 8B.
- Condicionamiento explicito al plan: el modelo esta entrenado para que el cuerpo de respuesta sea coherente con el plan declarado, no solo con la pregunta.
- Razonamiento multi-paso y planificacion estructurada, dado el formato de planes sobre el que se ha ajustado.
- Capacidad de codigo y matematicas presumiblemente heredada del base Qwen3 (no verificada en este checkpoint).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades multimodales: no disponibles.
- Modo thinking con etiquetas think: no confirmado.
- Idiomas: no disponible.

## Casos de uso

- Experimentacion en alineamiento: util para investigadores que quieran reproducir o extender el esquema plan-contrast DPO y comparar con DPO estandar sobre el mismo modelo base.
- Generacion condicionada a planes en pipelines de agentes: el modelo puede recibir un plan explicito y generar el cuerpo de respuesta que lo desarrolla, lo que encaja en arquitecturas de planificador-ejecutor.
- Evaluacion de robustez plan-respuesta: sirve como modelo de prueba para medir si un sistema detecta incoherencias entre el plan declarado y la respuesta generada.
- Investigacion sobre formatos de planificacion: el nombre del base (planfmt) sugiere entrenamiento previo en formato de planes; este checkpoint permite estudiar como evoluciona esa capacidad tras el DPO.
- Base para ajustes posteriores: al estar en bf16 exacto y con licencia Apache 2.0, puede servir de punto de partida para SFT o RL adicionales en entornos de investigacion.
- Reproducibilidad de experimentos: el repositorio incluye MANIFEST.md5 y referencias a commits concretos, lo que facilita auditar la cadena de entrenamiento en publicaciones o tesis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB.
- VRAM estimada en cuantizacion 8 bits (si se genera): en torno a 9-10 GB; en 4 bits, en torno a 5-6 GB. No se publican cuantizaciones oficiales.
- GPU recomendadas: H200 o H100 para entrenamiento (el autor uso 4x H200); para inferencia, A100 40/80 GB, L40S o RTX 4090 (24 GB) en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 con contexto limitado; en RTX 3090 (24 GB) de forma ajustada; en GPUs de 16 GB solo mediante cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir a GGUF, y transformers con accelerate. No hay pipeline declarado en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| klear8b-planswap-pcdpo-r1big-v1-s25 | 8,19B | no disponible | Apache 2.0 | Hugging Face, 20 descargas | Ajuste DPO de investigacion sobre base Qwen3 |
| Qwen3-8B (original) | ~8B | no disponible en esta ficha | Apache 2.0 | Ampliamente disponible | Modelo base de referencia de la familia |
| Modelo base del autor (planfmt-sftg-v3orth-revm2v2) | 8,19B | no disponible | Apache 2.0 | Hugging Face | Checkpoint previo de SFT sobre el que se aplica pcdpo |

La comparacion con alternativas comerciales o de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion con muy poca validacion externa: 20 descargas y 0 likes; no hay benchmarks ni evaluaciones independientes.
- Riesgo de alucinacion inherente a un modelo de 8B ajustado con DPO sobre un dataset privado; no se ha medido su tasa de error.
- El ajuste esta especializado en coherencia plan-respuesta; puede degradar otras capacidades del base Qwen3 si el DPO se aplico de forma agresiva (beta 2.0, KL desactivado).
- Al desactivar el termino KL, no hay garantia explicita de que la distribucion se mantenga proxima a la del modelo de referencia.
- Idiomas soportados no documentados; el dataset de entrenamiento es privado, lo que impide conocer su composicion linguistica.
- Contexto maximo no documentado; no asumir la ventana del Qwen3 original sin verificacion.
- Licencia Apache 2.0 permite uso comercial, pero la falta de evaluacion hace desaconsejable su despliegue en produccion sin pruebas exhaustivas.
- El repositorio depende de un dataset privado y de commits concretos; la reproducibilidad completa no esta garantizada para terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-r1big-v1-s25
- Modelo base: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Dataset referenciado (privado): mseo3/klear8b-planfmt-revmask-sft, ruta data/plan_swap_points_v1/pcdpo_v1 (commit @19ca293d)
- Codigo de entrenamiento: mopdRL, commit 8d0c8da5 (train_plan_format_grpo.sh)
- Paper, blog o demo: no disponibles en la informacion proporcionada.
