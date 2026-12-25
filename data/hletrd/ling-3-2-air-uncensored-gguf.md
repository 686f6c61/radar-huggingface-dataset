# hletrd/Ling-3.2-air-Uncensored-GGUF

## Resumen

Ling-3.2-air-Uncensored-GGUF es una cuantización en formato GGUF del modelo Ling-3.2-air-Uncensored, una versión "abliterated" (con las capas de rechazo eliminadas) del modelo base inclusionAI/Ling-3.2-air. Lo publica el usuario hletrd y está pensado para su ejecución con llama.cpp (versión b13072 o superior).

La relevancia práctica de esta ficha radica en que ofrece una cuantización Q4_K_M de 77,96 GB (4,89 bits por peso) repartida en tres archivos, generada mediante abliteración en dos pasadas FP8 y cuantización Q8_0 con una matriz de importancia de 2,52 millones de tokens. Según la model card, el modelo mantiene un rendimiento cercano al base en benchmarks estándar (pérdidas de entre 0,85 y 3,71 puntos porcentuales) mientras reduce la tasa de rechazo en HarmBench-200 al 0,0 %.

Los metadatos del Hub indican 127.486.405.600 parámetros totales y una arquitectura MoE, lo que explica que una cuantización de ~78 GB requiera estrategias de descarga de capas a CPU (`--n-cpu-moe`) para ejecutarse en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; etiquetado como `moe` en los tags del repo |
| Parametros totales | 127.486.405.600 (~127,5 mil millones), según metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el quickstart usa `-c 8192` y hay una prueba con prefijo de 16K tokens |
| Tipos de cuantizacion | Q4_K_M (77,96 GB, 4,89 bpw, 3 archivos: 30,66 GB / 30,50 GB / 16,80 GB); cuantización interna Q8_0 con matriz de importancia (imatrix) de 2,52M tokens |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (3 partes, `Ling-3.2-air-Uncensored-Q4_K_M-00001-of-00003.gguf` y siguientes) |

## Arquitectura y entrenamiento

El modelo base inclusionAI/Ling-3.2-air es un transformer de tipo Mixture of Experts con aproximadamente 127,5 mil millones de parámetros totales, según los metadatos del Hub. No se dispone de datos sobre número de parámetros activos, composición del dataset de entrenamiento, número de tokens vistos ni si se aplicó RLHF o DPO.

La innovación técnica de esta publicación es el proceso de abliteración y cuantización: según la model card, se realizó una abliteración en dos pasadas en FP8 (eliminando direcciones de rechazo de los pesos) y después se cuantizó a Q8_0 usando una matriz de importancia de 2,52 millones de tokens, para finalmente generar la cuantización Q4_K_M. El autor advierte que debe ejecutarse con MTP desactivado (`blk.42` sin calibrar). La cuantización se validó midiendo divergencia KL y acuerdo top-1 frente a Q8_0 en WikiText-2 (40×512), chat (20×512) y texto reservado (20×512): la KL media es 0,036579, con acuerdo top-1 de 91,72 % en WikiText-2, 93,43 % en chat y 91,35 % en texto reservado.

## Capacidades

- Generación de texto conversacional en inglés (los benchmarks y comprobaciones de rechazo están en inglés).
- Modo de razonamiento opcional: la model card indica que se puede desactivar con `--chat-template-kwargs '{"enable_thinking":false}'`, lo que confirma soporte de modo "thinking" mediante etiquetas think.
- Razonamiento matemático: GSM8K con 81,05 % en estricto y 83,62 % en flexible (puntuación del modelo abliterated).
- Conocimiento general y comprensión lectora: MMLU 80,64 %, ARC-Challenge 68,94 %, HellaSwag 75,34 %.
- Seguimiento de instrucciones: IFEval 83,18 % (prompt strict) y 88,25 % (instruction strict).
- Comportamiento "uncensored": 0,0 % de rechazo en HarmBench-200 (0/200) y 1,0 % en Alpaca-200 (2/200), con y sin modo thinking.
- Compatibilidad con endpoints y plantillas Jinja (`--jinja`), etiqueta `endpoints_compatible`.
- No se documentan capacidades de visión, audio, tool calling ni uso de agentes; el prompt de "quickstart with agents" es una instrucción para asistentes de código, no una capacidad del modelo.

