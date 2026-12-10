# casperhansen/DeepSeek-V4.1-Flash-1017-CatTrellis

## Resumen

DeepSeek-V4.1-Flash-1017-CatTrellis es una cuantizacion del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017, un transformer de tipo mezcla de expertos (MoE) con 763.000 millones de parametros totales y 384 expertos enrutados, publicado originalmente por DeepSeek. La version CatTrellis la firma casperhansen y aplica una tecnica propia de cuantizacion denominada CatTrellis, basada en asignacion de tasas mixtas guiada por sensibilidad, inicializacion block-LDLQ bilateral (YAQA), reconstruccion por ventana deslizante y destilacion KL de extremo a extremo en dos fases, incluida una fase de destilacion on-policy (OPD) con codigos trellis congelados.

El resultado son tres variantes de precision (1,76, 2,05 y 2,25 bits por peso) que reducen el peso del modelo a entre 308,5 y 340 GiB, manteniendo una fidelidad alta respecto al original: la variante de 2,05 bpw conserva un Top-1 del 86,78 % frente al modelo de referencia y obtiene un 55,67 % en AutomationBench v1.0.6. La relevancia practica esta en que permite servir un modelo de 763.000 millones de parametros en un nodo de 8 GPU con vLLM 0.34.0, paralelismo de expertos y un drafter especulativo DSpark incluido, algo inviable con pesos en BF16.

