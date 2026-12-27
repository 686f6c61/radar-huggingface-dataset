# kingjones777/Xing4.0-29B-Intent-ROCmFP4-GGUF

## Resumen

Xing4.0-29B-Intent-ROCmFP4-GGUF es una cuantización en 4 bits con formato ROCmFP4 del modelo XingChen-AGI/Xing4.0-29B-Intent, un fine-tune de Xing4.0-29B-A4B especializado en clasificación de intenciones guiada por esquema y extracción estructurada de información. El modelo base combina atención MLA, una capa MoE de 64 expertos con aproximadamente 4B de parámetros activos, conexiones hiper-vencionales con restricción de variedad y una capa MTP (multi-token prediction). El trabajo de cuantización lo publica el usuario kingjones777 y está optimizado y medido íntegramente sobre un AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con 128 GiB de memoria unificada.

La peculiaridad principal de esta publicación es que los tensores ROCmFP4 utilizan identificadores de tipo superiores a 100, por encima de `GGML_TYPE_COUNT` del llama.cpp oficial, y la arquitectura `xing4` (MLA con ancho de clave 192 y ancho de valor 128 más hiper-conexiones) vive en una rama concreta de un fork denominado ROCmFPX. En consecuencia, estos archivos no cargan en builds estándar de llama.cpp y requieren compilar el fork en la rama `xing4-port` (commit `cbc2cd5`).

El repositorio ofrece tres niveles de cuantización (STRIX_LEAN-imatrix de 16,78 GB, COHERENT de 17,85 GB y COHERENT-PAS de 18,76 GB), con 4,30 a 4,81 bits por peso de media, y publica métricas propias de perplejidad, velocidad de prefill y decodificación, y aciertos en tareas de intención y tool calling. La licencia es Apache 2.0 y los idiomas declarados son chino e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA (key width 192, value width 128), 64 expertos, hiper-conexiones con restricción de variedad (MHC) y capa MTP; arquitectura `xing4` |
| Parametros totales | 31.215.031.088 (~29B segun el nombre del modelo) |
| Parametros activos | ~4B (según la model card del fine-tune: "29B total, ~4B active") |
| Longitud de contexto | No especificada de forma explícita en la información disponible; la configuración de ejemplo usa `-c 16384` |
| Tipos de cuantizacion | ROCmFP4 (4,25 bits por peso con una escala por 32 pesos; 4,5 bits por peso con dos escalas por 32 pesos), combinado con Q5_K, Q6_K y Q8_0 según el archivo; routers, norms y scales en FP32 |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tensores ROCmFP4 propietarios del fork ROCmFPX) |

Detalle de los tres archivos publicados:

| Archivo | Tamaño | Bits por peso medio | Composición |
|---|---:|---:|---|
| Xing4.0-29B-Intent-Q4_0-ROCmFP4-STRIX_LEAN-imatrix.gguf | 16,78 GB | 4,30 | ROCmFP4 (4,25-4,5 bits) en expertos, draft head, atención, output head, shared experts y feed-forward; Q5_K (5,5 bits) en draft head e input embedding |
| Xing4.0-29B-Intent-Q4_0-ROCmFP4-COHERENT.gguf | 17,85 GB | 4,57 | ROCmFP4 (4,5 bits) en expertos, draft head, atención, output head, shared experts y feed-forward; Q6_K (6,56 bits) en draft head e input embedding |
| Xing4.0-29B-Intent-Q4_0-ROCmFP4-COHERENT-PAS.gguf | 18,76 GB | 4,81 | ROCmFP4 (4,5 bits) en expertos, draft head y output head; Q8_0 (8,5 bits) en atención, shared experts, feed-forward y draft head; Q6_K (6,56 bits) en draft head e input embedding |

## Arquitectura y entrenamiento