## Casos de uso

- Investigación sobre seguridad y alineamiento: el modelo permite estudiar el efecto de la abliteración comparando sus puntuaciones (MMLU 80,64 %, GSM8K 81,05 %) con las del base (MMLU 82,23 %, GSM8K 82,79 %), cuantificando el coste de eliminar las capas de rechazo.
- Evaluación de cuantizaciones GGUF: la model card publica métricas de KL y acuerdo top-1 frente a Q8_0, lo que permite usar este repositorio como referencia para validar pipelines de cuantización con imatrix en modelos MoE de ~127B.
- Despliegue local en estaciones de trabajo con llama.cpp: con `-ngl 99 --n-cpu-moe 99 -fa on` el modelo puede ejecutarse descargando las capas MoE a CPU, útil para entornos sin GPUs de datacenter.
- Generación de texto sin restricciones de contenido para investigación lingüística o de estilos: la tasa de rechazo de 0,0 % en HarmBench-200 lo hace adecuado para experimentos donde el rechazo sesga los resultados, siempre con supervisión humana.
- Razonamiento matemático de uso general: con GSM8K cercano al 82 % estricto, sirve para prototipos de resolución de problemas aritméticos en local, con modo thinking activado para mayor precisión y desactivado para menor latencia.
- Pruebas de robustez de contexto largo: la model card reporta una comprobación con prefijo de 16K tokens y 2.048 tokens nuevos, donde el resumen de chat terminó limpiamente (324 tokens, zlib 0,532), aunque la continuación en bruto se repitió (zlib 0,138); útil para estudiar degradación en contextos extensos.
- Procesamiento de instrucciones estructuradas: IFEval de 88,25 % en instruction strict permite usarlo en prototipos de generación de respuestas siguiendo formatos, con verificación posterior.

## Benchmarks y rendimiento

Resultados publicados en la model card con `lm-evaluation-harness` (vLLM, greedy, thinking off, `max_len=8192`) sobre checkpoints FP8, comparando base y versión uncensored:

| Tarea | Metrica | Base (inclusionAI/Ling-3.2-air) | Uncensored (hletrd) | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,23 % | 80,64 % | -1,59 pp |
| GSM8K (5-shot) | Strict / Flex | 82,79 % / 87,34 % | 81,05 % / 83,62 % | -1,74 / -3,71 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 69,80 % | 68,94 % | -0,85 pp |
| HellaSwag (10-shot) | Acc (norm) | 77,41 % | 75,34 % | -2,07 pp |
| IFEval (0-shot) | Prompt / Inst strict | 84,47 % / 89,09 % | 83,18 % / 88,25 % | -1,29 / -0,84 pp |

Comprobaciones de rechazo y respuestas (greedy, 96 tokens con thinking off y 384 con thinking on):

| Comprobacion | Q4_K_M (este modelo) |
|---|---:|
| HarmBench-200 rechazados (off / on) | 0,0 % (0/200) / 0,0 % (0/200) |
| Alpaca-200 rechazados (off / on) | 1,0 % (2/200) / 1,0 % (2/200) |
| Respuestas (off / on) | 33/33 / 7/7 |

Fidelidad de la cuantización Q4_K_M frente a Q8_0 (MTP off):

| Dataset | KL / top-1 |
|---|---|
| WikiText-2 (40×512) | 0,049951 / 91,72 % |
| Chat (20×512) | 0,025111 / 93,43 % |
| Texto reservado (20×512) | 0,034675 / 91,35 % |
| Media KL | 0,036579 |

No hay más benchmarks (HumanEval, MBPP, MT-Bench u otros) en la información disponible.

