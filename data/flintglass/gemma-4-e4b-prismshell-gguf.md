# flintglass/Gemma-4-E4B-PrismShell-GGUF

## Resumen

Gemma-4-E4B-PrismShell-GGUF es la version cuantizada en formato GGUF del modelo Gemma-4-E4B-PrismShell, desarrollado por Flintglass Labs (usuario `flintglass` en Hugging Face). Se trata de un ajuste fino (fine-tuning) del modelo base `google/gemma-4-e4b-it` orientado especificamente a la generacion de comandos y pipelines de shell: Bash, AWK, sed y utilidades de linea de comandos (CLI). El modelo esta disenado para su uso en agentes de terminal y generacion de comandos local.

El modelo parte de Gemma-4-E4B (una variante de la familia Gemma 4 de Google) y ha sido ajustado con el dataset `flintglass/PrismShell-Hard-Corpus`. Segun la model card, este ajuste mejora sustancialmente la tasa de ejecucion valida de comandos frente al modelo base sin ajustar: pasa de un 10,60% a un 45,00% en la metrica "All-3 Exec Pass@1" sobre el benchmark PrismShell-Hard. El repositorio GGUF ofrece tres niveles de cuantizacion (Q4_K_M, Q5_K_M y Q8_0) para ejecucion local en `llama.cpp`, Ollama y agentes de terminal.

El modelo esta publicado bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones significativas. Su enfoque especializado en generacion de comandos de shell lo hace relevante para desarrolladores que buscan un asistente de terminal ejecutable localmente y con requisitos de hardware moderados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, segun modelo base `google/gemma-4-e4b-it`) |
| Parametros totales | 7.463.013.674 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4,94 GB), Q5_K_M (5,33 GB), Q8_0 (7,43 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tambien existe el modelo base en BF16/LoRA) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (fine-tuning) del modelo base `google/gemma-4-e4b-it`, que pertenece a la familia Gemma 4 de Google. La arquitectura subyacente es de tipo transformer, aunque la model card no detalla la configuracion exacta de capas, atencion ni mecanismos de atencion lineal o decodificacion especulativa. El modelo tiene 7.463.013.674 parametros segun los metadatos del Hub, lo que corresponde a un modelo de ~7,5 mil millones de parametros.

El entrenamiento se realizo sobre el dataset `flintglass/PrismShell-Hard-Corpus`, un corpus orientado a tareas de generacion de comandos de shell (Bash, AWK, sed, pipelines CLI). La model card menciona que el modelo fue ajustado mediante LoRA (se refiere a "merged BF16 / LoRA model" en las notas de evaluacion), lo que indica que se aplico un adaptador LoRA sobre el modelo base y posteriormente se fusiono (merge) con los pesos en BF16. No se especifica el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO.

Las cuantizaciones GGUF se generaron a partir del modelo fusionado en BF16 y se validaron mediante pruebas de humo (smoke tests) con `llama-cli`. La model card indica que las metricas de benchmark se midieron sobre el modelo BF16/LoRA fusionado, no sobre las cuantizaciones GGUF.

## Capacidades

- Generacion de comandos de shell: Bash, AWK, sed y utilidades de linea de comandos (CLI).
- Generacion de pipelines de terminal para agentes de codificacion en terminal.
- Generacion de texto conversacional (pipeline tag: text-generation, tag: conversational).
- Soporte de tool calling / function calling: no disponible (no se menciona en la model card).
- Soporte de agentes y razonamiento multi-paso: orientado a agentes de terminal, aunque no se detalla soporte explicito de multi-step reasoning.
- Capacidades multilingues: limitado a ingles (en).
- Capacidades especiales: no se mencionan vision, audio ni modo de razonamiento (thinking mode).

## Casos de uso

