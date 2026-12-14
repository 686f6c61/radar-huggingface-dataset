# flintglass/GPT-OSS-20B-PrismJQ-GGUF

## Resumen

GPT-OSS-20B-PrismJQ-GGUF es la version cuantizada en formato GGUF del modelo GPT-OSS-20B-PrismJQ, un ajuste fino del modelo abierto GPT-OSS-20B de OpenAI orientado a la generacion y transformacion de JSON mediante la herramienta `jq` en entornos de linea de comandos. Lo publica el usuario flintglass (Flintglass Labs) bajo licencia Apache-2.0 y esta pensado para su uso local con `llama.cpp`, Ollama y agentes de codigo en terminal.

El modelo parte de una base de aproximadamente 20.900 millones de parametros (20.914.757.184 segun los metadatos del Hub) y se ha especializado mediante un corpus propio denominado PrismJQ-Hard-Corpus, con enfasis en tareas de transformacion JSON de dificultad alta. El repositorio incluye tres cuantizaciones (Q4_K_M, Q5_K_M y Q8_0) que cubren desde equipos con GPU de consumo hasta entornos de servidor.

Su relevancia actual radica en que demuestra una mejora sustancial sobre el modelo base sin ajustar en una tarea concreta y medible: segun la model card, pasa de un 21,60 % a un 61,40 % de acierto en la metrica All-3 Exec Pass@1 sobre el conjunto PrismJQ-Hard, reduciendo ademas el numero medio de tokens generados. Es un ejemplo de especializacion vertical de un modelo abierto de 20B para DevOps y automatizacion de pipelines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GPT-OSS-20B; no se detalla en la informacion proporcionada) |
| Parametros totales | 20.914.757.184 (~20,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (14,72 GB), Q5_K_M (15,73 GB), Q8_0 (20,73 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama y agentes de terminal) |

## Arquitectura y entrenamiento

No se dispone de detalles tecnicos sobre la arquitectura interna del modelo en la informacion proporcionada; se sabe que deriva de GPT-OSS-20B y que el ajuste se realizo sobre el modelo flintglass/GPT-OSS-20B-PrismJQ, que a su vez es un fine-tune del modelo base openai/gpt-oss-20b. La model card menciona que la evaluacion se hizo sobre el modelo BF16 fusionado con LoRA (merged BF16 / LoRA model), lo que indica que el ajuste se aplico mediante LoRA y posteriormente se fusiono con los pesos base.

El entrenamiento utilizo el dataset flintglass/PrismJQ-Hard-Corpus, orientado a tareas de transformacion JSON con `jq`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Las cuantizaciones GGUF se validaron mediante pruebas de humo con `llama-cli`, segun indica el autor.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline text-generation, tag conversational).
- Transformacion y filtrado de JSON mediante expresiones `jq`, tarea principal para la que fue ajustado.
- Generacion de comandos y pipelines de linea de comandos orientados a DevOps y automatizacion.
- Integracion en agentes de codigo de terminal y flujos de trabajo CLI.
- Ejecucion local mediante `llama.cpp` y Ollama, con soporte para endpoints compatibles (tag endpoints_compatible).
- Capacidad de razonamiento y generacion de codigo heredada del modelo base GPT-OSS-20B (no se detallan capacidades adicionales como tool calling, vision o audio en la informacion proporcionada).

## Casos de uso

