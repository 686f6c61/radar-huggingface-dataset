# 0x5446/Velora-Polish-4B-v7.2-OSS

## Resumen

Velora-Polish-4B-v7.2-OSS es un modelo de generacion de texto afinado por el desarrollador 0x5446 sobre la base Qwen/Qwen3-4B-Instruct-2507. Su proposito es actuar como pulidor de transcripciones de voz dictada, traductor de segunda etapa y modelo de comandos de voz dentro de la aplicacion Velora 2.0 para Apple Silicon. No es un modelo generalista: esta especializado en un contrato de prompt XML con modos `dictate`, `translate` y `command`.

El modelo se distribuye en BF16 (safetensors fusionados) junto a un adaptador LoRA, y el autor recomienda para inferencia en dispositivo la variante cuantizada MLX de 6 bits (aproximadamente 3,1 GB). El repositorio ocupa 8,6 GB y la huella BF16 declarada es de unos 8,1 GB.

Su relevancia actual radica en el enfoque de "Speculative Self-Drafting" sobre Apple Silicon: el modelo genera borradores que se verifican de forma especulativa, lo que reduce la latencia en tareas de dictado y edicion de texto en local, sin depender de la nube y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B-Instruct-2507), con adaptador LoRA |
| Parametros totales | 4B (segun el nombre del modelo; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (safetensors) y MLX 6-bit (repo hermano) |
| Idiomas soportados | Ingles, chino, japones y coreano (etiquetados); soporte secundario para frances, aleman y espanol heredado de Qwen3 |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 fusionado) + adaptador LoRA; variante MLX 6-bit en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507 y se afina mediante LoRA sobre un contrato de prompt XML unificado denominado `velora_format.txt = v7.2`. Este contrato define tres modos de operacion: `dictate` para pulir dictado, `translate` para traduccion en streaming de segunda etapa y `command` para emitir etiquetas de entrega (`replace`, `insert`, `notify`). El modelo esta disenado para el mecanismo de Speculative Self-Drafting implementado en `0x5446/mlx-swift-lm` (`PredictedOutputTokenIterator`), orientado a reducir latencia en inferencia local sobre Apple Silicon.

El entrenamiento incluye condicionamiento por terminos (`<terms>`) para recuperar errores foneticos de ASR (por ejemplo, "coober netties" a "Kubernetes") resistiendo distractores no pronunciados. Segun el autor, las particiones publicas de ajuste fino se limpiaron con un filtro de PII y entidades internas en dos pasadas y se auditaron para evitar solapamiento entre entrenamiento y evaluacion. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Pulido de dictado (`<mode>dictate</mode>`): elimina muletillas y tartamudeos, aplica autocorrecciones a mitad de frase y formatea parrafos y listas segun el tema.
- Adaptacion al contexto de aplicacion mediante `<app>chat|code|doc|email|search|general</app>`.
- Condicionamiento por terminos (`<terms>`) para corregir errores foneticos de ASR y resistir alucinaciones por distractores.
- Traduccion en streaming de segunda etapa (`<mode>translate</mode>`), entrenada y evaluada principalmente en EN a ZH y en code-switching ZH-EN.
- Comandos de voz (`<mode>command</mode>`) con salida de etiqueta de entrega `replace`, `insert` o `notify`.
- Generacion de texto conversacional y soporte multilingue (EN, ZH, JA, KO; FR, DE, ES de forma secundaria).
- No se documentan capacidades de vision, audio directo ni tool calling generico.

## Casos de uso

- Dictado en aplicaciones de escritorio: el modelo recibe la transcripcion bruta de ASR y devuelve texto limpio, con correcciones y formato, gracias al modo `dictate` y al condicionamiento por `<app>`.
- Correccion de terminos tecnicos mal transcritos: con la lista de terminos activos en `<terms>`, recupera nombres como "Kubernetes" a partir de transcripciones foneticas erroneas.
- Redaccion de correos y documentos por voz: el modo `dictate` con `<app>email</app>` o `<app>doc</app>` evita convertir prosa fluida en listas, segun los negativos de prosa pura documentados.
- Traduccion EN-ZH en flujos de trabajo bilingues: el modo `translate` ofrece traduccion fiel con cero deriva en numeros, URLs y listas segun la evaluacion del autor.
- Asistentes de voz con acciones: el modo `command` permite reescribir texto in situ (`replace`), insertar borradores en el cursor (`insert`) o mostrar tarjetas de respuesta no destructivas (`notify`).
- Inferencia local en Mac con Apple Silicon: la variante MLX 6-bit de aproximadamente 3,1 GB permite ejecutar el modelo en equipos de 24 GB o mas de memoria unificada sin conexion a la nube.

