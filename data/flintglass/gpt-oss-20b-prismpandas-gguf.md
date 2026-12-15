# flintglass/GPT-OSS-20B-PrismPandas-GGUF

## Resumen

GPT-OSS-20B-PrismPandas-GGUF es la version cuantizada en formato GGUF del modelo flintglass/GPT-OSS-20B-PrismPandas, un ajuste fino de GPT-OSS-20B orientado a la generacion de codigo analitico con pandas para Python. Lo publica el usuario flintglass (Flintglass Labs) bajo licencia Apache-2.0 y esta disenado para ejecutarse en local mediante llama.cpp, Ollama y agentes de ciencia de datos.

El modelo parte de GPT-OSS-20B (20.914.757.184 parametros segun los metadatos del Hub) y ha sido ajustado sobre el corpus flintglass/PrismPandas-Hard-Corpus. El repositorio GGUF ocupa 55,0 GB e incluye tres cuantizaciones: Q4_K_M (14,72 GB), Q5_K_M (15,73 GB) y Q8_0 (20,73 GB). Su relevancia radica en que ofrece una alternativa ejecutable en hardware de consumo para tareas de manipulacion de DataFrames, un nicho donde los modelos generalistas suelen fallar en la ejecucion exacta del codigo generado.

La model card reporta mejoras medibles frente al GPT-OSS-20B sin ajustar en el benchmark PrismPandas-Hard: 70,20 % de Pass@1 en ejecucion sobre ambos DataFrames frente al 60,00 % del base, y una tasa de codigo valido del 88,80 % frente al 77,20 %. No se dispone de informacion sobre arquitectura interna, contexto o datos de entrenamiento mas alla de lo indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GPT-OSS-20B; detalles de arquitectura no incluidos en la informacion) |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (GGUF) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible la arquitectura interna del modelo base GPT-OSS-20B ni del ajuste fino. Los metadatos indican que el modelo deriva de flintglass/GPT-OSS-20B-PrismPandas, que a su vez se ajusto sobre el corpus flintglass/PrismPandas-Hard-Corpus, compuesto por tareas de generacion de codigo pandas evaluadas sobre 500 tareas y 1.000 fixtures de DataFrame.

La model card menciona que las metricas de evaluacion se midieron sobre el modelo BF16 fusionado con LoRA, lo que sugiere que el ajuste se realizo mediante LoRA sobre el modelo base. Las cuantizaciones GGUF se probaron con llama-cli (smoke test), sin detalle sobre hiperparametros, numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de codigo Python orientado a pandas para manipulacion de DataFrames.
- Generacion de codigo valido con una tasa reportada del 88,80 % en el benchmark PrismPandas-Hard.
- Razonamiento sobre tareas analiticas con dos DataFrames de entrada (metrica Both-DF Exec Pass@1).
- Generacion de codigo ejecutable en el primer intento (Pass@1 del 70,20 % en el benchmark citado).
- Ejecucion local en llama.cpp y Ollama mediante cuantizaciones GGUF.
- Integracion en agentes de ciencia de datos y pipelines de analisis.
- Soporte conversacional (tag conversational en el Hub).
- Capacidades multilingues: solo ingles segun los metadatos.
- No se documentan capacidades de vision, audio, tool calling, function calling ni modo de razonamiento extendido.

## Casos de uso

- Generacion de codigo pandas en notebooks locales: el modelo puede producir scripts de manipulacion de DataFrames ejecutables en el primer intento (70,20 % Pass@1 en el benchmark del autor), lo que reduce iteraciones manuales en tareas de analisis exploratorio.
- Agentes de ciencia de datos en local: al estar en GGUF, se puede integrar en un agente que reciba un DataFrame y una pregunta en lenguaje natural y devuelva codigo pandas, sin depender de APIs externas.
- Automatizacion de tareas de limpieza de datos: el modelo puede generar transformaciones repetitivas (renombrado de columnas, filtrado, agregaciones) sobre esquemas de DataFrame conocidos, aprovechando su ajuste especifico en el dominio.
- Asistente de analisis en entornos con requisitos de privacidad: al ejecutarse en llama.cpp u Ollama, los datos del DataFrame no salen del equipo, lo que lo hace adecuado para entornos con datos sensibles.
- Generacion de codigo para pipelines de ETL: el modelo puede producir funciones pandas para transformaciones entre DataFrames, con una tasa de codigo valido del 88,80 % que reduce el riesgo de errores sintacticos.
- Evaluacion comparativa de modelos en tareas de codigo pandas: el benchmark PrismPandas-Hard (500 tareas, 1.000 fixtures) permite medir el modelo frente a alternativas generalistas en un dominio concreto.
- Prototipado rapido de scripts analiticos en equipos de investigacion: con cuantizaciones Q4_K_M de 14,72 GB, el modelo cabe en GPUs de consumo y permite iterar sobre codigo pandas sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el benchmark PrismPandas-Hard (n = 500 tareas, 1.000 fixtures de DataFrame, evaluacion en BF16):

