# murphy01242/Qwen4-35B-A3B-EXL3-4.5bpw-YAQA-ng6

## Resumen

Qwen4-35B-A3B-EXL3-4.5bpw-YAQA-ng6 es una cuantizacion EXL3 de 4,54 bits por peso del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario murphy01242. El modelo base es un transformer MoE hibrido con vision, orientado a generacion imagen-texto, conversacion y razonamiento, con una ventana de contexto de hasta 1.000.000 de tokens. Esta version comprime el checkpoint original para que quepa en una unica GPU con alrededor de 31 GiB de VRAM manteniendo contexto completo, lo que la hace relevante para despliegues locales de asistentes agenticos y voz en tiempo real.

La cuantizacion combina una calibracion Fisher bilateral (YAQA) sobre 300 filas de 2048 tokens en ingles, chino, codigo, matematicas y tool use, con una asignacion de precision por capas: expertos MoE enrutados a 4 y 5 bits, tronco denso a 6 bits, `lm_head` y encoder de vision a 8 bits, y una capa MTP nativa a 6 bits. Ademas incorpora una tabla de embeddings N-gram de 6 bits (`ng6`) que se lee desde disco sin ocupar VRAM.

El resultado declarado por el autor es un TTFT en caliente de 98,8 a 126,6 ms, un decode de 52,87 tok/s en baseline y 57,98 tok/s con MTP, y un rendimiento estable hasta 1M de tokens con 31,35 GiB de VRAM en una NVIDIA GB10. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion GatedDeltaNet + Qwen Sparse Attention (QSA), encoder de vision ViT y capa MTP nativa |
| Parametros totales | 11.446.263.424 (pesos del checkpoint cuantizado); el modelo base se denomina 35B-A3B |
| Parametros activos | 3B aproximados segun la nomenclatura A3B del modelo base (no confirmado en la informacion disponible) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | EXL3 pure-integer 4,54 bpw (expertos MoE a 4 y 5 bpw, tronco denso a 6 bpw, `lm_head` a 8 bpw, vision a 8 bpw, MTP a 6 bpw, tabla N-gram a 6 bits) |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida que combina capas de atencion lineal GatedDeltaNet con Qwen Sparse Attention (QSA), lo que permite escalar el contexto hasta 1M de tokens manteniendo un coste de memoria de KV practicamente plano. Incluye un encoder de vision de 27 bloques ViT para entrada imagen-texto y una capa de decodificacion especulativa MTP (multi-token prediction) integrada en el propio checkpoint. El checkpoint cuantizado conserva 40 capas con 21 capas de expertos enrutados a 4 bpw y 19 capas sensibles a 5 bpw, mientras que el tronco denso (`linear_attn`, `self_attn`, `shared_expert`) se mantiene a 6 bpw.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO, ya que la model card del autor solo describe el proceso de cuantizacion. La innovacion tecnica destacable es la calibracion Fisher bilateral (YAQA) sobre proyecciones densas con datos bilingues, que segun el autor mejora la perplejidad frente a una cuantizacion de 4,08 bpw (7,1597 frente a 7,1609 en WikiText-2, y 12,7077 frente a 12,7146 en chino held-out). La tabla N-gram de 6 bits se sirve desde disco mediante `trellis_disk`, eliminando su coste de VRAM.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con soporte multilingue adicional.
- Razonamiento multi-paso y modo de pensamiento (etiquetas think) segun las tareas `EN_Math_Th` y `CN_Think` reportadas.
- Generacion de codigo en Python y Rust, con tareas especificas medidas en los benchmarks del autor.
- Capacidades matematicas evaluadas en el conjunto de tareas de latencia.
- Vision multimodal: extraccion numerica exacta de graficos y entrada imagen-texto, con encoder ViT a 8 bpw.
- Tool calling y function calling, con tareas `EN_Tool` y `CN_Tool` medidas.
- Memoria de largo plazo mediante contexto de 1M de tokens, con recuperacion NIAH verificada de 16K a 1M.
- Decodificacion especulativa nativa mediante capa MTP a 6 bpw incluida en el checkpoint.
- Orientado a despliegue de baja latencia en una sola GPU.

## Casos de uso

