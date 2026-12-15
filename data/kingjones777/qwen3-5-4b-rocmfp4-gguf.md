# kingjones777/Qwen3.5-4B-ROCmFP4-GGUF

## Resumen

Qwen3.5-4B-ROCmFP4-GGUF es una cuantizacion en formato GGUF del modelo multimodal Qwen/Qwen3.5-4B, publicada por el usuario kingjones777. El artefacto emplea los formatos de cuantizacion ROCmFP4 y ROCmFPX, disenados especificamente para GPUs AMD con arquitectura gfx1151 (Strix Halo, Ryzen AI Max+ 395) y un fork de llama.cpp llamado ROCmFPX. El modelo base tiene 4.205.751.296 parametros y esta orientado a tareas image-text-to-text y conversacionales.

La relevancia de esta ficha radica en que es la primera cuantizacion ROCmFP4/ROCmFPX publicada para Qwen3.5-4B, con cuatro variantes verificadas individualmente en hardware real. El autor reporta metricas de rendimiento muy altas en Strix Halo (hasta 2077 tok/s de prompt processing y 63.7 tok/s de generacion), lo que la convierte en una opcion interesante para despliegue local en equipos AMD con memoria unificada. La licencia es Apache 2.0, heredada del modelo base.

Es importante senalar que estos ficheros requieren un build de llama.cpp compatible con ROCmFPX y no cargaran en llama.cpp estandar, Ollama ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-4B, multimodal image-text-to-text) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo de ejecucion) |
| Tipos de cuantizacion | ROCmFP4 (ftype 102), ROCmFPX Q6_0 (ftype 114), ROCmFPX Q8_0 (ftype 111 y 115) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj-BF16.gguf para entrada de imagen) |

Variantes publicadas:

| Fichero | ftype | Tamano | token_embd | Decode (t/s) | Correctness |
|---|---|---|---|---|---|
| Qwen3.5-4B-Q4_0_ROCMFP4_COHERENT.gguf | 102 | 2,37 GiB | Q6_K | 55,57 | 3/3 |
| Qwen3.5-4B-Q6_0_ROCMFPX_AGENT.gguf | 114 | 3,67 GiB | Q8_0 | 37,13 | 3/3 |
| Qwen3.5-4B-Q8_0_ROCMFPX.gguf | 111 | 4,07 GiB | Q8_0 | 37,25 | 3/3 |
| Qwen3.5-4B-Q8_0_ROCMFPX_AGENT.gguf | 115 | 4,12 GiB | Q8_0 | 36,92 | 3/3 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Qwen3.5-4B en la informacion proporcionada. Se sabe que es un modelo multimodal de tipo image-text-to-text con 4.205.751.296 parametros y embeddings atados (tied embeddings), lo que implica que no existe tensor `output.weight` y que la proteccion de la cabeza se realiza mediante `--token-embedding-type` en lugar de `--output-tensor-type`.

La cuantizacion se ha realizado a partir del GGUF BF16 del Hub, sin reconversion adicional, y cada artefacto ha sido auditado por nombre exacto de tensor y verificado en hardware real. El stack de cuantizacion es ROCmFPX, un fork de llama.cpp orientado a formatos ROCm-FP4. El modelo base no incluye drafter MTP/EAGLE, por lo que las metricas de decodificacion reportadas corresponden a la inferencia desplegada sin decodificacion especulativa.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Capacidad multimodal image-text-to-text (requiere el fichero mmproj-BF16.gguf y `-fa off`).
- Tool calling / function calling: el autor reporta 7/8 en modo required y 7/8 en modo auto.
- Modo thinking: desactivado por defecto en el comando de ejemplo, activable por peticion mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Cache de prompt: en el segundo turno se reportan 6962 tokens cacheados de 6986 tokens de prompt.
- Contexto largo: hasta 131.072 tokens cargados en el ejemplo de ejecucion.
- Idiomas soportados: no disponible.

## Casos de uso

