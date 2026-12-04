# 0xzknw/Qwen4-35B-A3B-EXL3-2.46bpw

## Resumen

Qwen4-35B-A3B-EXL3-2.46bpw es una cuantizacion EXL3 de 2,46 bits por peso (bpw) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen. La publica el usuario 0xzknw mediante la herramienta MLXL3, sobre la revision `849378c8db0d` del modelo base. El objetivo es reducir un MoE de 35 B de parametros (7,09 B reales en safetensors, con 32,2 B en expertos enrutados) a unos 12,84 GB de pesos de texto, de modo que quepa en GPUs de consumo y en configuraciones multi-GPU modestas sin renunciar demasiado a la fidelidad de distribucion.

La particularidad del modelo base es su arquitectura hibrida: combina atencion lineal GatedDeltaNet con atencion completa, un bloque MoE de 256 expertos por capa, una torre de vision y una cabeza MTP (multi-token prediction). Ademas incorpora una tabla de embeddings n-gram de 160 M filas x 128 dimensiones que se almacena en un fichero aparte de 15,68 GB y se lee por filas, por lo que puede residir en SSD.

Es relevante para quien quiera servir Qwen4 en hardware limitado con ExLlamaV3 en CUDA: la ficha incluye una evaluacion de divergencia KL frente al BF16 oficial (KL 0,1755, perplejidad 7,592 frente a 7,479) que permite juzgar el coste de la cuantizacion en texto enciclopedico en ingles. No hay benchmarks de tareas, ni evaluacion de chat, tool calling o vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion lineal GatedDeltaNet + atencion completa), con torre de vision y cabeza MTP; modelo base Qwen4-35B-A3B |
| Parametros totales | 35 B (nominales); 7.092.521.456 en safetensors del repo |
| Parametros activos | 3 B (nominal A3B); 32,2 B en expertos enrutados del total |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3: 2 bpw (expertos capas 8-31), 3 bpw (expertos capas 0-7 y 32-39), 4 bpw (atencion lineal, atencion completa, indexer, experto compartido, MTP), 8 bpw (cabeza de salida), n-gram trellis 6 bpw; embeddings, hiperconexiones, routers, proyecciones PLE y normas sin cuantizar; media 2,47 bpw sin cabeza |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3), libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo base es un MoE con 256 expertos enrutados por capa y 40 capas, de las cuales las 8 primeras y las 8 ultimas se mantienen a 3 bpw y las 24 centrales a 2 bpw, siguiendo el orden de asignacion "ends first" de ExLlamaV3. La atencion es hibrida: capas de atencion lineal GatedDeltaNet conviven con atencion completa e indexer, todas a 4 bpw. La cabeza de salida va a 8 bpw y las partes siempre activas (embeddings, hiperconexiones, routers, proyecciones PLE y normas) quedan sin cuantizar, 1,79 GB en total. La torre de vision y la capa MTP se incluyen en los shards; la MTP va a 4 bpw.

La receta usa el codebook `mul1` con `--out_scales auto` y tasas de bits enteras. La calibracion es la mezcla estandar de ExLlamaV3 (250 filas x 2.048 tokens) con Hessianos de expertos ponderados por afinidad de enrutamiento (`-mae 0,01`). La tabla n-gram se cuantiza a 6 bpw en lugar de los 4 habituales porque solo se leen unas pocas filas por token y el coste extra es principalmente de disco. No hay informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional, segun el pipeline `image-text-to-text` y la etiqueta `conversational`.
- Procesamiento de imagenes y texto (torre de vision incluida en los shards, sin cuantizar).
- Razonamiento multi-paso y decodificacion especulativa mediante la cabeza MTP (cuantizada a 4 bpw, aunque su calidad como draft no se midio).
- Modelo base MoE con 3 B de parametros activos, pensado para inferencia eficiente.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Capacidades de audio: no disponibles.

## Casos de uso

- Despliegue de Qwen4 en GPUs de consumo: con 12,84 GB de pesos de texto, el modelo cabe en una RTX 4090 de 24 GB o en dos GPUs de 16 GB, permitiendo servir un MoE de 35 B con 3 B activos en hardware asequible.
- Asistente conversacional multimodal: la torre de vision sin cuantizar permite enviar imagenes junto con texto en un chat multi-turno, usando el chat template del modelo base.
- Investigacion sobre cuantizacion extrema: la ficha aporta KL y acuerdo top-k frente al BF16, util para estudiar el efecto de 2-3 bpw en MoE con atencion hibrida.
- Prototipado de agentes con decodificacion especulativa: la cabeza MTP cuantizada permite probar decodificacion especulativa en ExLlamaV3, aunque su calidad como draft no esta medida.
- Evaluacion de recuperacion aumentada con n-gram embeddings: la tabla n-gram de 160 M filas en fichero aparte permite mantenerla en SSD y leer solo las filas necesarias por token, un patron util para memorias de gran capacidad en disco.
- Laboratorio de comparacion de cuantizaciones: sirve como referencia frente a builds de 2,0 bpw (por ejemplo, SourceHat-Labs) para medir el compromiso entre tamano y divergencia KL.

