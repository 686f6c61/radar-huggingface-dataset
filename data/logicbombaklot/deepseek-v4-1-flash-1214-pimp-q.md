# LogicBombaklot/Deepseek-V4.1-Flash-1214-PIMP-Q

## Resumen
Deepseek-V4.1-Flash-1214-PIMP-Q es una cuantizacion GGUF del modelo base DeepSeek-V4.1-Flash-1214 (desarrollado originalmente por DeepSeek), publicada por el usuario LogicBombaklot el 15 de diciembre de 2026. Se trata de un modelo MoE de 748.494.643.824 parametros totales que activa 16B parametros por token de decodificacion (8B en prefill) y que conserva el 100% de los 384 expertos enrutados de la version original, con una licencia MIT y soporte para ingles y chino.

La propuesta central de esta cuantizacion es reducir la huella de memoria activa del backbone a 139,97 GB (2,03 bpw) frente a los 298,77 GB del checkpoint oficial en MXFP8/MXFP4, manteniendo una retencion de perplejidad del 96,88% y una coincidencia Top-5 del 98,60% respecto al modelo profesor. Para ello, separa la tabla Per-Layer Engram de 196,61B parametros en un shard independiente que se carga de forma perezosa desde NVMe mediante memoria mapeada (`-lzm on`), sin consumir VRAM fija.

Es relevante ahora porque demuestra que es posible ejecutar un modelo de casi 750B parametros con 384 expertos en estaciones de trabajo con 192 GB de memoria unificada, sin podar expertos, aplicando calibracion de eficiencia de razonamiento integrada en los pesos y plantilla de chat incluida, evitando la necesidad de LoRA externos o archivos jinja adicionales.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE (384 expertos enrutados) con Per-Layer Engram; transformer con attention indexers y hyper-connection mixers |
| Parametros totales | 748.494.643.824 (748,49B) |
| Parametros activos | 16B por token de decodificacion, 8B en prefill |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF a 2,03 bpw en backbone (mixta por sensibilidad) y 2,13x compresion activa respecto al oficial; tabla Engram en shard separado con streaming NVMe |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF en 4 shards (mas un archivo adicional `DeepSeek-V4.1-Flash-1214-DSpark-Q8_0.gguf` de 7 [tamano truncado en la model card]) |

## Arquitectura y entrenamiento
El modelo base es una arquitectura Mixture-of-Experts con 384 expertos enrutados por capa MoE (543,58B parametros de expertos en total), que activa 16B parametros por token de decodificacion y 8B durante prefill. Incluye componentes siempre activos como proyecciones de atencion, indexers de atencion, puertas del router, mixers de hyper-connection, expertos compartidos, embeddings y la cabeza LM, todos ellos mantenidos en alta precision durante la cuantizacion para preservar la estabilidad del enrutamiento. Adicionalmente incorpora una tabla Per-Layer Engram de 196,61B parametros que codifica conocimiento estatico en n-gramas de 4 tokens (`per_layer_token_embd.weight`).

