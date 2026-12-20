# Coeloyannisairesearch/Qwen4-35B-A3B-192E-11G-GGUF

## Resumen

Qwen4-35B-A3B-192E-11G-GGUF es una derivada cuantizada en formato GGUF de un solo archivo del modelo MoE Qwen4-35B-A3B, publicada por el usuario Coeloyannisairesearch. Se trata de una poda estructural: conserva 192 de los 256 expertos enrutados del modelo base, junto con la capa de borrador MTP (multi-token prediction) integrada, y elimina el resto para reducir el peso en disco a unos 20,9 GB. El resultado es un checkpoint de 48.116.926.336 parametros totales (segun metadatos del Hub) que, con la tabla per-layer token embedding (PLE / n-gram) en CPU, se ejecuta con un pico de memoria de 11.030 MiB (10,8 GiB) a 65.536 tokens de contexto con cache KV en q8_0.

El modelo esta pensado para inferencia local en llama.cpp (b13002 o superior, con soporte Qwen4 MoE) y para entornos donde no se quiere dividir el peso en varios shards. El autor reporta 40,9 / 39,1 tok/s a 8k / 32k de contexto en Apple Silicon con Metal, y un 16% de aceleracion adicional al activar decodificacion especulativa con la capa MTP. Es relevante ahora porque demuestra que se puede recortar un MoE de 256 expertos a 192 manteniendo un comportamiento competitivo en tareas de codigo dificiles, con un coste de memoria que cabe en equipos de 24 GB.

La licencia es Apache-2.0, heredada del modelo base Qwen/Qwen4-35B-A3B, con la obligacion de notificar modificaciones que impone la seccion 4(b).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con 192 de 256 expertos enrutados, mas capa MTP de borrador y tabla PLE / n-gram por capa |
| Parametros totales | 48.116.926.336 (metadatos del Hub) |
| Parametros activos | no disponible (el nombre del modelo indica A3B, es decir, ~3B activos, pero no se detalla en la informacion proporcionada) |
| Longitud de contexto | 65.536 tokens (verificado con cache KV q8_0) |
| Tipos de cuantizacion | GGUF (el archivo publicado es una cuantizacion de un solo archivo; el autor menciona tambien UD-IQ1_S y UD-IQ1_M como referencias comparadas) |
| Idiomas soportados | ingles y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un solo archivo, 912 tensores, 20.934.201.248 bytes) |

## Arquitectura y entrenamiento

El modelo es una derivada por poda del Qwen4-35B-A3B original: en lugar de los 256 expertos enrutados del checkpoint base, conserva 192, lo que reduce el numero de tensores y el tamano en disco. Mantiene la capa de borrador MTP (multi-token prediction) integrada en el mismo archivo GGUF, lo que permite activar decodificacion especulativa con `--spec-type draft-mtp`. Tambien incluye la tabla per-layer token embedding (PLE / n-gram) del modelo base, tomada sin modificar de `unsloth/Qwen4-35B-A3B-GGUF`, que puede mantenerse mapeada en CPU con `-ot per_layer_token_embd=CPU` para no consumir VRAM.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO: el autor solo distribuye pesos modificados, no entrena un modelo nuevo. La innovacion tecnica destacable es el empaquetado en un unico archivo de 912 tensores (incluida la tabla PLE y la capa MTP), que elimina la necesidad de shards `-00002` o del flag `--ple`. El autor reporta que los 912 tensores coinciden byte a byte (via SHA-256) con el split de dos partes usado en sus tablas de benchmark.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo thinking activable (`--reasoning on`, `--reasoning-effort high|low`) y presupuesto de razonamiento configurable (`--reasoning-budget`).
- Generacion de codigo, incluida la resolucion de tareas de programacion dificiles (el autor reporta resultados en una prueba propia denominada "hard coding A").
- Decodificacion especulativa mediante la capa MTP integrada (`--spec-type draft-mtp --spec-draft-n-max 1`), con ~16% de aceleracion medida.
- Soporte multilingue (tags `en` y `multilingual`).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidad de vision: existen archivos `mmproj` upstream para la arquitectura base, pero la entrada de imagen no se ha evaluado en esta build.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local en estaciones de trabajo de 24 GB: con 11.030 MiB de pico a 65.536 tokens de contexto y 40,9 tok/s a 8k, el modelo puede mantener sesiones largas de refactorizacion o depuracion sin salir de la maquina.
- Generacion de codigo en pipelines de CI/CD: al ejecutarse en llama.cpp con un unico archivo GGUF, se puede invocar desde `llama-server` como servicio local para revisiones automaticas de parches o generacion de tests.
- Razonamiento con presupuesto controlado: el flag `--reasoning-budget` permite acotar el coste de la fase de pensamiento en tareas de matematicas o logica, algo util en entornos con latencia objetivo.
- Despliegue en Apple Silicon con Metal: el autor verifico la carga con 42/42 capas en GPU y la tabla PLE en CPU, lo que permite servir el modelo en un Mac de 24 GB sin cuantizacion adicional del KV cache mas alla de q8_0.
- Evaluacion comparativa de poda de expertos: investigadores que estudien el impacto de recortar de 256 a 192 expertos pueden usar este checkpoint como referencia reproducible (checksum SHA-256 publicado).
- Servicio conversacional multilingue de baja concurrencia: con `-np 1` y contexto de 65k, encaja en escenarios de un solo usuario o pocas sesiones simultaneas donde la memoria es la restriccion principal.
- Aceleracion mediante decodificacion especulativa: en tareas de codigo dificiles, activar la capa MTP aporta ~16% de velocidad a cambio de +638 MiB, util cuando la latencia importa mas que el margen de memoria.