## Benchmarks y rendimiento

Evaluacion determinista (`temp=0.0`, `enable_thinking=False`) en BF16 sobre NVIDIA A10G con 386 elementos reservados:

| Suite | Resultado | Notas |
|---|---|---|
| `E2` Tech Code-Switch & AEC (72 casos) | 85,4% pos exact / 0,0% neg false-edit | Contexto 75,0%, `<terms>` 95,8% |
| `E3` Format Structure (64 casos) | 93,3% List F1 / 100% neg no-list | Retencion literal 100%, ITN 100%, Parrafo 66,7% |
| `E4` Short Work Dictation (60 casos) | 100% no-answer-leak / 100% literal | Similitud de edicion media 96,9% |
| `E6` Two-Step Translate (60 casos) | 100% script / 100% struct / 100% literal | Cero deriva en numeros, URLs y listas |
| `E7` Voice Command `<delivery>` (60 casos) | 100,0% (60/60) | `insert` 20/20, `notify` 20/20, `replace` 20/20 |
| `E_struct_v72` Hard Structure (40 casos) | 85,0% global / 100,0% neg precision | Parrafos multiples y listas 1-2-3 con negativos de prosa pura |
| `E_en_dev_v72` Pure EN Dev (30 casos) | 93,3% global / 0,0% distractor halluc. | 100% recall de hotwords foneticos (6/6), 100% long-prose no-list (6/6) |

No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Huella BF16: aproximadamente 8,1 GB; el repositorio completo ocupa 8,6 GB.
- Variante MLX 6-bit: aproximadamente 3,1 GB, en el repo hermano `0x5446/Velora-Polish-4B-v7.2-OSS-mlx-6bit`.
- Hardware recomendado por el autor: Mac con Apple Silicon y 24 GB o mas de memoria unificada (nivel "Quality").
- No se documenta la VRAM necesaria en GPU NVIDIA ni se recomiendan modelos concretos de GPU; la evaluacion se realizo en una NVIDIA A10G.
- Opciones de despliegue: MLX en Apple Silicon segun el autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor remite a metricas de paridad y latencia especulativa en el repo MLX 6-bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Velora-Polish-4B-v7.2-OSS | 4B | No disponible | Pulido de dictado, traduccion y comandos de voz | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| Velora-Polish-1.7B-v7.2-OSS-mlx-6bit | 1,7B | No disponible | Misma tarea, para 8-16 GB de RAM | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo especializado: su rendimiento fuera del contrato XML de Velora (`dictate`, `translate`, `command`) no esta evaluado.
- La traduccion esta entrenada y evaluada principalmente en EN-ZH y code-switching ZH-EN; el soporte para JA, KO, FR, DE y ES es secundario y heredado de Qwen3.
- Riesgo de alucinacion en terminos no pronunciados: el autor documenta un 0,0% de alucinacion por distractor en `E_en_dev_v72`, pero el mecanismo de `<terms>` puede introducir terminos no dichos si la lista de terminos es incorrecta.
- El recuento de parametros del repositorio no esta verificado; el tamano de 4B procede del nombre del modelo.
- La evaluacion `E2-E7` se ejecuto con un prompt de evaluacion heredado de la version `v7`, no `v7.2`, y la suma offline excluye `E1` y `E5`.
- La licencia Apache 2.0 permite uso comercial, pero el modelo esta disenado para integrarse en Velora 2.0; su uso independiente no esta documentado.
- No se especifican la longitud de contexto ni el numero de tokens de entrenamiento, lo que limita la planificacion de despliegues con entradas largas.

## Enlaces

- Hugging Face: https://huggingface.co/0x5446/Velora-Polish-4B-v7.2-OSS
- Repo hermano MLX 6-bit: https://huggingface.co/0x5446/Velora-Polish-1.7B-v7.2-OSS-mlx-6bit
- Repo hermano MLX 6-bit 4B: https://huggingface.co/0x5446/Velora-Polish-4B-v7.2-OSS-mlx-6bit
- Codigo fuente: https://github.com/0x5446/velora
- Arquitectura (Speculative MLX): https://velora.novabox.ai/blog/speculative-mlx/
- Web oficial: https://velora.novabox.ai
- Libreria de inferencia: https://github.com/0x5446/mlx-swift-lm
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
