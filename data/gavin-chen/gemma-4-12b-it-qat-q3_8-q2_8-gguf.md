# Gavin-chen/gemma-4-12B-it-qat-Q3_8-Q2_8-GGUF

## Resumen

`Gavin-chen/gemma-4-12B-it-qat-Q3_8-Q2_8-GGUF` es una coleccion de checkpoints GGUF pre-cuantizados del modelo Gemma 4 12B Instruct QAT (proveniente de `unsloth/gemma-4-12B-it-qat-GGUF`, a su vez derivado de los pesos QAT `Q4_0` de Google). El autor, Gavin-chen, aplica una familia propia de cuantizacion de micro-bloques asimetrica con codebook espejo de sesgo cero, en cuatro variantes: `Q3_8`, `Q3_16`, `Q2_8` y `Q2_16`, con `QK = 256`, esquema `2× SoA` y alineacion de 2 bytes, usando la importance matrix de Unsloth.

La relevancia de esta publicacion es tecnica: los formatos `IQ3_S`, `IQ2_M` e `IQ2_S` de upstream colapsan (PPL del orden de 10¹⁰–10¹¹ y 0,00 % de coincidencia Top-1) sobre el checkpoint QAT `Q4_0` de Google, mientras que las cuatro variantes propuestas se mantienen estables con y sin imatrix. Con pesos de ~3,87–5,42 GiB, el modelo cabe en GPUs consumer de 8 GB y alcanza entre 32 y 39 tokens/s de decodificacion en una RTX 4060 Laptop.