- Asistente de voz en tiempo real: el TTFT en caliente de 98,8 a 126,6 ms permite alimentar un sistema TTS de baja latencia sin pausas conversacionales incomodas, que es el escenario para el que el autor diseno la cuantizacion.
- Agente local con memoria de largo plazo: la ventana de 1M tokens con VRAM plana de 31,35 GiB permite mantener historiales extensos de conversacion o documentos completos en una sola GPU sin reindexar.
- Generacion de codigo en produccion: las tareas `EN_Code_Py` y `EN_Code_Rs` muestran 60,05 y 56,07 tok/s con MTP, adecuado para autocompletado e integracion en pipelines de CI/CD con tool calling.
- Extraccion de datos de graficos e imagenes: el encoder de vision a 8 bpw logra extraccion numerica exacta en las cuatro pruebas de la model card, util para digitalizacion de informes y tablas.
- Atencion al cliente bilingue: el soporte de ingles y chino con calibracion bilingue y contexto largo permite gestionar conversaciones multi-turno con historial extenso.
- Razonamiento matematico asistido: el modo de pensamiento y las tasas de decode de 64,97 tok/s en `EN_Math_Th` lo hacen viable para tutoria o verificacion de calculos.
- Despliegue en estaciones de trabajo con una sola GPU: pensado para hardware tipo DGX Spark o GB10, permite ejecutar un modelo multimodal de 1M de contexto sin cluster.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de latencia y throughput del autor en una NVIDIA GB10 con contexto de 16K, cache K8V4 y temperatura 0,0. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Baseline | Con MTP 6 bpw |
|---|---:|---:|
| Decode medio (12 tareas) | 52,87 tok/s (18,9 ms/tok) | 57,98 tok/s (17,2 ms/tok) |
| Pico de decode | no disponible | 68,0 tok/s |
| TTFT en caliente | 98,8–126,6 ms | 165,6 ms de media |
| VRAM en decode | 19,77 GiB | 20,47 GiB |
| Perplejidad WikiText-2 | 7,1597 | no aplica |
| Perplejidad chino held-out | 12,7077 | no aplica |

| Contexto | VRAM total | Prefill | Decode | Latencia | NIAH |
|---|---:|---:|---:|---:|---|
| 16K | 31,35 GiB | 2.340,9 tok/s | 33,22 tok/s | 30,1 ms/tok | PASS |
| 128K | 31,35 GiB | 2.680,7 tok/s | 39,32 tok/s | 25,4 ms/tok | PASS |
| 512K | 31,35 GiB | 2.434,4 tok/s | 37,32 tok/s | 26,8 ms/tok | PASS |
| 1M | 31,35 GiB | 2.201,3 tok/s | 42,22 tok/s | 23,7 ms/tok | PASS (6/6) |

## Requisitos de hardware

- VRAM estimada: 19,77 GiB en decode baseline y 20,47 GiB con MTP a contexto corto; 31,35 GiB con contexto de 1M y cache K8V4.
- GPU recomendadas: NVIDIA GB10 (hardware de referencia del autor), DGX Spark; se requieren al menos 32 GiB de VRAM para contexto completo.
- No cabe en GPUs consumer de 24 GiB si se necesita el contexto de 1M; en contexto corto podria ajustarse a una RTX 4090 de 24 GiB, aunque no esta verificado en la informacion disponible.
- Opciones de despliegue: ExLlamaV3 (libreria nativa del checkpoint); no se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles.
- Latencia y throughput: TTFT de 98,8 a 126,6 ms en caliente, decode de 52,87 tok/s baseline y 57,98 tok/s con MTP; prefill de 2.201 a 2.746 tok/s segun contexto.
- La tabla N-gram `ng6` de 14,60 GiB se lee desde disco y no consume VRAM, pero requiere almacenamiento rapido local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-4.5bpw-YAQA-ng6 | 11,45B en checkpoint (base 35B-A3B) | 1M | Apache 2.0 | Cuantizacion EXL3 con MTP y vision a 8 bpw |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos aprox. | 1M | Apache 2.0 | Pesos sin cuantizar; mayor VRAM |
| Cuantizacion EXL3 4,08 bpw del mismo base | no disponible | 1M | Apache 2.0 | Referencia de perplejidad citada por el autor (7,1609 en WikiText-2) |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo cuantizado a 4,54 bpw: aunque el autor reporta perplejidad cercana a 4,08 bpw, existe perdida de fidelidad respecto al checkpoint original en tareas sensibles.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de factualidad en la informacion disponible.
- Idiomas principales limitados a ingles y chino; el soporte multilingue adicional no esta cuantificado.
- El rendimiento medido corresponde a una unica GPU GB10; el comportamiento en otras arquitecturas no esta verificado.
- La tabla N-gram de 14,60 GiB requiere almacenamiento local rapido; sin ella el rendimiento puede degradarse.
- Dependencia de ExLlamaV3: no es compatible directamente con otros runtimes sin conversion.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen4-35B-A3B.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente de las metricas declaradas.

## Enlaces

- Hugging Face: https://huggingface.co/murphy01242/Qwen4-35B-A3B-EXL3-4.5bpw-YAQA-ng6
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- TTS de referencia del autor: https://huggingface.co/murphy01242/Drama-3-EXL3-4.14bpw