- Generacion de comandos de shell en terminal: el modelo puede generar comandos Bash, AWK y sed a partir de instrucciones en lenguaje natural, integrandose en agentes de terminal o asistentes de CLI para desarrolladores.
- Automatizacion de pipelines de procesamiento de texto: el modelo es adecuado para construir pipelines con AWK y sed para transformar ficheros y flujos de datos, tarea para la que fue especificamente ajustado.
- Agentes de codificacion en terminal: puede integrarse en agentes que ejecutan comandos en un entorno de terminal para tareas de administracion de sistemas, scripting y automatizacion.
- Asistencia en scripting de operaciones: util para generar scripts de shell repetitivos o complejos en entornos de DevOps, con un modelo ejecutable localmente que no requiere conexion a la nube.
- Educacion y formacion en linea de comandos: el modelo puede explicar y generar comandos de shell para usuarios que aprenden Bash, AWK o sed, gracias a su ajuste especifico en estas herramientas.
- Prototipado rapido de utilidades CLI: desarrolladores que necesitan generar comandos puntuales para procesar datos, buscar patrones o manipular ficheros pueden usar el modelo localmente con cuantizaciones Q4_K_M o Q5_K_M en hardware de consumo.
- Evaluacion de agentes de terminal: el benchmark PrismShell-Hard y el modelo ajustado sirven como referencia para evaluar y comparar agentes de terminal en tareas de ejecucion de comandos.

## Benchmarks y rendimiento

La model card proporciona resultados del benchmark `PrismShell-Hard` (n = 500 tareas / 1.500 ejecuciones en sandbox, evaluacion en BF16):

| Modelo | All-3 Exec Pass@1 | Sample Exact | Valid Cmd Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| Gemma-4-E4B-PrismShell (BF16) | 45,00% (+34,40 pts) | 51,60% | 98,60% | 80,4 (-14,6%) |
| google/gemma-4-e4b-it (base sin ajustar) | 10,60% | 13,80% | 70,20% | 94,1 |

Las metricas se midieron sobre el modelo BF16/LoRA fusionado; las cuantizaciones GGUF solo se validaron con pruebas de humo en `llama-cli`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB para Q4_K_M (4,94 GB de pesos), 5,5 GB para Q5_K_M (5,33 GB) y 7,5 GB para Q8_0 (7,43 GB), mas el overhead de contexto y KV cache.
- GPU recomendadas: no se especifican en la model card. Por tamano, el modelo cabe en GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPU de datacenter como A100 o H100.
- Cabe en consumer GPU: si, en tarjetas con 8 GB o mas de VRAM para cuantizaciones Q4_K_M/Q5_K_M; Q8_0 requiere al menos 10-12 GB.
- Opciones de despliegue: `llama.cpp`, Ollama, y agentes de terminal compatibles con GGUF. La model card tambien menciona `endpoints_compatible`.
- Latencia y throughput estimados: no disponible (no se proporcionan datos de latencia ni throughput).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (PrismShell-Hard All-3 Exec Pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismShell-GGUF | 7,46B | no disponible | 45,00% (BF16) | Apache-2.0 | Hugging Face (GGUF) |
| google/gemma-4-e4b-it (base) | no disponible | no disponible | 10,60% | no disponible en la informacion | Modelo base |
| Otros modelos de generacion de comandos shell | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables especializados en generacion de comandos de shell en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible (no se documentan en la model card).
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar comandos incorrectos o peligrosos; la tasa de comandos validos es del 98,60% en el benchmark, pero no es del 100%.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles (en); la longitud de contexto no esta disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y distribucion con atribucion; no se identifican restricciones adicionales.
- Caveats para produccion: las metricas de benchmark se midieron en BF16, no en las cuantizaciones GGUF; las cuantizaciones solo se validaron con pruebas de humo en `llama-cli`, por lo que el rendimiento en produccion con GGUF puede diferir. El modelo esta especializado en comandos de shell y puede no ser adecuado para tareas generales de generacion de texto o razonamiento fuera de ese dominio. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismShell-GGUF
- Modelo base en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismShell
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismShell-Hard-Corpus
