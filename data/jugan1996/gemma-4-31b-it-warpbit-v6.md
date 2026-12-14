# Jugan1996/Gemma-4-31B-it-WarpBit-v6

## Resumen

Gemma-4-31B-it-WarpBit-v6 es una cuantizacion extrema del modelo denso google/gemma-4-31B-it, publicada por el usuario Jugan1996 (Lishu-Technologies) en Hugging Face. Aplica la tecnica propietaria WarpBit v0.6, descrita como un esquema de cuantizacion "data-free" (sin datos de calibracion ni destilacion) a 2,50 bits por peso sobre las 60 capas del decodificador, reduciendo el peso en GPU de 58,3 GiB en BF16 a 9,63 GiB. El objetivo declarado es ejecutar un modelo de 31B parametros en una unica GPU de consumo de 12 GB (RTX 3060) sin offload.

El modelo resuelve el problema del coste de memoria para inferencia de modelos grandes en hardware modesto, empleando un pipeline dual de 256 estados (De Bruijn) mas un lm_head con cuantizacion H4-Chirp a 4,125 bits y un embed_tokens con zero-copy en RAM fijada. Segun la model card, requiere un runtime especifico (WarpBit con kernels CUDA propios) integrado en vLLM 0.34+ con torch.compile y CUDA Graphs.

