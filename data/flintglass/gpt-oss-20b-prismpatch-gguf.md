# flintglass/GPT-OSS-20B-PrismPatch-GGUF

## Resumen

GPT-OSS-20B-PrismPatch-GGUF es la version cuantizada en formato GGUF de GPT-OSS-20B-PrismPatch, un ajuste fino del modelo base GPT-OSS-20B de 20.914.757.184 parametros orientado especificamente a la edicion quirurgica de codigo mediante bloques SEARCH/REPLACE. Lo publica el usuario flintglass (Flintglass Labs) bajo licencia Apache-2.0, y esta pensado para su uso en herramientas de agentes de programacion como Aider, Cline, LM Studio, llama.cpp y Ollama.

El modelo resuelve un problema muy concreto: aplicar parches de codigo precisos y minimos sobre ficheros existentes sin reescribir grandes bloques ni introducir cambios innecesarios. Segun la model card, el ajuste se realizo sobre el corpus PrismPatch-Hard y consigue una tasa de aplicacion exacta del 98,20% y un Pass@1 quirurgico del 86,80% en la evaluacion BF16, frente al 82,60% del GPT-OSS-20B sin ajustar, reduciendo ademas el numero medio de tokens generados en un 53,2%.

Su relevancia actual radica en que ofrece una alternativa local y de codigo abierto para tareas de patching en pipelines de desarrollo, con cuantizaciones que van de 14,72 GB (Q4_K_M) a 20,73 GB (Q8_0), lo que permite ejecutarlo en estaciones de trabajo con GPU de consumo alta o en servidores con GPU profesionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de GPT-OSS-20B; la model card no detalla la arquitectura interna) |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (formato GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en BF16/LoRA segun la model card |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base GPT-OSS-20B ni sobre el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se indica es que GPT-OSS-20B-PrismPatch es un ajuste fino del modelo GPT-OSS-20B original, entrenado sobre el dataset flintglass/PrismPatch-Hard-Corpus, orientado a la generacion de parches de codigo en formato SEARCH/REPLACE.

La innovacion tecnica destacable es el enfoque en "surgical code patching": el modelo genera bloques SEARCH/REPLACE minimos que se aplican de forma exacta sobre el fichero objetivo. Los datos de evaluacion indican que el ajuste reduce el numero medio de lineas cambiadas (de 3,73 a 2,97) y el numero medio de tokens generados (de 173,6 a 81,2), lo que sugiere un entrenamiento orientado a la concision y precision en la edicion. Las metricas se midieron sobre el modelo BF16/LoRA fusionado; las cuantizaciones GGUF solo se probaron con llama-cli segun la model card.

## Capacidades

- Generacion de texto orientada a edicion de codigo y aplicacion de parches en formato SEARCH/REPLACE.
- Edicion quirurgica de ficheros: genera cambios minimos y localizados sobre codigo existente.
- Integracion con agentes de programacion (Aider, Cline) y herramientas de inferencia local (llama.cpp, Ollama, LM Studio).
- Soporte de conversacion multi-turno (tag conversational en el Hub).
- Capacidad de razonamiento y generacion de codigo heredada del modelo base GPT-OSS-20B.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles (en) segun los metadatos.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Aplicacion automatica de parches en repositorios: el modelo genera bloques SEARCH/REPLACE que Aider o Cline aplican directamente sobre el codigo, con una tasa de aplicacion exacta del 98,20% segun la evaluacion del autor, lo que reduce los fallos de aplicacion en pipelines de edicion automatizada.
- Refactorizacion localizada en produccion: para cambios pequenos y precisos (renombrar funciones, corregir condiciones, ajustar firmas) el modelo produce parches de 2,97 lineas medias frente a 3,73 del base, minimizando el riesgo de regresiones en revisiones de codigo.
- Asistente de correccion de bugs en IDE: integrado via Ollama o LM Studio, el modelo sugiere parches quirurgicos sobre el fichero abierto sin necesidad de reescribir secciones completas, adecuado para entornos con requisitos de privacidad donde el codigo no puede salir de la maquina local.
- Automatizacion de tareas de mantenimiento en CI/CD: el modelo puede generar parches para actualizaciones de dependencias o correcciones de linting que se aplican y validan en pipelines, gracias a su formato de salida estructurado SEARCH/REPLACE.
- Generacion de parches en entornos con recursos limitados: las cuantizaciones Q4_K_M (14,72 GB) y Q5_K_M (15,73 GB) permiten ejecutar el modelo en GPU de consumo alta, habilitando agentes de codigo locales sin infraestructura en la nube.
- Evaluacion y benchmarking de agentes de programacion: el corpus PrismPatch-Hard (n=500 parches) y las metricas publicadas (Surgical Pass@1, Exec Pass@1, Exact Apply Rate) sirven como referencia para comparar el rendimiento de otros modelos en tareas de patching.
- Edicion asistida de codigo en ingles: para equipos que trabajan en ingles, el modelo cubre el ciclo completo de lectura de contexto, generacion del parche y aplicacion exacta sin intervencion manual.

## Benchmarks y rendimiento

Evaluacion sobre PrismPatch-Hard (n = 500 parches, evaluacion en BF16):

| Modelo | Surgical Pass@1 | Exec Pass@1 | Exact Apply Rate | Avg Changed Lines | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| GPT-OSS-20B-PrismPatch (BF16) | 86,80% (+4,20 pts) | 86,80% | 98,20% | 2,97 | 81,2 (-53,2%) |
| openai/gpt-oss-20b (base sin ajustar) | 82,60% | 83,80% | 90,20% | 3,73 | 173,6 |

Nota de la model card: las metricas se midieron sobre el modelo BF16/LoRA fusionado; las cuantizaciones GGUF solo se probaron con llama-cli (smoke test), por lo que el rendimiento de las versiones cuantizadas puede diferir del mostrado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15 GB para Q4_K_M (14,72 GB de pesos), 16 GB para Q5_K_M (15,73 GB) y 21 GB para Q8_0 (20,73 GB), mas overhead de contexto y KV cache.
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; RTX 4090 (24 GB) para Q8_0 con contexto moderado; RTX 3090 (24 GB) como alternativa.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) para todas las cuantizaciones; en GPUs de 16 GB solo con Q4_K_M o Q5_K_M y contexto reducido; en GPUs de 12 GB no cabe en VRAM y requeriria offload a CPU.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama, LM Studio, y cualquier runtime compatible con GGUF; compatible con endpoints (tag endpoints_compatible en el Hub).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en patching | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-OSS-20B-PrismPatch-GGUF | 20.914.757.184 | no disponible | Surgical Pass@1 86,80%; Exact Apply 98,20% (BF16) | Apache-2.0 | Hugging Face (GGUF) |
| openai/gpt-oss-20b (base) | 20B (aprox.) | no disponible | Surgical Pass@1 82,60%; Exact Apply 90,20% | no disponible en la informacion | Hugging Face |
| Otros modelos de patching de codigo | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa disponible se limita al modelo base sin ajustar, que es el punto de referencia que la propia model card utiliza. No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al ser un ajuste sobre GPT-OSS-20B, hereda los sesgos del modelo base.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion; en tareas de patching, un bloque SEARCH/REPLACE mal generado puede no aplicar (mitigado parcialmente por la tasa de aplicacion exacta del 98,20% en BF16).
- Limitaciones de idioma: solo soporta ingles (en) segun los metadatos del Hub; no se garantiza rendimiento en castellano u otros idiomas.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la model card, lo que impide planificar su uso en ficheros muy grandes sin validacion previa.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Caveat de produccion: las metricas de rendimiento corresponden al modelo BF16/LoRA fusionado, no a las cuantizaciones GGUF, que solo se probaron con llama-cli; se recomienda validar el rendimiento de la cuantizacion elegida en el caso de uso concreto.
- El modelo esta especializado en patching SEARCH/REPLACE; su uso fuera de esa tarea (generacion de codigo desde cero, conversacion general) no esta evaluado y puede degradar respecto al modelo base.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/GPT-OSS-20B-PrismPatch-GGUF
- Modelo base ajustado: https://huggingface.co/flintglass/GPT-OSS-20B-PrismPatch
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPatch-Hard-Corpus
- Modelo original GPT-OSS-20B: https://huggingface.co/openai/gpt-oss-20b
