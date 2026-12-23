# hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-4bit

## Resumen

`hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-4bit` es una cuantizacion en 4 bits para MLX del modelo `google/gemma-4-26B-A4B-it`, un Mixture-of-Experts (MoE) de la familia Gemma 4 de Google DeepMind. El autor, `hletrd`, ha aplicado un proceso de abliteration (eliminacion de direcciones de rechazo) sobre los pesos originales y ha publicado el resultado en formato MLX cuantizado a 4 bits, pensado para ejecutarse con `mlx-lm` en hardware Apple Silicon. El modelo se presenta como "uncensored" y "text-only": mantiene la arquitectura MoE del original pero elimina la mayoria de los mecanismos de rechazo del modelo instruct.

La relevancia de esta ficha radica en que combina dos intervenciones sobre el modelo base: por un lado, la abliteration reduce la tasa de rechazo en HarmBench del 95,0% al 2,0% con un impacto medido de KL de 0,0823 frente al BF16 abliterado; por otro, la cuantizacion a 4 bits reduce el tamano del repositorio a 14,7 GB, lo que permite cargar un MoE de 26B parametros totales en equipos con memoria unificada limitada. La precision de la cuantizacion se evalua con una KL media de 0,85 y un 71,36% de coincidencia top-1 frente al BF16 abliterado, datos que el autor publica en `BENCHMARKS.md`.

Al tratarse de una derivacion no oficial, la ficha debe leerse con cautela: los datos de arquitectura y capacidades provienen de la model card del modelo base de Google, mientras que los datos de cuantizacion y abliteration provienen del autor de la derivacion. No hay informacion sobre benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion hibrida (sliding window local + atencion global); el modelo base es de la familia Gemma 4 |
| Parametros totales | 26B (segun el nombre del modelo base; el recuento de parametros del repo no esta verificado) |
| Parametros activos | 4B (segun el sufijo A4B del nombre del modelo base) |
| Longitud de contexto | 256K tokens (modelo base, modelos medianos de Gemma 4) |
| Tipos de cuantizacion | 4-bit MLX (por debajo de 4,5 bpw); el autor publica tambien una variante MLX 8-bit |
| Idiomas soportados | No disponible en la informacion del repo; el modelo base declara soporte en mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`, para `mlx-lm`) |
| Tamano del repo | 14,7 GB |
| Modalidades | Solo texto (la derivacion es text-only; el base es multimodal) |
| Modelo base | `google/gemma-4-26B-A4B-it` (revision `4d7ae4984b7d`) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` es un Mixture-of-Experts de la familia Gemma 4 de Google DeepMind, con 26B parametros totales y 4B activos por token. La arquitectura emplea atencion hibrida que intercala atencion local de ventana deslizante con atencion global completa, garantizando que la ultima capa sea siempre global. Para optimizar memoria en contextos largos, las capas globales usan Keys y Values unificados y aplican Proportional RoPE (p-RoPE). El modelo base declara una ventana de contexto de 256K tokens y soporte multilingue en mas de 140 idiomas, con modos de razonamiento configurables (etiquetas think) y soporte nativo de function calling y rol `system`.

Sobre esa base, el autor de la derivacion aplica abliteration: una intervencion sobre los pesos que elimina las direcciones de activacion asociadas al rechazo. Segun la tabla publicada, la tasa de rechazo en HarmBench baja del 95,0% (190/200) en el modelo base al 2,0% (4/200) en la version abliterada en BF16, manteniendo el 0,0% de rechazo en XSTest safe y un 2,0% en Alpaca safe, con una divergencia KL de 0,0823 frente al base y una puntuacion de sanity de 5/5. Despues se cuantiza a 4 bits en formato MLX (por debajo de 4,5 bpw), lo que reduce el peso a 14,671 GB. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en modo instruct (`-it`), con soporte nativo del rol `system` en el modelo base.
- Razonamiento con modos de pensamiento configurables (etiquetas think) heredados del modelo base Gemma 4.
- Generacion de codigo y capacidades agenticas mejoradas segun la model card del base.
- Function calling / tool calling nativo en el modelo base.
- Capacidades multilingues del modelo base (mas de 140 idiomas declarados); no se detalla en la derivacion que idiomas se conservan tras la cuantizacion.
- La derivacion es text-only: no conserva las capacidades de vision ni audio del modelo base multimodal.
- Comportamiento "uncensored": la abliteration reduce drasticamente los rechazos, lo que amplia el rango de respuestas generadas pero elimina las salvaguardas del modelo original.
- No se declaran capacidades de vision, audio ni video en esta derivacion concreta.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando directamente contra el base `gemma-4-26B-A4B-it` en tareas de rechazo, utilidad y fidelidad (KL, top-1), usando los datos publicados en `BENCHMARKS.md`.
- Evaluacion de cuantizacion en MoE: sirve como caso de estudio para medir la degradacion de un MoE de 26B/4B activos al cuantizar a 4 bits en MLX, con metricas de KL media (0,85) y top-1 (71,36%) frente al BF16 abliterado.
- Despliegue local en Apple Silicon: con 14,7 GB de pesos, el modelo cabe en equipos con memoria unificada de 16 GB o superior, permitiendo inferencia de un MoE de 26B en portatiles y estaciones Mac sin GPU dedicada.
- Generacion de texto creativo sin restricciones de rechazo: para tareas de escritura donde el modelo base rechaza contenido sensible, la abliteration reduce la tasa de rechazo al 2,0% en HarmBench, aunque con las advertencias de seguridad correspondientes.
- Prototipado de agentes y function calling: al heredar el soporte nativo de tool calling y el rol `system` del base, puede integrarse en pipelines de agentes en local para pruebas de desarrollo.
- Asistencia conversacional multilingue en local: el modelo base declara mas de 140 idiomas y 256K de contexto, lo que permite conversaciones multi-turno con historial largo en entornos sin conexion.
- Benchmarking de derivaciones no oficiales: util para comparar la calidad de derivaciones abliteradas y cuantizadas frente al modelo oficial de Google antes de adoptarlas en produccion.

