# CosmicBee/Qwen4-35B-A3B-MunchMunch-EXL3

## Resumen

Qwen4-35B-A3B-MunchMunch-EXL3 es una cuantizacion EXL3 (ExLlamaV3) a 2,50 bits por peso del modelo Qwen4-35B-A3B, publicada por el usuario CosmicBee. Se trata de un checkpoint derivado, no de un modelo entrenado desde cero: su interes reside en que comprime un modelo MoE de gran tamano hasta unos 10,59 GB de VRAM en inferencia, lo que permite ejecutarlo en GPUs de consumo de 12-16 GB con margen para la cache KV. La cuantizacion es de tipo "stock", es decir, sin modulos de runtime personalizados ni claves no estandar (non_stock_key_count = 0), por lo que funciona con ExLlamaV3 sin modificaciones.

La modificacion principal respecto al modelo base es la eliminacion de la tabla de embeddings por capa (PLE, Per-Layer Embedding) de la capa 2, configurada con ple_layer_ids = []. Segun el autor, esto reduce el peso en disco a 13,2 GB y el consumo en VRAM a aproximadamente 10,59 GB, unas 6,6 veces menos que el checkpoint BF16 con PLE activado (~70 GB). El modelo base Qwen4-35B-A3B es un transformer de tipo MoE (mezcla de expertos) de la familia Qwen4, con licencia Apache 2.0.

La relevancia de esta ficha es practica: demuestra que un MoE de 35B parametros totales puede desplegarse en hardware de consumo con una perdida de calidad medida muy contenida en tareas de matematicas e instrucciones, e incluso una mejora aparente en algunos benchmarks respecto al BF16 de referencia. No obstante, los datos de evaluacion son los que reporta el autor y deben tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), familia Qwen4; cuantizado en formato EXL3 (ExLlamaV3) |
| Parametros totales | 7.046.921.856 (segun safetensors del checkpoint cuantizado); el modelo base se denomina 35B-A3B |
| Parametros activos | no disponible (el modelo base indica A3B, pero no se detalla el reparto por experto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,50 bpw (2,611 bpw en capas decodificadoras, 6,008 bpw en LM head) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3 de ExLlamaV3) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion, no un entrenamiento. La arquitectura subyacente es la del modelo base Qwen4-35B-A3B, un transformer con capas de mezcla de expertos (MoE) de la familia Qwen4. La cuantizacion EXL3 aplica cuantizacion por bloques con escalas y correcciones, alcanzando 2,611 bits por peso en las capas decodificadoras y 6,008 bits por peso en la cabeza de lenguaje (LM head), lo que resulta en un fichero de 13,2 GB en disco. La innovacion tecnica destacable es la eliminacion de la tabla PLE de la capa 2 (ple_layer_ids = []), que reduce drasticamente el peso sin requerir modulos de runtime adicionales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO, ya que la model card del checkpoint cuantizado no los detalla. La evaluacion reportada por el autor se realizo sobre el checkpoint post-cuantizacion, con muestreo, limites de tokens y evaluadores identicos a los del BF16 con PLE activado, lo que permite una comparacion directa pero limitada a los benchmarks listados.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Razonamiento matematico: resultados reportados en GSM8K y MATH-500 en modo sin thinking.
- Generacion de codigo: evaluado en LiveCodeBench v6 en modo thinking con limite de 65.536 tokens.
- Seguimiento de instrucciones: evaluado en IFBench en modo thinking con limite de 8.192 tokens.
- Modo thinking (etiquetas think) soportado, segun los benchmarks que distinguen modos con y sin thinking.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de consumo: con 10,59 GB de VRAM en inferencia, el modelo cabe en tarjetas de 12-16 GB (por ejemplo, RTX 4070 Ti, RTX 4080, RTX 4090) dejando espacio para cache KV, lo que permite ejecutar un MoE de gran tamano en estaciones de trabajo modestas.
- Asistente de razonamiento matematico local: los resultados en GSM8K (95,50%) y MATH-500 (64,00%) en modo sin thinking lo hacen adecuado para resolver problemas aritmeticos y algebraicos en entornos sin conexion o con requisitos de privacidad.
- Generacion de codigo en pipelines locales: el rendimiento en LiveCodeBench v6 (48,00% con limite de 65.536 tokens) permite integrarlo en flujos de autocompletado o revision de codigo en maquinas con una sola GPU.
- Prototipado de agentes con instrucciones complejas: IFBench mide el seguimiento de instrucciones con restricciones; el modelo puede usarse para validar prompts y cadenas de instrucciones antes de migrar a infraestructura mayor.
- Experimentacion con cuantizacion extrema: util para investigadores que quieran medir el impacto de 2,5 bpw frente a BF16 en tareas especificas, ya que el autor publica deltas medidos bajo el mismo harness.
- Evaluacion comparativa de checkpoints: al ser 100% compatible con ExLlamaV3 sin claves no estandar, sirve como referencia reproducible en estudios de compresion de modelos MoE.
- Servicio de inferencia de baja latencia en una sola GPU: con 120,7 tok/s en decodificacion (B=1) en RTX 4090, es viable para aplicaciones interactivas de chat o generacion en tiempo real.

