# mradermacher/Qwen3.8-27B-think-pi-adapted-bf16-i1-GGUF

## Resumen

Qwen3.8-27B-think-pi-adapted-bf16-i1-GGUF es una cuantizacion GGUF del modelo prithivMLmods/Qwen3.8-27B-think-pi-adapted-bf16, un ajuste fino orientado a agentes y razonamiento (thinking) construido sobre una base Qwen de 27.320 millones de parametros. El autor de esta publicacion es mradermacher, especialista en cuantizaciones GGUF, que distribuye versiones con imatrix (i1) para uso en llama.cpp y entornos compatibles.

El modelo base incorpora tecnicas de entrenamiento por refuerzo (GRPO, async-GRPO) mediante TRL, adaptadores LoRA y un "harness adapter" orientado a tareas de agente (tags harbor, openenv, pi, harness-adapter). Los datasets de entrenamiento referenciados son scale800-harbor, harness-adapters, termgrade-train-harbor y termgrade-environments, todos ellos centrados en evaluacion y ejecucion de tareas de agente.

Esta ficha cubre la version cuantizada publicada por mradermacher con licencia Apache 2.0, idioma declarado ingles y orientacion a generacion de texto conversacional con capacidad de razonamiento extendido (etiquetas think). Es relevante para desarrolladores que quieran desplegar un modelo de 27B con capacidades de agente en hardware de consumo o servidores modestos mediante cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8), no disponible el detalle exacto de la variante |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, imatrix |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en bf16 |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de una base Qwen de 27,3B parametros. El autor del modelo base (prithivMLmods) aplico tecnicas de entrenamiento por refuerzo con GRPO y async-GRPO a traves de TRL, combinadas con adaptadores LoRA y un harness adapter para tareas de agente. Los datasets empleados (harness-hub/scale800-harbor, harness-hub/harness-adapters, harness-hub/termgrade-train-harbor, ai-and/termgrade-environments) apuntan a un entrenamiento orientado a ejecucion de tareas, evaluacion de terminal y entornos de agente.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases adicionales de RLHF o DPO mas alla del GRPO mencionado. La cuantizacion publicada por mradermacher emplea imatrix (importancia matricial) para mejorar la calidad de las cuantizaciones de baja precision, con versiones que van desde i1-Q2_K (11,3 GB) hasta i1-Q6_K (22,5 GB). El repositorio incluye un fichero imatrix para que otros usuarios puedan generar sus propias cuantizaciones.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento extendido mediante etiquetas think (modo thinking).
- Capacidades de agente: el modelo base se entreno con harness adapters y entornos de agente (harbor, openenv).
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible, pero los tags de agente y harness-adapter sugieren orientacion a este uso.
- Razonamiento multi-paso: inferido del entrenamiento con GRPO y harness de agente.
- Capacidad de vision: la model card indica "This is a vision model - mmproj files (if any) will be in the static repository", por lo que podria soportar vision si se incluyen los ficheros mmproj en la version estatica.
- Capacidades multilingues: limitadas al ingles segun el campo language.

## Casos de uso

- Agentes autonomos de terminal: el modelo base se entreno con termgrade-environments y harness de terminal, por lo que es adecuado para tareas de ejecucion de comandos y resolucion de problemas en entornos de consola.
- Automatizacion de tareas de agente multi-paso: gracias al entrenamiento con GRPO y async-GRPO, puede emplearse en pipelines donde el modelo debe planificar y ejecutar secuencias de acciones con retroalimentacion.
- Razonamiento con modo thinking en produccion: util para tareas que requieren cadena de razonamiento explicita antes de responder, como analisis de incidencias o depuracion de codigo.
- Despliegue en hardware de consumo: las cuantizaciones i1-Q4_K_M (17,1 GB) e i1-Q4_K_S (15,9 GB) permiten ejecutar el modelo en GPUs con 24 GB de VRAM (RTX 3090, RTX 4090) mediante llama.cpp u Ollama.
- Evaluacion de modelos de agente: sirve como referencia para comparar el rendimiento de harness adapters y entornos de agente en tareas estandarizadas.
- Generacion de codigo asistida: aunque no se detalla el rendimiento en benchmarks de codigo, el entrenamiento con entornos de terminal y harness sugiere utilidad en tareas de scripting y automatizacion.
- Prototipado de asistentes conversacionales en ingles: con contexto conversacional y modo thinking para respuestas mas elaboradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion):
  - i1-Q2_K: 11,3 GB
  - i1-Q3_K_S: 12,4 GB
  - i1-IQ3_S: 12,9 GB
  - i1-Q3_K_M: 13,8 GB
  - i1-IQ4_XS: 15,6 GB
  - i1-Q4_K_S: 15,9 GB
  - i1-Q4_K_M: 17,1 GB
  - i1-Q5_K_M: 19,7 GB
  - i1-Q6_K: 22,5 GB
- GPU recomendadas: RTX 3090/4090 (24 GB) para cuantizaciones Q4 y Q5; A100/H100 para bf16 o Q6_K con contexto largo.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 y GPUs con 16-24 GB para cuantizaciones Q3-Q4. Las cuantizaciones Q5-Q6 requieren 20-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El modelo base es compatible con transformers y text-generation-inference.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-think-pi-adapted-bf16-i1-GGUF (este) | 27,3B | no disponible | Apache 2.0 | GGUF | Cuantizacion i1 con imatrix, orientado a agentes |
| Qwen3.8-27B-think-pi-adapted-bf16 (base) | 27,3B | no disponible | Apache 2.0 | safetensors | Modelo original en bf16, mismo entrenamiento |
| Qwen3.8-27B-think-pi-adapted-bf16-GGUF (static) | 27,3B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas sin imatrix |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como modelo de 27B con modo thinking, puede generar razonamientos plausibles pero incorrectos.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Contexto: no se especifica la longitud de contexto, lo que impide garantizar conversaciones de contexto largo.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de los datasets de entrenamiento.
- Vision: solo disponible si se incluyen los ficheros mmproj en la version estatica; esta version i1 no los incluye.
- Produccion: al ser una cuantizacion de baja precision, las cuantizaciones Q2-Q3 pueden degradar la calidad; se recomienda Q4_K_M o superior para uso en produccion.
- Fecha de creacion futura (2026-12-03): verificar la vigencia y el estado del repositorio antes de usarlo.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/Qwen3.8-27B-think-pi-adapted-bf16-i1-GGUF
- Modelo base: https://huggingface.co/prithivMLmods/Qwen3.8-27B-think-pi-adapted-bf16
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen3.8-27B-think-pi-adapted-bf16-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3.8-27B-think-pi-adapted-bf16-i1-GGUF
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