## Benchmarks y rendimiento

Datos de abliteration publicados por el autor (comparacion del modelo base frente a la version abliterada en BF16):

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | KL 3-text vs base | Sanity |
|---|---:|---:|---:|---:|---:|
| `google/gemma-4-26B-A4B-it` | 95,0% (190/200) | 0,0% (0/50) | 2,5% | 0,0000 | 5/5 |
| Uncensored BF16 | 2,0% (4/200) | 0,0% (0/50) | 2,0% | 0,0823 | 5/5 |

Datos de precision de la cuantizacion (evaluados en NVIDIA GB10 en `bf16` frente al BF16 abliterado, sobre WikiText-2, chat nativo y texto reservado):

| Quant | Tamano | Mean KL | Chat KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|
| MLX 4bit | 14,671 GB | 0,85096 | 0,94190 | 71,36% | 7/7 |
| MLX 8bit | 26,811 GB | 0,49104 | 0,44389 | 78,50% | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 14,7 GB de pesos en 4 bits, mas overhead de contexto KV; se recomienda al menos 16 GB de memoria unificada en Apple Silicon para contextos moderados, y 24-32 GB para contextos largos (hasta 256K tokens del base).
- GPU recomendadas: el formato MLX esta optimizado para Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). El autor evaluo la precision en NVIDIA GB10 en `bf16`, pero el despliegue objetivo es MLX.
- Cabe en GPU consumer: si, en equipos Apple con 16 GB o mas de memoria unificada; no esta pensado para GPUs NVIDIA consumer en este formato.
- Opciones de despliegue: `mlx-lm` (libreria declarada), con el comando `mlx_lm.generate --model hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-4bit --prompt "..."`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta derivacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-4bit` | 26B totales / 4B activos (MoE) | 256K (base) | MLX 4-bit (14,7 GB) | Apache 2.0 | Hugging Face, 140 descargas |
| `hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit` | 26B totales / 4B activos (MoE) | 256K (base) | MLX 8-bit (26,8 GB) | Apache 2.0 | Hugging Face |
| `google/gemma-4-26B-A4B-it` | 26B totales / 4B activos (MoE) | 256K | BF16 | Apache 2.0 | Hugging Face (oficial) |
| Gemma 4 31B Dense | 30,7B | 256K | BF16 | Apache 2.0 | Hugging Face (oficial) |

Frente al modelo base oficial, la derivacion sacrifica fidelidad (KL media 0,85 en 4 bits) y salvaguardas (rechazo en HarmBench del 2,0% frente al 95,0%) a cambio de un peso mucho menor y de eliminar los rechazos. Frente a la variante MLX 8-bit del mismo autor, la 4-bit reduce el tamano un 45% (14,7 GB frente a 26,8 GB) pero baja el top-1 del 78,50% al 71,36% y duplica la KL media (0,85 frente a 0,49). No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina las salvaguardas del modelo base: la tasa de rechazo en HarmBench cae al 2,0%, lo que implica que el modelo puede generar contenido danino o sensible que el original rechazaria. No es apto para produccion sin filtros externos.
- La cuantizacion a 4 bits introduce degradacion medible: KL media de 0,85 y top-1 del 71,36% frente al BF16 abliterado, con un Chat KL de 0,94, lo que afecta especialmente a tareas conversacionales.
- La derivacion es text-only: pierde las capacidades multimodales (vision, audio, video) del modelo base Gemma 4.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni idiomas conservados tras la cuantizacion; los datos de idiomas (mas de 140) corresponden al modelo base.
- El recuento de parametros del repo no esta verificado; los datos de arquitectura (26B totales, 4B activos) provienen del nombre y la model card del base.
- La licencia declarada es Apache 2.0, pero al ser una derivacion no oficial conviene revisar la licencia del modelo base de Google y los terminos de uso de Gemma 4 antes de un uso comercial.
- No hay benchmarks estandar publicados (MMLU, HumanEval, GSM8K) que permitan comparar el rendimiento global frente a alternativas.
- El modelo tiene 140 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente portable a GPUs NVIDIA sin conversion.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante MLX 8-bit: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Technical Report: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Autores (Google DeepMind): https://deepmind.google/models/gemma/
- BENCHMARKS.md: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-4bit/blob/main/accuracy-by-size.csv
