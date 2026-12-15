# flintglass/Gemma-4-26B-A4B-PrismShell-GGUF

## Resumen

Gemma-4-26B-A4B-PrismShell-GGUF es la version cuantizada en formato GGUF del modelo Gemma-4-26B-A4B-PrismShell, un ajuste fino de tipo LoRA sobre la base google/gemma-4-26b-a4b-it orientado especificamente a la generacion de comandos y pipelines de shell (Bash, AWK, sed) para entornos de linea de comandos. Lo publica el usuario flintglass (Flintglass Labs) bajo licencia Apache-2.0 y esta pensado para su uso local con llama.cpp, Ollama y agentes de codigo en terminal.

El modelo parte de una arquitectura Gemma 4 de tipo mixture-of-experts con 26B de parametros nominales y unos 4B activos (de ahi la nomenclatura A4B), con 25.233.142.046 parametros de pesos completos segun los metadatos del Hub. El ajuste se realizo sobre el corpus flintglass/PrismShell-Hard-Corpus y busca reducir la verbosidad y aumentar la tasa de comandos validos ejecutables en sandbox frente al modelo base sin ajustar.

Es relevante porque demuestra un caso de uso muy concreto (generacion de pipelines CLI) donde un ajuste fino ligero sobre un modelo generalista mejora de forma medible la tasa de exito en ejecucion y reduce a la mitad los tokens generados. Esta version GGUF incluye cuantizaciones Q4_K_M y Q5_K_M para despliegue en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo mixture-of-experts (Gemma 4, 26B-A4B) |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~4B (segun nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (15,64 GB), Q5_K_M (17,82 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |
| Modelo base | flintglass/Gemma-4-26B-A4B-PrismShell (a su vez basado en google/gemma-4-26b-a4b-it) |
| Dataset de ajuste | flintglass/PrismShell-Hard-Corpus |
| Tamano del repo | 35,9 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 4 de tipo mixture-of-experts (MoE) con 26B de parametros nominales y aproximadamente 4B activos por token, lo que permite un coste de inferencia cercano al de un modelo de 4B manteniendo la capacidad de un modelo de 26B. Sobre esa base se aplico un ajuste fino LoRA (el autor menciona "merged BF16 / LoRA model" en la evaluacion) entrenado con el corpus PrismShell-Hard-Corpus, orientado a tareas de generacion de comandos de shell, AWK y pipelines de CLI.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La evaluacion reportada se realizo sobre el modelo fusionado en BF16; las cuantizaciones GGUF solo se sometieron a pruebas basicas de humo con llama-cli.

## Capacidades

- Generacion de comandos y pipelines de shell (Bash, AWK, sed) para entornos de linea de comandos.
- Generacion de texto conversacional en ingles.
- Soporte de ejecucion en llama.cpp y Ollama.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Orientado a agentes de codigo en terminal.
- Capacidad de generacion concisa: el ajuste reduce el numero medio de tokens generados frente al modelo base (76,7 frente a 169,3).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito.

## Casos de uso

- Generacion de pipelines de shell en terminal: el modelo produce comandos Bash/AWK/sed validos con una tasa de comandos validos del 98,20% segun la evaluacion del autor, lo que lo hace adecuado para asistir a desarrolladores que trabajan en CLI.
- Agentes de codigo en terminal: puede integrarse en herramientas que sugieren y ejecutan comandos, ya que el ajuste prioriza la ejecucion correcta en sandbox (58,40% de Pass@1 en las tres ejecuciones).
- Automatizacion de tareas de administracion de sistemas: generacion de scripts de procesamiento de texto con AWK y sed para tareas repetitivas de manipulacion de ficheros.
- Asistencia en entornos sin salida a internet: al ejecutarse en local con llama.cpp u Ollama, permite generar comandos sin enviar datos a servicios externos.
- Prototipado rapido de scripts: la concision (76,7 tokens de media) reduce el tiempo de lectura y revision de los comandos generados.
- Integracion en pipelines de CI/CD: puede usarse para generar o validar comandos en pasos de build, aunque no se documenta soporte de tool calling.
- Educacion y formacion en linea de comandos: como asistente que propone comandos concretos y validos en ingles.

## Benchmarks y rendimiento

Evaluacion publicada por el autor sobre PrismShell-Hard (n = 500 tareas, 1.500 ejecuciones en sandbox, evaluacion en BF16):

| Modelo | All-3 Exec Pass@1 | Sample Exact | Valid Cmd Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismShell (BF16) | 58,40% (+20,60 pts) | 65,60% | 98,20% | 76,7 (-54,7%) |
| google/gemma-4-26b-a4b-it (base sin ajustar) | 37,80% | 45,60% | 68,40% | 169,3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores corresponden al modelo fusionado en BF16; las cuantizaciones GGUF solo se probaron con llama-cli.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB para Q4_K_M (15,64 GB de pesos) y unos 18 GB para Q5_K_M (17,82 GB), mas overhead de contexto y KV cache.
- GPU recomendadas: A100, H100 o GPUs con 24 GB o mas (RTX 3090, RTX 4090) para Q5_K_M con contexto amplio; GPUs de 16 GB pueden ejecutar Q4_K_M con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con ambas cuantizaciones y en GPUs de 16 GB con Q4_K_M y contexto limitado.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama, y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (PrismShell-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismShell-GGUF | ~25,2B totales / ~4B activos | no disponible | 58,40% Pass@1 (BF16) | Apache-2.0 | GGUF en HF |
| google/gemma-4-26b-a4b-it | ~25,2B totales / ~4B activos | no disponible | 37,80% Pass@1 | no disponible en la informacion | Modelo base |
| flintglass/Gemma-4-26B-A4B-PrismShell | ~25,2B totales / ~4B activos | no disponible | 58,40% Pass@1 (BF16) | Apache-2.0 | Pesos completos en HF |

No se dispone de datos sobre otros modelos comparables de generacion de comandos shell en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion en comandos: aunque la tasa de comandos validos es del 98,20%, un 1,80% de comandos generados no son validos y podrian ser peligrosos si se ejecutan sin revision.
- El modelo esta especializado en shell/AWK/sed; su rendimiento en tareas generales de texto o codigo fuera de ese dominio no esta documentado.
- No se documenta longitud de contexto; no se recomienda para tareas que requieran ventanas largas.
- No se documenta soporte de tool calling ni de agentes multi-paso.
- Las metricas de benchmarks se midieron en BF16; el rendimiento de las cuantizaciones GGUF no se ha evaluado formalmente (solo pruebas de humo).
- Licencia Apache-2.0 permite uso comercial, pero el modelo base google/gemma-4-26b-a4b-it tiene su propia licencia que debe verificarse antes de uso comercial.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; madurez y soporte de la comunidad no verificables.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismShell-GGUF
- Modelo base ajustado: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismShell
- Dataset de ajuste: flintglass/PrismShell-Hard-Corpus (referenciado en la model card; no se proporciona URL directa)
- Modelo base original: google/gemma-4-26b-a4b-it (referenciado en la model card; no se proporciona URL directa)
