# kingjones777/Qwen3.5-9B-ROCmFP4-GGUF

## Resumen

Qwen3.5-9B-ROCmFP4-GGUF es una cuantizacion en formato GGUF del modelo multimodal Qwen/Qwen3.5-9B, publicada por el usuario kingjones777. No es un modelo entrenado desde cero, sino un derivado cuantizado del modelo base de Qwen, orientado especificamente a GPUs AMD con arquitectura RDNA 3.5 (gfx1151, chip Strix Halo / Ryzen AI Max+ 395) mediante los tipos de tensor FP4 y FP8 propietarios del fork ROCmFPX de llama.cpp.

El modelo conserva la naturaleza multimodal del original (pipeline image-text-to-text) e incluye un proyector `mmproj-BF16.gguf` para vision. Con 8.953.803.264 parametros (aproximadamente 9B), soporta una ventana de contexto de 131.072 tokens y se distribuye en cuatro variantes de cuantizacion con tamanos entre 5,19 GiB y 8,77 GiB. Su relevancia radica en que habilita inferencia local de un modelo de 9B con vision y contexto largo en hardware AMD integrado de consumo, con velocidades de generacion de hasta 40 tok/s en el hardware objetivo.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones, aunque los tipos de tensor FP4/FP8 requieren un build de llama.cpp con soporte ROCmFPX (no funcionan en llama.cpp mainline).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 131.072 tokens (cargados y verificados en la model card) |
| Tipos de cuantizacion | Q4_0 ROCMFP4 (ftype 102, 5,19 GiB), Q6_0 ROCMFPX (ftype 114, 7,90 GiB), Q8_0 ROCMFPX (ftype 111, 8,67 GiB), Q8_0 ROCMFPX AGENT (ftype 115, 8,77 GiB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con tipos de tensor FP4/FP8 del fork ROCmFPX de llama.cpp) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Qwen3.5-9B ni los datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo que si se detalla es la configuracion de cuantizacion: `tie_word_embeddings: false`, lo que significa que `output.weight` esta presente de forma independiente y `--output-tensor-type` tiene efecto real. Tanto la cabeza de salida como el embedding se mantienen en q6_K incluso en la variante de 4 bits, lo que eleva el coste a 4,97 BPW en lugar de ~4,7 BPW, porque dos matrices de 248320x4096 representan una fraccion significativa de un archivo de 9B.

No se incluye cabeza MTP/draft en el modelo fuente, por lo que no se reportan cifras de decodificacion especulativa. La cuantizacion emplea tipos de tensor FP4/FP8 procedentes del fork ROCmFPX de llama.cpp, que no existen en llama.cpp mainline y requieren un build compatible con ROCmFPX para cargarse.

## Capacidades

- Generacion de texto conversacional (pipeline conversational, endpoints_compatible).
- Razonamiento con modo thinking: la model card indica que se activa por peticion mediante `chat_template_kwargs.enable_thinking` y que en el ejemplo de lanzamiento se desactiva con `--think off`.
- Capacidades de vision (image-text-to-text) verificadas 4/4 sobre una imagen de cuatro cuadrantes de color con el `mmproj-BF16.gguf` incluido. La vision requiere `-fa off`.
- Tool calling / function calling: la model card reporta 7/8 en modo required y 7/8 en modo auto.
- Generacion de codigo: se midio a 40,4 tok/s (media de dos prompts de codigo).
- Contexto largo: 131.072 tokens cargados; cache de prompt en el segundo turno con 6962 de 6986 tokens reutilizados.
- Multilingue: no disponible (el campo de idiomas del Hub no esta poblado).

## Casos de uso

- Asistente local con vision en PC AMD: el modelo permite analizar imagenes (capturas, diagramas, fotos) junto con texto en un equipo con Ryzen AI Max+ 395, usando el `mmproj-BF16.gguf` y el motor Super Roc o Lemonade, sin depender de la nube.
- Generacion de codigo en local: con 40,4 tok/s de generacion de codigo y soporte de tool calling, es adecuado para autocompletado, refactorizacion y generacion de scripts en un flujo de desarrollo local.
- Agentes multi-paso: la variante `Qwen3.5-9B-Q6_0_ROCMFPX_AGENT.gguf` (ftype 114) esta orientada a uso agentico, con tool calling 7/8 y contexto de 131k tokens para mantener el estado de tareas largas.
- Razonamiento con modo thinking: activando `enable_thinking` por peticion, el modelo puede resolver problemas matematicos o logicos con cadenas de razonamiento extensas dentro del contexto de 131k.
- Atencion al cliente o chat multi-turno: la cache de prompt reutiliza 6962 de 6986 tokens en el segundo turno, lo que reduce el coste de prefijo en conversaciones con contexto largo.
- Procesamiento de documentos largos: la ventana de 131.072 tokens permite resumir o extraer informacion de documentos extensos en una sola pasada, con el modelo cargado en 2 segundos segun la medicion.
- Despliegue en entornos con memoria limitada: la variante Q4_0 ROCMFP4 ocupa 5,19 GiB y alcanza 39,34 tok/s, adecuada para hardware AMD con menos VRAM donde las variantes Q8 no caben.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si incluye mediciones de rendimiento de inferencia y verificaciones funcionales:

