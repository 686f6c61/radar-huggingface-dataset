# liqdmetal/Qwen4-35B-A3B-1M-Strata-Pack

## Resumen

Qwen4-35B-A3B-1M-Strata-Pack es un paquete de inferencia preconstruido para el motor Strata (licencia MIT), no un modelo nuevo. Reorganiza los pesos del modelo Qwen4-35B-A3B, cuantizado como UD-Q4_K_XL por unsloth, en el formato que espera la ruta `--pack` de Strata, e incluye el drafter MTP convertido al formato de runtime del motor. El objetivo es servir el modelo con ventanas de 1.048.576 tokens en una única GPU de 32 GB (RTX 5090), algo imposible si se carga el GGUF convencional completo.

El problema que resuelve es de gestion de memoria: Qwen4-35B-A3B tiene unos 55B parametros efectivos, compuestos por un tronco de 35B y una tabla de embeddings n-gram de 20B (`per_layer_token_embd.weight`) que la mayoria de cuantizaciones almacenan en el mismo fichero. El pack separa el tronco (40 capas densas), los 256 expertos enrutados por capa y la tabla PLE en tres artefactos que el motor coloca de forma independiente, permitiendo mantener en VRAM el tronco, una cache de expertos LRU y la cache KV sin arrastrar la tabla completa como pesos ordinarios.

Es relevante porque demuestra serving de contexto extremo (hasta 902.252 tokens medidos con recuperacion de aguja) en hardware de consumo, con un rendimiento de 308-783 tok/s en decodificacion segun la longitud del prompt. No incorpora reentrenamiento ni fusion de pesos: los bytes de expertos y tabla PLE son identicos a los del GGUF de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con tronco de 40 capas, 256 expertos enrutados por capa y tabla de embeddings n-gram (PLE) de 20B; drafter MTP para decodificacion especulativa |
| Parametros totales | 35.037.607.040 (tronco, segun safetensors); ~55B incluyendo la tabla n-gram de 20B |
| Parametros activos | no disponible (modelo A3B, activacion estimada ~3B, sin cifra oficial en la informacion) |
| Longitud de contexto | 1.048.576 tokens declarados (`context_length = 1048576`, `rope.freq_base = 1e7`); contexto entrenado de 262.144 segun la model card; recuperacion medida hasta 902.252 tokens |
| Tipos de cuantizacion | UD-Q4_K_XL (base unsloth); KV cache q4_0; drafter MTP en q4_0 (`rt-q4_0-4kxl`) |
| Idiomas soportados | en (segun metadatos del repo) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tronco), binarios propios de Strata (`experts.bin`, `dense.bin`, perfil de residencia), runtime MTP |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas de tronco y 256 expertos enrutados por capa. La innovacion estructural es la tabla de embeddings n-gram de 20B parametros (PLE), que se consulta por token y se lee bajo demanda en lugar de residir como pesos densos. El pack anade un drafter MTP (multi-token prediction) para decodificacion especulativa con `--spec 4` y umbral `--spec-min-p 0.35`.

El pack no entrena nada: `trunk40-4kxl.gguf` se genera con `qwen4_split_gguf.py` mediante cortes de fila byte-exactos de los tensores fusionados, sin recuantizacion, y el drafter se convierte con `qwen4_mtp_rt.py`. No hay informacion en la model card sobre volumen de tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO del modelo base. La separacion en tres artefactos (tronco, pool de expertos cacheable, tabla PLE leida con `--ple-io direct`) es la innovacion tecnica clave del pack: el perfil `prof40x256-full.bin` decide que expertos permanecen residentes en la cache LRU.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto muy largo (hasta 1.048.576 tokens declarados).
- Recuperacion de informacion en contexto profundo: needle in a haystack verificado a 42.692 tokens con 60 % de profundidad y multi-needle 6/6 a 65.087 tokens.
- Tool calling / function calling en JSON: 22/30 en modo estricto y 28/30 en modo semantico sobre 30 casos.
- Reemision estructurada (test Rosetta): 3/3 casos y 3/3 reparaciones.
- Decodificacion especulativa mediante drafter MTP integrado.
- Capacidades multilingues limitadas al ingles segun los metadatos del repo.
- No se documentan capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Analisis de repositorios completos: con ventanas de hasta 1M tokens, el modelo puede ingerir un codebase entero y responder preguntas de arquitectura o dependencias sin chunking ni recuperacion externa, aprovechando la recuperacion multi-needle verificada a 65k tokens.
- Procesamiento de expedientes y contratos largos: documentos de cientos de miles de tokens caben en una sola ventana, lo que elimina la perdida de contexto entre fragmentos en tareas de extraccion y comparacion de clausulas.
- Agentes con tool calling sobre APIs: el soporte de function calling en JSON (28/30 semantico) permite integrar el modelo en pipelines de automatizacion donde el agente encadena llamadas a herramientas con contexto acumulado largo.
- Asistentes de investigacion sobre corpus tecnicos: la ventana extendida y la reemision estructurada (Rosetta 3/3) lo hacen adecuado para resumir papers o normativa manteniendo citas exactas del texto fuente.
- Serving en hardware de consumo: una unica RTX 5090 de 32 GB sirve el modelo con 31.291 MiB de VRAM y 308-783 tok/s, lo que habilita prototipos y demos en estaciones de trabajo sin clúster.
- Generacion de codigo con contexto de proyecto: el modelo puede mantener ficheros relacionados y convenciones del proyecto en la misma ventana, reduciendo inconsistencias en tareas de refactorizacion multi-fichero.
- Evaluacion de contexto largo en investigacion: el pack y su configuracion (`strata-1m-q4kxl.json`) sirven como banco de pruebas reproducible para estudiar el compromiso entre residencia de KV, cache de expertos y throughput.

