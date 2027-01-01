# hypermnesic/Qwen2.5-1.5B-TS2

## Resumen
Qwen2.5-1.5B-TS2 es un punto de control derivado de Qwen/Qwen2.5-1.5B publicado por hypermnesic, en el que se ha aplicado una poda estructural de anchura en las capas MLP mediante el metodo Toposynthesis (TS²). El resultado es un modelo de 1.196.897.792 parametros fisicos, menor que el base, guardado como safetensors independiente y compatible con cuantizacion posterior (INT8, INT4, GGUF).

La propuesta es reducir huella en memoria y VRAM antes de cuantizar, manteniendo el mismo formato de ejecucion que el modelo original (transformers, text-generation-inference). En la validacion del autor, la perdida NLL en un conjunto retenido empeora de 3.0790 (referencia completa) a 3.7671, frente a 11.2635 de una poda por magnitud equivalente. En tareas de razonamiento zero-shot (arc_challenge, hellaswag, winogrande, n=200), el rendimiento cae de forma apreciable respecto al base.

El modelo se actualizo el 31 de diciembre de 2026 y acumula 280 descargas en el Hub. La model card lo posiciona como pieza de un stack local junto a RAG y QLoRA, sin datos publicados sobre datos de entrenamiento adicionales ni sobre el proceso de compresion mas alla de la poda.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (base Qwen/Qwen2.5-1.5B) con poda estructural de anchura en MLP: 6.272 de 8.960 unidades MLP por capa (30 % eliminado), 28 capas |
| Parametros totales | 1.196.897.792 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Soporta cuantizacion posterior: INT8, INT4 y GGUF (segun la model card) |
| Idiomas soportados | Frances e ingles (tags de idioma: fr, en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano de repo 2,4 GB; export de 2.293,8 MB) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen2.5-1.5B, un transformer denso, y aplica Toposynthesis (TS²), descrito por el autor como un metodo de poda estructural guiada por uso con compactacion fisica directa de los tensores MLP. Se eliminan 30 % de las unidades MLP (6.272 de 8.960 por capa en las 28 capas), sin mascara dispersa en inferencia, de modo que el despliegue trabaja sobre tensores ya reducidos y puede combinarse con cuantizacion post-hoc.

No hay informacion sobre datos de entrenamiento adicionales, numero de tokens, composicion del dataset ni fases de RLHF/DPO; el checkpoint se deriva del modelo base con pesos modificados. La model card no documenta innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades
- Generacion de texto conversacional y completado de prompts, heredado de Qwen2.5-1.5B.
- Razonamiento zero-shot basico, con resultados publicados en arc_challenge, hellaswag y winogrande.
- Multilinguismo limitado segun la model card: frances e ingles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes, modo thinking, vision ni audio.
- Compatible con pipelines de text-generation en transformers y con text-generation-inference segun los tags del Hub.
- Base para cuantizacion posterior (INT8/INT4/GGUF) y combinacion con RAG o QLoRA segun la model card.

## Casos de uso
- Prototipado de asistentes conversacionales locales en frances e ingles: el checkpoint cabe en GPUs de consumo con BF16 (~2,3 GB de pico) y evita la dependencia de API, por lo que sirve para iterar sobre prompts en un equipo de escritorio.
- Flujos con disponibilidad de memoria muy ajustada: la eliminacion fisica del 30 % de las unidades MLP reduce el tamano del checkpoint a 2.293,8 MB, lo que ayuda en portatiles sin GPU dedicada o en GPUs de 4-8 GB junto con cuantizacion INT4/GGUF.
- Pieza de referencia para evaluar tecnicas de poda estructural: los numeros publicados de NLL (3.7671 frente a 3.0790 del base y 11.2635 de la poda por magnitud) permiten reproducir la comparacion en conjuntos propios.
- Base para fine-tuning QLoRA en contextos low-resource: al partir de un checkpoint mas pequeno que el 1.5B original, el coste de memoria de adaptadores y activaciones baja, segun el flujo que el propio autor situa junto a RAG y QLoRA.
- Generacion de borradores desatendida en batch: con 36,61 tok/s de decode en RTX 5080 en BF16, puede servir para tareas de generacion masiva de texto breve donde la calidad del base no sea critica.
- Evaluacion comparativa de riveras de cuantizacion: el autor indica que es combinable con INT8/INT4/GGUF, por lo que es util como modelo control para medir perdida de calidad al cuantizar tras una poda estructural.

## Benchmarks y rendimiento
Evaluacion zero-shot con lm-eval (limit=200 por tarea, seed=0, use_kernels=False, batch_size=16, BF16, sin post-tuning):

