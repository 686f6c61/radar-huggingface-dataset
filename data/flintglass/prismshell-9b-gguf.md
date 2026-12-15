# flintglass/PrismShell-9B-GGUF

## Resumen

PrismShell-9B-GGUF es la distribucion en formato GGUF del modelo PrismShell-9B, desarrollado por Flintglass Labs (bajo el identificador de autor flintglass), especializado en generacion de comandos y pipelines de linea de comandos para Bash, AWK, sed y utilidades CLI. El modelo base cuenta con 8.953.803.264 parametros (aproximadamente 9B) y esta afinado sobre el corpus propietario flintglass/PrismShell-Hard-Corpus para tareas de generacion de comandos ejecutables en entornos de shell.

La relevancia de esta publicacion radica en que ofrece cuantizaciones listas para su uso en llama.cpp, Ollama y agentes de codigo en terminal, con tres variantes de cuantizacion (Q4_K_M, Q5_K_M y Q8_0) que permiten desplegar el modelo en hardware de consumo. El autor reporta una mejora sustancial frente a su base no afinada (Qwen/Qwen3.5-9B) en tareas de generacion de comandos validados en sandbox, pasando de un 19,80% a un 50,00% en la metrica All-3 Exec Pass@1.

El modelo esta liberado bajo licencia Apache-2.0, lo que facilita su adopcion comercial, y esta orientado exclusivamente al idioma ingles. Su proposito principal es servir como motor local para asistentes de terminal, generacion de pipelines de shell y automatizacion de tareas administrativas en sistemas Unix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura base heredada de Qwen/Qwen3.5-9B; detalles especificos no disponibles) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (5,29 GB), Q5_K_M (6,05 GB), Q8_0 (8,87 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tambien existe el modelo base en safetensors/BF16 en flintglass/PrismShell-9B) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de Qwen/Qwen3.5-9B (transformer denso de aproximadamente 9B parametros) y ha sido afinado mediante LoRA sobre el dataset flintglass/PrismShell-Hard-Corpus, un corpus orientado a generacion de comandos de shell, utilidades AWK, sed y pipelines CLI. La model card indica que las metricas de evaluacion se midieron sobre el modelo fusionado en BF16 con la adaptacion LoRA aplicada, y que las cuantizaciones GGUF se probaron mediante smoke tests con llama-cli.

No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset, ni sobre el uso de tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion lineal. El proceso de cuantizacion a GGUF sigue el esquema estandar de llama.cpp con los niveles K-quants mencionados.

## Capacidades

- Generacion de comandos Bash y scripts de shell ejecutables en entornos Unix.
- Generacion de pipelines con herramientas CLI clasicas: AWK, sed, grep y utilidades similares.
- Generacion de texto conversacional en ingles (tag conversational).
- Integracion con llama.cpp y Ollama para inferencia local.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte para agentes de codigo en terminal orientados a tareas de shell.
- Generacion de comandos con alta tasa de validez sintactica (98,80% de comandos validos reportados en la evaluacion del modelo base).
- No se documentan capacidades de vision, audio, tool calling estructurado ni modo de razonamiento explicito.

## Casos de uso

- Asistencia interactiva en terminal: el modelo puede generar comandos Bash a partir de descripciones en lenguaje natural, integrándose en herramientas tipo agente CLI que ejecutan y validan los comandos en un sandbox antes de aplicarlos al sistema.
- Generacion de pipelines de procesamiento de texto: resulta adecuado para construir cadenas con awk, sed y grep en tareas de transformacion de logs o ficheros, gracias a su afinamiento especifico sobre este dominio.
- Automatizacion de tareas administrativas: permite generar scripts de mantenimiento, copias de seguridad o limpieza de directorios a partir de instrucciones en ingles, con la ventaja de ejecutarse completamente en local sin enviar datos a servicios externos.
- Integracion en agentes de codigo para CI/CD: puede utilizarse como componente de generacion de comandos en pipelines de integracion continua que necesiten construir invocaciones de shell dinamicas a partir de parametros.
- Educacion y formacion en linea de comandos: sirve como asistente local para explicar y proponer comandos equivalentes a una tarea descrita, sin coste de API y con baja latencia en hardware de consumo.
- Despliegue en entornos aislados: al distribuirse en GGUF y con licencia Apache-2.0, es apto para entornos sin conexion a internet o con requisitos de confidencialidad, ejecutandose en CPU o GPU de gama media mediante Ollama o llama.cpp.
- Generacion de one-liners y utilidades de shell en scripts de aprovisionamiento: el modelo puede producir comandos validos para tareas de configuracion de sistemas, aprovechando su alta tasa de comandos validos reportada.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluacion del modelo base fusionado en BF16 sobre el conjunto PrismShell-Hard (n = 500 tareas, 1.500 ejecuciones en sandbox). Las cuantizaciones GGUF solo fueron sometidas a smoke tests, por lo que no hay metricas cuantitativas de rendimiento para las versiones cuantizadas.

