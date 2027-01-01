# GargantuaLabs/NemoChonk-Nano-95B-A7B-Preview-GQX-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GQX-GGUF es una coleccion de cuantizaciones GGUF de precision mixta publicadas por Gargantua Labs sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`. El modelo base es un transformer de mezcla de expertos (MoE) de 95B de parametros totales y 7B activos, con capacidad multimodal de imagen-texto a texto y una ventana de contexto nativa de 1.048.576 tokens (1M).

La aportacion de esta publicacion es el esquema de cuantizacion "GQX": asignacion de precision por sensibilidad a cada tensor MoE bajo presupuestos estrictos de VRAM (48 GB y 32 GB), con destilacion posterior a la cuantizacion (post-quant QAD) para reducir la divergencia KL en multiples dominios sin incrementar el tamano. Se distribuyen dos tiers principales: 44,4 GB (objetivo <= 48 GB de VRAM) y 28,4 GB (objetivo <= 32 GB, p. ej. una RTX 5090).

Es relevante porque permite ejecutar un modelo MoE multimodal de 95B y contexto de 1M en hardware de consumo de gama alta con llama.cpp sin parches, incluyendo proyector de vision (`mmproj`) y cabeza de decodificacion especulativa MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal, con capas recurrentes y bottleneck latente; cabeza de prediccion multi-token (MTP) opcional |
| Parametros totales | 95B (segun nomenclatura del modelo base; recuento sin verificar) |
| Parametros activos | 7B (segun nomenclatura del modelo base) |
| Longitud de contexto | 1.048.576 tokens (1M) nativa; 262.144 recomendado en el ejemplo de uso estandar |
| Tipos de cuantizacion | Tier 48G: F32, Q8_0, MXFP4, IQ3_S, IQ3_XXS (0 tensores de 2 bits). Tier 32G: F32, Q8_0, Q5_K, Q6_K, IQ2_S, IQ2_XS, IQ2_XXS (0 tensores de 1 bit). Proyectores: BF16 y Q8_0. MTP: MXFP4 |
| Idiomas soportados | No disponible (calibracion multilingue incluye tailandes y texto multilingue, pero no se lista el conjunto completo) |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | GGUF (single-file, compatible con llama.cpp estandar) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 95B parametros totales con 7B activos por token, combinando capas de atencion, capas recurrentes, expertos compartidos y un cuello de botella latente. La publicacion preserva en alta precision los pesos no enrutados (atencion, recurrentes, experto compartido, bottleneck latente y proyeccion de salida): Q8_0 en el tier 48G y Q5_K/Q6_K/Q8_0 en el tier 32G, para mantener intacta la recuperacion en contexto largo de 1M y el tool calling.

La cuantizacion emplea superbloques GGML estandar sin modificaciones ni parches de runtime. La calibracion imatrix cubre dominios de programacion, terminal, JSON de herramientas, razonamiento, contexto largo, tailandes y texto multilingue, con una cobertura declarada del 99,9233 % y 0 tensores con datos defectuosos. Los expertos enrutados de mayor sensibilidad conservan MXFP4 nativo en el tier 48G. Ademas, se aplica destilacion post-cuantizacion sobre pesos densos/bottleneck cuantizados con 0 bytes extra: en el tier 48G se reporta una reduccion de la divergencia KL del 13,54 % en programacion, 2,74 % on-policy y 2,71 % en 7 dominios; en el tier 32G, mejora en 9 de 9 dominios frente a PTQ.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento del modelo base, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de esfuerzo configurable (`reasoning_effort`, incluido `max`) mediante plantilla Jinja embebida sin modificar.
- Procesamiento multimodal imagen-texto a texto mediante proyector `mmproj` (BF16 o Q8_0).
- Ventana de contexto nativa de 1.048.576 tokens, con ejemplos de despliegue a 262.144 y a 1M.
- Soporte de tool calling / function calling y salida en JSON para herramientas.
- Decodificacion especulativa mediante cabeza MTP opcional en MXFP4 (`mtp-...-MXFP4.gguf`).
- Capacidad de razonamiento multi-turno con etiquetas think preservadas entre turnos (la model card menciona `[THINK]...[/THINK]`).
- Capacidades multilingues parcialmente documentadas (calibracion con tailandes y texto multilingue).
- Ejecucion en llama.cpp/llama-server estandar (commit verificado `df263f8d224348370e1c5cd0cab7cd04c863f953`).

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con historial extenso gracias a la ventana de 1M tokens, ejecutables en una sola GPU de 32 GB con el tier GQX-32G.
- Analisis de documentos largos y recuperacion en contexto: ingestas de contratos, informes o bases de codigo completas con `-c 1048576`, manteniendo la recuperacion gracias a los pesos de atencion y bottleneck en alta precision.
- Generacion de codigo y agentes de terminal: el modelo esta calibrado en dominios de programacion, terminal y JSON de herramientas, y soporta tool calling, por lo que encaja en pipelines de CI/CD o agentes que ejecutan comandos.
- Asistentes multimodales con vision: uso del proyector `mmproj` para tareas de imagen-texto (descripcion, extraccion de informacion de capturas o documentos escaneados) en llama-server con `--mmproj`.
- Despliegue en estacion de trabajo con una RTX 5090 (32 GB): el tier GQX-32G (28,4 GB, `min_VRAM` 31,74 GB, `min_unified` 32,59 GB) permite servir el modelo con contexto de 262K y Fast Attention activado.
- Servidores con GPU de 48 GB: el tier GQX-48G (44,4 GB, `min_VRAM` 47,74 GB) ofrece mayor fidelidad (MXFP4 en expertos sensibles, Q8_0 en backbone) para cargas de razonamiento y programacion de mayor exigencia.
- Aceleracion de inferencia con decodificacion especulativa: añadir la cabeza MTP MXFP4 (3,53 GB) para reducir la latencia de generacion en despliegues interactivos.
- Evaluacion comparativa de cuantizaciones: los tiers permiten medir el impacto de la precision mixta y la destilacion post-cuantizacion en tareas de codigo y contexto largo con el mismo runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas de cuantizacion: reduccion de divergencia KL tras la destilacion post-cuantizacion (-13,54 % en codigo, -2,74 % on-policy, -2,71 % en 7 dominios para el tier 48G; mejora en 9/9 dominios para el tier 32G), cobertura imatrix del 99,9233 % y 0 tensores con datos defectuosos.