La relevancia es alta para despliegue en el borde (edge) y entornos con GPUs consumer, aunque la licencia es AGPL 3.0 con opcion comercial y la model card esta mayoritariamente en ingles con datos de evaluacion en muestras muy pequenas (n=25 a n=50), lo que limita la fiabilidad estadistica de los resultados reportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma-4), 60 capas, hidden=5376, intermediate=21504 |
| Parametros totales | 31B (modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | WarpBit v0.6 256S Dual-Pipeline a 2,50 b/w (cuerpo) + H4-Chirp a 4,125 b/w (lm_head); embed_tokens en zero-copy pinned RAM |
| Idiomas soportados | en, zh |
| Licencia | gemma (model card cita AGPL 3.0 / comercial en el badge; tags de HF indican gemma) |
| Formato de pesos | safetensors (repo de 9,6 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 60 capas con dimension oculta de 5376 y capa intermedia de 21504, disenado de forma que cada proyeccion es multiplo exacto de 256, lo que facilita el esquema de cuantizacion por bloques de 256 estados. WarpBit v0.6 sustituye los pesos BF16 por una representacion de 2,50 bits por peso usando un pipeline dual de 256 estados derivado de secuencias De Bruijn, con un SQNR ponderado de 13,994 dB en el cuerpo y 19,918 dB en el lm_head. No se emplean datos de calibracion ni destilacion (zero-calibration, zero-distillation), y el lm_head se desvincula del embedding en tiempo de carga.

El runtime requiere kernels CUDA propios (csrc/f2_256s_dualpipe.cu) y una llave criptografica de 384 bytes (vault_key_384b.json) que bloquea los pesos. La model card menciona integracion con vLLM 0.34+, torch.compile con @torch.library.custom_op, CUDA Graphs y una fusion k_eq_v para atencion sin duplicados. No se detalla el dataset de entrenamiento original del modelo base ni si hubo RLHF/DPO adicional; la model card solo indica que gemma-4-31B-it es un modelo post-entrenado con RLHF. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento matematico (evaluado en GSM8K) y resolucion de problemas tipo ARC.
- Generacion y ejecucion de codigo Python (pass@1 medido sobre suite de tests unitarios).
- Respuesta a preguntas de comprension lectora (BoolQ).
- Inferencia en tiempo real B=1 con 18,15 tok/s en RTX 3060 12 GB.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades de vision o audio: no disponible en la informacion.
- Modo thinking explicito: no disponible en la informacion.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU consumer: el modelo cabe en 9,63 GiB de pesos en una RTX 3060 12 GB, permitiendo ejecutar un 31B en hardware de gama media sin offload a CPU.
- Asistente de codigo local: con 90% pass@1 en Python segun la model card, puede integrarse en entornos de desarrollo sin conexion para autocompletado y generacion de funciones.
- Razonamiento matematico en el borde: util para tutoria o resolucion de problemas en dispositivos con recursos limitados, gracias a los 96% reportados en GSM8K.
- Chat multilingue en y zh: adecuado para aplicaciones de atencion al cliente en esos dos idiomas, aunque no se documenta soporte de espanol.
- Prototipado e investigacion de cuantizacion extrema: sirve como referencia para estudiar el impacto de 2,50 b/w en calidad, comparando con el modelo BF16 original.
- Evaluacion de pipelines vLLM con kernels personalizados: util para equipos que quieran probar el runtime WarpBit con torch.compile y CUDA Graphs en produccion de baja latencia.
- Inferencia en entornos con restricciones de memoria (edge servers, portatiles con GPU): el formato safetensors de 9,6 GB permite distribucion y carga rapida.

## Benchmarks y rendimiento

Resultados reportados en la model card, medidos en una unica RTX 3060 12 GB con vLLM 0.34+ y zero-shot:

| Benchmark | Resultado | Protocolo |
|---|---|---|
| ARC-Easy | 100,0% (50/50) | Split de test oficial, n=50 |
| ARC-Challenge | 96,0% (48/50) | Split de test oficial, n=50 |
| GSM8K | 96,0% (24/25) | Split de test principal, n=25 |
| BoolQ | 84,0% (42/50) | Split de validacion, n=50 |
| Python pass@1 (ejecucion real) | 90,0% (9/10) | Suite de tests unitarios con exec() |
| Velocidad B=1 | 18,15 tok/s | Explicacion de fisica en chino, 128 tokens |
| SQNR cuerpo (60 capas) | 13,994 dB | Ponderado |
| SQNR lm_head | 19,918 dB | H4-Chirp |

No se han publicado comparaciones directas con el modelo base BF16 ni con otras cuantizaciones en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,63 GiB de pesos en GPU (8,952 GiB cuerpo + 0,677 GiB lm_head) mas overhead de activaciones y KV cache; la model card indica ejecucion 100% sin offload en 12 GB.
- GPU verificada: NVIDIA RTX 3060 12 GB.
- GPU recomendadas: RTX 3060 12 GB (minimo verificado); se desconoce comportamiento en A100, H100 o RTX 4090, aunque por memoria cabria en cualquier GPU con 12 GB o mas.
- Cabe en GPU consumer: si, en RTX 3060 12 GB y superiores (RTX 4070, 4080, 4090) segun el tamano de pesos.
- Opciones de despliegue: vLLM 0.34+ con runtime WarpBit y kernels CUDA propios; no se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: 18,15 tok/s en B=1 sobre RTX 3060 12 GB; no se reportan datos para otros lotes o GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-it-WarpBit-v6 | 31B | no disponible | 2,50 b/w (WarpBit) | gemma / AGPL 3.0-comercial | Hugging Face, ModelScope |
| google/gemma-4-31B-it (BF16) | 31B | no disponible | BF16 (58,3 GiB) | gemma | Hugging Face |
| Otras cuantizaciones de Gemma-4-31B (GPTQ/AWQ) | 31B | no disponible | 4-8 bits tipico | gemma | no disponible en la informacion |

No se dispone de datos de rendimiento de las alternativas en la informacion proporcionada para una comparacion cuantitativa.

## Limitaciones y advertencias

- Los benchmarks se han medido con muestras muy pequenas (n=10 a n=50), por lo que los porcentajes tienen alta varianza y no deben tomarse como estimaciones robustas.
- La cuantizacion a 2,50 b/w implica perdida de fidelidad (SQNR de 13,994 dB en el cuerpo); puede degradar tareas no evaluadas.
- La model card esta mayoritariamente en ingles y no documenta sesgos conocidos del modelo base.
- Solo se declaran idiomas en y zh; el rendimiento en espanol u otros idiomas no esta verificado.
- La licencia es ambigua: el tag de Hugging Face indica "gemma" mientras que el badge de la model card cita AGPL 3.0 con opcion comercial; es necesario revisar los terminos antes de uso comercial.
- Requiere un runtime propietario (WarpBit) y kernels CUDA especificos, lo que limita la portabilidad y anade dependencia de un unico proveedor.
- Los pesos estan bloqueados por una llave criptografica de 384 bytes (vault_key_384b.json), lo que puede complicar la reproducibilidad y el despliegue.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de seguridad ni de robustez.
- No hay informacion sobre longitud de contexto, soporte de tool calling ni capacidades multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Gemma-4-31B-it-WarpBit-v6
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Repositorio GitHub WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Documentacion de arquitectura v6: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/ARCHITECTURE_V6.md
- Licencia comercial: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Mirror en ModelScope: https://modelscope.cn/models/jugan96/Gemma-4-31B-it-WarpBit-v6