El modelo base Xing4.0-29B-A4B emplea una arquitectura MoE con 29B de parámetros totales y aproximadamente 4B activos por token, con 64 expertos y atención MLA de dimensiones reducidas (192 para clave y 128 para valor). Incorpora además hiper-conexiones con restricción de variedad (manifold-constrained hyper-connections) y una capa MTP para predicción multi-token, lo que habilita mecanismos de decodificación especulativa. El fine-tune sobre el que se basa esta cuantización está orientado a clasificación de intenciones guiada por esquema y extracción estructurada de información.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO durante el entrenamiento del modelo base o del fine-tune. En su lugar, la model card del repositorio cuantizado describe el proceso de cuantización: ROCmFP4 es un formato de 4 bits diseñado para GPU AMD que almacena una escala cada 32 pesos (4,25 bpp) o dos escalas cada 32 pesos (4,5 bpp), manteniendo routers, norms y scales en FP32. Se proporciona una matriz de importancia (`xing4-intent-agentic.imatrix`, 88 MB) utilizada en la variante STRIX_LEAN; según la model card, añadir el imatrix reduce la brecha de perplejidad en contexto largo en aproximadamente un 40 % respecto a la misma configuración sin imatrix (de 8,2080 a 8,0411).

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Clasificación de intenciones guiada por esquema (intent recognition) en el formato de prompt del SDK del proveedor.
- Extracción estructurada de información con salidas JSON.
- Soporte de tool calling en estilo OpenAI (`tool_choice` en modo `required` y `auto`).
- Razonamiento multietapa y extracción de argumentos en el contexto de agentes clasificadores.
- Capacidad de decodificación especulativa mediante la capa MTP incorporada como draft head en los archivos GGUF.
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Enrutado de peticiones en asistentes de voz o chat: el modelo clasifica la intención del usuario y extrae los argumentos estructurados (fecha, canción, ciudad) con una tasa de acierto de 10/10 en el conjunto de prueba del autor, lo que permite despachar a la herramienta correcta sin lógica ad-hoc.
- Extracción de datos estructurados de formularios o correos: gracias a su fine-tune específico para information extraction, genera JSON consistente con un esquema dado en cada petición; el prefill rápido (889,3 tok/s en COHERENT-PAS a 512 tokens) es útil porque el esquema viaja en cada prompt.
- Despliegue en un asistente local sobre AMD Ryzen AI Max+ 395 (Strix Halo): los archivos ROCmFP4 están calibrados para gfx1151 con memoria unificada de 128 GiB, de modo que puede ejecutarse sin GPU discreta dedicada.
- Investigación en cuantización de precisión reducida sobre GPUs AMD: los tres niveles (4,30 a 4,81 bpp) y las comparaciones publicadas de perplejidad y velocidad sirven como referencia reproducible.
- Integración en pipelines de agentes con tool calling: el modelo emite llamadas a herramientas en formato OpenAI, y la model card reporta 6/8 aciertos en el conjunto de tool calls; los fallos se producen cuando responde con texto en lugar de invocar la herramienta.
- Servicio conversacional multilingüe chino/inglés para clasificación de peticiones: la ventana de 16K utilizada en el ejemplo de `llama-server` permite mantener historial más esquemas largos, con un coste de KV de 0,80 MiB por token (almacenada descomprimida).
- Evaluación de imatrix en modelos MoE de precisión mixta: los archivos LEAN y las métricas de la model card permiten estudiar el impacto de la matriz de importancia sobre perplejidad en contexto largo.

## Benchmarks y rendimiento

Los datos disponibles son mediciones propias del autor sobre un Ryzen AI Max+ 395 (gfx1151, ROCm 7.2.4, `llama-bench -fa 0`, 3 repeticiones, varianza inferior al 0,2 %). No se adjuntan resultados de benchmarks públicos como MMLU, HumanEval o GSM8K.

| Archivo | PPL contexto largo ↓ | PPL wikitext-2 ↓ | pp512 (tok/s) | tg128 (tok/s) | pp512 @ 4K | tg128 @ 4K | Intent | Tool calls |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| COHERENT-PAS | 7,5294 ± 0,266 | 9,5500 ± 0,143 | 889,3 | 30,17 | 455,4 | 7,71 | 10/10 | 6/8 |
| COHERENT | 7,7713 ± 0,275 | 9,9729 ± 0,150 | 871,4 | 35,33 | 448,4 | 8,00 | 10/10 | 6/8 |
| STRIX_LEAN-imatrix | 8,0411 ± 0,290 | 9,9830 ± 0,149 | 879,2 | 35,91 | 450,7 | 8,02 | 9/10 | 5/8 |

Notas sobre las métricas: PPL de contexto largo medida sobre un corpus mixto del autor en 3 ventanas de 4096 tokens; PPL de wikitext-2 sobre `wiki.test.raw` con 128 chunks a `-c 512`; intent = 10 casos en formato de prompt del SDK; tool calls = 8 casos OpenAI con `tool_choice` en modo required y auto. Según la model card, STRIX_LEAN sin imatrix obtiene 8,2080 (contexto largo) y 10,0947 (wikitext-2), y falla en el caso de doble herramienta "Set an alarm for 6am and play some jazz" al perder la parte `play_music`.

## Requisitos de hardware

