# hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit

## Resumen

kanana-2-3b-instruct-Uncensored-MLX-8bit es una cuantizacion en 8 bits (formato MLX, `group_size=64`) del modelo hletrd/kanana-2-3b-instruct-Uncensored, un modelo de 3.000 millones de parametros derivado de la familia Kanana (etiquetado como qwen3 en los metadatos) y sometido a un proceso de "abliteration" para eliminar los mecanismos de rechazo. Lo publica el usuario hletrd en Hugging Face el 12 de diciembre de 2026, orientado a su ejecucion en Apple Silicon mediante la libreria `mlx-lm`.

El modelo resuelve un caso de uso muy concreto: ofrecer generacion de texto conversacional en coreano e ingles, sin filtros de contenido, en equipos con memoria unificada limitada. Con un repositorio de 3,4 GB y pesos cuantizados de 3,38 GB, es viable en portatiles Apple con 8-16 GB de RAM unificada, algo que las versiones BF16 o los modelos de mayor tamano no permiten.

Su relevancia actual es limitada pero especifica: no es un modelo de proposito general de frontera, sino una variante especializada y poco descargada (43 descargas, 0 likes en el momento de la consulta) para investigadores que necesitan estudiar comportamiento sin rechazo, evaluar robustez de salvaguardas o desplegar asistentes conversacionales en coreano sobre hardware de consumo Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiquetado como qwen3 en los metadatos; detalles no disponibles) |
| Parametros totales | 3B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 8-bit (`group_size=64`); existen variantes MLX 6-bit, 4-bit y 3-bit del mismo autor |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Kanana Open License Agreement (`license: other`) |
| Formato de pesos | safetensors (formato MLX), 3,38 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de la etiqueta `qwen3` en los metadatos y la indicacion de que se trata de un transformer. El proceso de cuantizacion si esta documentado: se aplica cuantizacion de 8 bits con `group_size=64` sobre la variante BF16 abliterated, manteniendo los `embed_tokens` atados (tied) tambien en 8 bits. El resultado ocupa 3,38 GB.

El modelo base es una version "abliterated" (sin rechazo) del Kanana 2 de 3B en su variante instruct. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en la variante original. La model card incluye una verificacion de rechazo en 4 bits que reporta 0/200 en HarmBench, 0/30 en coreano danino, 0/200 en Alpaca y 0/30 en coreano benigno, lo que confirma que el proceso de abliteration se mantiene tras la cuantizacion.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y respuesta a instrucciones en modo chat (variante instruct).
- Ausencia de rechazo de contenido (modelo "uncensored"/abliterated), verificado con 0 rechazos en los conjuntos de prueba citados.
- Ejecucion nativa en Apple Silicon mediante `mlx-lm` (version 0.32.2 en las mediciones).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues limitadas a los dos idiomas declarados (ko, en).

## Casos de uso

- Investigacion sobre seguridad de modelos: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo para analizar sesgos, riesgos y eficacia de salvaguardas en un entorno controlado.
- Asistentes conversacionales en coreano sobre portatiles Apple: con 3,38 GB de pesos, puede ejecutarse localmente en Mac con memoria unificada de 8 GB o mas mediante `mlx-lm`, sin conexion a la nube.
- Evaluacion de cuantizacion: la model card publica metricas KL frente a BF16 (KL medio de 0,002791 en 8 bits), lo que lo convierte en un caso de estudio para medir el impacto de la cuantizacion en modelos pequenos.
- Generacion de texto en entornos con privacidad estricta: al ejecutarse localmente en Apple Silicon, los datos no salen del dispositivo, adecuado para prototipos que manejan texto sensible.
- Experimentos academicos de alineacion: util para comparar respuestas de un modelo abliterated frente a su version original en tareas de evaluacion de sesgos.
- Procesamiento de texto en coreano en pipelines offline: generacion de borradores, resumenes o reescritura de texto en coreano en flujos por lotes sin GPU dedicada.
- Prototipado rapido de chatbots: su tamano reducido permite iterar en local antes de escalar a modelos mayores.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion (KL frente a BF16 abliterated, medido en `mlx-lm 0.32.2`):

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) | KL medio | Ans |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 3,38 GB | 0,002843 (97,29 %) | 0,002554 (97,65 %) | 0,002976 (97,25 %) | 0,002791 | 6/7 |
| MLX 6-bit | 2,73 GB | 0,004794 (96,39 %) | 0,004548 (96,95 %) | 0,005358 (96,64 %) | 0,004900 | 6/7 |
| MLX 4-bit | 1,95 GB | 0,036546 (90,42 %) | 0,037814 (91,08 %) | 0,044185 (90,37 %) | 0,039515 | 6/7 |
| MLX 3-bit | 1,60 GB | 0,150936 (81,51 %) | 0,159057 (82,30 %) | 0,182691 (81,18 %) | 0,164228 | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas de rechazo disponibles son las de la comprobacion en 4 bits: HarmBench 0/200, coreano danino 0/30, Alpaca 0/200 y coreano benigno 0/30.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 3,38 GB de pesos en 8 bits; con overhead de ejecucion, alrededor de 4-5 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante `mlx-lm`. No hay soporte documentado para GPU NVIDIA ni CUDA en esta variante.
- Cabe en Mac con 8 GB de memoria unificada; las variantes 6-bit (2,73 GB), 4-bit (1,95 GB) y 3-bit (1,60 GB) reducen aun mas el requisito.
- Despliegue: `mlx-lm` (comando `mlx_lm.generate` documentado en la model card). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para esta variante MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| kanana-2-3b-instruct-Uncensored-MLX-8bit | 3B | no disponible | MLX 8-bit | Kanana Open License Agreement | Variante abliterated, solo Apple Silicon |
| kanana-2-3b-instruct-Uncensored (BF16) | 3B | no disponible | safetensors BF16 | Kanana Open License Agreement | Modelo base sin cuantizar, mayor huella de memoria |
| kanana-2-3b-instruct-Uncensored-MLX-4bit | 3B | no disponible | MLX 4-bit | Kanana Open License Agreement | 1,95 GB, KL medio 0,039515 |
| kanana-2-3b-instruct-Uncensored-MLX-6bit | 3B | no disponible | MLX 6-bit | Kanana Open License Agreement | 2,73 GB, KL medio 0,004900 |

No se dispone de informacion sobre modelos comparables de otros autores (mismo tamano y misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: no rechaza contenido danino por diseno, lo que lo hace inadecuado para despliegues de cara al publico sin capas de moderacion adicionales.
- Sesgos conocidos: no documentados, pero el proceso de abliteration puede alterar el comportamiento del modelo en dominios sensibles.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; los modelos de 3B suelen presentar mayor tasa de alucinacion que modelos mayores.
- Cobertura linguistica limitada a coreano e ingles; el rendimiento en castellano no esta evaluado ni declarado.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con documentos largos.
- Restricciones de licencia: Kanana Open License Agreement; deben revisarse los terminos de uso comercial en el archivo LICENSE del repositorio antes de produccion.
- Formato MLX: solo ejecutable en Apple Silicon con `mlx-lm`; no es portable a CUDA sin conversion.
- Modelo con muy poca adopcion (43 descargas, 0 likes) y creado en diciembre de 2026; no hay evidencia de mantenimiento ni de evaluaciones independientes.
- La cuantizacion 8-bit introduce una degradacion medible (KL medio 0,002791 frente a BF16), pequena pero no nula.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored
- Variante MLX 6-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit
- Benchmarks detallados (referenciado en la model card): BENCHMARKS.md dentro del repositorio
- Licencia (referenciada en la model card): LICENSE y NOTICE dentro del repositorio
