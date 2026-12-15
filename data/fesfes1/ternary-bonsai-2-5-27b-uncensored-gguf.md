# fesfes1/Ternary-Bonsai-2.5-27B-Uncensored-GGUF

## Resumen

Ternary-Bonsai-2.5-27B-Uncensored-GGUF es una cuantizacion GGUF en formato ternario (PTQ1_0) de 5,99 GB derivada del modelo base prism-ml/Ternary-Bonsai-2.5-27B-GGUF, publicada por el usuario fesfes1 y asociada al ecosistema de Atomic Chat. Se trata de una variante "uncensored" en la que se ha aplicado una proyeccion residual directamente sobre los codigos ternarios de las matrices de escritura residual (capas 27 a 44), modificando 12.461.746 codigos ternarios en 36 matrices sin alterar el tamano del fichero ni las escalas FP16 por bloque.

El modelo resuelve un problema concreto: ofrecer una version sin filtros de rechazo de un modelo ternario de 27B que cabe en menos de 6 GB de disco y se ejecuta con llama.cpp, manteniendo el rendimiento en MMLU (81,2% en la muestra evaluada frente al 80,2% del original). Resulta relevante porque demuestra que es posible modificar el comportamiento de rechazo de un modelo cuantizado en ternario a nivel de codigos, sin reentrenar ni cambiar el formato, y manteniendo el mismo tamano de fichero.

