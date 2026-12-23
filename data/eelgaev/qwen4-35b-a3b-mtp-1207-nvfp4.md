# eelgaev/Qwen4-35B-A3B-MTP-1207-NVFP4

## Resumen

`eelgaev/Qwen4-35B-A3B-MTP-1207-NVFP4` es una cabeza de predicción multi-token (MTP, multi-token prediction) extraída del modelo Qwen4-35B-A3B de Qwen, correspondiente al commit "Update MTP weights (1207)" del 7 de diciembre de 2026, y cuantizada por el usuario eelgaev. No es un modelo generativo completo: es un modelo borrador (draft model) que se usa junto con el modelo objetivo Qwen4-35B-A3B para acelerar la decodificación mediante decodificación especulativa.

El repositorio contiene únicamente la cabeza MTP, con sus 256 expertos enrutados cuantizados en NVFP4 y el resto de tensores en BF16 tal como los distribuye Qwen. El tamaño del repositorio es de 0,6 GB (0,56 GB según la model card), frente a los 1,72 GB de la versión BF16 equivalente, lo que supone un ahorro de aproximadamente 1,1 GB de memoria sin pérdida de velocidad ni cambios en la salida verificada.

Su relevancia radica en que la primera versión de la cabeza MTP de Qwen4-35B-A3B redactaba bien durante unos tres tokens y después colapsaba; la actualización de diciembre de 2026 mantiene la aceptación mucho más profunda. La mayoría de las copias del modelo base todavía incluyen la cabeza antigua, por lo que este repositorio permite incorporar la nueva a un checkpoint ya existente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza MTP (multi-token prediction) de un modelo MoE Qwen4-35B-A3B; 256 expertos enrutados por capa |
| Parametros totales | No disponible (el recuento del repositorio no está verificado y no debe inferirse de él) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la CLI de ejemplo de Legion usa `--ctx-size 131072` para el modelo objetivo) |
| Tipos de cuantizacion | NVFP4 (W4A16) en los expertos enrutados; BF16 en el resto de tensores |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (layout NVFP4 de NVIDIA ModelOpt) |

## Arquitectura y entrenamiento

La cabeza MTP forma parte de la arquitectura MoE de Qwen4-35B-A3B. En concreto, este repositorio incluye la capa MTP con sus 256 expertos enrutados (`mtp.layers.0.mlp.experts.{0..255}.{gate,up,down}_proj`). Los expertos enrutados están cuantizados en NVFP4 con el layout de checkpoint de NVIDIA ModelOpt, el mismo que emplea el trunk del checkpoint NVFP4 de RadixArk. El resto de componentes —atención (q/k/v/o y el indexer), el experto compartido y su gate, el router, los mezcladores de hiperconexión, `fc_embedding`/`fc_hidden` y las normas— permanecen en BF16 byte a byte tal como los publica Qwen.