## Benchmarks y rendimiento

Datos reportados por el autor, medidos sobre el checkpoint EXL3 de 2,5 bpw frente al BF16 con PLE activado, con el mismo muestreo, limites y evaluadores:

| Benchmark | Modo / limite | BF16 original (PLE-ON, ~70 GB) | EXL3 2,5 bpw (10,59 GB VRAM) | Delta |
|---|---|---:|---:|---|
| GSM8K (n=200) | Greedy, sin thinking | 95,00% | 95,50% (191/200) | +0,50% |
| MATH-500 (n=100) | Greedy, sin thinking | 58,00% | 64,00% (64/100) | +6,00% |
| IFBench (n=300) | Thinking, limite 8.192 tok | 44,33% (133/300, 90 cortados) | 46,67% (140/300, 10 cortados) | +2,34% (9x menos cortes) |
| LiveCodeBench v6 (n=175) | Thinking, limite 65.536 tok | no disponible | 48,00% (84/175) | from_2025_02 (131): 46,56% (61/131); 18 cortados / 0 fallos |

Notas de rendimiento: 2,611 bpw en capas decodificadoras y 6,008 bpw en LM head; 13,2 GB en disco; 10,59 GB de VRAM en runtime; 120,7 tok/s en decodificacion con B=1 en RTX 4090 usando ExLlamaV3 estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: 10,59 GB en runtime con ExLlamaV3 (13,2 GB en disco).
- GPU recomendadas: RTX 4090 para el rendimiento reportado (120,7 tok/s en B=1); cualquier GPU con 12-16 GB de VRAM puede alojar el modelo con cache KV.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas (RTX 4070 Ti, RTX 4080, RTX 4090) y en GPUs de 16 GB con mayor margen para contexto.
- Opciones de despliegue: ExLlamaV3 (libreria nativa del formato); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que el formato es EXL3 y no GGUF.
- Latencia y throughput: 120,7 tok/s en decodificacion con lote 1 en RTX 4090; no se reportan datos de prefill ni de lotes mayores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MunchMunch-EXL3 | 7.046.921.856 en safetensors (base 35B-A3B) | no disponible | EXL3 2,50 bpw | Apache 2.0 | Hugging Face (2 descargas) |
| Qwen4-35B-A3B (BF16, PLE-ON) | 35B-A3B | no disponible | BF16 (~70 GB) | Apache 2.0 | Hugging Face (modelo base) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma familia o tamano en la documentacion proporcionada; la unica comparacion directa es con el checkpoint BF16 del que deriva.

## Limitaciones y advertencias

- Los benchmarks son reportados por el autor del checkpoint, no verificados de forma independiente; los deltas positivos frente a BF16 (por ejemplo, +6,00% en MATH-500) deben interpretarse con cautela y no como una mejora garantizada.
- La eliminacion de la tabla PLE de la capa 2 (ple_layer_ids = []) modifica el modelo respecto al base; no se documenta el impacto de esta eliminacion en tareas fuera de los benchmarks evaluados.
- El checkpoint tiene muy poca traccion: 2 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma del modelo base en la documentacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen4-35B-A3B.
- El formato EXL3 solo es compatible con ExLlamaV3; no se puede usar directamente en vLLM, llama.cpp, Ollama o TGI sin conversion.
- La cuantizacion a 2,5 bpw es agresiva; aunque los benchmarks reportados no muestran degradacion, el comportamiento en tareas de razonamiento largo o contextos extensos puede diferir del BF16.
- No se dispone de datos sobre longitud de contexto soportada, lo que limita la planificacion de despliegues con ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/CosmicBee/Qwen4-35B-A3B-MunchMunch-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