| Tarea (0-shot, n=200) | Metrica | Qwen/Qwen2.5-1.5B | Qwen2.5-1.5B-TS2 |
|---|---|---:|---:|
| arc_challenge | acc_norm | 0,430 (±0,0351) | 0,315 (±0,0329) |
| hellaswag | acc_norm | 0,625 (±0,0343) | 0,485 (±0,0354) |
| winogrande | acc | 0,650 (±0,0338) | 0,555 (±0,0352) |

Perdida de validacion con el mismo presupuesto (30 % de unidades MLP eliminadas, conjunto retenido):

| Variante | NLL de referencia completa | NLL de poda por magnitud | NLL de TS² | Tamano exportado | Pico VRAM reservada |
|---|---:|---:|---:|---:|---:|
| Qwen2.5-1.5B-TS2 | 3,0790 | 11,2635 | 3,7671 | 2.293,8 MB | 2,30 GB |

Throughput publicado en `hypermnesic/Qwen2.5-1.5B-TS2` (NVIDIA GeForce RTX 5080, 16 GB VRAM, transformers 5.27.1, use_kernels=False, prompt de 512 tokens, 128 tokens generados, greedy do_sample=False, mediana de 3 pasadas tras warmup):

| Prefill (tok/s) | Decode (tok/s) | Pico VRAM (GiB) |
|---:|---:|---:|
| 17.415,08 | 36,61 | 2,44 |

## Requisitos de hardware
- VRAM estimada en BF16: pico de 2,30 GB reservada segun el autor en 512 tokens de prompt + 128 generados; pico medido de 2,44 GiB en RTX 5080.
- Tamano en disco: 2.293,8 MB el export safetensors (repo de 2,4 GB).
- GPU recomendadas segun los datos aportados: NVIDIA GeForce RTX 5080 (16 GB) para el rendimiento publicado; el modelo cabe en cualquier GPU consumer con 4 GB o mas en BF16.
- Con cuantizacion INT8/INT4/GGUF cabria en GPUs de 2-4 GB y en CPU, aunque no hay cifras publicadas de VRAM ni latencia para esas variantes.
- Opciones de despliegue: transformers (text-generation) y text-generation-inference, segun los tags del Hub; no hay guia publicada para vLLM, llama.cpp ni Ollama, aunque la model card menciona compatibilidad GGUF.
- Latencia y throughput conocidos: 17.415,08 tok/s de prefill y 36,61 tok/s de decode en el entorno citado.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Notas de comparacion |
|---|---:|---|---|---|
| Qwen2.5-1.5B-TS2 (este) | 1.196.897.792 | No disponible | Apache-2.0 | Poda estructural del 30 % en MLP; NLL 3,7671; arc_challenge 0,315; hellaswag 0,485; winogrande 0,555 |
| Qwen/Qwen2.5-1.5B | No disponible en la informacion | No disponible | Apache-2.0 | Referencia completa: NLL 3,0790; arc_challenge 0,430; hellaswag 0,625; winogrande 0,650 |
| Poda por magnitud del mismo base | Mismo presupuesto (30 % MLP) | No disponible | Apache-2.0 | NLL 11,2635; sin metricas de razonamiento publicadas |

## Limitaciones y advertencias
- La calidad cae de forma notable respecto al base: -0,115 en arc_challenge, -0,140 en hellaswag y -0,095 en winogrande; en validacion, la NLL sube de 3,0790 a 3,7671.
- Los benchmarks publicados usan subconjuntos de 200 elementos con intervalos de confianza de ±0,03 a ±0,035, por lo que hay incertidumbre apreciable en las cifras.
- Riesgo de alucinacion no evaluado en la informacion disponible; la degradacion de razonamiento aumenta el riesgo en tareas de pregunta-respuesta factual.
- Idiomas limitados a frances e ingles segun los tags; el resto de idiomas del base no esta garantizado.
- Longitud de contexto no confirmada en la ficha; debe consultarse el tokenizador y la configuracion del checkpoint.
- La poda se aplica solo a capas MLP: las cabezas de atencion y embeddings no se compactan.
- No hay documentacion sobre el origen de los datos usados para guiar la poda (poda guiada por uso), lo que dificulta auditar sesgos introducidos por ese conjunto.
- Licencia Apache-2.0 heredada de Qwen2.5-1.5B: permite uso comercial, pero las evaluaciones tipo lm-eval del autor se declaran para evaluacion tecnica; no hay evaluaciones de seguridad ni de sesgos publicadas.
- No se dispone de datos de rendimiento fuera de BF16 en RTX 5080; las cifras de prefill y decode no son extrapolables a otros hardwares.
- La model card senala que extender el metodo a otras arquitecturas es trabajo interno en curso; no hay garantia de replicabilidad fuera de Qwen2.5-1.5B.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hypermnesic/Qwen2.5-1.5B-TS2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Web del autor: https://hypermnesic.ai