La cuantización se realizó con la herramienta `legion st mtp-nvfp4` (PR #536 de Legion) sobre los archivos del repositorio BF16 (`model.safetensors` con sha256 `bd766cde5271c89ee08cee9a9b16545ccbb0dbee91bbef37283e90db41ec4e57`), de forma determinista. Se aplica la receta estándar de NVFP4: `weight_scale_2 = amax / (6 * 448)` por proyección de experto (gate y up comparten escala, down tiene la suya), escala E4M3 por cada 16 elementos (`amax16 / 6 / weight_scale_2`) y código E2M1 por elemento, con redondeo al par más cercano y saturación. No se emplean datos de calibración ni búsqueda tipo GPTQ/AWQ. Las activaciones no están calibradas, por lo que no existe `input_scale`; `config.json` declara los expertos como `W4A16_NVFP4`.

## Capacidades

- Decodificación especulativa como modelo borrador (draft model) para Qwen4-35B-A3B: propone tokens que el modelo objetivo verifica después.
- Predicción multi-token (MTP): genera varios tokens candidatos por paso de decodificación.
- Aceptación profunda de borradores gracias a la cabeza actualizada de 2026-12-07 (la primera cabeza colapsaba tras unos tres tokens).
- Integración con el motor Legion mediante `--spec mtp --spec-draft <repo>`.
- Compatibilidad con modelos objetivo en GGUF (por ejemplo Q5_K_M) y en NVFP4 (checkpoint de RadixArk).
- No es un modelo de generación autónomo: no genera texto por sí solo ni soporta tool calling, visión, audio ni razonamiento multi-paso de forma independiente.

## Casos de uso

- Aceleración de la inferencia de Qwen4-35B-A3B en un DGX Spark: la cabeza NVFP4 mantiene la velocidad de la BF16 (1,000x en Q5_K_M y 0,986x en NVFP4 sobre nueve prompts de un usuario) con 1,1 GB menos de memoria, lo que permite servir el modelo con mayor margen en los 128 GB de memoria unificada del GB10.
- Servicio de chat multi-turno con caché de prefijo: con 3 chats simultáneos se midieron 81,7 / 109,6 / 87,3 tok/s en Q5_K_M y 69,6 / 107,3 / 81,2 tok/s en NVFP4, adecuado para atender varias conversaciones concurrentes en un único nodo.
- Despliegue con 16 usuarios concurrentes: se alcanzaron 143,5 / 266,1 tok/s (Q5_K_M) y 139,6 / 313,4 tok/s (NVFP4), útil para entornos de desarrollo compartido o prototipos de atención al cliente.
- Generación estructurada (JSON) y tareas de conteo: la suite de Legion mide 190,5 / 129,6 tok/s en Q5_K_M y 198,9 / 111,8 tok/s en NVFP4, frente a 94,7 / 80,4 tok/s de la cabeza original con los mismos flags, lo que la hace adecuada para pipelines que exigen salida estructurada.
- Actualización de checkpoints existentes sin reentrenar: los repositorios creados antes de la actualización de la cabeza pueden incorporar esta versión para mejorar la aceptación de borradores en producción.
- Inferencia con contexto largo: la configuración de ejemplo usa 128K tokens de contexto (`--ctx-size 131072`), apta para análisis de documentos extensos con decodificación especulativa.
- Evaluación reproducible: la cuantización es determinista y la salida con ancho de borrador fijo (`--spec-fixed --spec-k 3 --spec-p-min 0`) es byte a byte idéntica a la de la cabeza BF16 en 6 prompts y 3 chats por objetivo, lo que facilita validaciones de regresión.

## Benchmarks y rendimiento

Mediciones de la model card con Legion, tok/s de decodificación, 1 usuario salvo indicación, mediana de dos servidores por fila, misma sesión, en un NVIDIA DGX Spark (GB10, 128 GB de memoria unificada):

| Modelo objetivo | Cabeza MTP | count / JSON | LRU / IPv4 | cache / story | 3 chats | 4 / 16 usuarios | Pesos cargados |
|--|--|--|--|--|--|--|--:|
| Q5_K_M GGUF | BF16 | 187,4 / 133,4 | 101,2 / 129,3 | 82,5 / 66,1 | 83,2 / 108,7 / 92,2 | 140,2 / 259,3 | 27,09 GiB |
| Q5_K_M GGUF | esta (NVFP4) | 190,5 / 129,6 | 100,3 / 128,9 | 83,6 / 71,1 | 81,7 / 109,6 / 87,3 | 143,5 / 266,1 | 26,01 GiB |
| RadixArk NVFP4 | BF16 | 200,4 / 114,1 | 101,5 / 116,1 | 71,1 / 51,7 | 71,3 / 102,7 / 79,3 | 142,8 / 304,1 | 23,79 GiB |
| RadixArk NVFP4 | esta (NVFP4) | 198,9 / 111,8 | 94,3 / 111,2 | 68,7 / 52,2 | 69,6 / 107,3 / 81,2 | 139,6 / 313,4 | 22,71 GiB |

Otros datos de rendimiento:

| Metrica | Valor |
|---|---|
| Velocidad relativa a la cabeza BF16 (9 prompts, 1 usuario) | 1,000x (Q5_K_M) y 0,986x (NVFP4) |
| Aceptación por posición de borrador | Dentro de unos pocos puntos de la cabeza BF16 |
| Prefill 8K (Q5_K_M) | 3.149 vs 3.137 tok/s |
| Prefill 8K (NVFP4) | 4.124 vs 4.126 tok/s |
| Cabeza original con los mismos flags (RadixArk NVFP4) | count 94,7 / JSON 80,4 |

Prompts: suite estructurada / código / prosa / chat de Legion, temperatura 0, 256 tokens por prompt y 384 por chat. La salida con `--spec-fixed --spec-k 3 --spec-p-min 0` es byte a byte idéntica a la de la cabeza BF16 en ambos objetivos.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 0,56 GB en disco, frente a 1,72 GB de la cabeza BF16. En las mediciones, los pesos cargados pasan de 27,09 a 26,01 GiB (Q5_K_M) y de 23,79 a 22,71 GiB (RadixArk NVFP4), lo que supone unos 1,1 GB menos de memoria.
- Hardware de referencia: un NVIDIA DGX Spark (GB10, 128 GB de memoria unificada). No se han publicado mediciones en otras GPU.
- GPU recomendadas: no disponibles más allá del DGX Spark; al ser una cabeza MTP de un MoE de 35B, el requisito real vendrá marcado por el modelo objetivo que se sirva junto a ella.
- GPU de consumo: no disponible; no hay datos publicados sobre RTX 4090 u otras consumer GPU.
- Despliegue: Legion (motor de referencia), con soporte de cabezas safetensors mediante `--spec-draft` (PR #520). La CLI de ejemplo es `legion serve --model <target> --device cuda --max-seqs 16 --ctx-size 131072 --prefix-cache-states 0 --spec mtp --spec-draft <this repo> --spec-draft-vocab-list builtin --spec-draft-vocab-conv on --spec-pad-longest on --spec-chain-stop on`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de benchmarks (entre 68,7 y 198,9 tok/s según prompt y objetivo en un usuario; hasta 313,4 tok/s con 16 usuarios en NVFP4).

## Comparativa con modelos similares

| Modelo | Tipo | Tamano en disco | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eelgaev/Qwen4-35B-A3B-MTP-1207-NVFP4 (esta) | Cabeza MTP, solo head | 0,56 GB | NVFP4 en expertos, BF16 en resto | apache-2.0 | Hugging Face, 111 descargas |
| eelgaev/Qwen4-35B-A3B-MTP-1207 | Cabeza MTP, solo head | 1,72 GB | BF16 | apache-2.0 (segun el modelo base) | Hugging Face |
| Cabeza MTP original de Qwen4-35B-A3B | Cabeza MTP incluida en el modelo | No disponible por separado | BF16 | apache-2.0 (modelo base) | Incluida en copias previas al 2026-12-07 |

Respecto a la cabeza BF16 del mismo autor, esta versión es byte a byte equivalente en salida verificada con ancho de borrador fijo, rinde a 1,000x (Q5_K_M) y 0,986x (NVFP4) de su velocidad y ahorra 1,1 GB. Frente a la cabeza original de Qwen, la actualización de 2026-12-07 mantiene la aceptación mucho más profunda: con los mismos flags, la original obtiene count 94,7 / JSON 80,4 tok/s en RadixArk NVFP4, frente a 198,9 / 111,8 de esta cabeza.

## Limitaciones y advertencias

- No es un modelo autónomo: solo funciona como borrador de decodificación especulativa junto a un modelo objetivo Qwen4-35B-A3B compatible.
- Las activaciones no están calibradas y no existe `input_scale`; los motores que exigen `input_scale` para capas MoE en NVFP4 pueden no cargar esta cabeza. En ese caso debe usarse el repositorio BF16.
- La cuantización NVFP4 solo afecta a los expertos enrutados; no se ha evaluado el impacto de la cuantización en tareas fuera de la suite de Legion.
- Los datos de rendimiento proceden de un único tipo de hardware (DGX Spark, GB10) y de una suite concreta de prompts (temperatura 0, 256/384 tokens); no hay mediciones en otras GPU ni con otros motores.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir el tamaño del modelo ni la VRAM necesaria.
- Idiomas soportados no disponibles en la información proporcionada.
- Licencia apache-2.0 para esta cabeza; el uso comercial del modelo objetivo depende de la licencia de Qwen4-35B-A3B, que no se detalla en la información disponible.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un borrador, la verificación la realiza siempre el modelo objetivo.
- La cabeza está pensada para el commit "Update MTP weights (1207)"; usarla con checkpoints que ya incluyan esa actualización puede ser redundante o incompatible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eelgaev/Qwen4-35B-A3B-MTP-1207-NVFP4
- Repositorio BF16 de la misma cabeza: https://huggingface.co/eelgaev/Qwen4-35B-A3B-MTP-1207
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Legion: https://github.com/eelgaev/Legion
- PR #520 de Legion (soporte de cabezas safetensors en `--spec-draft`): https://github.com/eelgaev/Legion/pull/520
- PR #536 de Legion (conversor `legion st mtp-nvfp4`): https://github.com/eelgaev/Legion/pull/536
- Objetivo GGUF de ejemplo: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Objetivo NVFP4 de ejemplo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
