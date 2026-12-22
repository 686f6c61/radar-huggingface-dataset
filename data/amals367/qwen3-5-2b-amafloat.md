# AmaLS367/Qwen3.5-2B-AmaFloat

## Resumen

Qwen3.5-2B-AmaFloat es un repack sin pérdida (lossless) del modelo Qwen/Qwen3.5-2B publicado por el usuario AmaLS367. No se trata de un modelo nuevo ni de una cuantización: es el mismo conjunto de pesos en formato bf16, recomprimido en un contenedor propietario denominado AmaFloat (.amaf v3) que reduce el shard de pesos de 4.548.221.488 a 3.061.275.074 bytes, un 32,69 % menos. La verificación con `amafloat verify` confirma la reconstrucción bit a bit de los 632 tensores originales.

Su relevancia es práctica: permite ejecutar un modelo de 2B parámetros con aproximadamente 1 GiB menos de VRAM en una GPU consumer (Tesla T4) sin penalización medible de velocidad de decodificación. La contrapartida es que requiere un runner específico (AmaFloat v0.1.0 con backend CUDA) en lugar de Transformers, vLLM o llama.cpp, y que la licencia Apache-2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen/Qwen3.5-2B; no se detalla en la informacion proporcionada) |
| Parametros totales | 2B (segun el nombre del modelo base Qwen/Qwen3.5-2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no aplica: repack sin perdida en bf16 (no es cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | AmaFloat (.amaf v3, fichero unico `model.amaf`); el original es safetensors de un solo shard |

Datos adicionales del repositorio: tamano del repo 3,1 GB, pipeline text-generation, libreria `amafloat`, creado el 2026-12-22. SHA-256 de `model.amaf`: `5002ace0f11c8379b1ab5ffd7b7e04510476a7a3d8232115a0bafc02de922ee6`. SHA-256 del safetensors original: `aa33250c4fc64891ddfaba3a314fd9542ea371843c387178b425fbcc5ed680b1`.

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: no hay datos sobre tipo de transformer, número de capas, cabezas de atención, tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. Lo único que se afirma es que el repack no introduce cuantización ni fine-tuning, y que los pesos reconstruidos son bit-idénticos a los del checkpoint original de Qwen/Qwen3.5-2B (commit `15852e8c16360a2fea060d615a32b45270f8a8fc`).

La innovación técnica reside exclusivamente en la compresión del contenedor de pesos: AmaFloat almacena los tensores bf16 en un formato comprimido sin pérdida y el runner los descomprime en tiempo de carga. La model card advierte explícitamente de que la garantía es sobre los pesos, no sobre una inferencia numéricamente idéntica entre distintos kernels. El modo `--hz` del runner reduce el uso de VRAM en aproximadamente 1 GiB según las mediciones del autor.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Capacidades heredadas del modelo base Qwen/Qwen3.5-2B; la model card no detalla cuales son (razonamiento, codigo, matematicas, tool calling, agentes, modo thinking o vision no se documentan).
- Vision: la model card indica que la inferencia de vision no fue probada.
- Multilingue: no disponible; no se listan idiomas soportados.
- Ejecucion mediante el runner AmaFloat con backend CUDA y modo chat interactivo (`--chat`, `--prompt`, `--max-tokens`).
- No se documenta soporte de function calling ni de agentes en la informacion proporcionada.

## Casos de uso

- Inferencia en GPU consumer con VRAM limitada: en una Tesla T4 el runner reporta 2898 MiB frente a 3922 MiB del original, lo que permite dejar mas memoria libre para contexto largo o procesos concurrentes en tarjetas de 16 GB o menos.
- Despliegue en entornos Colab o notebooks gratuitos: el bundle de release (.amaf v3) esta probado en Colab con T4, por lo que es adecuado para prototipado y demos sin infraestructura propia.
- Chat interactivo de proposito general: el runner incluye modo `--chat` con prompt y limite de tokens, util para asistentes conversacionales ligeros en local.
- Evaluacion comparativa de formatos de compresion: al garantizar reconstruccion bit a bit, sirve como banco de pruebas para medir el impacto de la descompresion en latencia y memoria frente al safetensors original.
- Distribucion de modelos con ancho de banda reducido: el ahorro del 32,69 % en el shard de pesos (1,49 GB menos) abarata la descarga y el almacenamiento en espejos internos.
- Integracion en pipelines de generacion de texto en produccion solo si se acepta el runner propietario; para stacks estandar (vLLM, TGI, llama.cpp) no es la opcion adecuada porque el formato no es compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son mediciones del runner en Colab Tesla T4:

| Modo | VRAM reportada por el runner | Decode tok/s, mediana (3 ejecuciones) |
|---|---:|---:|
| Original | 3922 MiB | 63,43 |
| AmaFloat --hz | 2898 MiB | 63,52 |

Condiciones de la medicion: prompt `The capital of France is`, `--max-tokens 128 --ignore-eos`, 127 pasos de decodificacion cronometrados. Ejecuciones originales: 63,43 / 63,45 / 63,31 tok/s; comprimidas: 64,07 / 63,52 / 61,39 tok/s. El autor senala que la memoria depende del contexto y del runtime.

## Requisitos de hardware

- VRAM estimada: 2898 MiB en Tesla T4 con el modo `--hz` (frente a 3922 MiB del original); la memoria depende del contexto y del runtime.
- GPU recomendadas: Tesla T4 (probada); no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU consumer: cabe en tarjetas con al menos 4 GB de VRAM segun la medicion en T4; no hay datos para GPUs mas pequenas.
- Opciones de despliegue: exclusivamente el runner AmaFloat v0.1.0 con backend CUDA. La model card indica explicitamente no usar Transformers directamente. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 63,52 tok/s de mediana en decodificacion sobre Tesla T4 con `--hz`, sin diferencia clara respecto al original (63,43 tok/s).
- Comando de referencia: `./amafloat-run --backend cuda --model final --weights final/model.amaf --hz --chat --prompt "What is 2+2?" --max-tokens 64`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Compatibilidad de runtime |
|---|---|---|---|---|---|
| Qwen3.5-2B-AmaFloat | 2B | no disponible | .amaf v3 (unico fichero) | Apache-2.0 | Solo runner AmaFloat (CUDA) |
| Qwen/Qwen3.5-2B (original) | 2B | no disponible | safetensors (un shard) | Apache-2.0 | Transformers y ecosistema estandar |
| Otras cuantizaciones del base (GGUF, AWQ, GPTQ) | 2B | no disponible | GGUF / safetensors cuantizado | Apache-2.0 (heredada) | llama.cpp, vLLM, Ollama |

La diferencia clave frente al original es el tamano en disco y en VRAM (32,69 % menos en el shard, ~1 GiB menos en ejecucion) a cambio de perder compatibilidad con el ecosistema estandar. Frente a cuantizaciones con perdida, AmaFloat conserva los pesos bf16 exactos, pero no reduce tanto el tamano como un formato de 4 u 8 bits. No se dispone de datos de benchmarks para comparar calidad con alternativas.

## Limitaciones y advertencias

- Dependencia de un runtime propietario: sin el runner AmaFloat v0.1.0 con CUDA no se puede cargar el modelo; la model card desaconseja Transformers directamente.
- La garantia de reconstruccion bit a bit aplica a los pesos, no a la inferencia: distintos kernels pueden producir resultados numericos ligeramente distintos.
- Vision no probada; no hay informacion sobre capacidades multimodales en funcionamiento.
- No se documentan sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto; deben evaluarse sobre el modelo base Qwen/Qwen3.5-2B.
- El indice safetensors original no aplica a este fichero comprimido unico; herramientas que esperen ese indice fallaran.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial, pero conviene conservar los ficheros de licencia y tokenizer incluidos en el repo.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.
- El ahorro de VRAM medido (1 GiB) corresponde a una T4 y a un contexto concreto; no hay datos para contextos largos ni para otras GPUs.

## Enlaces

- Hugging Face: https://huggingface.co/AmaLS367/Qwen3.5-2B-AmaFloat
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Release del runner AmaFloat v0.1.0: https://github.com/AmaLS367/AmaFloat/releases/tag/v0.1.0
- Avatar del proyecto: https://huggingface.co/AmaLS367/Qwen3.5-2B-AmaFloat/resolve/main/assets/amafloat-avatar.webp