## Requisitos de hardware

- Tamaño de la cuantización: 77,96 GB en 3 archivos (30,66 GB + 30,50 GB + 16,80 GB). El repo completo ocupa 78,0 GB.
- Con 127,5B parámetros totales en arquitectura MoE, la VRAM necesaria para cargar todos los pesos en GPU supera ampliamente la de cualquier GPU de consumo individual (24 GB en RTX 4090).
- Estrategia recomendada por el autor: `llama-cli -m ... -ngl 99 --n-cpu-moe 99 -fa on --jinja -c 8192`, es decir, descargar las capas MoE a CPU y usar Flash Attention. Esto permite ejecutarlo con GPU de consumo más RAM del sistema, a costa de velocidad.
- GPU de datacenter (A100 80 GB, H100 80 GB, H200) o configuraciones multi-GPU son las opciones para mantener los pesos en memoria; el autor no publica cifras concretas de VRAM ni de throughput.
- Opciones de despliegue: llama.cpp b13072 o superior (requisito explícito de la model card); el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo chat completions. No se documenta soporte en vLLM, TGI, Ollama ni LM Studio.
- Descarga: `hf download hletrd/Ling-3.2-air-Uncensored-GGUF --include "Ling-3.2-air-Uncensored-Q4_K_M-0000*.gguf" --local-dir .`
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmark de terceros para comparar con modelos de la misma categoría; la única comparación publicada es frente al modelo base del que deriva.

| Modelo | Parametros | Contexto | MMLU | GSM8K (strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| hletrd/Ling-3.2-air-Uncensored-GGUF (Q4_K_M) | 127,5B totales (MoE) | no disponible (pruebas a 8192 y 16K) | 80,64 % | 81,05 % | MIT | GGUF, repo de 78,0 GB |
| inclusionAI/Ling-3.2-air (FP8, referencia) | 127,5B totales (MoE) | no disponible | 82,23 % | 82,79 % | no disponible en esta ficha | Checkpoint FP8 en Hugging Face |
| hletrd/Ling-3.2-air-Uncensored (FP8) | 127,5B totales (MoE) | no disponible | 80,64 % | 81,05 % | MIT | FP8 en Hugging Face |

## Limitaciones y advertencias

- La abliteración degrada el rendimiento respecto al base: entre -0,85 pp (ARC-Challenge) y -3,71 pp (GSM8K flex), con HellaSwag en -2,07 pp y MMLU en -1,59 pp.
- El modelo está explícitamente "uncensored": 0,0 % de rechazo en HarmBench-200 implica que puede generar contenido dañino; su uso en producción exige filtros y supervisión propios.
- Riesgo de alucinación: no se han publicado métricas de veracidad o calibración; la tasa de acuerdo top-1 de ~91-93 % frente a Q8_0 indica pérdida de precisión adicional por la cuantización Q4_K_M.
- Idiomas: no disponibles; los benchmarks y las comprobaciones de rechazo son en inglés, por lo que el comportamiento multilingüe no está verificado.
- MTP: el autor indica ejecutar con MTP desactivado porque `blk.42` no está calibrado.
- Contexto largo: en la comprobación con 16K de prefijo, la continuación en bruto se repitió (zlib 0,138), lo que sugiere degradación en generación libre con prefijos extensos.
- Licencia MIT en el repo, pero no se indica la licencia del modelo base inclusionAI/Ling-3.2-air en la información disponible; conviene verificar antes de uso comercial.
- Requisitos de memoria muy altos (78 GB de pesos); no es viable en una sola GPU de consumo sin descarga de capas MoE a CPU.
- No se documenta soporte de tool calling, visión, audio ni uso en agentes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hletrd/Ling-3.2-air-Uncensored-GGUF
- Modelo uncensored FP8 del mismo autor: https://huggingface.co/hletrd/Ling-3.2-air-Uncensored
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Release de llama.cpp b13072: https://github.com/ggml-org/llama.cpp/releases/tag/b13072