- Transformacion de JSON en pipelines de datos: el modelo convierte estructuras JSON entre esquemas mediante expresiones `jq` generadas automaticamente, con una tasa de validez sintactica del 91,80 % segun la evaluacion del autor, lo que reduce el trabajo manual de escribir filtros complejos.
- Automatizacion de tareas DevOps en terminal: integrado en agentes CLI, el modelo puede proponer comandos `jq` para extraer campos de respuestas de API, logs en JSON o manifiestos de Kubernetes, acelerando tareas repetitivas de scripting.
- Procesamiento local de datos sensibles: al ejecutarse en formato GGUF con `llama.cpp` u Ollama, permite manipular JSON con informacion confidencial sin enviar datos a servicios en la nube, algo relevante en entornos regulados.
- Asistente de codigo en editores y shells: el modelo puede generar y corregir expresiones `jq` a partir de descripciones en lenguaje natural, util para desarrolladores que no dominan la sintaxis de `jq`.
- Validacion y limpieza de registros JSON: en tareas de normalizacion de datasets o registros de eventos, el modelo genera expresiones para filtrar, renombrar o aplanar campos de forma consistente.
- Educacion y documentacion tecnica: sirve como ejemplo practico de especializacion de un modelo abierto de 20B mediante LoRA sobre un corpus especifico, y puede usarse para explicar transformaciones JSON paso a paso en materiales formativos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto PrismJQ-Hard (n = 500 tareas, 1.500 ejecuciones JSON, evaluacion en BF16):

| Modelo | All-3 Exec Pass@1 | Sample Exact | Valid `jq` Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| GPT-OSS-20B-PrismJQ (BF16) | 61,40 % | 68,40 % | 91,80 % | 79,7 |
| openai/gpt-oss-20b (base sin ajustar) | 21,60 % | 26,80 % | 36,40 % | 311,6 |

La mejora reportada es de +39,80 puntos en All-3 Exec Pass@1 y una reduccion del 74,4 % en tokens medios generados. El autor indica que las metricas se midieron sobre el modelo BF16/LoRA fusionado y que las cuantizaciones GGUF solo se sometieron a pruebas de humo con `llama-cli`, por lo que el rendimiento exacto de cada cuantizacion no esta publicado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15 GB para Q4_K_M (14,72 GB de pesos), 16 GB para Q5_K_M (15,73 GB) y 21 GB para Q8_0 (20,73 GB), mas overhead de contexto y cache KV.
- GPU recomendadas: tarjetas con 24 GB o mas de VRAM (RTX 3090, RTX 4090, A10G, L40S) para Q8_0; tarjetas de 16 GB (RTX 4080, RTX 4060 Ti 16GB) para Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 con Q8_0; en GPUs de 16 GB con Q4_K_M o Q5_K_M; tambien es viable en CPU con suficiente RAM usando `llama.cpp`.
- Opciones de despliegue: `llama.cpp` (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en PrismJQ-Hard (All-3 Exec Pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-OSS-20B-PrismJQ-GGUF (este modelo) | ~20,9B | no disponible | 61,40 % (medido en BF16) | Apache-2.0 | GGUF en Hugging Face |
| openai/gpt-oss-20b (base sin ajustar) | ~20B | no disponible | 21,60 % | no disponible en la informacion | Modelo base de OpenAI |
| flintglass/GPT-OSS-20B-PrismJQ (BF16/LoRA) | ~20,9B | no disponible | 61,40 % | Apache-2.0 | Pesos completos en Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta ajustado especificamente para tareas de `jq` y JSON; su rendimiento en otras tareas puede degradarse respecto al modelo base GPT-OSS-20B.
- Solo soporta ingles segun los metadatos; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion en expresiones `jq`: la tasa de validez reportada es del 91,80 %, lo que implica que aproximadamente 1 de cada 12 expresiones generadas puede ser invalida o incorrecta.
- Las metricas publicadas corresponden al modelo BF16 fusionado; las cuantizaciones GGUF solo se probaron con pruebas de humo, por lo que su calidad real en produccion no esta cuantificada.
- No se dispone de informacion sobre longitud de contexto, sesgos conocidos ni detalles del dataset de entrenamiento.
- Aunque la licencia Apache-2.0 permite uso comercial, conviene revisar las condiciones del modelo base GPT-OSS-20B del que deriva.
- El modelo es un fine-tune de terceros no oficial; no cuenta con el respaldo del equipo que desarrollo GPT-OSS.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/GPT-OSS-20B-PrismJQ-GGUF
- Modelo base (fine-tune BF16/LoRA): https://huggingface.co/flintglass/GPT-OSS-20B-PrismJQ
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
