# kingjones777/LFM2-24B-A2B-ROCmFPX-GGUF

## Resumen

LFM2-24B-A2B-ROCmFPX-GGUF es una cuantizacion comunitaria en formato GGUF del modelo LFM2-24B-A2B de Liquid AI, publicada por el usuario kingjones777. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 23.843.661.440 parametros totales y aproximadamente 2.000 millones de parametros activos, disenado para generacion de texto en ingles. La particularidad de esta publicacion es el uso de tipos de cuantizacion ROCmFP4 y ROCmFPX, formatos especificos para GPUs AMD gfx1151 (Ryzen AI Max+ 395 / Strix Halo) que no son compatibles con llama.cpp estandar.

El modelo resuelve el problema de ejecutar un MoE de ~24B parametros en hardware AMD de consumo con memoria unificada (hasta 128 GB), ofreciendo cuatro variantes de cuantizacion entre 12,54 GiB y 23,26 GiB. La variante mas ligera (Q4_0_ROCMFP4_COHERENT) alcanza 95,24 tok/s de decodificacion y 2.193,3 tok/s de procesamiento de prompt en un Ryzen AI Max+ 395, con 128.000 tokens de contexto cargados. Es relevante ahora porque demuestra que los formatos FP4 especificos de ROCm permiten inferencia local competitiva de modelos MoE grandes en plataformas AMD sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), 40 capas, hidden size 2048, 64 expertos |
| Parametros totales | 23.843.661.440 (~23,8B) |
| Parametros activos | ~2B (segun model card) |
| Longitud de contexto | 128.000 tokens (cargados en la medicion de Super Roc) |
| Tipos de cuantizacion | ROCmFP4 (Q4_0, ftype 102), ROCmFPX (Q6_0 ftype 114, Q8_0 ftype 111, Q8_0 AGENT ftype 115) |
| Idiomas soportados | Ingles (en) |
| Licencia | lfm1.0 (other, heredada del modelo base) |
| Formato de pesos | GGUF (requiere fork ROCmFPX de llama.cpp) |

## Arquitectura y entrenamiento

El modelo base LFM2-24B-A2B de Liquid AI emplea una arquitectura Mixture-of-Experts con 40 capas, dimension oculta de 2048 y 64 expertos, activando aproximadamente 2.000 millones de parametros por token. Esta publicacion no contiene informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden al modelo base y no se detallan en la model card disponible.

La innovacion tecnica de esta ficha reside en la cuantizacion: los pesos se derivaron de un GGUF BF16 sin perdida (no de una recuantizacion de un build de menor precision), y se aplicaron formatos ROCmFP4/ROCmFPX especificos para gfx1151. Las variantes AGENT (Q6_0 y Q8_0) mantienen mas tensores en mayor precision para mejorar la coherencia en tool calling. El embedding esta atado (no existe `output.weight` separado), por lo que la proteccion de la cabeza se aplica via `--token-embedding-type` (Q6_K en el build de 4 bits, Q8_0 en los de 6 y 8 bits). No hay tensores MTP, EAGLE ni nextn, por lo que no es posible la decodificacion especulativa.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento opcional (etiquetas think, activables por peticion mediante `chat_template_kwargs.enable_thinking`).
- Razonamiento aritmetico y factual basico verificado en las pruebas del autor (17x23 = 391, capital de Japon = Tokyo, dias de 2024 = 366).
- Soporte de tool calling / function calling, con variantes AGENT disenadas para enrutamiento de llamadas a herramientas.
- Capacidad de agente y razonamiento multi-paso, segun el proposito declarado de las variantes AGENT.
- Generacion de codigo (medida en 105,7 tok/s en el build de 4 bits).
- Contexto largo de hasta 128.000 tokens (cargado y medido; sin pruebas de calidad en contexto largo).
- Capacidades multilingues limitadas al ingles segun los metadatos del Hub.

## Casos de uso

- Inferencia local en equipos AMD Strix Halo: el modelo esta optimizado para Ryzen AI Max+ 395 con 128 GB de memoria unificada, donde la variante Q4_0 de 12,54 GiB deja espacio para contexto largo y otros procesos.
- Asistentes de codigo en estacion de trabajo: con 105,7 tok/s de generacion de codigo y soporte de tool calling, puede integrarse en editores o agentes de programacion locales sin depender de la nube.
- Enrutamiento de llamadas a herramientas en pipelines de agentes: las variantes Q6_0_ROCMFPX_AGENT y Q8_0_ROCMFPX_AGENT estan disenadas para mantener coherencia en tool calling, aunque el autor no publico evaluacion cuantitativa de esta capacidad.
- Procesamiento de documentos largos en local: los 128.000 tokens de contexto permiten analizar contratos, informes o bases de codigo extensas en una sola pasada con 1.721 tok/s de procesamiento de prompt a 8K.
- Chat conversacional multi-turno con cache de prompt: la medicion muestra 4.815 de 4.854 tokens de prompt reutilizados en el segundo turno, lo que reduce coste computacional en conversaciones largas.
- Despliegue con Lemonade o Super Roc para prototipado rapido: el flujo `lemonade pull` y `lemonade chat` facilita pruebas locales sin configurar manualmente el fork de llama.cpp.
- Evaluacion de cuantizaciones FP4 en hardware AMD: util para investigadores que comparan fidelidad y velocidad entre los cuatro builds (12,54 a 23,26 GiB) en la misma plataforma.