El modelo base tiene 11.907.350.576 parametros segun los metadatos del Hub y esta orientado a conversacion (etiqueta `conversational`). Su uso requiere un fork especifico de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4); detalles internos no disponibles |
| Parametros totales | 11.907.350.576 (~12B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `Q3_8` (3,5625 bpw), `Q3_16` (3,3125 bpw), `Q2_8` (2,5625 bpw), `Q2_16` (2,3125 bpw); referencia `Q4_0` (QAT de Google) y `Q3_K_M` |
| Idiomas soportados | No disponibles |
| Licencia | Gemma |
| Formato de pesos | GGUF (llama.cpp); requiere fork `Gavin0725/llama.cpp-q3_8` |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 12B Instruct en su variante QAT (quantization-aware training), con pesos base `Q4_0` publicados por Google y redistribuidos por Unsloth en GGUF. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; unicamente se confirma el caracter instruct y conversacional del checkpoint.

La innovacion tecnica de esta ficha reside en la cuantizacion: una familia de micro-bloques con codebook espejo asimetrico de sesgo cero, tamano de bloque `QK = 256`, disposicion `2× SoA` y alineacion de 2 bytes, calibrada con la importance matrix de Unsloth (`imatrix_unsloth.gguf_file`). Segun el autor, estas variantes evitan el colapso numerico que sufren los tipos `IQ3_S`, `IQ2_M` e `IQ2_S` de upstream al aplicarse sobre pesos QAT `Q4_0`, manteniendose estables tanto con imatrix como sin ella. La carga de estos GGUF exige el fork `Gavin0725/llama.cpp-q3_8`, que no es compatible con llama.cpp estandar.

## Capacidades

- Generacion de texto conversacional multi-turno (etiqueta `conversational` en el Hub).
- Instrucciones en formato chat, segun la evaluacion con plantilla de chat alineada (Chat PPL sobre WikiText-2 a 30 contextos).
- Razonamiento y generacion de codigo: capacidades heredadas de Gemma 4 Instruct, aunque no se documentan resultados especificos en la informacion disponible.
- Capacidades multilingues: no documentadas para esta ficha.
- Tool calling y function calling: no documentados en la informacion disponible.
- Modo thinking o etiquetas think: no documentado.
- Vision o audio: no documentados.
- Ejecucion en llama.cpp mediante GPU CUDA (compilacion con `GGML_CUDA=ON`), con soporte de offload completo (`-ngl 99`).

## Casos de uso

- Despliegue en portatiles con GPU de 8 GB: la variante `Q2_16` (3,87 GiB) permite ejecutar un modelo de 12B en una RTX 4060 Laptop con 39,37 tokens/s de decodificacion, adecuado para asistentes locales sin conexion.
- Evaluacion comparativa de esquemas de cuantizacion: el paquete incluye cuatro niveles con metricas publicadas (PPL, KLD medio, KLD al 99 %, coincidencia Top-1), lo que permite estudiar el compromiso entre tamano y fidelidad sobre un modelo QAT.
- Chat conversacional en local con contexto moderado: usar `Q3_8` (5,42 GiB) cuando se disponga de algo mas de VRAM, ya que reduce la PPL a 22,69 frente a 52,87 de `Q2_16` y mantiene 32,48 tokens/s.
- Investigacion sobre cuantizacion de modelos QAT: los datos del autor muestran que los formatos IQ de upstream colapsan sobre QAT `Q4_0`, lo que convierte este repositorio en un caso de estudio reproducible con imatrix.
- Prototipado de inferencia en llama.cpp: el fork permite cargar los cuatro formatos con la misma interfaz de linea de comandos (`llama-cli -m ... -ngl 99 -cnv`), util para integrar el modelo en scripts locales.
- Analisis de robustez numerica: la comparacion con `Q3_K_M` (5,67 GiB, PPL 22,21, Top-1 82,05 %) sirve como referencia para validar implementaciones propias de kernels GGML.

## Benchmarks y rendimiento

Datos publicados por el autor: WikiText-2 con plantilla de chat alineada a 30 contextos, medidos en una RTX 4060 de 8 GB. Referencia base: `gemma-4-12B-it-qat-UD-Q4_K_XL.gguf` (6,26 GiB, 329/329 `Q4_0`, Chat PPL 20,53 ± 0,94).

| Fichero | Formato | Tamano | 30c Chat PPL | KLD medio vs base | KLD 99 % | Same Top-1 | RTX 4060 pp512 / tg128 |
|---|---|---:|---:|---:|---:|---:|---:|
| `gemma-4-12B-it-qat-Q3_8.gguf` | `Q3_8` (3,5625 bpw) | 5,42 GiB | 22,69 | 0,2617 | 2,402 | 80,28 % | 1185,8 / 32,48 t/s |
| `gemma-4-12B-it-qat-Q3_16.gguf` | `Q3_16` (3,3125 bpw) | 5,02 GiB | 25,31 | 0,3640 | 3,086 | 77,03 % | 1191,8 / 34,66 t/s |
| `gemma-4-12B-it-qat-Q2_8.gguf` | `Q2_8` (2,5625 bpw) | 4,14 GiB | 45,95 | 1,0913 | 7,399 | 59,62 % | 1260,3 / 37,02 t/s |
| `gemma-4-12B-it-qat-Q2_16.gguf` | `Q2_16` (2,3125 bpw) | 3,87 GiB | 52,87 | 1,2453 | 7,271 | 57,20 % | 1307,2 / 39,37 t/s |
| *(referencia)* `Q3_K_M` | `Q3_K_M` | 5,67 GiB | 22,21 | 0,2365 | 2,209 | 82,05 % | 1109,5 / 29,88 t/s |
| *(referencia)* `IQ3_S` / `IQ2_M` / `IQ2_S` | IQ upstream | 3,80–5,15 GiB | 10⁹–10¹¹ (colapso) | 20,4–25,3 | — | 0,00 % | 1155–1169 / 28,0–32,8 t/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor senala que, sobre QAT, `Q2_16` reduce la PPL en 22,07 puntos y el KLD medio en un 32,7 % respecto a Gemma 4 12B no QAT (74,94 → 52,87; 1,8517 → 1,2453).

## Requisitos de hardware

- VRAM estimada para inferencia: 3,87 GiB (`Q2_16`), 4,14 GiB (`Q2_8`), 5,02 GiB (`Q3_16`) y 5,42 GiB (`Q3_8`) solo para pesos; a anadir KV cache y overhead, no cuantificados en la informacion disponible.
- GPU recomendadas: RTX 4060 de 8 GB (medicion oficial del autor, variante Laptop incluida); cualquier GPU consumer con al menos 6–8 GB de VRAM para las variantes Q2 y Q3; GPUs de datacenter (A100, H100) no evaluadas en la informacion disponible.
- Cabe en consumer GPU: si, desde 8 GB de VRAM con las cuatro variantes; la referencia `Q3_K_M` (5,67 GiB) tambien cabe.
- Opciones de despliegue: llama.cpp mediante el fork `Gavin0725/llama.cpp-q3_8`, compilado con `-DGGML_CUDA=ON -DCMAKE_CUDA_ARCHITECTURES=native -DGGML_NATIVE=ON`. vLLM, Ollama y TGI no estan soportados segun la informacion disponible, ya que los tipos `Q3_8`/`Q2_8` son propietarios del fork.
- Latencia y throughput estimados: en RTX 4060 de 8 GB, 1185,8–1307,2 t/s de prompt processing (pp512) y 32,48–39,37 t/s de generacion (tg128), con mayor velocidad a menor bpw.

## Comparativa con modelos similares

Comparacion con otras cuantizaciones del mismo modelo base (Gemma 4 12B Instruct QAT):

| Variante | Parametros | Tamano | Chat PPL 30c | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `Q3_8` (este repo) | ~12B | 5,42 GiB | 22,69 | Gemma | HF + fork llama.cpp |
| `Q3_16` (este repo) | ~12B | 5,02 GiB | 25,31 | Gemma | HF + fork llama.cpp |
| `Q2_8` (este repo) | ~12B | 4,14 GiB | 45,95 | Gemma | HF + fork llama.cpp |
| `Q2_16` (este repo) | ~12B | 3,87 GiB | 52,87 | Gemma | HF + fork llama.cpp |
| `Q3_K_M` (referencia) | ~12B | 5,67 GiB | 22,21 | Gemma | llama.cpp estandar |
| `Q4_K_XL` (base QAT) | ~12B | 6,26 GiB | 20,53 | Gemma | llama.cpp estandar |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere un fork especifico de llama.cpp (`Gavin0725/llama.cpp-q3_8`): llama.cpp estandar, Ollama y vLLM no cargan los tipos `Q3_8`, `Q3_16`, `Q2_8` ni `Q2_16`.
- Degradacion notable en cuantizaciones bajas: `Q2_8` y `Q2_16` elevan la PPL a 45,95 y 52,87 y reducen la coincidencia Top-1 a 59,62 % y 57,20 %; no son adecuadas para tareas que exijan alta fidelidad.
- Riesgo de alucinacion: no documentado en la informacion disponible, pero inherente a modelos instruct de 12B, especialmente en las variantes Q2.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue verificada.
- Longitud de contexto: no disponible; no debe asumirse una ventana concreta sin verificacion.
- Licencia Gemma: conlleva restricciones y condiciones de uso comercial propias de la familia Gemma, que deben revisarse antes de desplegar en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; proyecto de autor individual sin validacion independiente.
- Los resultados de benchmark provienen del propio autor y de una unica configuracion hardware (RTX 4060 de 8 GB, WikiText-2 a 30 contextos); no hay evaluacion independiente de tareas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gavin-chen/gemma-4-12B-it-qat-Q3_8-Q2_8-GGUF
- Modelo base GGUF: https://huggingface.co/unsloth/gemma-4-12B-it-qat-GGUF
- Fork de llama.cpp requerido: https://github.com/Gavin0725/llama.cpp-q3_8
- Informe de benchmarks: https://github.com/Gavin0725/llama.cpp-q3_8/blob/master/BENCHMARK_REPORT.md
- Showcase de referencia (LFM2.5-230M): https://huggingface.co/Gavin-chen/LFM2.5-230M-Q3_8-Q2_8-GGUF