| Modelo | All-3 Exec Pass@1 | Sample Exact | Valid Cmd Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| PrismShell-9B (BF16) | 50,00% (+30,20 pts) | 55,80% | 98,80% | 77,4 (-7,6%) |
| Qwen/Qwen3.5-9B (base sin afinar) | 19,80% | 25,80% | 79,20% | 83,8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5-6 GB para Q4_K_M, 6,5-7 GB para Q5_K_M y 9-10 GB para Q8_0, considerando el peso de los ficheros mas el overhead de contexto y buffers de llama.cpp.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M y Q5_K_M; RTX 4070/4080 o RTX 3090/4090 para Q8_0 con contextos amplios. En entornos de servidor, A100, H100 o L40S ofrecen margen sobrado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para Q4_K_M y Q5_K_M; Q8_0 requiere al menos 10-12 GB para operar con comodidad.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF. El tag endpoints_compatible sugiere compatibilidad con servidores de inferencia tipo API.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card solo menciona smoke tests con llama-cli sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas shell | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismShell-9B-GGUF | ~9B | No disponible | All-3 Exec Pass@1: 50,00% (BF16) | Apache-2.0 | GGUF en HF, cuantizaciones Q4_K_M/Q5_K_M/Q8_0 |
| Qwen/Qwen3.5-9B (base) | ~9B | No disponible | All-3 Exec Pass@1: 19,80% | No disponible en la informacion | Modelo base referenciado como origen del afinamiento |
| Otras alternativas de generacion de shell | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa documentada por el autor es frente a Qwen/Qwen3.5-9B sin afinar, sobre el que PrismShell-9B mejora en 30,20 puntos en All-3 Exec Pass@1, 30 puntos en Sample Exact y 19,6 puntos en tasa de comandos validos, con un 7,6% menos de tokens medios generados. No se dispone de comparativas con otros modelos especializados en generacion de comandos de shell.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al estar entrenado solo en ingles y sobre un corpus de shell, su comportamiento fuera de ese dominio es incierto.
- Riesgo de alucinacion: aunque la tasa de comandos validos reportada es alta (98,80% en BF16), la validez sintactica no garantiza correccion semantica ni seguridad de ejecucion; los comandos generados deben validarse en sandbox antes de ejecutarse en produccion.
- Limitaciones de contexto e idioma: el modelo solo soporta ingles y no se especifica la longitud de contexto; el uso en otros idiomas o en tareas fuera de Bash/AWK/sed no esta respaldado por evaluacion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion del aviso de licencia; no se identifican restricciones adicionales en la informacion disponible.
- Caveat de cuantizacion: las metricas publicadas corresponden al modelo BF16 fusionado; las cuantizaciones GGUF solo pasaron smoke tests, por lo que el rendimiento real de las versiones Q4_K_M, Q5_K_M y Q8_0 puede degradarse respecto a las cifras reportadas.
- Madurez del proyecto: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un proyecto reciente o poco validado por la comunidad; conviene evaluar su comportamiento en el caso de uso concreto antes de adoptarlo en produccion.
- Ejecucion de comandos: al tratarse de un modelo orientado a generar comandos de shell, existe riesgo operativo si se integra sin validacion previa; se recomienda ejecucion en sandbox y revision humana en tareas destructivas.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/flintglass/PrismShell-9B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismShell-9B
- Dataset de entrenamiento: flintglass/PrismShell-Hard-Corpus (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- Repositorio del autor en Hugging Face: https://huggingface.co/flintglass