## Requisitos de hardware

- VRAM estimada (formula de OpenEvals `gguf_memory.py --kv nemochonk-nano`: core + 2,712 GB de KV/estado a 262.144 de contexto + 1,50 GB de overhead de runtime):
  - Tier GQX-48G: archivo de 44,399 GB, `min_VRAM` 47,74 GB, `min_unified` 48,59 GB (con 0,856 GB de `token_embd` en RAM de host).
  - Tier GQX-32G: archivo de 28,400 GB, `min_VRAM` 31,74 GB, `min_unified` 32,59 GB.
  - Extras opcionales: `mmproj` BF16 3,375 GB o Q8_0 1,827 GB; cabeza MTP MXFP4 3,530 GB.
- GPU recomendadas: tier 32G orientado a una RTX 5090 de 32 GB; tier 48G orientado a GPU de 48 GB (la model card no cita modelos concretos adicionales).
- Cabe en GPU de consumo: si, en el tier 32G sobre una RTX 5090 de 32 GB; el tier 48G requiere hardware profesional o de gama alta con 48 GB.
- Opciones de despliegue: llama.cpp y llama-server estandar (commit verificado `df263f8d224348370e1c5cd0cab7cd04c863f953`), con `-ngl 999 -fa on`, `--jinja` y `--mmproj` para vision. No se mencionan vLLM, Ollama ni TGI.
- Parametros de muestreo recomendados: `--temp 1.0 --top-p 1.0 --min-p 0.005`; para contexto de 1M, `-ctk q8_0 -ctv q8_0`, y para 262K, `-ctk bf16 -ctv bf16`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-GQX-48G (esta publicacion) | 95B totales / 7B activos | 1.048.576 | Si (`mmproj`) | Mistral 5 Ecosystem Open-Weight | GGUF single-file 44,4 GB |
| NemoChonk-Nano-95B-A7B-Preview-GQX-32G (esta publicacion) | 95B totales / 7B activos | 1.048.576 | Si (`mmproj`) | Mistral 5 Ecosystem Open-Weight | GGUF single-file 28,4 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | 1.048.576 | Si | Mistral 5 Ecosystem Open-Weight | Pesos originales del autor (no se detalla formato en la informacion disponible) |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros de 95B/7B proviene de la nomenclatura del modelo y esta marcado como no verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Los dos tiers son cuantizaciones con perdida: el tier 32G usa tensores IQ2 (5 IQ2_S, 9 IQ2_XS, 42 IQ2_XXS) en expertos enrutados, con el riesgo de degradacion asociado en tareas de razonamiento y codigo.
- La destilacion post-cuantizacion se aplica solo a pesos densos/bottleneck; no corrige la perdida en los expertos enrutados de baja precision.
- Los tamanos de archivo y presupuestos de VRAM son estimaciones de la model card; no hay mediciones independientes ni benchmarks publicos de calidad.
- La licencia Mistral 5 Ecosystem Open-Weight impone condiciones de uso; deben revisarse los terminos de `LICENSE.md` antes de cualquier uso comercial.
- No se detalla la lista completa de idiomas soportados; la calibracion multilingue no garantiza calidad uniforme fuera de los dominios cubiertos.
- La ejecucion requiere una version de llama.cpp con soporte para NemoChonk (commit verificado); versiones anteriores pueden no cargar el modelo.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modo de razonamiento con etiquetas think y `reasoning_effort max` incrementa el consumo de tokens.
- La model card esta parcialmente truncada en la seccion de uso multimodal; no se dispone de detalles completos de esa configuracion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.

## Enlaces

- Hugging Face (esta publicacion): https://huggingface.co/GargantuaLabs/NemoChonk-Nano-95B-A7B-Preview-GQX-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Organizacion Gargantua Labs: https://huggingface.co/GargantuaLabs
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia: LICENSE.md (en el repositorio de Hugging Face)