## Benchmarks y rendimiento

El autor publica mediciones en su model card, todas ejecutadas con llama.cpp b13002 en Apple Silicon (24 GB), thinking activado con `--reasoning-budget 2048`, cache KV q8_0, PLE en CPU, muestreo con semilla (`temperature 1.0`, `top_p 0.95`, `top_k 20`, `min_p 0`, sin penalizaciones; semillas `20261205` y `20261211`), limite de respuesta de 8.192 tokens y contexto de 32.768 tokens.

| Metrica | Valor |
|---|---|
| Pico de memoria total (65.536 ctx, q8_0 KV, PLE en CPU) | 11.030 MiB (10,8 GiB) |
| Velocidad a 8k de contexto | 40,9 tok/s |
| Velocidad a 32k de contexto | 39,1 tok/s |
| Split de dos partes (referencia) | 10.999 MiB, 41,1 / 39,3 tok/s |
| Decodificacion especulativa con MTP | ~16% mas rapida, +638 MiB |
| "hard coding A" (dos semillas) | 43/80 vs 29/80 intentos (comparado con UD-IQ1_S) |
| "hard coding A" con MTP | 34/80 vs 43/80 (diferencia no estadisticamente separada) |

El autor advierte que todas las puntuaciones, salvo la fila de 4096 de su tabla de ajustes, se midieron con el thinking limitado a 2.048 tokens, y que las comparaciones con UD-IQ1_S y UD-IQ1_M usaron el sampler de thinking de Qwen en lugar de los ajustes recomendados por Unsloth para esos archivos. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 11.030 MiB (10,8 GiB) de pico total con 65.536 tokens de contexto, cache KV q8_0 y PLE en CPU; ~9,6 GiB activos mas KV cache en GPU segun el autor.
- GPU recomendadas: Apple Silicon con Metal (verificado en un equipo de 24 GB); no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en equipos con al menos 12 GB de VRAM si se mantiene la tabla PLE en CPU; con 24 GB hay margen para contexto largo y cache KV en q8_0.
- Opciones de despliegue: llama.cpp b13002 o superior (requisito explicito por el soporte Qwen4 MoE); `llama-server` y `llama-cli` (este ultimo no fue probado en este archivo por el autor). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 40,9 tok/s a 8k y 39,1 tok/s a 32k en Apple Silicon; ~16% adicional con decodificacion especulativa MTP.
- Flags relevantes: `--load-mode mmap --lazy-mode on --cache-ram 0 -ot per_layer_token_embd=CPU -c 65536 -ctk q8_0 -ctv q8_0 -np 1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-192E-11G-GGUF (este) | 48.116.926.336 totales, 192/256 expertos | 65.536 | 40,9 / 39,1 tok/s; 43/80 en hard coding A | Apache-2.0 | Hugging Face, GGUF unico |
| Qwen/Qwen4-35B-A3B (base) | no disponible en la informacion | no disponible | no disponible | Apache-2.0 | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (fuente de la tabla PLE) |
| UD-IQ1_S (variante 192E de Qwen4-35B-A3B) | no disponible | no disponible | 29/80 en hard coding A (comparacion del autor) | Apache-2.0 (derivada) | Publicada por terceros |
| UD-IQ1_M (variante 192E de Qwen4-35B-A3B) | no disponible | no disponible | no disponible | Apache-2.0 (derivada) | Publicada por terceros |

El autor menciona otras builds de 192 expertos de Qwen4-35B-A3B publicadas antes (Jakevin y Privoid), sin datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- La poda de 256 a 192 expertos es una modificacion de pesos: el comportamiento puede degradarse respecto al modelo base en dominios no evaluados, y el autor no publica una comparacion completa contra el original.
- Los benchmarks propios se limitan a una tarea ("hard coding A") con 80 intentos y dos semillas; la diferencia con MTP (34/80 vs 43/80) no esta estadisticamente separada segun el propio autor.
- Las comparaciones con UD-IQ1_S y UD-IQ1_M usaron ajustes de sampler distintos a los recomendados por Unsloth, lo que puede sesgar la comparativa.
- Todas las puntuaciones, salvo la fila de 4096, se midieron con thinking limitado a 2.048 tokens; el rendimiento con presupuestos mayores no esta caracterizado.
- La entrada de imagen (`--mmproj`) no ha sido evaluada en esta build, aunque existan archivos mmproj upstream.
- `llama-cli` y `-ngl 99` no fueron probados en este archivo; el soporte esta verificado solo con `llama-server` en llama.cpp b13002.
- Requiere llama.cpp b13002 o superior con soporte Qwen4 MoE; versiones anteriores no cargaran el modelo correctamente.
- Licencia Apache-2.0: uso comercial permitido, pero la seccion 4(b) obliga a notificar las modificaciones (la poda de expertos) y a conservar avisos de atribucion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; no hay datos sobre sesgos.
- El modelo esta etiquetado como `en` y `multilingual`, pero no se detalla que idiomas concretos cubre ni su calidad relativa.

## Enlaces

- Hugging Face: https://huggingface.co/Coeloyannisairesearch/Qwen4-35B-A3B-192E-11G-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fuente de la tabla PLE: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio llama.cpp (requerido, b13002 o superior): no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada
