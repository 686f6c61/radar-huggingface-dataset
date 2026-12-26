# abooka8/ATOM-5B-Instruct-v1.0

## Resumen

ATOM-5B-Instruct-v1.0 es un ajuste fino (finetune) del modelo Qwen/Qwen3.5-4B, publicado por el usuario abooka8 en Hugging Face, orientado a conversacion, generacion de codigo y razonamiento en ruso e ingles. Aunque el nombre comercial indica "5B", el checkpoint completo en Transformers contiene 4.539.265.536 parametros unicos (4,54B), y se distribuye ya con los pesos fusionados, de modo que se puede cargar directamente sin adaptador LoRA separado.

Su relevancia reside en que emplea una metodologia de entrenamiento por refuerzo (GRPO, variante "GRPO-v5 Control") sobre el modelo base Qwen3.5-4B, con una evaluacion interna de 1.056 tareas en la que resuelve 880 (83,33%), frente a 859 del checkpoint GRPO-v3. Se publica con licencia Apache 2.0, soporta el pipeline text-generation de Transformers y ofrece pesos en safetensors (BF16) y en GGUF (Q8_0 y Q4_K_M) para llama.cpp.

El modelo esta pensado para un publico bilingue ruso-ingles, con enfasis en tareas de programacion Python y razonamiento en un solo paso (el autor recomienda decodificacion voraz y modo de razonamiento desactivado en sus ejemplos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5-4B (clase Qwen3_5ForConditionalGeneration); no se especifica si es MoE |
| Parametros totales | 4.539.265.536 (4,54B) segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (los ejemplos usan `-c 4096` en llama.cpp) |
| Tipos de cuantizacion | BF16 (safetensors), Q8_0 y Q4_K_M (GGUF) |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (9,08 GB) y GGUF (Q8_0 4,48 GB; Q4_K_M 2,74 GB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5-4B de Alibaba (familia Qwen3.5), cargada con la clase `Qwen3_5ForConditionalGeneration` de Transformers. Segun la model card, los pesos han sido fusionados tras el ajuste fino, por lo que no se necesita cargar un adaptador LoRA por separado. El ejemplo de codigo usa `attn_implementation="eager"` y `use_kernels=False`, sin `trust_remote_code`, lo que sugiere un checkpoint compatible con builds recientes de Transformers (se citan Transformers 5.27.1 y PyTorch 2.14.1 en las comprobaciones de exportacion locales).

El entrenamiento se realizo mediante GRPO (Group Relative Policy Optimization), segun indica la model card y las etiquetas del repositorio. Existen dos variantes evaluadas, "v5 Control" y "v5 Dynamic", con resultados muy proximos (880 vs. 877 correctas sobre 1.056 tareas). La evaluacion se hizo con decodificacion voraz (greedy), un prompt a la vez, con el modo de razonamiento desactivado y sin solver externo; se permitio hasta 1.536 tokens generados en HARD-EXT y 768 en el resto de splits. La puntuacion se midio con el adaptador Control fusionado en FP32 y evaluado en FP16 antes de la conversion de release. El autor no detalla el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y conversacion multi-turno en ruso e ingles, con plantilla de chat (`apply_chat_template`).
- Generacion de codigo, con enfasis declarado en Python (el autor menciona un conjunto especifico Python-52 y un set Python development de 120 tareas).
- Razonamiento y resolucion de problemas (el autor reporta hasta 130/144 en un set Russian-144).
- Soporte de modo de razonamiento conmutable (`enable_thinking=False` en Transformers, `--reasoning off --reasoning-budget 0` en llama.cpp), por lo que el modelo puede operar con o sin generacion de cadenas de razonamiento.
- Capacidad multimodal declarada mediante el tag `image-text-to-text` en Hugging Face; no obstante, la model card no detalla el uso de vision y el ejemplo de llama.cpp usa `--no-mmproj`, por lo que esta capacidad no esta verificada en la informacion disponible.
- Soporte de tool calling / function calling: no disponible explicitamente en la model card.
- Soporte de agentes y multi-step reasoning: no disponible.

## Casos de uso

- Atencion al cliente en ruso: el modelo puede gestionar conversaciones multi-turno en ruso con la plantilla de chat de Qwen3.5 y decodificacion determinista (temperatura 0) para respuestas consistentes; su entrenamiento GRPO con foco en seguimiento de instrucciones es adecuado para este tipo de tarea.
- Asistente de programacion Python: en el set interno de desarrollo Python resuelve 107/120 tareas, lo que lo hace util como autocompletado de codigo y generacion de funciones; conviene validar el codigo generado en un entorno aislado, como advierte el autor.
- Generacion de codigo en pipelines de CI/CD: con la plantilla de chat y `do_sample=False` se puede integrar en llamadas automatizadas para sugerir parches o tests; la licencia Apache 2.0 permite uso comercial.
- Despliegue en local o edge con llama.cpp: las versiones Q8_0 (4,48 GB) y Q4_K_M (2,74 GB) permiten ejecutar el modelo en portatiles o CPUs; el ejemplo del autor usa `-c 4096 -n 256 --single-turn`, adecuado para preguntas cortas de programacion.
- Traduccion y asistencia bilingue ruso-ingles: los tags y la model card confirman soporte ru/en; util para glosarios tecnicos o soporte interno en equipos mixtos.
- Filtrado y depuracion logica: el conjunto Development (240 tareas, 238 correctas) sugiere buena capacidad para problemas de tipo razonamiento corto, aplicable a verificacion de expresiones logicas o transformacion de listas (el ejemplo de la model card elimina duplicados de una lista Python).

## Benchmarks y rendimiento

| Split | Tareas | GRPO-v3 | v5 Control | v5 Dynamic |
|---|---:|---:|---:|---:|
| Development | 240 | 232 | 238 | 237 |
| EXT | 200 | 152 | 152 | 151 |
| HARD-EXT | 300 | 233 | 231 | 228 |
| Python development | 120 | 96 | 107 | 107 |
| Python-52 | 52 | 18 | 22 | 23 |
| Russian-144 | 144 | 128 | 130 | 131 |
| Total | 1.056 | 859 | 880 | 877 |
| Subconjunto Public-500 | 500 | 385 | 383 | 379 |

Todos los datos provienen de la evaluacion interna del autor (greedy, modo de razonamiento desactivado, sin solver externo, criterio de credito completo). El autor indica que estos conjuntos se usaron para seleccion del modelo y que un holdout privado quedo excluido. Comparativa con GRPO-v3 en un test exacto de McNemar bilateral: p = 0,0019 (32 corregidas, 11 perdidas sobre 1.056).

Calidad de las cuantizaciones GGUF (sobre las mismas 1.056 tareas):

| Formato | Correctas | Comparativa |
|---|---:|---|
| FP16 (referencia) | 880 | 100% |
| Q8_0 | 868 | -12 respuestas |
| Q4_K_M | 842 | -38 respuestas |

No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte que el BF16 solo paso comprobaciones de carga y generacion, por lo que su puntuacion completa "puede diferir".

## Requisitos de hardware

- VRAM estimada para inferencia (orientativa a partir del tamano de ficheros, no confirmada en la model card):
  - BF16 (safetensors 9,08 GB): aproximadamente 10 GB de memoria mas cache KV; requiere GPU con BF16.
  - Q8_0 (4,48 GB): aproximadamente 5-6 GB de memoria mas cache KV, apto para GPU consumer de 8 GB (RTX 3060, RTX 4060) o Apple Silicon.
  - Q4_K_M (2,74 GB): aproximadamente 3-4 GB de memoria mas cache KV, apto para GPU consumer de 4-6 GB.
- GPU recomendadas: el autor no las especifica; por tamano, torres como A10, L4, RTX 3090/4090 y A100/H100 son sobredimensionadas, mientras que RTX 3060/4060 son suficientes en Q8_0 o Q4_K_M.
- Despliegue: Transformers 5.x (clase `Qwen3_5ForConditionalGeneration`) y llama.cpp con un build Qwen3.5-compatible. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. El autor solo indica que las comprobaciones se realizaron en CPU con BF16 y llama.cpp con `-c 4096 -n 256`.
- En llama.cpp se recomienda `--no-mmproj --reasoning off --reasoning-budget 0 --temp 0 --single-turn` para reproducir la configuracion de evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ATOM-5B-Instruct-v1.0 | 4,54B | no disponible | 880/1.056 (evaluacion interna) | Apache 2.0 | HF, GGUF (Q8_0, Q4_K_M) |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | no disponible | segun Qwen3.5-4B (no confirmado en la informacion) | HF, Transformers |
| GRPO-v3 (checkpoint anterior del proyecto) | similar | no disponible | 859/1.056 | Apache 2.0 | interno del proyecto |

La comparativa con modelos externos no esta disponible en la informacion proporcionada; solo se dispone de la comparacion con el modelo base y con la version GRPO-v3 del mismo proyecto.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos en la model card.
- Alucinacion: el autor advierte que el codigo generado debe verificarse en un entorno aislado antes de usarlo en produccion.
- Idiomas: solo ruso e ingles; no hay soporte declarado de castellano ni otros idiomas.
- Capacidad multimodal: aunque el tag de Hugging Face incluye `image-text-to-text`, la model card no describe uso de vision y los ejemplos usan `--no-mmproj`; no debe asumirse funcionalidad visual.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener su propia licencia que conviene revisar antes de redistribuir.
- Rendimiento: las cifras de benchmark son evaluaciones internas del proyecto, no comparables directamente con benchmarks publicos estandar (MMLU, HumanEval). El BF16 no tiene puntuacion completa verificado.
- Cuantizacion: Q4_K_M tiene una perdida de calidad medida (-38 respuestas sobre 1.056 frente a FP16); el autor recomienda Q8_0 como opcion cuantizada principal.
- Repositorio pequeno (3 descargas, 0 likes en el momento de la ficha), lo que implica poca validacion externa por parte de la comunidad.
- Los conjuntos de evaluacion se usaron para seleccion del modelo; el holdout privado fue excluido, por lo que los resultados pueden estar sesgados hacia esas tareas.
- La cifra "5B" del nombre comercial no coincide con los 4,54B reales; a efectos de planificacion de memoria, usar el dato de parametros efectivos.

## Enlaces

- Hugging Face: https://huggingface.co/abooka8/ATOM-5B-Instruct-v1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Fichero safetensors: ./model.safetensors (en el repo)
- GGUF Q8_0: ./gguf/ATOM-5B-Instruct-v1.0-Q8_0.gguf
- GGUF Q4_K_M: ./gguf/ATOM-5B-Instruct-v1.0-Q4_K_M.gguf
- Hashes: ./SHA256SUMS
- Validacion: ./validation.json
- Evaluacion completa: ./evaluation.json