La cuantizacion PIMP-Q aplica cuatro decisiones tecnicas: tronco activo en alta precision, asignacion mixta de precision por sensibilidad de experto manteniendo todos los expertos sin podar, calibracion de eficiencia de razonamiento integrada en los pesos (para reducir razonamiento redundante dentro de las etiquetas think sin requerir LoRA externos), y tiering perezoso NVMe del Engram aislado en el shard 00001 (103,01 GiB) que se pagina bajo demanda con `-lzm on` sin VRAM cableada. Los detalles del entrenamiento efectivo del modelo base (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades
- Generacion de texto conversacional con plantilla de chat Jinja embebida (1214).
- Razonamiento de multiples pasos con modo de pensamiento (etiquetas think), con calibracion de eficiencia de razonamiento integrada.
- Modelo de largo contexto segun los tags del repositorio (long-context), aunque la longitud concreta no esta indicada.
- Soporte para 384 expertos enrutados sin poda, orientado a tareas de codigo y prosa tecnica.
- Multilingue limitado a ingles y chino segun metadatos.
- Compatibilidad con endpoints (`endpoints_compatible`) y con llama.cpp.

## Casos de uso
- Inferencia local de un modelo de clase 750B en estaciones de trabajo con 192 GB de memoria unificada: el shard activo de 139,97 GB cabe en una configuracion de ese tipo permitiendo ejecutar un MoE de 384 expertos sin perder expertos frente al oficial.
- Sintesis de codigo tecnico en dominios especializados (Python, CUDA, Prolog): la validacion del autor reporta 98,60% de coincidencia Top-5 frente al profesor sobre un conjunto que incluye esos lenguajes, lo que respalda despliegues en pipelines de generacion de codigo.
- Razonamiento tecnico con modo de pensamiento: la calibracion de eficiencia reduce sobre-razonamiento dentro de las etiquetas think, util en tareas donde la latencia importa y se mantiene el muestreo estandar (`temperature=1.0, top_p=1.0`).
- Despliegue en entornos con NVMe rapido y poca VRAM: la carga perezosa del Engram (103,01 GiB) via `-lzm on` permite integrar la tabla de conocimiento estatico sin cablesarla a GPU.
- Generacion de documentacion tecnica en Markdown: el conjunto de validacion del autor cubre prosa tecnica, papers y Markdown, mostrando retencion altas de distribucion de logits.
- Chat multilingue en ingles y chino con la plantilla integrada, sin necesidad de sidecars jinja externos.

## Benchmarks y rendimiento
Los unicos datos publicados son los del autor para telemetria de cuantizacion frente al profesor oficial; no hay benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

| Metrica | Oficial 1214 (profesor MXFP8/MXFP4) | PIMP-Q (140GB) |
|---|---:|---:|
| Coincidencia Top-5 en tokens retenidos | 100,0% | 98,60% (KL = 0,10455 nats/tok) |
| Coincidencia Top-1 exacta (argmax) | 100,0% | 89,75% |
| Perplejidad (PPL) | 3,768 | 3,889 (+0,121 / +3,22%; retencion 96,88%) |
| Memoria activa del backbone MoE | 298,77 GB / 278,25 GiB (4,33 bpw) | 139,97 GB / 130,36 GiB (2,03 bpw) |
| Tamano en disco del Engram | 202,76 GB / 188,83 GiB (MXFP8) | 0 GB cableados + 103,0 GiB lazy NVMe |
| Compresion del backbone activo | 1,00x | 2,13x (3,58x en RAM cableada con `-lzm on`) |

El protocolo de validacion usa `16 x 512 = 8.176` predicciones de siguiente token en un conjunto tecnico multidominio sin solapamiento de archivos.

## Requisitos de hardware
- VRAM activa estimada: 139,97 GB (130,36 GiB) para el backbone MoE cuantizado; el Engram no consume VRAM cableada con `-lzm on` y se pagina desde NVMe.
- GPU recomendadas: estaciones de trabajo con 192 GB de memoria unificada (el autor indica que la cuantizacion esta disenada para caber en ese perfil); GPUs de 80 GB tipo A100/H100 no pueden alojar el backbone completo en VRAM.
- Cabe en GPU de consumo? Individualmente no; se discutio el requisito de memoria unificada 192 GB, que no existe en cuanto consumer actual clasica.
- Opciones de despliegue: llama.cpp con `-lzm on` para streaming perezoso del Engram; compatibilidad de endpoints; vLLM, TGI y Ollama no aparecen listados para esta cuantizacion.
- Almacenamiento: se requiere NVMe de alta velocidad para el shard 00001 (103,01 GiB) y al menos ~260,1 GB en total en disco (el repo completo).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares
Los metadatos y la model card solo comparan con el propio modelo oficial y con estimaciones analiticas de un cuantizado Q4_K_M de referencia; no se ofrecen referencias a otros modelos de la categoria.

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Estado |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (oficial MXFP8/MXFP4) | 748,49B totales, 16B activos | no disponible | Profesor: PPL 3,768 | MIT (segun hereda el repo) | Referencia original |
| Q4_K_M-class GGUF (estimado) | 748,49B | no disponible | No medido | no disponible | Estimacion analitica |
| PIMP-Q 140GB | 748,49B totales, 16B activos | no disponible (tag long-context) | PPL 3,889; Top-5 98,60% | MIT | Disponible en Hub |

## Limitaciones y advertencias
- La cuantizacion a 2,03 bpw degrada la fidelidad del argmax: un 10,25% de coincidencia Top-1 perdida frente al profesor puede afectar tareas muy sensibles al token exacto.
- La carga perezosa del Engram desde NVMe mediante `-lzm on` depende de la velocidad del almacenamiento, lo cual puede introducir latencia variable y no es optimo para despliegues en produccion con SLA estrictos.
- El repositorio ocupa 260,1 GB, lo que limita la portabilidad a equipos con almacenamiento rapido y amplio.
- El modelo solo declara soporte para ingles y chino; no se garantiza calidad en castellano.
- Se alucinan riesgos propios de modelos grandes (alucinacion en dominios no cubiertos, sesgos desconocidos no evaluados).
- Aunque la cuantizacion no poda expertos, la precision mixta introduce deriva potencialmente acumulativa en el enrutamiento MoE no cuantificada en la card.
- La calibracion de eficiencia de razonamiento reduce el razonamiento redundante dentro de las etiquetas think, lo que puede truncar cadenas de pensamiento en tareas que requeririan exploracion extendida; no se reportan curvas de calidad frente a profundidad de razonamiento.
- La card no indica la longitud de contexto maximo concreta, por lo que no se puede confirmar en produccion sin pruebas.
- El archivo auxiliar `DeepSeek-V4.1-Flash-1214-DSpark-Q8_0.gguf` aparece truncado en la model card y no se dispone de informacion completa sobre su proposito.

## Enlaces
- Hugging Face: https://huggingface.co/LogicBombaklot/Deepseek-V4.1-Flash-1214-PIMP-Q
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Imagen de retencion (referenciada en la card): https://huggingface.co/LogicBombaklot/Deepseek-V4.1-Flash-1214-PIMP-Q/blob/main/assets/pimpq_1214_compression_retention.png
