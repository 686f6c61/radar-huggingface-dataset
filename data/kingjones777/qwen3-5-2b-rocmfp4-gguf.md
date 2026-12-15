# kingjones777/Qwen3.5-2B-ROCmFP4-GGUF

## Resumen

Qwen3.5-2B-ROCmFP4-GGUF es una cuantizacion en formato GGUF del modelo multimodal Qwen/Qwen3.5-2B, publicada por el usuario kingjones777. El modelo base pertenece a la familia Qwen3.5 de Alibaba y esta orientado a tareas de imagen-texto-a-texto (pipeline image-text-to-text), con un total de 1.881.825.088 parametros. La cuantizacion emplea los formatos ROCmFP4 y ROCmFPX, disenados especificamente para acelerar la inferencia en GPUs AMD con arquitectura gfx1151 (Strix Halo, Ryzen AI Max+ 395).

El repositorio incluye cuatro variantes cuantizadas (102, 111, 114 y 115) junto con un proyector multimodal `mmproj-BF16.gguf` para entrada de imagen. La relevancia de esta publicacion radica en que es la primera cuantizacion ROCmFP4/ROCmFPX de este modelo base, construida directamente desde el GGUF BF16 del Hub sin reconversion, y verificada individualmente en hardware real. Requiere un fork especifico de llama.cpp (ROCmFPX) o el motor Super Roc, por lo que no es compatible con builds estandar de llama.cpp, Ollama o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 1.881.825.088 (aproximadamente 1,88 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (segun configuracion de ejecucion documentada) |
| Tipos de cuantizacion | ROCmFP4 (ftype 102), ROCmFPX (ftypes 111, 114, 115) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-2B es un modelo multimodal de aproximadamente 1,88 mil millones de parametros que procesa entradas de imagen y texto para generar texto. La model card no proporciona detalles sobre la arquitectura interna (numero de capas, dimensiones de atencion, mecanismo de atencion), datos de entrenamiento, numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO. Lo que si se documenta es que el modelo emplea embeddings atados (tied embeddings): no existe el tensor `output.weight`, por lo que la proteccion de la cabeza de salida depende unicamente de `--token-embedding-type`.

La cuantizacion se realizo con la pila ROCmFPX sobre el GGUF BF16 publicado en el Hub, sin reconversion del modelo original. Se generaron cuatro variantes con diferentes relaciones de compresion y recetas (COHERENT y AGENT), todas auditadas por nombre exacto de tensor. La receta AGENT busca aumentar la aceptacion de borradores especulativos, pero como Qwen3.5-2B no incluye drafter MTP/EAGLE, ese beneficio no es aplicable en la practica.

## Capacidades

- Generacion de texto conversacional y multimodal (entrada de imagen y texto, salida de texto).
- Razonamiento con modo de pensamiento (thinking) controlable mediante `chat_template_kwargs.enable_thinking`; por defecto puede desactivarse con `--think off`.
- Soporte de tool calling / function calling: la model card reporta 7/8 en llamadas requeridas y 7/8 en modo automatico.
- Capacidad de agente y razonamiento multi-paso (segun la receta AGENT y las pruebas de tool calls).
- Procesamiento de contexto largo: se ha cargado con 131.072 tokens de contexto.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Vision: el pipeline es image-text-to-text y se incluye `mmproj-BF16.gguf`, pero la build medida en Super Roc 0.20.0 reporta vision como no soportada.

## Casos de uso

- Asistente conversacional local en Strix Halo: el modelo puede gestionar conversaciones multi-turno con hasta 131.072 tokens de contexto, con una velocidad de generacion de 127 tok/s a 1k de prompt y 110,15 tok/s a 8k, lo que lo hace adecuado para uso interactivo en un Ryzen AI Max+ 395.
- Automatizacion de agentes con tool calling: la tasa de exito de 7/8 en llamadas a herramientas permite integrarlo en flujos de agente que invocan APIs o funciones externas, aunque requiere validacion adicional en produccion.
- Generacion de codigo asistida: el modelo alcanza 129,2 tok/s en generacion de codigo (media de dos prompts), adecuado para autocompletado y generacion de fragmentos en entornos de desarrollo locales.
- Procesamiento de documentos con contexto largo: con 131.072 tokens de contexto y cache de prompt (6962 de 6986 tokens cacheados en el segundo turno), es viable para resumir o consultar documentos extensos en local.
- Despliegue en entornos con GPU AMD y memoria unificada: al estar disenado para gfx1151 y ocupar aproximadamente 1,12 GiB en la variante 4-bit, encaja en equipos con 128 GB de memoria unificada sin necesidad de GPU dedicada de gran VRAM.
- Integracion via Lemonade: la model card documenta el uso con Lemonade (`lemonade pull Qwen3.5-2B-ROCmFP4`), lo que facilita su incorporacion en flujos de trabajo locales ya existentes.
- Servidor local compatible con API: el comando `superroc serve` expone el modelo en `127.0.0.1:8080` con nombre servido `qwen3.5-2b`, util para prototipos y pruebas de integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta metricas de rendimiento de inferencia medidas en hardware real:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 1 s |
| Prompt tok/s (p1k) | 3865,5 |
| Prompt tok/s (p8k) | 515,8 |
| Generacion tok/s (p1k) | 127,0 |
| Generacion tok/s (p8k) | 110,15 |
| Generacion de codigo tok/s | 129,2 (media de 2 prompts) |
| Tool calls (requeridas / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheado / prompt) | 6962 / 6986 |
| Contexto cargado | 131.072 tokens |
| Vision | No soportada por esta build |
| Drafter | Desactivado |

Rendimiento por variante (Ryzen AI Max+ 395, 128 GB unificada, `-ngl 999 -c 4096 -fa on -fit off`, 300 tokens, mediana de 3):

| ftype | Variante | Tamano | token_embd | Decode (tok/s) | Correctitud |
|---|---|---|---|---|---|
| 102 | Q4_0_ROCMFP4_COHERENT | 1,12 GiB | Q6_K | 106,44 | 3/3 |
| 114 | Q6_0_ROCMFPX_AGENT | 1,68 GiB | Q8_0 | 75,05 | 3/3 |
| 111 | Q8_0_ROCMFPX | 1,83 GiB | Q8_0 | 77,38 | 3/3 |
| 115 | Q8_0_ROCMFPX_AGENT | 1,85 GiB | Q8_0 | 76,77 | 3/3 |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: entre 1,12 GiB (variante 4-bit, ftype 102) y 1,85 GiB (variante 8-bit AGENT, ftype 115), mas el proyector `mmproj-BF16.gguf` para entrada de imagen.
- GPU objetivo: AMD Strix Halo (gfx1151), Ryzen AI Max+ 395 con 128 GB de memoria unificada. Las metricas reportadas se midieron exclusivamente en este hardware.
- Compatibilidad con GPU consumer: el modelo esta disenado para memoria unificada de APU AMD; no se documenta compatibilidad con GPUs NVIDIA (A100, H100, RTX 4090) ni con otras GPUs AMD distintas de gfx1151.
- Opciones de despliegue: Super Roc 0.20.0 (motor local para Strix Halo), fork ROCmFPX de llama.cpp, y Lemonade configurado con el binario ROCm (`lemonade config set llamacpp.rocm_bin=/opt/superroc/lemonade`). No es compatible con llama.cpp estandar, Ollama ni LM Studio.
- Latencia y throughput: prompt processing de 3865,5 tok/s a 1k y 515,8 tok/s a 8k; generacion de 127 tok/s a 1k y 110,15 tok/s a 8k; generacion de codigo de 129,2 tok/s. Tiempo de carga de 1 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-ROCmFP4-GGUF (este) | 1,88 mil millones | 131.072 | GGUF (ROCmFP4/ROCmFPX) | Apache 2.0 | Hugging Face, requiere build ROCmFPX o Super Roc |
| Qwen/Qwen3.5-2B (base) | 1,88 mil millones | No disponible | BF16 GGUF / safetensors | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GGUF de Qwen3.5-2B | 1,88 mil millones | No disponible | GGUF estandar | Apache 2.0 | No disponible en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere un build de llama.cpp compatible con ROCmFPX o el motor Super Roc; no carga en llama.cpp estandar, Ollama ni LM Studio.
- La build medida en Super Roc 0.20.0 reporta vision como no soportada, pese a que el pipeline es image-text-to-text y se incluye `mmproj-BF16.gguf`; la entrada de imagen requiere `-fa off`.
- La variante `Q6_0_ROCMFPX_AGENT` (ftype 114) es la opcion mas debil: es mas grande que la 4-bit y mas lenta que la 8-bit estandar; la receta AGENT no aporta beneficio porque Qwen3.5-2B no incluye drafter MTP/EAGLE.
- El modelo base emplea tied embeddings sin tensor `output.weight`, por lo que `--output-tensor-type` es un no-op silencioso; la proteccion de la cabeza depende de `--token-embedding-type`.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero las metricas de rendimiento solo se han verificado en Ryzen AI Max+ 395 con 128 GB; el comportamiento en otro hardware no esta documentado.
- El modelo tiene 752 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.
- No se han publicado resultados de benchmarks estandar, por lo que no es posible comparar su calidad frente a alternativas con datos objetivos.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-2B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- ROCmFPX (fork de llama.cpp): https://github.com/charlie12345/ROCmFPX
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Perfil de Donato Capitella (builds ROCmFPX para Strix Halo): https://github.com/kyuz0