## Benchmarks y rendimiento

El autor publico mediciones de velocidad de inferencia, no resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). No se han publicado resultados de benchmarks en la informacion disponible.

Mediciones de rendimiento en Ryzen AI Max+ 395 (128 GB, Super Roc 0.20.1, una peticion a la vez, 2026-11-23):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 14 s |
| Prompt tok/s (p1k) | 2.193,3 |
| Prompt tok/s (p8k) | 1.721,0 |
| Generacion tok/s (p1k) | 101,76 |
| Generacion tok/s (p8k) | 84,63 |
| Generacion de codigo tok/s | 105,7 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 5/8 |
| Cache de prompt turno 2 | 4.815 / 4.854 tokens |
| Contexto cargado | 128.000 tokens |
| Drafter | desactivado |

Rendimiento por cuantizacion (Ryzen AI MAX+ 395, gfx1151, ROCm, `-ngl 999 -c 4096 -fa on -fit off`, mediana de 3 con warm-up descartado):

| Archivo | ftype | Tamano | bpw | Decode (tok/s) | Uso recomendado |
|---|---|---|---|---|---|
| Q4_0_ROCMFP4_COHERENT | 102 | 12,54 GiB | 4,52 | 95,24 | El mas pequeno; mejor ajuste para Strix Halo de 128 GB |
| Q6_0_ROCMFPX_AGENT | 114 | 20,47 GiB | 7,37 | 67,51 | Enrutamiento de agentes/tool calls a 6 bits |
| Q8_0_ROCMFPX | 111 | 22,92 GiB | 8,26 | 67,37 | Mayor fidelidad, enrutamiento simple |
| Q8_0_ROCMFPX_AGENT | 115 | 23,26 GiB | 8,38 | 66,53 | Mayor fidelidad + enrutamiento de agentes |

Correccion: 3/3 en todas las cuantizaciones (17x23 = 391, capital de Japon = Tokyo, dias de 2024 = 366, max_tokens 1024).

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: entre 12,54 GiB (Q4_0) y 23,26 GiB (Q8_0 AGENT), segun el archivo elegido.
- GPU recomendada: AMD Ryzen AI Max+ 395 (gfx1151, Strix Halo) con 128 GB de memoria unificada; es el unico hardware para el que el autor publica mediciones.
- Compatibilidad con GPU de consumo: si, en plataformas AMD Strix Halo con memoria unificada; no hay datos de ejecucion en GPUs NVIDIA o en GPUs AMD discretas.
- Opciones de despliegue: Super Roc (motor de inferencia del autor), Lemonade (via configuracion de binario ROCm de llama.cpp), y el fork charlie12345/ROCmFPX de llama.cpp. El llama.cpp estandar no carga estos archivos (reporta `invalid ggml type`).
- Latencia y throughput estimados: 14 s de carga, 2.193,3 tok/s de prompt a 1K, 101,76 tok/s de generacion a 1K, 84,63 tok/s a 8K, con una peticion concurrente.
- Contexto: 128.000 tokens cargados correctamente en la medicion de Super Roc.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2-24B-A2B-ROCmFPX-GGUF (esta ficha) | ~23,8B totales / ~2B activos | 128.000 tokens | 95,24 tok/s decode (Q4_0 en Strix Halo) | lfm1.0 | GGUF ROCmFP4/ROCmFPX, requiere fork |
| LiquidAI/LFM2-24B-A2B (base) | ~23,8B totales / ~2B activos | no disponible en esta ficha | no disponible | lfm1.0 | Pesos originales en Hugging Face |
| LiquidAI/LFM2-24B-A2B-GGUF (BF16) | ~23,8B totales / ~2B activos | no disponible en esta ficha | no disponible | lfm1.0 | GGUF BF16 estandar (llama.cpp) |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y formato de distribucion.

## Limitaciones y advertencias

- El llama.cpp estandar no carga estos archivos (`invalid ggml type`); es obligatorio usar el fork charlie12345/ROCmFPX o Super Roc.
- El modelo esta entrenado y etiquetado unicamente en ingles; no hay soporte multilingue declarado.
- No se publicaron pruebas de perplejidad ni comparacion de calidad A/B frente al BF16 de origen, por lo que la perdida de fidelidad de la cuantizacion no esta cuantificada.
- No se realizaron pruebas de contexto largo ni evaluacion cuantitativa de tool calling; las variantes AGENT estan nombradas para ese proposito pero no benchmarkeadas.
- Riesgo de alucinacion inherente a modelos de lenguaje; no hay datos especificos de mitigacion en esta publicacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: licencia lfm1.0 heredada del modelo base; deben revisarse los terminos de uso comercial antes de desplegar en produccion.
- El rendimiento medido corresponde a una unica plataforma (Ryzen AI Max+ 395, 128 GB) y a una sola peticion concurrente; no hay datos de escalado a mayor concurrencia.
- Sin decodificacion especulativa disponible (no hay tensores MTP, EAGLE ni nextn), por lo que no puede acelerarse con drafter.
- El repositorio ocupa 85,0 GB debido a la inclusion de las cuatro variantes de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/LFM2-24B-A2B-ROCmFPX-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2-24B-A2B
- GGUF BF16 de origen: https://huggingface.co/LiquidAI/LFM2-24B-A2B-GGUF
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Perfil de Donato Capitella (builds ROCmFPX para Strix Halo): https://github.com/kyuz0
