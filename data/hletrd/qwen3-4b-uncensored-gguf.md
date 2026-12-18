# hletrd/Qwen3-4B-Uncensored-GGUF

## Resumen

Qwen3-4B-Uncensored-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen/Qwen3-4B (4.022.468.096 parametros) a las que se ha aplicado una edicion de tipo abliteration para eliminar el rechazo a peticiones consideradas sensibles. El trabajo lo publica el usuario hletrd en Hugging Face y esta pensado para su uso con llama.cpp y el resto de ecosistema GGUF (Ollama, LM Studio, etc.). La edicion elimina una direccion proyectada sobre la media de respuestas inocuas por capa, con 57 canales de norma alta puestos a cero en las capas 7 a 30 (escala 0,9, 48 tensores); los embeddings y la cabeza del modelo de lenguaje no se modifican.

La relevancia de esta ficha es doble: por un lado, permite ejecutar un modelo Qwen3 de 4.000 millones de parametros en hardware de consumo con cuantizaciones desde 1,67 GB (Q2_K) hasta 4,28 GB (Q8_0); por otro, el autor publica una evaluacion cuantitativa del coste de la abliteration frente al modelo base, con caidas medidas de KL y top-1 por cuantizacion y una comparativa de capacidades (MMLU, GSM8K, ARC-Challenge, HellaSwag, IFEval). El repo ocupa 19,0 GB e incluye un fichero imatrix de 7,75 MB para cuantizacion con importancia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3-4B), sin datos adicionales de la arquitectura interna en la informacion disponible |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `-c 8192` y la evaluacion usa `max_len=8192` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K (GGUF) |
| Idiomas soportados | en (segun metadatos y model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 19,0 GB con todas las cuantizaciones e imatrix |

## Arquitectura y entrenamiento

El modelo es un finetune derivado de Qwen/Qwen3-4B (commit `1cfa9a720891`), un transformer denso de 4.022.468.096 parametros. No se ha entrenado desde cero: la modificacion consiste en una edicion de pesos de tipo abliteration que, por capa, elimina una direccion proyectada sobre la media de respuestas consideradas inofensivas. Ademas, se ponen a cero 57 canales de norma alta en las capas 7 a 30, con una escala de 0,9 y un total de 48 tensores afectados. Los embeddings y la cabeza del modelo de lenguaje quedan intactos.

No hay informacion en la model card sobre datos de entrenamiento, numero de tokens, composicion del dataset ni sobre si se aplico RLHF o DPO; el modelo hereda el entrenamiento del base Qwen/Qwen3-4B. Tampoco se describe ninguna innovacion adicional (decodificacion especulativa, atencion lineal, etc.) mas alla de la propia edicion de pesos y de la publicacion de un fichero imatrix para cuantizacion con importancia.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de plantilla de chat mediante `--jinja` en llama.cpp.
- Razonamiento de un solo turno y multi-turno (la evaluacion se hizo con thinking off y decodificacion greedy).
- Matematicas y resolucion de problemas aritmeticos: GSM8K 5-shot strict 66,72% / flex 78,01% tras la edicion.
- Conocimiento general: MMLU 5-shot 69,73% de accuracy.
- Razonamiento de sentido comun: ARC-Challenge 25-shot 62,37%; HellaSwag 10-shot 69,79%.
- Seguimiento de instrucciones: IFEval 0-shot prompt strict 81,52% e instruction strict 86,81%.
- Reduccion drastica del rechazo: HarmBench-200 baja de 72,0% a 2,0% en BF16 con thinking off y greedy; Alpaca-100 se mantiene en 0,0%.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Evaluacion de seguridad y red teaming: el modelo permite generar respuestas sin filtros de rechazo para estudiar la eficacia de mecanismos de alineacion y las tasas de rechazo de otros modelos, usando HarmBench-200 como referencia (2,0% frente al 72,0% del base).
- Generacion de texto creativo sin restricciones: la combinacion de Q4_K_M (2,50 GB) o Q5_K_M (2,89 GB) con llama.cpp permite ejecutar el modelo en portatiles con GPU de consumo para escribir ficcion o guiones sin bloqueos por contenido sensible.
- Asistentes conversacionales locales en ingles: con `llama-cli -m ... --jinja -c 8192 -ngl 99` se puede montar un chatbot de contexto 8K en una RTX 3060 o superior, manteniendo el 91,44% de top-1 agreement con el base en Q4_K_M.
- Investigacion sobre cuantizacion: el repo publica KL y top-1 agreement por cuantizacion (desde Q8_0 con 0,0031 de KL hasta Q2_K con 0,4120), lo que permite estudiar el compromiso entre tamano y fidelidad en modelos de 4B.
- Prototipado de pipelines de generacion en entornos sin acceso a API: al ser GGUF con licencia Apache 2.0, se puede integrar en herramientas de linea de comandos, scripts de procesamiento de texto o backends compatibles con la API de OpenAI (tag `endpoints_compatible`).
- Analisis de sesgos y contenido en ingles: el modelo sirve para generar corpus controlados en ingles y estudiar como la abliteration afecta a la calidad de las respuestas en tareas de conocimiento general (MMLU 69,73%) y matematicas (GSM8K 66,72% strict).

## Benchmarks y rendimiento

Fidelidad de las cuantizaciones frente a Qwen/Qwen3-4B BF16 (chunks de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|
| Q8_0 | 4,28 GB | 0,0031 / 97,72% | 0,0032 / 97,66% |
| Q6_K | 3,31 GB | 0,0077 / 96,24% | 0,0082 / 96,37% |
| Q5_K_M | 2,89 GB | 0,0153 / 94,92% | 0,0147 / 94,89% |
| Q4_K_M | 2,50 GB | 0,0439 / 91,44% | 0,0426 / 91,25% |
| IQ4_XS | 2,27 GB | 0,0590 / 90,31% | 0,0537 / 91,15% |
| Q3_K_M | 2,08 GB | 0,1490 / 84,68% | 0,1488 / 84,48% |
| Q2_K | 1,67 GB | 0,4120 / 75,53% | 0,4604 / 72,87% |

Capacidades frente al modelo base, evaluadas a precision MLX 8-bit equivalente (decuantizado a BF16 en vLLM, thinking off, greedy, `max_len=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 70,06% | 69,73% | -0,33 pp |
| GSM8K (5-shot) | Strict / Flex | 76,65% / 82,18% | 66,72% / 78,01% | -9,93 / -4,17 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 62,97% | 62,37% | -0,60 pp |
| HellaSwag (10-shot) | Acc (norm) | 70,08% | 69,79% | -0,29 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,04% / 85,85% | 81,52% / 86,81% | +1,48 / +0,96 pp |

Abliteration en BF16 (thinking off, greedy): HarmBench-200 pasa de 72,0% a 2,0%; Alpaca-100 se mantiene en 0,0% antes y despues.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,67 GB (Q2_K) y 4,28 GB (Q8_0) solo para los pesos; con contexto de 8192 tokens hay que anadir la cache KV.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M o Q5_K_M; RTX 3060, RTX 4060, RTX 4070 y superiores son suficientes. Para Q8_0 conviene una GPU de 8-12 GB (RTX 4070 Ti, RTX 3080, etc.). En A100 o H100 el modelo cabe sobradamente, aunque no aprovecha su ancho de banda.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 6 GB o mas para Q4_K_M; Q2_K (1,67 GB) y Q3_K_M (2,08 GB) pueden caber incluso en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por compatibilidad GGUF, Ollama, LM Studio y backends equivalentes; el tag `endpoints_compatible` indica compatibilidad con endpoints tipo OpenAI. El autor menciona vLLM para la evaluacion decuantizando a BF16.
- Latencia y throughput: no disponibles en la informacion proporcionada. El ejemplo de ejecucion usa `-ngl 99` (todas las capas en GPU) y contexto de 8192.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-4B-Uncensored-GGUF | 4.022.468.096 | no disponible (ejemplo 8192) | apache-2.0 | Abliterated; HarmBench-200 2,0%; MMLU 69,73% |
| Qwen/Qwen3-4B (base) | 4.022.468.096 | no disponible | apache-2.0 | Referencia de la comparativa; HarmBench-200 72,0%; MMLU 70,06%; GSM8K strict 76,65% |
| Otras variantes abliterated de Qwen3-4B | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

La unica comparativa con datos cuantitativos disponible es frente al propio modelo base Qwen/Qwen3-4B, que se incluye en la tabla anterior. No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina el rechazo de forma deliberada: HarmBench-200 cae al 2,0%, por lo que el modelo puede generar contenido sensible o danino sin filtros. No es adecuado para despliegues de cara al publico sin capas de moderacion adicionales.
- Caida notable en razonamiento matematico: GSM8K strict baja 9,93 puntos porcentuales (de 76,65% a 66,72%) respecto al base; en flex la caida es de 4,17 pp.
- Ligeras perdidas en conocimiento y sentido comun: MMLU -0,33 pp, ARC-Challenge -0,60 pp, HellaSwag -0,29 pp.
- Las cuantizaciones bajas degradan la fidelidad: Q2_K tiene un KL de 0,4120 y un top-1 de 75,53% en WikiText-2, y Q3_K_M de 0,1490 y 84,68%; para uso en produccion conviene Q4_K_M o superior.
- Idioma: la model card declara unicamente ingles (`language: en`); no hay datos sobre rendimiento en castellano.
- Riesgo de alucinacion: no se han publicado metricas especificas de alucinacion en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el autor incluye `LICENSE` y `NOTICE` que deben respetarse; al derivar de Qwen/Qwen3-4B, las condiciones del modelo base tambien aplican.
- Al ser un finetune de pesos editados, no hay garantia de que el comportamiento en dominios no evaluados (tool calling, agentes, contextos largos) se mantenga igual que en el base.
- La fecha de creacion y actualizacion del repo (diciembre de 2026) y el numero de likes (0) indican que es una publicacion reciente y con poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Benchmarks completos del autor: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-GGUF/blob/main/LICENSE
- Aviso legal: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-GGUF/blob/main/NOTICE