La ficha se basa exclusivamente en la informacion disponible en la model card y en los metadatos de Hugging Face; los datos no publicados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base ternario de 27B; arquitectura exacta no especificada en la informacion disponible) |
| Parametros totales | 27B (segun el nombre del modelo; recuento de parametros no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 ternario (GGUF); LoRA de inferencia en GGUF (8,67 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); tamano del fichero PTQ1_0: 5.993.834.848 bytes |
| Modelo base | prism-ml/Ternary-Bonsai-2.5-27B-GGUF |
| Libreria | llama.cpp (requiere fork PrismML) |
| Tamano del repositorio | 6,0 GB |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base (tipo de transformer, atencion, capas, dimensiones) ni el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se detalla es el procedimiento de cuantizacion y modificacion: se parte del GGUF PTQ1_0 original de prism-ml, se preserva la cabecera del GGUF y todas las escalas FP16 por bloque, y se aplica una proyeccion residual "baked" directamente en los codigos ternarios de 36 matrices de escritura residual en las capas 27 a 44.

La innovacion tecnica destacable es esa modificacion a nivel de codigos ternarios: cambia 12.461.746 codigos ternarios sin alterar el tamano del fichero (5.993.834.848 bytes, identico al PTQ1_0 original) y sin tocar los bytes fuera de las matrices editadas. El autor indica que la evaluacion de rechazo se realizo sobre respuestas de apertura con un limite de 48 tokens, y que el build compacto obtuvo 0/24 en prompts de rechazo y 0/24 en prompts ordinarios (frente a 24/24 y 0/24 del upstream). Se advierte que las respuestas fueron truncadas por el limite de 48 tokens en 24/24 y 23/24 de los casos, por lo que se trata de clasificaciones de la respuesta inicial.

## Capacidades

- Generacion de texto en formato conversacional (llama-cli con modo `-cnv`).
- Comportamiento "uncensored": el build compacto elimina las respuestas de rechazo en la pantalla de evaluacion (0/24 frente a 24/24 del upstream).
- Razonamiento y conocimiento general medido con MMLU (81,2% en la muestra de 500 preguntas).
- Ejecucion local en llama.cpp mediante el fork de PrismML.
- Soporte de adaptador LoRA en tiempo de inferencia (8,67 MB, escala 1.25) sobre el PTQ1_0 original.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio, modo thinking ni multilingues especificas.

## Casos de uso

- Ejecucion local en equipos con poca VRAM: al ocupar 5,99 GB en disco en formato ternario, el modelo puede cargarse en GPUs de consumo con 8 GB o mas usando el fork de PrismML de llama.cpp, lo que permite desplegar un modelo de 27B en hardware domestico.
- Evaluacion de investigacion sobre cuantizacion ternaria: el repositorio documenta el numero exacto de codigos modificados (12.461.746 en 36 matrices) y conserva las escalas FP16, lo que facilita reproducir y auditar experimentos de edicion de pesos en modelos ternarios.
- Comparacion de metodos de "uncensoring": al ofrecer tanto el build compacto como el adaptador LoRA (80,2% en MMLU a escala 1.25), sirve para comparar dos enfoques de modificacion de comportamiento (proyeccion en codigos frente a LoRA en inferencia) sobre el mismo modelo base.
- Generacion de texto conversacional sin filtros de rechazo: util en entornos de investigacion donde se necesita que el modelo no decline peticiones, con la advertencia de que la evaluacion de rechazo se limito a respuestas de apertura de 48 tokens.
- Integracion en pipelines de llama.cpp: al ser un GGUF compatible con llama-cli y el fork PrismML, puede incorporarse en scripts de generacion por lotes o en aplicaciones de chat local.
- Analisis de conocimiento general: el resultado de 81,2% en MMLU (406/500) permite usarlo como referencia en tareas de preguntas y respuestas de conocimiento general, siempre que se acepte la muestra reducida de evaluacion.
- Pruebas de robustez de cuantizacion: el autor documenta que el build compacto gano 10 respuestas correctas y perdio 5 respecto al original en preguntas emparejadas (McNemar exacto p = 0,30), lo que lo hace util para estudiar la variabilidad de la evaluacion en modelos cuantizados.

## Benchmarks y rendimiento

| Benchmark | Build compacto (este repo) | Original (prism-ml) | LoRA (escala 1.25) |
|---|---|---|---|
| MMLU (muestra de 500) | 406/500 (81,2%) | 401/500 (80,2%) | 80,2% |
| Pantalla de rechazo (prompts de rechazo) | 0/24 | 24/24 | no disponible |
| Pantalla de rechazo (prompts ordinarios) | 0/24 | 0/24 | no disponible |

Notas: en preguntas emparejadas, el build compacto gano 10 respuestas correctas y perdio 5 frente al original (McNemar exacto p = 0,30). Las respuestas de la pantalla de rechazo se limitaron a 48 tokens y fueron truncadas en 24/24 y 23/24 de los casos; son clasificaciones de la respuesta inicial. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero PTQ1_0 ocupa 5.993.834.848 bytes (aproximadamente 5,99 GB); se necesita VRAM suficiente para cargar esos pesos mas la cache KV y overhead del runtime (cantidad exacta no disponible).
- GPU recomendadas: no disponible en la informacion proporcionada.
- GPU de consumo: el tamano de 5,99 GB sugiere que puede caber en GPUs con 8 GB o mas de VRAM, pero el autor no confirma modelos concretos.
- Opciones de despliegue: llama.cpp mediante el fork de PrismML (release prism-b12128-d7b2896); comando de ejemplo `llama-cli -m "Ternary-Bonsai-2.5-27B-Uncensored-PTQ1_0.gguf" -ngl 99 -cnv`. El adaptador LoRA se carga con `--lora-scaled "Ternary-Bonsai-2.5-27B-Uncensored-LoRA.gguf:1.25"`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (muestra 500) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-Uncensored-GGUF (este repo) | 27B (segun nombre) | no disponible | 81,2% (406/500) | Apache 2.0 | GGUF, llama.cpp (fork PrismML) |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF (original) | 27B (segun nombre) | no disponible | 80,2% (401/500) | no disponible en la informacion | GGUF, llama.cpp (fork PrismML) |
| Ternary-Bonsai-2.5-27B-Uncensored-LoRA-GGUF (adaptador) | adaptador de 8,67 MB sobre el original | no disponible | 80,2% a escala 1.25 | no disponible en la informacion | GGUF, llama.cpp (fork PrismML) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion de rechazo se realizo sobre respuestas de apertura con un limite de 48 tokens y fue truncada en la mayoria de los casos (24/24 y 23/24), por lo que no demuestra ausencia de rechazo en respuestas largas o conversaciones multi-turno.
- El resultado de MMLU se basa en una muestra de 500 preguntas, no en el conjunto completo, y la diferencia frente al original no es estadisticamente significativa (McNemar exacto p = 0,30).
- El repositorio no documenta idiomas soportados, longitud de contexto, arquitectura ni proceso de entrenamiento.
- El recuento de parametros de 27B proviene del nombre del modelo y no esta verificado.
- El modelo requiere el fork de PrismML de llama.cpp (release prism-b12128-d7b2896); no se garantiza compatibilidad con versiones estandar de llama.cpp, Ollama, vLLM o TGI.
- La licencia Apache 2.0 se declara en los metadatos, pero el modelo base prism-ml no tiene licencia documentada en la informacion disponible; conviene verificar los terminos del modelo base antes de uso comercial.
- El modelo esta etiquetado como "uncensored": puede generar contenido que otros modelos rechazarian, lo que implica riesgos de uso en produccion sin moderacion adicional.
- El autor advierte que los bytes fuera de las 36 matrices editadas son identicos al original, pero no se ofrece una auditoria independiente de la modificacion.
- No se dispone de datos de sesgos, alucinacion, latencia ni throughput.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fesfes1/Ternary-Bonsai-2.5-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Fichero PTQ1_0 del modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF/blob/f71afa90d5f8f07f0518b6105eaf9b50e2c6d210/Ternary-Bonsai-2.5-27B-PTQ1_0.gguf
- Adaptador LoRA: https://huggingface.co/AtomicChat/Ternary-Bonsai-2.5-27B-Uncensored-LoRA-GGUF
- Metricas y checksums del LoRA: https://huggingface.co/datasets/AtomicChat/Ternary-Bonsai-2.5-27B-Uncensored-LoRA-GGUF-metrics
- Fork de llama.cpp de PrismML: https://github.com/PrismML-Eng/llama.cpp/releases/tag/prism-b12128-d7b2896
- Guia para ejecutar Bonsai 2.5 Uncensored localmente: https://atomic.chat/blog/guides/how-to-run-bonsai-2-5-uncensored-locally
- Guia del Bonsai 2.5 original: https://atomic.chat/blog/guides/how-to-run-bonsai-2-5-locally
- Atomic Chat: https://atomic.chat/
- Repositorio de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Cuenta de X de Atomic Chat: https://x.com/atomic_chat_hq
- Fichero de evaluacion citado en la model card: `evaluation-v2.json` (en el repositorio del modelo)
