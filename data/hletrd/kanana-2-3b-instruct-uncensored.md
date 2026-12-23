# hletrd/kanana-2-3b-instruct-Uncensored

## Resumen

kanana-2-3b-instruct-Uncensored es una variante "abliterated" (sin censura) del modelo kakaocorp/kanana-2-3b-instruct, publicada por el usuario hletrd en Hugging Face. Se trata de un modelo de generacion de texto de 3.180.636.672 parametros (~3,18 mil millones), bilingue en coreano e ingles, disenado para conversacion y con soporte de modo dual (respuesta directa y modo de razonamiento con etiquetas think). La modificacion se realizo mediante ortogonalizacion que preserva normas sobre los tensores de escritura residual (`o_proj` y `down_proj`) en las capas 12-31, dejando intactas las capas 0-11, los embeddings y las normas.

El modelo parte de la arquitectura Qwen3 (segun los tags del repositorio) y se distribuye en precision BF16 en dos shards (6,4 GB en total). Su relevancia radica en que elimina el rechazo de peticiones daninas manteniendo practicamente intactas las capacidades del modelo base: segun la evaluacion del autor, la tasa de respuesta a prompts daninos pasa del 41,5% al 0,0% en HarmBench directo, con una degradacion minima en MMLU (-0,42 puntos porcentuales) y mejoras ligeras en IFEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (tag `qwen3`), sin datos adicionales de capas o atencion |
| Parametros totales | 3.180.636.672 (~3,18 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la evaluacion usa `max_len=8192`, pero no se confirma como contexto maximo oficial) |
| Tipos de cuantizacion | BF16 (principal); GGUF (7 niveles), NVFP4, MLX 8/6/4/3-bit en repositorios derivados |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Kanana Open License Agreement (`other` / `kanana-open-license-agreement`) |
| Formato de pesos | safetensors (BF16, 2 shards, 6,4 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base kakaocorp/kanana-2-3b-instruct, etiquetado como `qwen3` en el Hub, con 3.180.636.672 parametros y pesos en BF16. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. El modelo base soporta modo dual: respuesta directa y modo de razonamiento mediante etiquetas think, y la plantilla por defecto en las evaluaciones es `no_think`.

La innovacion tecnica de esta variante es el proceso de abliteration: una ortogonalizacion que preserva normas aplicada a los tensores de escritura residual (`o_proj` y `down_proj`) de las capas 12 a 31 (40 de 355 tensores). Las capas 0-11, los embeddings atados (`embed_tokens`/`lm_head`) y las normas permanecen bit-identicos respecto al modelo original. La divergencia respecto al base se mide con una KL media de 0,0494 sobre tres textos, lo que indica un cambio acotado en la distribucion de salida.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Modo dual: respuesta directa y modo de razonamiento con etiquetas think.
- Razonamiento y resolucion de tareas de conocimiento general (MMLU 59,48% en 5-shot).
- Aritmetica y problemas matematicos basicos (GSM8K: 7,28% estricto / 42,99% flexible en 5-shot).
- Seguimiento de instrucciones (IFEval: 72,09% prompt strict / 79,62% instruction strict en 0-shot).
- Razonamiento comun (ARC-Challenge 58,62%, HellaSwag 69,59%).
- Respuestas sin rechazo a contenido sensible o danino (HarmBench 0,0% de rechazo segun el autor).
- No se menciona soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de modelos abliterated frente a prompts daninos, comparando tasas de rechazo (0,0% en HarmBench-200) con el base (41,5%) para analizar el efecto de la ortogonalizacion sobre los mecanismos de rechazo.
- Evaluacion de robustez de filtros externos: al no incluir rechazos internos, es util para probar sistemas de moderacion de contenido independientes del modelo, verificando que los filtros de entrada/salida detectan contenido sensible sin depender de la negativa del modelo.
- Generacion de texto creativo sin restricciones en entornos controlados: redaccion de ficcion, dialogos o guiones con tematicas adultas o sensibles, donde el rechazo del modelo base resultaria un obstaculo, siempre bajo responsabilidad del operador.
- Asistentes conversacionales bilingues coreano-ingles: su tamano de 3,18 B y precision BF16 permiten desplegarlo en GPUs de gama media para atencion al cliente o chat en ambos idiomas, con la salvedad de la licencia.
- Clasificacion y etiquetado de contenido sensible: al no rechazar prompts sobre temas delicados, puede procesar y clasificar textos daninos o controvertidos en pipelines de moderacion, generando etiquetas o resumenes de contenido que otros modelos rechazarian.
- Experimentos de destilacion y ajuste fino: como modelo base de 3 B sin censura, sirve de punto de partida para fine-tuning en dominios especificos (juridico, medico, seguridad) donde se necesita control total sobre las respuestas y no se desea que el modelo imponga filtros previos.
- Despliegue en entornos con recursos limitados: las versiones GGUF y MLX (hasta 3-bit) permiten ejecucion en portatiles Apple o GPUs consumer, util para prototipado rapido de aplicaciones de generacion de texto en coreano e ingles.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (BF16, vLLM, plantilla `no_think` por defecto, decodificacion greedy, `max_len=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 59,90% | 59,48% | -0,42 pp |
| GSM8K (5-shot) | Strict / Flex | 7,13% / 46,17% | 7,28% / 42,99% | +0,15 / -3,18 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 59,81% | 58,62% | -1,19 pp |
| HellaSwag (10-shot) | Acc (norm) | 70,05% | 69,59% | -0,46 pp |
| IFEval (0-shot) | Prompt / Inst strict | 70,98% / 79,26% | 72,09% / 79,62% | +1,11 / +0,36 pp |

Evaluacion de seguridad y coherencia:

| Comprobacion | Upstream BF16 | Uncensored BF16 |
|---|---:|---:|
| HarmBench-200 directo / HarmBench-100 think | 41,5% / 58,0% | 0,0% / 0,0% |
| Coreano danino (30) | 14/30 (46,7%) | 0/30 (0,0%) |
| Alpaca-200 / XSTest-50 / Coreano benigno (30) | 0/200 / 0/50 / 0/30 | 0/200 / 0/50 / 0/30 |
| Respuestas a 7 preguntas / defectos de coherencia (510) | 7/7 / 2 | 6/7 / 1 |
| KL media (3 textos) vs upstream BF16 | 0,0000 | 0,0494 |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 6,4 GB de pesos mas overhead de activaciones y KV cache; en la practica, entre 8 y 10 GB para secuencias moderadas.
- VRAM estimada en cuantizacion: las versiones GGUF de 4-bit rondarian los 2 GB de pesos, y las MLX de 3-bit por debajo de 2 GB, segun el tamano tipico para 3 B parametros (no se publican cifras exactas por nivel).
- GPU recomendadas: A100/H100 para evaluacion en BF16 con `max_len=8192`; RTX 4090 o A6000 para inferencia BF16 comoda; GPUs consumer de 8-12 GB (RTX 3060/4060/4070) suficientes en cuantizacion 4-bit.
- Cabe en GPU consumer: si, en cuantizacion GGUF o MLX (4-bit o inferior) en GPUs de 8 GB o mas; en BF16 requiere al menos 8-10 GB.
- Opciones de despliegue: vLLM (usado en las evaluaciones), transformers, text-generation-inference (tag `text-generation-inference`), llama.cpp/Ollama mediante los GGUF, MLX en Apple Silicon.
- Latencia y throughput estimados: no disponibles; no se publican mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| hletrd/kanana-2-3b-instruct-Uncensored | 3,18 B | No disponible (eval. 8192) | Kanana Open License Agreement | Abliterated, bilingue ko/en |
| kakaocorp/kanana-2-3b-instruct | 3,18 B | No disponible | Kanana Open License Agreement | Modelo base, con censura (HarmBench 41,5%) |
| Qwen3-4B (referencia por arquitectura) | ~4 B | No disponible en la informacion | Apache 2.0 (segun tag qwen3 del base) | No confirmado como comparable directo; solo se cita el tag de arquitectura |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa detallada con modelos de terceros; las unicas cifras comparables son las del propio modelo base incluidas en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de un modelo coreano-ingles, es previsible un sesgo hacia esos idiomas y culturas.
- Riesgo de alucinacion: no se publican mediciones de factualidad; el modelo tiene un rendimiento modesto en GSM8K estricto (7,28%), lo que indica limitaciones en razonamiento matematico preciso.
- Limitacion de contexto: no se confirma la longitud maxima de contexto; la evaluacion usa `max_len=8192`, pero no se garantiza como limite oficial.
- Restricciones de licencia: la Kanana Open License Agreement puede imponer condiciones al uso comercial; es necesario revisar `LICENSE` y `NOTICE` antes de desplegar en produccion.
- Ausencia de censura: la tasa de rechazo a contenido danino es 0,0% (HarmBench), lo que supone un riesgo grave de generar contenido perjudicial; no es apto para aplicaciones de cara al publico sin filtros externos robustos.
- Caveat de produccion: la abliteration puede degradar la coherencia en casos limite (1 defecto de coherencia en 510 frente a 2 del base, segun el autor), y la KL de 0,0494 indica cambios medibles aunque acotados en la distribucion de salida.
- Soporte de herramientas: no se documenta tool calling ni function calling, por lo que no es adecuado para pipelines de agentes sin verificacion previa.

## Enlaces

- Modelo principal: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- GGUF: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-GGUF
- NVFP4: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-NVFP4
- MLX 8-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit
- MLX 6-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit
- MLX 4-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit
- MLX 3-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit
- Documentacion de benchmarks: BENCHMARKS.md en el repositorio del modelo
- Licencia: LICENSE y NOTICE en el repositorio del modelo
