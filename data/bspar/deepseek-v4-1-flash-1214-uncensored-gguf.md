# bspar/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GGUF es una conversión a formato GGUF del modelo OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored, una variante sin censura del DeepSeek-V4.1-Flash de DeepSeek. El repositorio, publicado por el usuario bspar, prepara los pesos para su uso en llama.cpp con la arquitectura `deepseek41`, e incluye además las tablas Engram, un borrador especulativo DSpark y un proyector de visión. La conversión es sin pérdida: los expertos enrutados se copian en MXFP4 bit a bit y las capas lineales FP8 más las tablas Engram se descomprimen exactamente a BF16.

El modelo tiene 196.613.849.600 parámetros totales según los metadatos del Hub y el repositorio ocupa 708,3 GB. La edición de "uncensoring" (eliminación de comportamientos de rechazo) es obra de OpenUncensored; este repositorio solo convierte su publicación original FP4/FP8. Es relevante ahora porque permite ejecutar un modelo de casi 200.000 millones de parámetros en llama.cpp con decodificación especulativa integrada (DSpark) y tablas Engram cargadas bajo demanda, algo que hasta hace poco requería infraestructura propietaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo DeepSeek (`deepseek41` en llama.cpp), con expertos enrutados (MoE), tablas Engram y borrador especulativo DSpark |
| Parametros totales | 196.613.849.600 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en la configuración de ejemplo (`-c 32768`); máximo no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, bit-exact), BF16 (lineales FP8 descomprimidas y tablas Engram), F32 (router y compuerta Engram) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (7 shards de 306 GB en total para el modelo de texto, más Engram BF16 de 393 GB, DSpark de 8,5 GB y mmproj de 0,97 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo DeepSeek con mezcla de expertos (MoE): los expertos enrutados se almacenan en MXFP4 y las capas lineales en FP8 (e4m3), que en esta conversión se descomprimen a BF16 porque llama.cpp mainline aún no soporta FP8/MXFP8 de forma nativa. El modelo incorpora además tablas Engram (`per_layer_token_embd`), que se cargan con `--ple` y que por defecto se leen de disco bajo demanda (`--lazy-mode auto`) en lugar de mantenerse residentes, lo que reduce la memoria residente a unos 307 GB en Apple Silicon. También incluye un borrador especulativo DSpark (`--spec-type draft-dspark`) para decodificación especulativa y un proyector de visión (`--mmproj`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La edición sin censura elimina el comportamiento de rechazo del modelo base; el resto de pesos proviene del release original de DeepSeek. La conversión se realizó con `convert_hf_to_gguf.py --outtype bf16` de llama.cpp b13418.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento activado por defecto (se desactiva por petición con `"chat_template_kwargs": {"enable_thinking": false}`).
- Capacidades matemáticas básicas verificadas en la model card (por ejemplo, `17*23` devuelve 391 con y sin pensamiento).
- Visión: el repositorio incluye un proyector multimodal (`mmproj`, 0,97 GB) para entrada de imágenes.
- Decodificación especulativa mediante el borrador DSpark integrado.
- Tablas Engram para memoria de contexto extendida por capas.
- Soporte de plantillas de chat Jinja (`--jinja`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible explícitamente, aunque el modo de pensamiento y el contexto de 32.768 tokens lo permiten.

## Casos de uso

- Inferencia local de gran escala en estaciones de trabajo Apple Silicon: con unos 307 GB de memoria cableada en un Mac Studio de 512 GB, el modelo se ejecuta con llama.cpp y alcanza 31,3 tok/s en decodificación y 1.115 tok/s en prefill, lo que lo hace viable para uso interactivo en hardware de escritorio de gama alta.
- Razonamiento matemático y analítico con modo de pensamiento: el modelo activa por defecto el modo de pensamiento, adecuado para problemas que requieren cadenas de razonamiento largas dentro de la ventana de 32.768 tokens.
- Procesamiento multimodal: el proyector de visión incluido permite tareas de descripción de imágenes y preguntas visuales integradas en el mismo pipeline de llama.cpp.
- Investigación sobre modelos sin censura: útil para estudiar comportamiento de rechazo, alineación y seguridad en modelos de gran escala, dado que la edición elimina los filtros de negativa.
- Servicio de API compatible con OpenAI: el tag `endpoints_compatible` y el uso de `llama-server` permiten exponer el modelo como endpoint HTTP para integrarlo en aplicaciones existentes.
- Evaluación de decodificación especulativa: el borrador DSpark permite medir el impacto de la especulación (33,9 tok/s frente a 31,3 tok/s, con ~37% de tokens aceptados) en un modelo de casi 200.000 millones de parámetros.
- Generación de código y texto técnico de dominio abierto: el modelo base DeepSeek-V4.1-Flash está orientado a tareas generales de texto y código, aunque no hay benchmarks publicados en la información disponible que lo confirmen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye mediciones de rendimiento de inferencia en un Mac Studio M5 Ultra de 512 GB con llama.cpp b13418 (Metal, `-fa on`, `-c 32768`, un solo stream, pensamiento desactivado, temperatura 0, mediana de 3 ejecuciones):

| Configuración | Decodificación (respuesta de 800 tokens) | Prefill (prompt de 4.026 tokens) |
|---|---|---|
| llama.cpp sin borrador | 31,3 tok/s | 1.115 tok/s |
| llama.cpp con borrador DSpark | 33,9 tok/s (~37% de tokens aceptados) | 1.103 tok/s |
| oMLX 0.8.6rc2 con MTP (mismos pesos) | 52,9 tok/s | 3.198 tok/s |

## Requisitos de hardware

- VRAM/memoria estimada: unos 307 GB cableados con la tabla Engram leída bajo demanda en Apple Silicon (oMLX: unos 309 GB). El repositorio completo ocupa 708,3 GB en disco.
- GPU recomendadas: no hay datos específicos para GPU NVIDIA en la información proporcionada; el modelo se midió en un Mac Studio M5 Ultra de 512 GB.
- Cabe en GPU de consumo: no; con 196.613.849.600 parámetros y pesos MXFP4/BF16, requiere memoria de clase servidor (A100/H100 de 80 GB en configuración multi-GPU o estaciones con 300+ GB de memoria unificada).
- Opciones de despliegue: llama.cpp b13418 o posterior (`llama-server` con `--ple`, `--mmproj`, `--spec-type draft-dspark`, `-ngl 99 -ngld 99 -fa on -c 32768 --jinja`); build MLX/oMLX con los mismos pesos en bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ4e-ngram-mtp.
- Latencia y throughput: 31,3 tok/s en decodificación y 1.115 tok/s en prefill con llama.cpp sin borrador; 33,9 tok/s con DSpark; 52,9 tok/s y 3.198 tok/s con oMLX y MTP, en M5 Ultra de 512 GB.
- Almacenamiento: se recomienda SSD rápido, ya que la tabla Engram de 393 GB se lee de disco bajo demanda con `--lazy-mode auto`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GGUF (este) | 196.613.849.600 | 32.768 (configuración de ejemplo) | 31,3 tok/s decodificación en M5 Ultra (llama.cpp) | MIT | GGUF en HF |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | no disponible | MIT (según este repo) | Pesos originales FP4/FP8 en HF |
| bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ4e-ngram-mtp | no disponible (mismos pesos) | no disponible | 52,9 tok/s decodificación en M5 Ultra (oMLX) | MIT | MLX/oMLX en HF |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La edición elimina el comportamiento de rechazo: las salidas no están filtradas y el usuario es responsable de su uso. Esto implica riesgo de contenido inapropiado o dañino en producción.
- Riesgo de alucinación: no hay benchmarks publicados que cuantifiquen la fiabilidad del modelo; solo se verificó manualmente una multiplicación simple.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe.
- Longitud de contexto: la configuración de ejemplo usa 32.768 tokens; el máximo real no está documentado.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero la responsabilidad sobre el contenido generado recae en el usuario.
- Requisitos de hardware muy elevados: ~307 GB de memoria residente y 708,3 GB de disco; no es viable en GPU de consumo.
- Dependencia de llama.cpp b13418 o posterior; versiones anteriores no soportan la arquitectura `deepseek41`, las tablas Engram ni el borrador DSpark.
- La tabla Engram se lee de disco bajo demanda con `--lazy-mode auto`; un SSD lento degradará la latencia.
- La conversión a BF16 de las capas FP8 duplica el tamaño de esos tensores respecto al release nativo.
- El modo de pensamiento está activado por defecto; en producción conviene desactivarlo por petición si no se necesita.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bspar/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Build MLX/oMLX: https://huggingface.co/bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ4e-ngram-mtp
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp b13418: https://github.com/ggml-org/llama.cpp/releases/tag/b13418