## Benchmarks y rendimiento

Medidas del autor en una RTX 5090 (32 GB), diciembre de 2026, con `--kv q4_0 --max-context 1048576 --kv-resident 786432 --expert-cache auto --spec 4 --spec-min-p 0.35 --prefill 512 --cvec-mode project` y 31.291 MiB de VRAM en reposo:

| Metrica | Resultado |
|---|---|
| Decodificacion, 1.487 tokens de prompt | 783 tok/s |
| Decodificacion, 10.680 tokens de prompt | 377 tok/s |
| Decodificacion, 42.696 tokens de prompt | 327 tok/s |
| Decodificacion, 85.384 tokens de prompt | 308 tok/s |
| Needle in a haystack, 42.692 tokens, 60 % profundidad | acierto |
| Multi-needle, 6 agujas a 65.087 tokens | 6/6 |
| Tool-call JSON, 30 casos (estricto / semantico) | 22/30 / 28/30 |
| Rosetta (reemision estructurada), 3 casos + 3 reparaciones | 3/3, 3/3 |
| Aguja a 902.252 tokens (86 % de la ventana) | recuperada |

Compromiso entre residencia de KV y rendimiento (misma tarjeta y suite):

| KV residente | 1.487 tok | 10.680 tok | 42.696 tok | 85.384 tok | VRAM |
|---|---|---|---|---|---|
| 524.288 | 966 | 328 | 300 | 284 | 29.895 MiB |
| 786.432 (usado) | 783 | 377 | 327 | 308 | 31.291 MiB |
| 1.048.576 | 609 | 315 | 267 | 254 | 32.148 MiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 31.291 MiB con la configuracion de referencia en una RTX 5090 de 32 GB; 29.895 MiB con KV residente de 524.288; 32.148 MiB con residencia completa de 1.048.576 (al limite de la tarjeta).
- GPU recomendadas: RTX 5090 (32 GB) es el objetivo medido; no hay datos para A100, H100 u otras GPU en la informacion disponible.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB; en tarjetas de 24 GB no hay margen con esta configuracion segun las cifras publicadas.
- Despliegue: exclusivamente mediante el motor Strata (MIT), clonando el repositorio y arrancando `serve.server` desde `terminal/` con `--engine strata`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Fichero adicional obligatorio: shard 2 del GGUF `unsloth/Qwen4-35B-A3B-GGUF` en UD-IQ4_XS (11,52 GB) para la tabla PLE via `--ple-gguf`.
- Throughput: 308-783 tok/s en decodificacion segun longitud de prompt; concurrencia limitada (cuatro slots concurrentes miden 382 tok/s agregados frente a 425 en un solo stream, con 7,41 GiB de tier de expertos).
- Almacenamiento: 46,8 GB de repositorio mas 11,52 GB del shard PLE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-1M-Strata-Pack | 35B tronco + 20B PLE | 1.048.576 declarados (262.144 entrenados) | Pack Strata | Apache-2.0 | Hugging Face, 0 descargas |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 35B tronco + 20B PLE | no disponible en la informacion | GGUF (UD-Q4_K_XL, UD-IQ4_XS) | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (original) | 35B tronco + 20B PLE | 262.144 entrenados | safetensors | Apache-2.0 | no disponible en la informacion |

No hay datos de benchmarks comparativos con modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- El motor emite una advertencia de "past the trained context of 262144" que, segun el autor, es un valor por defecto compilado y no una propiedad de los pesos; la recuperacion por encima de 262k solo esta medida hasta 902.252 tokens, y mas alla no hay datos.
- La VRAM es la restriccion dominante: la configuracion de referencia ocupa 31.291 MiB de 32 GB, sin margen para otros procesos en la GPU.
- El pack esta optimizado para profundidad de contexto, no para concurrencia: cuatro slots concurrentes rinden 382 tok/s agregados frente a 425 en un solo stream.
- Los numeros dependen de la tarjeta, driver y limite de potencia concretos; el autor advierte que variaran con la potencia y el PCIe.
- Requiere un fichero externo (shard 2 del GGUF de unsloth) y reescribir las rutas absolutas del fichero de configuracion antes de arrancar.
- Idiomas: solo ingles segun los metadatos; no se documenta soporte multilingue.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; aplican los del modelo base Qwen4-35B-A3B.
- Licencia Apache-2.0 permite uso comercial, pero el pack depende del motor Strata (MIT) y de los pesos base de Qwen4; conviene verificar las condiciones de ambos por separado.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay validacion independiente de las cifras del autor.

## Enlaces

- Hugging Face del pack: https://huggingface.co/liqdmetal/Qwen4-35B-A3B-1M-Strata-Pack
- Modelo base cuantizado: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor Strata: https://github.com/alesha-pro/Strata