- Los archivos ocupan entre 16,78 GB y 18,76 GB, por lo que requieren al menos esa cantidad de memoria de GPU o memoria unificada disponible. Con cuantización ROCmFP4 no hay versión más pequeña publicada en este repositorio.
- Memoria KV: la arquitectura almacena K y V descomprimidas, con un coste medido de 0,80 MiB por token (320,3 MiB para una secuencia de 400 tokens); a 16K de contexto el KV excede los 12 GiB, algo a considerar al planificar memoria.
- GPU objetivo declaradas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con ROCm 7.2.4. No se han probado ni documentado otros objetivos, y el fork ROCmFPX tiene la rama configurada para compilar con `-DGPU_TARGETS=gfx1151`.
- No se declara compatibilidad con GPUs consumer NVIDIA ni con Apple Silicon; en llama.cpp oficial los archivos se rechazan.
- Despliegue: exclusivamente con el fork ROCmFPX (rama `xing4-port`, commit `cbc2cd5`), compilando con `-DGGML_HIP=ON -DGGML_HIP_GRAPHS=ON -DGGML_HIP_NO_VMM=ON -DLLAMA_CURL=OFF -DLLAMA_BUILD_WEBUI=OFF`. Ejemplo de arranque: `llama-server -m Xing4.0-29B-Intent-Q4_0-ROCmFP4-COHERENT-PAS.gguf -ngl 999 -fa off -fit off --jinja -c 16384 --parallel 1`.
- Rendimiento medido con `-fa 0`: prefill de 871-889 tok/s a 512 tokens y 448-455 tok/s a 4K; decodificación de 30,17-35,91 tok/s a 128 tokens y 7,71-8,02 tok/s a 4K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xing4.0-29B-Intent-ROCmFP4-GGUF (este) | 29B totales / ~4B activos | No disponible (ejemplo a 16K) | GGUF ROCmFP4 (4,30-4,81 bpp) | PPL wikitext-2 9,55-9,98; 889 tok/s prefill | Apache 2.0 | Hugging Face, requiere fork ROCmFPX |
| Xing4.0-29B-Intent (base del cuantizado) | 29B totales / ~4B activos | No disponible | Pesos originales no cuantizados | No disponible | Apache 2.0 | Hugging Face (XingChen-AGI) |
| Xing4.0-29B-A4B (modelo pre-fine-tune) | 29B totales / ~4B activos | No disponible | No disponible | No disponible | No disponible | Referenciado en la model card |
| Otros MoE de ~30B con GGUF 4 bits | No disponible | No disponible | GGUF Q4_0/Q4_K_M | No disponible | Variable | llama.cpp oficial |

En la información disponible no se publican resultados comparativos frente a otros modelos de la misma categoría; la comparativa interna se limita a los tres niveles de cuantización del repositorio.

## Limitaciones y advertencias

- Los archivos no cargan en llama.cpp oficial: los tipos ROCmFP4 usan identificadores ≥ 100, superiores a `GGML_TYPE_COUNT`, y la arquitectura `xing4` solo existe en la rama `xing4-port` del fork ROCmFPX. Cualquier actualización del fork puede romper la compatibilidad si no se fija el commit `cbc2cd5`.
- La cuantización ROCmFP4 está pensada para GPUs AMD; la compatibilidad con NVIDIA, Apple o CPU no está documentada y previsiblemente no funciona sin recompilar o recuantizar.
- RocmFP4 es un formato propietario del fork: la etiqueta automática de Hugging Face puede mostrar valores incorrectos de tamaño o tipo, y herramientas estándar (convertidores, visores, servidores) pueden no reconocer los tensores.
- Solo se declaran idiomas chino e inglés; el comportamiento en castellano u otros idiomas no está evaluado.
- En el conjunto de tool calls el modelo acierta 6/8: falla al responder con texto en lugar de invocar una herramienta en casos de saludo y de petición de hechos. STRIX_LEAN baja a 5/8 por el caso de doble herramienta.
- El modelo está especializado en clasificación de intenciones y extracción estructurada tras un fine-tune específico; no se reportan evaluaciones de razonamiento general, matemáticas o código, por lo que no debe asumirse un rendimiento comparable al del modelo base en esas tareas.
- La atención se ejecuta con `-fa off` (flash attention desactivado) por ser más rápida en esta configuración; con `-fa` activado el rendimiento no está medido aquí.
- El KV se almacena descomprimido a 0,80 MiB por token: contextos largos consumen memoria rápidamente y compiten con los propios pesos en memoria unificada.
- No se han publicado datos de sesgos, alucinación o robustez fuera de los conjuntos internos del autor; las métricas de perplejidad provienen de mediciones puntuales con varianza de ±0,15 a ±0,29.
- La licencia Apache 2.0 aplica al modelo y al repositorio, pero el código del fork ROCmFPX tiene su propia licencia que debe verificarse antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Xing4.0-29B-Intent-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/XingChen-AGI/Xing4.0-29B-Intent
- Fork ROCmFPX (rama `xing4-port`, commit `cbc2cd5`): https://github.com/kingjones30/ROCmFPX
- Matriz de importancia: `xing4-intent-agentic.imatrix` dentro del mismo repositorio de Hugging Face.