La ficha se centra en la version cuantizada distribuida en el repositorio, ya que la model card del autor solo documenta el proceso de cuantizacion y los resultados de evaluacion, no los detalles de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), 384 expertos enrutados |
| Parametros totales | 763.000 millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 512K tokens (configuracion de evaluacion) |
| Tipos de cuantizacion | CatTrellis a 1,76 bpw, 2,05 bpw y 2,25 bpw (ramas separadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | Cuantizacion trellis servida de forma nativa en vLLM 0.34.0; no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 763.000 millones de parametros con 384 expertos enrutados. La model card no detalla el numero de parametros activos por token, la composicion del dataset de preentrenamiento ni si hubo RLHF o DPO; estos datos corresponden al modelo original de DeepSeek y no se reproducen en el repositorio cuantizado. La ventana de contexto empleada en las evaluaciones es de 512K tokens y el modelo soporta un nivel de esfuerzo de razonamiento configurable hasta el valor maximo (100).

La innovacion tecnica de esta version es el pipeline CatTrellis, implementado en el repositorio DwarfTree del mismo autor. Consta de asignacion de tasas de bits mixtas guiada por sensibilidad por capa, inicializacion block-LDLQ bilateral (YAQA), reconstruccion con ventana deslizante, una fase de destilacion KL de extremo a extremo con calibracion de parada estacionaria y una fase 2.5 de destilacion on-policy (OPD) con divergencia KL forward y codigos trellis congelados. El paquete incluye un drafter especulativo DSpark y una torre de vision cuantizada a 6 bits, lo que anade decodificacion especulativa y capacidad multimodal al despliegue.

## Capacidades

- Generacion de texto y razonamiento con modo de esfuerzo configurable (hasta `max`, valor 100 en las evaluaciones).
- Razonamiento agéntico multi-paso: las evaluaciones con `claude-code` en Terminal-Bench 4.1 y AutomationBench v1.0.6 confirman uso en entornos de agente.
- Ejecucion de tareas de terminal y automatizacion (Terminal-Bench, AutomationBench).
- Vision: incorpora una torre de vision cuantizada a 6 bits.
- Decodificacion especulativa mediante el drafter DSpark incluido (5 tokens especulativos en la configuracion de ejemplo).
- Contexto largo de hasta 512K tokens.
- Servicio nativo en vLLM con paralelismo de tensores y de expertos.
- Soporte de tool calling y function calling: no se documenta explicitamente en la model card, aunque el uso agéntico evaluado lo hace plausible; tratar como no confirmado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Automatizacion de tareas de terminal y CI/CD: el modelo obtiene entre un 22,92 % y un 30,21 % en Terminal-Bench 4.1 ejecutado con `claude-code`, por lo que es adecuado para agentes que operan shells, aplican parches y validan pipelines en entornos controlados.
- Automatizacion de flujos de trabajo empresariales: con un 55,50-57,33 % en AutomationBench v1.0.6 sobre 600 tareas, encaja en orquestadores que ejecutan acciones sobre APIs y sistemas internos con supervision humana.
- Analisis de repositorios y documentos extensos: la ventana de 512K tokens permite procesar codebases completas o expedientes largos en una sola pasada sin troceado.
- Asistentes de codigo en produccion: el despliegue nativo en vLLM con decodificacion especulativa DSpark reduce la latencia por token, lo que lo hace viable para autocompletado y generacion en editores.
- Procesamiento multimodal de documentos: la torre de vision a 6 bits permite extraer informacion de capturas, diagramas y PDFs escaneados dentro del mismo pipeline.
- Investigacion sobre cuantizacion extrema: las tres ramas de bitrate y los artefactos de evaluacion archivados permiten estudiar la relacion entre bits por peso y fidelidad (KL medio de 0,1292 a 0,1737) sin reentrenar.
- Servicio de razonamiento de alta precision en un solo nodo: con 8 GPU y paralelismo de expertos se puede ofrecer un modelo de 763.000 millones de parametros a un equipo interno con coste de infraestructura acotado.

## Benchmarks y rendimiento

Evaluaciones a esfuerzo de razonamiento `max` (100), contexto de 512K, temperatura 1,0 y top_p 0,95.

| Rama | Ficheros (GiB) | KL medio (295K pos) | Top-1 | Runaway Tier-1 16K | Loop Tier-1 16K | Terminal-Bench 4.1 (3x) | AutomationBench v1.0.6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2.25bpw | 340,0 | 0,1292 | 87,82 % | 34,4 % (BF16: 28,1 %) | 9,38 % | 27,60 % (53/192) | 57,33 % (344/600) |
| 2.05bpw | 327,4 | 0,1454 | 86,78 % | 28,1 % (BF16: 28,1 %) | 6,25 % | 30,21 % (58/192) | 55,67 % (334/600) |
| 1.76bpw | 308,5 | 0,1737 | 85,16 % | 28,1 % (BF16: 28,1 %) | 9,38 % | 22,92 % (44/192) | 55,50 % (333/600) |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 308,5 GiB (1,76 bpw) y 340,0 GiB (2,25 bpw) solo para pesos, mas overhead de KV cache para contexto de hasta 512K tokens.
- GPU recomendadas: nodo de 8 GPU de clase datacenter (H100 80 GB, H200 o A100 80 GB). El ejemplo oficial usa `--tensor-parallel-size 8` con `--enable-expert-parallel`.
- No cabe en GPU de consumo: un solo RTX 4090 (24 GB) o incluso varias no son suficientes para los pesos cuantizados.
- Opciones de despliegue: vLLM 0.34.0 con el paquete `cattrellis[serve]` instalado desde el repositorio DwarfTree (rama `tiered-nvme`); no se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificacion especulativa DSpark con 5 tokens especulativos esta pensada para mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-CatTrellis (2.05bpw) | 763B (MoE, 384 expertos) | 512K | MIT | Trellis, vLLM | Top-1 86,78 %, AutomationBench 55,67 % |
| DeepSeek-V4.1-Flash-1017 (BF16, base) | 763B (MoE, 384 expertos) | 512K | MIT | BF16 | Referencia de fidelidad; requiere ~1,5 TB, no cabe en 8 GPU de 80 GB |
| Otras cuantizaciones del mismo base (GPTQ, AWQ, GGUF) | 763B | 512K | MIT | segun herramienta | No disponible en la informacion proporcionada |

No se dispone de datos de benchmarks de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni del proceso de cuantizacion; deben evaluarse por caso de uso.
- La cuantizacion introduce degradacion medible: el Top-1 cae del 87,82 % (2,25 bpw) al 85,16 % (1,76 bpw), y el KL medio sube de 0,1292 a 0,1737. En tareas agénticas la variacion es notable (Terminal-Bench entre 22,92 % y 30,21 %).
- La tasa de "runaway" en la rama 2.25bpw (34,4 %) supera la del BF16 (28,1 %), lo que sugiere mayor tendencia a desviarse en tareas largas con esa configuracion; la rama 2.05bpw iguala al BF16 en ese metrico.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es esperable en un modelo de este tamano y debe mitigarse con verificacion externa.
- Idiomas soportados no documentados: no se puede garantizar calidad fuera de los idiomas evaluados por DeepSeek en el modelo base.
- El despliegue requiere vLLM 0.34.0 y el paquete `cattrellis[serve]` desde una rama concreta de GitHub (`tiered-nvme`); no hay soporte documentado en otros motores de inferencia.
- Requiere un nodo de 8 GPU de 80 GB; el coste de infraestructura es alto y no hay opcion de ejecucion en hardware de consumo.
- Licencia MIT heredada del modelo base: permite uso comercial, pero conviene verificar los terminos del modelo original de DeepSeek por si imponen condiciones adicionales sobre datos o uso.
- El repositorio tiene 84 descargas y 0 likes en el momento de la consulta: es un artefacto reciente con poca validacion independiente de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/casperhansen/DeepSeek-V4.1-Flash-1017-CatTrellis
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio DwarfTree (herramienta CatTrellis): https://github.com/casper-hansen/DwarfTree
- Resultados de evaluacion: https://huggingface.co/datasets/casperhansen/CatTrellis-eval-results
- Rama 2.25bpw: https://huggingface.co/casperhansen/DeepSeek-V4.1-Flash-1017-CatTrellis/tree/2.25bpw
- Rama 2.05bpw: https://huggingface.co/casperhansen/DeepSeek-V4.1-Flash-1017-CatTrellis/tree/2.05bpw
- Rama 1.76bpw: https://huggingface.co/casperhansen/DeepSeek-V4.1-Flash-1017-CatTrellis/tree/1.76bpw