- Inferencia local en equipos Strix Halo: el modelo esta optimizado para Ryzen AI Max+ 395 con 128 GB de memoria unificada y el motor Super Roc, ofreciendo 55-64 tok/s de generacion en el quant de 4 bits.
- Asistentes conversacionales con contexto largo: la ventana de 131.072 tokens permite mantener conversaciones extensas con historial completo y cache de prompt eficiente (6962/6986 tokens cacheados en el segundo turno).
- Pipelines de generacion de codigo: el autor reporta 64,5 tok/s en generacion de codigo (media de 2 prompts), adecuado para autocompletado y generacion asistida en local.
- Integracion con tool calling: los 7/8 de acierto en tool calls permiten usar el modelo en agentes que invocan funciones externas dentro de un flujo controlado.
- Despliegue via Lemonade: el autor documenta un flujo de instalacion con `lemonade config`, `lemonade pull` y `lemonade chat` para usuarios de ese entorno.
- Experimentacion con cuantizacion ROCmFP4/ROCmFPX: util para investigadores que evaluan formatos de cuantizacion de 4 bits en GPUs AMD y comparan fidelidad (3/3 correctness en todas las variantes) frente a Q8.
- Procesamiento de imagenes con texto: aunque el build medido reporta vision no soportada, el fichero mmproj-BF16.gguf esta incluido para entrada de imagen con `-fa off` en builds compatibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente reporta metricas de inferencia medidas en hardware real:

| Metrica | Valor |
|---|---|
| Tiempo de carga (s) | 2 |
| Prompt tok/s (p1k) | 2077,3 |
| Prompt tok/s (p8k) | 2086,9 |
| Generacion tok/s (p1k) | 63,7 |
| Generacion tok/s (p8k) | 57,03 |
| Generacion de codigo tok/s | 64,5 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cached / prompt tokens) | 6962 / 6986 |
| Contexto cargado | 131.072 tokens |
| Vision | no soportada por este build |
| Drafter | off |

Hardware de medida: Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0 (release candidate), una peticion a la vez, medido el 2026-11-23. Para la tabla de decode por variante se uso `-ngl 999 -c 4096 -fa on -fit off`, 300 tokens, warm-up descartado, mediana de 3 ejecuciones.

## Requisitos de hardware

- VRAM/memoria estimada: entre 2,37 GiB (variante 4-bit) y 4,12 GiB (variante Q8_0 AGENT) para los pesos, mas el mmproj-BF16.gguf para entrada de imagen.
- GPU recomendada: AMD Strix Halo (gfx1151), Ryzen AI Max+ 395 con 128 GB de memoria unificada. Es el unico hardware verificado por el autor.
- Compatibilidad con GPU consumer: no se reportan pruebas en GPUs NVIDIA ni en otras AMD; los ficheros requieren un build de llama.cpp con soporte ROCmFPX.
- Opciones de despliegue: Super Roc (motor del autor), build de llama.cpp con ROCmFPX, y Lemonade configurado con `llamacpp.rocm_bin=/opt/superroc/lemonade`. No cargan en llama.cpp estandar, Ollama ni LM Studio.
- Latencia y throughput: carga en 2 s; prompt processing 2077-2087 tok/s; generacion 55,57 tok/s (4-bit) y 37,13-37,25 tok/s (Q8/Q6) en la prueba de 300 tokens; 63,7 tok/s (p1k) y 57,03 tok/s (p8k) en la medicion de Super Roc.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-ROCmFP4-GGUF (este) | 4.205.751.296 | 131.072 tokens (configurado) | 55,57 tok/s decode en Strix Halo (4-bit) | Apache 2.0 | GGUF, requiere ROCmFPX |
| Qwen/Qwen3.5-4B (base) | 4.205.751.296 | no disponible en la informacion | no disponible | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GGUF de Qwen3.5-4B | 4.205.751.296 | no disponible | no disponible | Apache 2.0 | no disponible en la informacion |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere un build de llama.cpp compatible con ROCmFPX; no funciona en llama.cpp estandar, Ollama ni LM Studio.
- Orientado exclusivamente a AMD Strix Halo (gfx1151); no hay pruebas en otras GPUs.
- La variante Q6_0_ROCMFPX_AGENT (ftype 114) es la opcion mas debil segun el autor: es mas grande que la de 4 bits y mas lenta que la Q8_0 simple. La receta AGENT no aporta beneficio porque Qwen3.5-4B no incluye drafter.
- El build medido no soporta vision, aunque se incluye mmproj-BF16.gguf para builds compatibles con `-fa off`.
- Los embeddings estan atados (no existe `output.weight`), por lo que `--output-tensor-type` es un no-op silencioso; la proteccion de la cabeza debe hacerse con `--token-embedding-type`.
- No se reportan datos de sesgos, alucinacion ni calidad multilingue en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el stack de cuantizacion tienen sus propias condiciones que deben verificarse.
- Las metricas de rendimiento se han medido con una sola peticion simultanea; el throughput en concurrencia no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-4B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- ROCmFPX (stack de cuantizacion): https://github.com/charlie12345/ROCmFPX
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
