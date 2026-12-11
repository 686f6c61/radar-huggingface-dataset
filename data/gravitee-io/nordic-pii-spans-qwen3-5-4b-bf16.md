# gravitee-io/nordic-pii-spans-qwen3.5-4b-BF16

## Resumen

Nordic PII Spans (Qwen3.5-4B) es un modelo especializado en la deteccion y extraccion de datos personales (PII) en texto en noruego (Bokmål y Nynorsk) y sueco. Lo desarrolla gravitee-io y parte del modelo base Qwen/Qwen3.5-4B, sobre el que se ha realizado un ajuste fino supervisado. Su proposito es devolver, para cada fragmento de texto, una lista estructurada en JSON con cada dato personal encontrado, su categoria (PERSON, PHONE, etc.) y un identificador de referencia que permite anonimizar o pseudonimizar el texto de forma coherente.

La relevancia del modelo radica en su especializacion: en lugar de un modelo generalista, ofrece una tarea acotada con una salida JSON estricta y un rendimiento medido en F1 exacto cercano a 0,96 sobre un conjunto de test de 2.000 textos. Esto lo hace adecuado para pipelines de redaccion de datos en entornos nordicos, donde los modelos multilingues genericos suelen rendir peor en Bokmål, Nynorsk y sueco.

Esta version concreta es el build BF16 en safetensors (9,1 GB), pensado para vLLM y Transformers, y sirve como punto de partida para los builds GGUF (Ollama/llama.cpp) y NVFP4 (vLLM sobre Blackwell) publicados por el mismo autor. El modelo tiene 4.539.265.536 parametros, licencia Apache 2.0 y una torre de vision heredada de Qwen3.5-4B que no se entreno (solo se uso texto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con torre de vision heredada sin entrenar; clase `Qwen3_5ForConditionalGeneration` |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion; el ejemplo de despliegue usa `--max-model-len 4096` |
| Tipos de cuantizacion | BF16 (este repo); el autor publica ademas Q8_0 GGUF y NVFP4 (compressed-tensors) |
| Idiomas soportados | nb (Bokmål), nn (Nynorsk), sv (sueco) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen3.5-4B, un transformer decoder-only de 4.539 millones de parametros. La clase de pesos es `Qwen3_5ForConditionalGeneration`, lo que implica que el checkpoint incluye la torre de vision del modelo base, aunque esta no se entreno ni se utiliza: el ajuste se realizo exclusivamente sobre texto. El entrenamiento fue un fine-tuning supervisado orientado a una tarea de extraccion de spans con salida JSON estructurada.

La innovacion tecnica principal es el formato de salida y el control del modo de razonamiento. El modelo fue entrenado para responder inmediatamente despues de un bloque de razonamiento vacio, de modo que en produccion debe desactivarse el modo thinking mediante `"chat_template_kwargs": {"enable_thinking": false}`. Con el modo thinking activado, el modelo tiende a razonar en lugar de emitir la respuesta JSON, lo que degrada la tarea. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Extraccion de PII en noruego (Bokmål y Nynorsk) y sueco, devolviendo JSON con `spans`, `label`, `text` y `ref`.
- Agrupacion por persona: el campo `ref` permite asociar distintos datos (por ejemplo, nombre y telefono) a la misma entidad para pseudonimizacion coherente.
- Salida JSON estricta, apta para consumo programatico en pipelines de redaccion.
- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Soporte de despliegue via vLLM y Transformers; el autor ofrece tambien builds para Ollama/llama.cpp (GGUF) y vLLM sobre Blackwell (NVFP4).
- Modo thinking desactivable por peticion (etiquetas think); debe ir desactivado para la tarea.
- Capacidades multilingues limitadas a nb, nn y sv.
- Vision: la torre existe en los pesos pero no fue entrenada; no debe considerarse una capacidad utilizable.

## Casos de uso

- Redaccion de documentos legales: el modelo identifica nombres, telefonos y otros datos personales en contratos y expedientes en noruego o sueco, y el campo `ref` permite sustituirlos de forma consistente en todo el documento antes de compartirlo con terceros.
- Cumplimiento del RGPD en atencion al cliente: integrado en un pipeline previo al almacenamiento de transcripciones o correos, detecta y enmascara PII en Bokmål, Nynorsk y sueco, idiomas que los modelos genericos suelen cubrir peor.
- Anonimizacion de historiales clinicos: extrae nombres de pacientes y profesionales y los agrupa por `ref`, permitiendo pseudonimizar registros sanitarios nordicos manteniendo la coherencia entre menciones.
- Preparacion de datasets para entrenamiento: limpia corpus nordicos de datos personales antes de publicarlos o reutilizarlos, con una salida JSON facil de validar y auditar.
- Enmascarado en logs y trazas de aplicaciones: desplegado con vLLM y `max-model-len 4096`, procesa lotes de lineas de log en tiempo de escritura para evitar que PII llegue a sistemas de observabilidad.
- Pseudonimizacion en investigacion social: sustituye identificadores de entrevistados en transcripciones cualitativas en noruego y sueco, conservando la vinculacion entre menciones mediante el campo `ref`.
- Filtrado previo en buscadores internos: detecta y oculta datos personales en indices documentales corporativos antes de exponerlos a busquedas de empleados.

## Benchmarks y rendimiento

El autor reporta resultados en su model card sobre 2.000 textos de test y 100 textos de check, con tres metricas: F1 exacto, F1 con solapamiento y proporcion de texto personal cubierto.

| Build | Repo | Ejecucion | Tamano | Test (F1 exacto / F1 solape / cobertura) | Check (F1 exacto / F1 solape / cobertura) |
|---|---|---|---|---|---|
| Q8_0 GGUF | nordic-pii-spans-qwen3.5-4b | Ollama, llama.cpp | 4,5 GB | 0,961 / 0,985 / 0,977 | 0,940 / 0,965 / 0,956 |
| BF16 safetensors | nordic-pii-spans-qwen3.5-4b-BF16 | vLLM, Transformers | 9,1 GB | 0,958 / 0,985 / 0,977 | 0,951 / 0,973 / 0,957 |
| NVFP4 (compressed-tensors) | nordic-pii-spans-qwen3.5-4b-NVFP4 | vLLM en NVIDIA Blackwell | 5,4 GB | 0,953 / 0,981 / 0,970 | 0,943 / 0,961 / 0,955 |

Segun el autor, BF16 y Q8_0 son igual de precisos dentro del ruido, y NVFP4 cede entre medio punto y un punto. Todas las mediciones se realizaron en una RTX PRO 6000 Blackwell con vLLM 0.26 (y llama.cpp para el GGUF). No se han publicado resultados en benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,1 GB en BF16 para los pesos; con overhead de KV cache y contexto de 4096 tokens, se recomienda al menos 12-16 GB de VRAM.
- GPU recomendadas: RTX PRO 6000 Blackwell (entorno de referencia del autor), A100, H100, L40S y GPUs consumer de gama alta con 16 GB o mas (RTX 4090, RTX 4080 Super).
- Cabe en GPU consumer: si, en BF16 con 16 GB o mas; para GPUs de 8-12 GB conviene usar el build Q8_0 GGUF (4,5 GB) o NVFP4 (5,4 GB).
- Opciones de despliegue: vLLM (`vllm serve ... --max-model-len 4096`) y Transformers para este build; Ollama y llama.cpp para el GGUF; vLLM sobre Blackwell para NVFP4.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nordic PII Spans (Qwen3.5-4B) BF16 | 4,54 B | no disponible (ejemplo a 4096) | Extraccion de PII en nb/nn/sv | Apache 2.0 | Hugging Face (BF16, GGUF, NVFP4) |
| Qwen3.5-4B (base) | 4 B | no disponible | Modelo generalista multimodal | Apache 2.0 (segun el autor) | Hugging Face |
| Modelos NER nordicos genericos (p. ej. basados en XLM-R) | no disponible | no disponible | NER multilingue | variable | Hugging Face |

La comparativa con alternativas especificas de extraccion de PII nordica no esta disponible en la informacion proporcionada; no se han encontrado datos de rendimiento de competidores directos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse solo con texto nordico, su comportamiento fuera de nb, nn y sv no esta validado.
- Riesgo de alucinacion: como todo modelo generativo, puede emitir spans o etiquetas incorrectas; el autor reporta F1 exacto de 0,958 en test, lo que implica errores residuales que requieren validacion en produccion.
- Limitacion de contexto: la informacion no especifica la longitud de contexto nativa; el ejemplo de despliegue limita a 4096 tokens, por lo que textos mas largos deben trocearse.
- Idioma: solo soporta noruego (Bokmål y Nynorsk) y sueco; no debe usarse en otros idiomas.
- Modo thinking: debe desactivarse en cada peticion (`enable_thinking: false`); con thinking activado el modelo razona en lugar de responder con el JSON esperado.
- Torre de vision: incluida en los pesos pero no entrenada; no debe usarse para tareas de imagen.
- Licencia: Apache 2.0, permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B.
- El modelo es un ajuste fino de terceros (gravitee-io) y la model card principal con la informacion completa vive en el repositorio del autor original (unified-analytics); este repo es solo el build BF16.

## Enlaces

- Repositorio Hugging Face (este build): https://huggingface.co/gravitee-io/nordic-pii-spans-qwen3.5-4b-BF16
- Repositorio principal del autor (model card completa y GGUF): https://huggingface.co/unified-analytics/nordic-pii-spans-qwen3.5-4b
- Build BF16 del autor: https://huggingface.co/unified-analytics/nordic-pii-spans-qwen3.5-4b-BF16
- Build NVFP4: https://huggingface.co/unified-analytics/nordic-pii-spans-qwen3.5-4b-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- vLLM: https://github.com/vllm-project/vllm
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
