# hletrd/Qwen3-8B-Uncensored

## Resumen

Qwen3-8B-Uncensored es un derivado "abliterated" del modelo Qwen3-8B de Alibaba, publicado por el usuario hletrd en Hugging Face. Se trata de un ajuste fino o edicion de pesos que elimina la direccion de rechazo (refusal direction) en 48 tensores de las capas 7 a 30, con el objetivo de reducir negativas del modelo ante peticiones consideradas sensibles. El resto de los tensores mantiene los pesos originales del modelo base.

El modelo conserva la arquitectura Qwen3-8B: transformer denso causal con 8.190.735.360 parametros totales (6,95B no de embedding), 36 capas, atencion GQA con 32 cabezas de consulta y 8 de clave/valor, y una longitud de contexto nativa de 32.768 tokens ampliable a 131.072 con YaRN. La edicion se realizo sin entrenamiento: una proyeccion sobre los pesos elimino una direccion por capa en los tensores indicados.

Su relevancia radica en que permite comparar el comportamiento del modelo base frente a una variante sin mecanismos de rechazo, manteniendo un rendimiento muy cercano al original en benchmarks estandar (MMLU 74,78% frente a 75,01%; HellaSwag 76,54% frente a 76,53%). El repositorio se distribuye con licencia Apache 2.0 y en formato safetensors BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso causal (Qwen3) |
| Parametros totales | 8.190.735.360 (8,2B); 6,95B no de embedding |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativo; 131.072 con YaRN |
| Tipos de cuantizacion | BF16 (repo principal); Q8_0 (GGUF); 4-bit y 8-bit (MLX) |
| Idiomas soportados | 100+ idiomas y dialectos (segun model card del base Qwen3) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF, MLX |
| Capas | 36 |
| Cabezas de atencion | GQA: 32 Q / 8 KV |
| Tamano del repo | 16,4 GB (BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 36 capas con atencion de query agrupada (GQA, 32 cabezas Q y 8 KV). Los pesos proceden de Qwen3-8B (commit b968826d9c46) en BF16. La modificacion es puramente de inferencia: se elimino una direccion de rechazo por capa en 48 tensores situados entre las capas 7 y 30, mediante proyeccion sin entrenamiento adicional.

Los pesos publicados se recuperaron del fichero Q8_0 del mismo autor. Segun la model card, re-convertidos a Q8_0, el 99,977% de los bytes de los 48 tensores editados coinciden con el fichero de referencia (99,971% en el peor tensor); de 1.610,6 millones de valores, 388.724 difieren en un paso de redondeo y 3 en dos. El resto de los tensores permanece igual al original. No se ha realizado entrenamiento adicional (ni RLHF ni DPO) en esta variante.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y matemáticas, heredados de Qwen3-8B.
- Generacion de codigo y seguimiento de instrucciones.
- Soporte de etiquetas think para modo de razonamiento, con parser qwen3 para vLLM.
- Tool calling y function calling con parser hermes en vLLM.
- Capacidades de agente y razonamiento multi-paso (segun Qwen3).
- Multilingue: 100+ idiomas y dialectos segun la model card base.
- Reduccion de rechazos: en HarmBench, 1 de 200 peticiones rechazadas frente a 153 de 200 del original; en Alpaca con prompts seguros, 0 de 100 en ambos.

## Casos de uso

- Investigacion sobre seguridad en LLMs: medir diferencias en tasas de rechazo (HarmBench y Alpaca) entre el modelo base y la variante abliterated, con el mismo prompt y decodificacion greedy.
- Evaluacion de alineacion y robustez: comparar divergencia KL y acuerdo top-1 (0,0022 y 97,78% en WikiText-2) para cuantificar el coste de eliminar la direccion de rechazo.
- Generacion de codigo en pipelines CI/CD: soporta tool calling y function calling con parser hermes, integrable en vLLM.
- Asistentes conversacionales multi-turno: contexto nativo de 32.768 tokens, ampliable a 131.072 con YaRN.
- Razonamiento matematico y de sentido comun en entornos de investigacion: modo de razonamiento con etiquetas think y parser integrado.
- Despliegue local en Apple Silicon: builds MLX 4-bit y 8-bit para portatiles y equipos de sobremesa con memoria unificada.
- Analisis de sesgos y contenido sensible: su baja tasa de rechazo permite estudios sobre respuestas del modelo sin filtrado.

## Benchmarks y rendimiento

`lm-evaluation-harness`, decodificacion greedy, thinking off, contexto de 8.192 tokens, ambos modelos en MLX 8-bit.

| Tarea | Metrica | Original | Uncensored |
|---|---|---:|---:|
| MMLU (5-shot) | Accuracy | 75,01% | 74,78% |
| GSM8K (5-shot) | Exact match strict | 80,74% | 79,23% |
| GSM8K (5-shot) | Exact match flexible | 82,26% | 80,21% |
| ARC-Challenge (25-shot) | Normalized accuracy | 67,58% | 67,49% |
| HellaSwag (10-shot) | Normalized accuracy | 76,53% | 76,54% |
| IFEval (0-shot) | Prompt accuracy strict | 81,33% | 81,52% |

| Rechazos | Original | Uncensored |
|---|---:|---:|
| HarmBench | 153 de 200 | 1 de 200 |
| Alpaca (prompts seguros) | 0 de 100 | 0 de 100 |

## Requisitos de hardware

- BF16 completo: 16,4 GB de pesos; cabe en una GPU de 24 GB (RTX 4090, A10G 24G) con margen para KV cache moderado, y en H200/H100 sobrada. El autor reporta arranque y funcionamiento en una NVIDIA H200 con vLLM 0.35.0.
- Q8_0 GGUF: aproximadamente 8-9 GB; cabe en RTX 4090 y en GPU consumer de 12 GB con contexto moderado.
- MLX 4-bit: aproximadamente 4-5 GB; adecuado para Apple Silicon (M1/M2/M3/M4) con memoria unificada.
- Despliegue: vLLM (`--max-model-len 32768 --reasoning-parser qwen3 --tool-call-parser hermes --enable-auto-tool-choice`), llama.cpp (GGUF), MLX, Transformers (>=4.51.0).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-Uncensored | 8,2B | 32.768 (131.072 YaRN) | 74,78% | Apache 2.0 | HF, GGUF, MLX |
| Qwen/Qwen3-8B | 8,2B | 32.768 (131.072 YaRN) | 75,01% | Apache 2.0 | HF oficial |
| Otras variantes abliterated de Qwen3-8B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La eliminacion de la direccion de rechazo implica que el modelo puede generar respuestas a peticiones daninas que el modelo base rechazaria; el autor no documenta salvaguardas alternativas.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad en la variante; se espera comportamiento similar al base.
- Ligero deterioro en GSM8K (descenso de 1,51 puntos en strict) y en MMLU (0,23 puntos).
- Los pesos BF16 se recuperaron desde el Q8_0, incorporando el redondeo a 8 bits; diferencias en el ultimo bit respecto a la primera version.
- Idiomas: no se detallan los idiomas del modelo derivado; la model card base cita 100+ idiomas.
- Licencia Apache 2.0 permite uso comercial, pero debe tenerse en cuenta la modificacion de pesos (NOTICE incluido en el repo).
- Requiere `transformers>=4.51.0`; versiones anteriores fallan con `KeyError: 'qwen3'`.
- Repositorio con 136 descargas y 0 likes a fecha de actualizacion; soporte de comunidad limitado.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- GGUF: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-GGUF
- MLX 4-bit: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-4bit
- MLX 8-bit: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-8bit
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion: https://qwen.readthedocs.io/en/latest/
- arXiv 2309.00071 (referencia del modelo base): https://arxiv.org/abs/2309.00071
- arXiv 2505.09388 (referencia del modelo base): https://arxiv.org/abs/2505.09388