| Modelo | Both-DF Exec Pass@1 | Sample DF Exact | Valid Code Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| GPT-OSS-20B-PrismPandas (BF16) | 70,20 % (+10,20 pts) | 82,40 % | 88,80 % | 247,0 (-10,4 %) |
| openai/gpt-oss-20b (base sin ajustar) | 60,00 % | 70,60 % | 77,20 % | 275,7 |

Nota: las metricas se midieron sobre el modelo BF16 fusionado con LoRA; las cuantizaciones GGUF solo se sometieron a smoke test con llama-cli. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15-16 GB para Q4_K_M (14,72 GB de pesos), 16-17 GB para Q5_K_M (15,73 GB) y 21-22 GB para Q8_0 (20,73 GB), anadiendo overhead de contexto y KV cache.
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 o Q5_K_M; RTX 4080/4070 Ti (16 GB) para Q4_K_M; A100/H100 para despliegues con mayor concurrencia o contexto largo.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q8_0 y en GPUs de 16 GB con Q4_K_M. En GPUs de 12 GB o menos no cabe en VRAM y requeriria offload a CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF; el Hub marca endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento en PrismPandas-Hard |
|---|---|---|---|---|---|
| GPT-OSS-20B-PrismPandas-GGUF (este) | 20,9 B | no disponible | Apache-2.0 | GGUF | 70,20 % Pass@1 (BF16) |
| openai/gpt-oss-20b (base sin ajustar) | no disponible | no disponible | no disponible | no disponible | 60,00 % Pass@1 |
| Alternativas de codigo pandas en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa disponible en la informacion es frente a openai/gpt-oss-20b sin ajustar, donde el modelo ajustado mejora en 10,20 puntos porcentuales en Both-DF Exec Pass@1, 11,80 puntos en Sample DF Exact y 11,60 puntos en Valid Code Rate, ademas de reducir el numero medio de tokens generados en un 10,4 %.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al estar ajustado sobre un corpus especifico de pandas, puede tener sesgos hacia los patrones de ese dataset.
- Riesgo de alucinacion: como cualquier modelo generativo de codigo, puede producir APIs de pandas inexistentes o argumentos incorrectos; la tasa de codigo valido del 88,80 % implica que aproximadamente 1 de cada 9 generaciones no es valida.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; no se especifica longitud de contexto, lo que impide evaluar su comportamiento en conversaciones largas o DataFrames con esquemas extensos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base GPT-OSS-20B y del corpus de ajuste.
- Caveat para produccion: las metricas se midieron en BF16; las cuantizaciones GGUF solo pasaron un smoke test con llama-cli, por lo que el rendimiento real en Q4_K_M, Q5_K_M y Q8_0 puede degradarse respecto a lo reportado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- No se dispone de informacion sobre tool calling, function calling ni capacidades de agente multi-paso, lo que limita su uso en pipelines agenticos complejos sin validacion previa.

## Enlaces

- Modelo GGUF: https://huggingface.co/flintglass/GPT-OSS-20B-PrismPandas-GGUF
- Modelo base ajustado: https://huggingface.co/flintglass/GPT-OSS-20B-PrismPandas
- Dataset de ajuste: flintglass/PrismPandas-Hard-Corpus (referenciado en los metadatos del Hub; no se proporciona URL directa)
- Modelo base original: openai/gpt-oss-20b (referenciado en la model card; no se proporciona URL directa)
