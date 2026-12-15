# flintglass/Inkling-2-Mini-PrismPandas-GGUF

## Resumen

Inkling-2-Mini-PrismPandas-GGUF es la version cuantizada en formato GGUF del modelo flintglass/Inkling-2-Mini-PrismPandas, un ajuste fino (LoRA fusionado) orientado a la generacion de codigo analitico con pandas en Python. Lo publica el usuario flintglass (Flintglass Labs) sobre el modelo base thinkingmachines/Inkling-2-Mini, y esta pensado para ejecutarse en local con llama.cpp, Ollama y agentes de ciencia de datos.

El modelo cuenta con aproximadamente 26.070 millones de parametros en pesos completos y se distribuye bajo licencia Apache-2.0, con soporte unicamente para ingles. Su propuesta de valor es especializarse en tareas de manipulacion de DataFrames: segun la model card, alcanza un 70,80 % de Pass@1 en ejecucion sobre dos DataFrames en el benchmark PrismPandas-Hard, frente al 0 % del modelo base sin ajustar.

La relevancia actual radica en que ofrece una alternativa cuantizada (Q4_K_M, Q6_K y Q8_0) para desplegar generacion de codigo pandas en hardware local, reduciendo el consumo de tokens medios por tarea un 30,9 % respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: thinkingmachines/Inkling-2-Mini) |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0; proyector multimodal mmproj en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors/BF16 |

## Arquitectura y entrenamiento

No se dispone de detalles arquitectonicos del modelo base Inkling-2-Mini en la informacion proporcionada (tipo de transformer, atencion, etc.). Se sabe que el modelo derivado es un ajuste fino de tipo LoRA fusionado sobre thinkingmachines/Inkling-2-Mini, entrenado con el corpus flintglass/PrismPandas-Hard-Corpus, un dataset orientado a tareas dificiles de manipulacion de DataFrames con pandas.

La model card indica que las metricas de evaluacion se midieron sobre el modelo BF16 fusionado (LoRA), y que las cuantizaciones GGUF se probaron de forma basica con llama-cli. Existe un archivo mmproj-Inkling-2-Mini-BF16.gguf (0,60 GB), lo que sugiere soporte de proyeccion multimodal en el modelo base, aunque no se detalla su funcionamiento. No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, ni uso de RLHF o DPO.

## Capacidades

- Generacion de codigo Python especializado en pandas para analisis y transformacion de DataFrames.
- Razonamiento sobre tareas analiticas con dos DataFrames simultaneos (metrica "Both-DF Exec Pass@1").
- Generacion de codigo ejecutable con alta tasa de validez (86,40 % segun la model card).
- Conversacional (tag "conversational" en el Hub).
- Compatible con endpoints y con llama.cpp/Ollama.
- Soporte de proyeccion multimodal (archivo mmproj presente) segun la model card.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Generacion de scripts pandas en notebooks locales: el modelo produce codigo ejecutable para limpieza, agregacion y merge de DataFrames, util en entornos sin conexion donde se requiere privacidad de datos.
- Agentes de ciencia de datos en local: integrado en pipelines que reciben dos DataFrames y generan operaciones de transformacion, aprovechando su entrenamiento especifico en tareas de doble DataFrame.
- Automatizacion de tareas ETL con Python: puede generar funciones de transformacion de datos para integrar en scripts de procesamiento por lotes.
- Asistente de analisis exploratorio: ayuda a redactar consultas pandas sobre esquemas de datos conocidos, reduciendo la necesidad de consultar documentacion.
- Evaluacion y benchmarking interno: util como referencia para medir generacion de codigo pandas en entornos controlados con llama.cpp.
- Despliegue en estaciones de trabajo con GPU consumer: las cuantizaciones Q4_K_M (16,28 GB) permiten ejecutar el modelo en GPUs de 24 GB como la RTX 4090.
- Prototipado de agentes de datos con Ollama: la distribucion GGUF facilita pruebas rapidas en entornos de desarrollo sin infraestructura de servidor.

## Benchmarks y rendimiento

Resultados del benchmark PrismPandas-Hard (n = 500 tareas, 1.000 fixtures de DataFrame, evaluacion en BF16):

| Modelo | Both-DF Exec Pass@1 | Sample DF Exact | Valid Code Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| Inkling-2-Mini-PrismPandas (BF16) | 70,80 % | 80,60 % | 86,40 % | 353,6 |
| thinkingmachines/Inkling-2-Mini (base sin ajustar) | 0,00 % | 0,00 % | 0,00 % | 512,0 |

La model card indica que las metricas se midieron sobre el modelo BF16 fusionado y que las cuantizaciones GGUF solo se probaron con llama-cli, sin datos de rendimiento especificos para las versiones cuantizadas.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q4_K_M ~16,28 GB; Q6_K ~21,88 GB; Q8_0 ~25,91 GB; proyector mmproj ~0,60 GB adicional.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q6_K; A100/H100 para Q8_0 o BF16 completo.
- Cabe en GPU consumer de 24 GB con Q4_K_M y Q6_K; Q8_0 requiere ~26 GB y no cabe en 24 GB sin offload.
- Opciones de despliegue: llama.cpp, llama-cli, Ollama y servidores compatibles con GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento PrismPandas-Hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-PrismPandas-GGUF | 26,07 mil millones | no disponible | 70,80 % Both-DF Pass@1 (BF16) | Apache-2.0 | GGUF en HF |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | 0,00 % Both-DF Pass@1 | no disponible | HF |
| Otros modelos de codigo pandas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas con otros modelos especializados en generacion de codigo pandas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de rendimiento en castellano.
- El benchmark se midio en BF16; las cuantizaciones GGUF solo se probaron con llama-cli, por lo que su rendimiento real puede diferir.
- El modelo base sin ajustar obtiene 0 % en el benchmark, lo que sugiere un ajuste muy especifico que puede degradar capacidades generales fuera del dominio pandas.
- No se dispone de informacion sobre sesgos, alucinaciones o calidad del codigo fuera de tareas pandas.
- La longitud de contexto no esta documentada, lo que limita su uso en tareas con contextos largos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es inexistente.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base thinkingmachines/Inkling-2-Mini, cuya licencia no se detalla en la informacion disponible.
- El tag mmproj sugiere soporte multimodal, pero no hay documentacion sobre su uso ni calidad.

## Enlaces

- Hugging Face: https://huggingface.co/flintglass/Inkling-2-Mini-PrismPandas-GGUF
- Modelo base ajustado: https://huggingface.co/flintglass/Inkling-2-Mini-PrismPandas
- Dataset: flintglass/PrismPandas-Hard-Corpus (referenciado en los metadatos, sin URL directa en la informacion proporcionada)
- Modelo base original: thinkingmachines/Inkling-2-Mini (referenciado en la model card, sin URL directa en la informacion proporcionada)