## Benchmarks y rendimiento

Evaluacion de divergencia frente al BF16 oficial en 100 filas x 2.048 tokens de wikitext-2 test, con ExLlamaV3 y `eval/model_diff.py`:

| Modelo | Tamano texto (sin n-gram) | KL(BF16‖quant) | KL(quant‖BF16) | Top-1 | Top-2 | Top-3 | Perplejidad |
|---|---|---|---|---|---|---|---|
| Este EXL3 2,46 bpw | 12,84 GB | 0,1755 | 0,1701 | 84,19 % | 57,12 % | 33,52 % | 7,592 (+0,113) |
| SourceHat-Labs 2,0 bpw | 12,35 GB | 0,2362 | 0,2272 | 81,25 % | 51,28 % | 27,62 % | 7,766 (+0,288) |
| BF16 oficial | — | 0 | 0 | 100 % | 100 % | 100 % | 7,479 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Cada modelo se midio una sola vez, sin repeticiones.

## Requisitos de hardware

- Pesos de texto: 12,84 GB; con cabeza MTP y torre de vision, 14,20 GB en dos shards.
- Tabla n-gram: 15,68 GB en fichero separado (`ngram_embedding.safetensors`), legible desde SSD porque solo se leen unas pocas filas por token.
- VRAM estimada para inferencia: alrededor de 14-15 GB para pesos en GPU, mas cache KV y overhead de ExLlamaV3; el total depende de la longitud de contexto (no disponible).
- GPU recomendadas: RTX 4090 (24 GB) para una sola GPU; A100 40/80 GB, H100 o configuraciones multi-GPU para mayor contexto y throughput.
- Cabe en GPU de consumo: si, en RTX 4090 y en GPUs de 16 GB si se reparte la carga o se reduce el contexto.
- Opciones de despliegue: ExLlamaV3 en CUDA (soporte de Qwen4 anadido tras la release 1.6.9, commit `3843db68`); se recomienda una release posterior o instalar desde ese commit. Soporte nativo en Apple Silicon para Qwen4 en MLXL3 no disponible aun.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | KL vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este Qwen4-35B-A3B EXL3 2,46 bpw | 35 B (3 B activos) | no disponible | EXL3 2,46 bpw | 0,1755 | Apache-2.0 | Hugging Face (0 descargas) |
| SourceHat-Labs Qwen4-35B-A3B EXL3 2,0 bpw | 35 B (3 B activos) | no disponible | EXL3 2,0 bpw | 0,2362 | Apache-2.0 (heredada) | Hugging Face |
| Qwen4-35B-A3B BF16 oficial | 35 B (3 B activos) | no disponible | BF16 | 0 (referencia) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La evaluacion de calidad se limita a texto enciclopedico en ingles (wikitext-2), con filas de como maximo 2.048 tokens; no hay benchmarks de tareas ni evaluacion humana.
- No se midieron otros idiomas ni codigo; el comportamiento multilingue y de programacion es incierto.
- Cada modelo se midio una sola vez, sin repeticiones, por lo que la variabilidad estadistica no esta caracterizada.
- Las cifras provienen de logits sobre texto fijo: generacion libre, chat, tool calling y vision no se probaron.
- La capa MTP se cuantizo pero su calidad como draft no se midio; la decodificacion especulativa puede degradar la aceptacion.
- Solo se probo la configuracion ExLlamaV3 descrita; no hay validacion en otros runtimes ni en Apple Silicon.
- El repo tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026: es un artefacto reciente y poco contrastado.
- Requiere mantener `ngram_embedding.safetensors` en el directorio del modelo; si falta, la inferencia puede fallar.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial, pero conviene verificar los terminos del modelo original Qwen4-35B-A3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xzknw/Qwen4-35B-A3B-EXL3-2.46bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Commit con soporte Qwen4 en ExLlamaV3: https://github.com/turboderp-org/exllamav3/commit/3843db68ce634d28129a09b5dd234e697127ca11
- Herramienta MLXL3: https://github.com/0xZKnw/mlxl3
- Build de comparacion SourceHat-Labs 2,0 bpw: https://huggingface.co/SourceHat-Labs/Qwen4-35B-A3B-EXL3-2.0bpw
- Perfil del autor: https://huggingface.co/0xzknw