| Metrica | Valor |
|---|---|
| Tiempo de carga (s) | 2 |
| Prompt tok/s (p1k) | 1214,6 |
| Prompt tok/s (p8k) | 1244,4 |
| Generacion tok/s (p1k) | 40,13 |
| Generacion tok/s (p8k) | 37,18 |
| Generacion de codigo tok/s | 40,4 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cached / prompt tokens) | 6962 / 6986 |
| Contexto cargado | 131.072 tokens |
| Vision | pass (4/4) |
| Drafter | off |

Rendimiento por variante (Ryzen AI Max+ 395, gfx1151, ROCm 7.2.4, `-ngl 999 -c 4096 -fa on -fit off -np 1`, 300 tokens, 12 muestras):

| Archivo | ftype | Tamano | Decode (t/s) | Spread |
|---|---|---|---|---|
| Qwen3.5-9B-Q4_0_ROCMFP4_COHERENT.gguf | 102 | 5,19 GiB | 39,34 | 1,0036 |
| Qwen3.5-9B-Q6_0_ROCMFPX_AGENT.gguf | 114 | 7,90 GiB | 26,23 | 1,0004 |
| Qwen3.5-9B-Q8_0_ROCMFPX.gguf | 111 | 8,67 GiB | 23,92 | 1,0013 |
| Qwen3.5-9B-Q8_0_ROCMFPX_AGENT.gguf | 115 | 8,77 GiB | 23,78 | 1,0004 |

## Requisitos de hardware

- VRAM estimada: entre 5,19 GiB (Q4_0 ROCMFP4) y 8,77 GiB (Q8_0 ROCMFPX AGENT) para los pesos, mas el `mmproj-BF16.gguf` para vision y la cache KV para el contexto (131k tokens).
- GPU objetivo: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada. La model card indica que un preview build funciona tambien en RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas para esas chips.
- Si la GPU tiene menos memoria que el modelo, algunas capas pueden residir en memoria del sistema a menor velocidad.
- No cabe en GPUs consumer NVIDIA con los tipos ROCmFP4/FP8, que son especificos de AMD; en NVIDIA habria que usar el modelo base Qwen3.5-9B en GGUF estandar.
- Opciones de despliegue: Super Roc (motor de inferencia local de la model card), Lemonade (`lemonade pull Qwen3.5-9B-ROCmFP4`), y cualquier build de llama.cpp con soporte ROCmFPX. llama.cpp mainline no carga estos tipos de tensor.
- Latencia y throughput: 1214,6 tok/s de prompt processing (p1k), 40,13 tok/s de generacion (p1k) y 37,18 tok/s (p8k) en el hardware objetivo. La model card advierte que una pasada anterior de los mismos archivos, con otros trabajos compartiendo la GPU, dio cifras un 20% inferiores con un 20%+ de spread; recomienda medir en una maquina inactiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-ROCmFP4-GGUF (este) | ~9B | 131.072 | Apache 2.0 | AMD Strix Halo / RDNA 3.5 | Cuantizacion FP4/FP8 ROCmFPX, multimodal, 40 tok/s |
| Qwen/Qwen3.5-9B (base) | ~9B | No disponible | Apache 2.0 | General | Modelo original sin cuantizar; pesos completos |
| Qwen3.5-9B en GGUF estandar | ~9B | No disponible | Apache 2.0 | General (incluye NVIDIA) | Cuantizaciones Q4_K/Q8_0 en llama.cpp mainline; sin FP4/FP8 ROCm |

No se dispone de datos de benchmarks del modelo base Qwen3.5-9B en la informacion proporcionada, por lo que no se puede comparar rendimiento numerico frente a alternativas.

## Limitaciones y advertencias

- Los tipos de tensor FP4/FP8 ROCmFPX no existen en llama.cpp mainline: es obligatorio un build compatible con ROCmFPX (Super Roc o builds de terceros). Cargar estos archivos en llama.cpp estandar fallara.
- La vision requiere `-fa off`; con `-fa on` la vision no funciona segun la model card.
- Las velocidades publicadas solo estan medidas en Ryzen AI Max+ 395 (gfx1151); para otras GPUs AMD (RDNA 3, RDNA 4) no hay cifras y el soporte es de preview.
- El benchmark es sensible a la carga de la GPU: con otros trabajos residentes las cifras pueden caer un 20% o mas.
- No se incluye cabeza MTP/draft, por lo que no hay decodificacion especulativa.
- El campo de idiomas del Hub no esta poblado; no hay informacion sobre cobertura multilingue en la model card.
- No hay datos publicados de sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los formatos ROCmFPX pueden tener sus propias condiciones de atribucion.
- El repositorio ocupa 33,7 GB por las cuatro variantes mas el proyector; descargar solo el archivo necesario.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-9B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes en otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
