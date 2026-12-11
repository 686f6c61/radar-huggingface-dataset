# kabcnd/Kenzan-Qwen4-35B-A3B-PinGrid-GGUF

## Resumen

Kenzan-Qwen4-35B-A3B-PinGrid es una familia de cuantizaciones GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario kabcnd bajo licencia Apache 2.0. El modelo base es un Mixture-of-Experts de aproximadamente 35.900 millones de parametros totales (3B activos por defecto con top-8) que combina 30 capas de atencion lineal GatedDeltaNet con 10 capas de Qwen Sparse Attention, ademas de una cabeza de prediccion multi-token (MTP) y una tabla de embeddings N-gram por capa (denominada Engram) de 20.500 millones de parametros. El paquete esta pensado para ejecutarse en Apple Silicon con 16 GB de memoria unificada.

El trabajo de kabcnd no es un reentrenamiento, sino una recalibracion quirurgica de la cuantizacion: reasigna bits entre tensores segun su sensibilidad (medida por normas L2), comprime la capa MTP a Q2_K para liberar espacio y lo reinvierte en mejoras monotonicas de precision en tensores criticos, y hornea un `expert_used_count = 10` en la cabecera GGUF para promediar el ruido de cuantizacion de los expertos en tiempo de inferencia. Ademas introduce tablas Engram comprimidas a Q1_0 (2,68 GiB) y Q2_0 (5,36 GiB), que segun el autor son las primeras por debajo de 4 bits compatibles con llama.cpp.

La relevancia actual reside en que permite ejecutar un sistema de 56.000 millones de parametros (incluyendo Engram) en un footprint de disco de 12,71 GiB con la build Core mas la tabla Q1_0, manteniendo un 60/60 en BFCL-Lite-60 y un throughput de 67-71 t/s en un Mac mini M6. No obstante, el modelo base Qwen4-35B-A3B no aparece en los canales publicos habituales de Qwen en la informacion disponible, por lo que debe tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 30 capas GatedDeltaNet (atencion lineal) + 10 capas Qwen Sparse Attention con Lightning Indexer; 40 capas totales; 4 Hyper-Connections; 256 expertos enrutados + 1 compartido; cabeza MTP en blk.40; tabla Engram N-gram por capa inyectada en blk.2 |
| Parametros totales | 35.896.231.808 (backbone); ~56B incluyendo la tabla Engram de 20,5B |
| Parametros activos | ~3B con top-8 por defecto; el GGUF hornea top-10; configurable a top-12 via `--override-kv` |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M (Core, 10,02 GiB), IQ2_XXS (Max, 11,00 GiB); tabla Engram en Q1_0 (2,68 GiB) o Q2_0 (5,36 GiB); capa MTP en Q2_K; tensores selectos en IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, Q4_K, Q5_K, Q6_K, Q8_0 |
| Idiomas soportados | no disponible (la model card menciona salida multilingue limpia al usar top-12) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida: 30 de sus 40 capas usan GatedDeltaNet, un mecanismo de atencion lineal con estado recurrente, mientras que las 10 restantes usan Qwen Sparse Attention con un Lightning Indexer para seleccionar tokens relevantes. El bloque MoE contiene 256 expertos enrutados mas uno compartido, con enrutamiento softmax top-k normalizado (`norm_w = true`). Incorpora ademas cuatro Hyper-Connections (`hc_count = 4`), una cabeza de prediccion multi-token en el bloque 40 y una tabla de embeddings N-gram por capa (Engram) de 128 x 160.003.584 entradas, inyectada en el bloque 2.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens procesados ni las tecnicas de alineacion (RLHF, DPO) del modelo base. La contribucion del autor de esta ficha es exclusivamente de cuantizacion e inferencia: perfilado forense de sensibilidad por tensor en Metal 4, reasignacion de bits monotona sin degradaciones, compresion de la capa MTP de Q4_K a Q2_K (manteniendo 90-92% de aceptacion de draft), expansion del ensemble top-k en tiempo de inferencia para cancelar ruido de cuantizacion, y soporte de formatos Q1_0/Q2_0 de bloque 128/64 para las filas Engram de ancho 128, incompatibles con los superbloques QK_K de 256.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Tool calling y function calling: el autor reporta 60/60 (100%) en BFCL-Lite-60 con evaluacion AST.
- Razonamiento multi-paso y uso como agente, apoyado en el enrutamiento MoE y la cabeza MTP para decodificacion especulativa.
- Decodificacion especulativa integrada mediante la capa MTP (blk.40) con 90-92% de aceptacion de draft en M6.
- Capacidades multilingues: la model card menciona salida multilingue limpia al operar con top-12, sin detallar idiomas.
- Ajuste en tiempo de inferencia del numero de expertos activos (top-8, top-10 horneado, top-12 via override) para equilibrar calidad y coste.
- No se mencionan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Asistentes locales en Apple Silicon de 16 GB: el paquete Core + Engram Q1_0 ocupa 12,71 GiB en disco y cabe en la memoria unificada de un Mac mini M6, permitiendo un asistente conversacional privado sin conexion.
- Automatizacion de agentes con tool calling: el 60/60 en BFCL-Lite-60 y el soporte de function calling lo hacen adecuado para orquestar APIs y flujos multi-paso en entornos de desarrollo locales.
- Generacion de codigo asistida en IDE: la ventana de contexto no esta documentada, pero el modelo puede integrarse en extensiones que requieran tool calling y razonamiento sobre repositorios pequenos o medianos.
- Prototipado e investigacion de arquitecturas hibridas: util para estudiar el comportamiento de GatedDeltaNet, Sparse Attention y Engram en condiciones de cuantizacion extrema, comparando PPL entre builds Core y Max.
- Despliegue en estaciones de trabajo con una sola GPU consumer: las builds GGUF son compatibles con llama.cpp y pueden ejecutarse en GPUs con 12-16 GB de VRAM usando offload parcial de la tabla Engram a CPU (`-ot per_layer_token_embd=CPU`).
- Evaluacion de tecnicas de cuantizacion: sirve como referencia reproducible para medir el efecto de la reasignacion de bits por sensibilidad y del ensemble top-k sobre la perplejidad WikiText-2.
- Servicio de inferencia de baja latencia en local: los 67-71 t/s reportados en M6 permiten atender conversaciones interactivas con decodificacion especulativa activada.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la model card y se limitan a perplejidad en WikiText-2 (holdout `wt2_holdout_128k.txt`, `-c 2048 --chunks 14`) y a BFCL-Lite-60. La tabla de perplejidad de la model card aparece truncada en la informacion proporcionada, por lo que solo se recogen los valores completos citados en el texto.

| Metrica | Build | Valor |
|---|---|---|
| PPL WikiText-2 (k=8) | Core (10,02 GiB) | no disponible en el extracto |
| PPL WikiText-2 (k=10, por defecto) | Core | 6,7623 |
| PPL WikiText-2 (k=10, por defecto) | UD-IQ2_XXS comunidad (11,06 GiB) | 6,8180 |
| PPL WikiText-2 (k=12, kernel ne20_12) | Core | 6,7478 |
| PPL WikiText-2 (k=12, kernel ne20_12) | Max | 6,6604 |
| BFCL-Lite-60 (AST) | Core/Max | 60/60 (100,0%) |
| Throughput generacion servidor | Mac mini M6, Metal 4 | 67-71 t/s |
| Throughput con MTP | Mac mini M6 | 70,95 t/s |
| Aceptacion de draft MTP (Q2_K) | Mac mini M6 | 90-92% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: la build Core requiere 10,02 GiB mas la tabla Engram elegida (2,68 GiB en Q1_0 o 5,36 GiB en Q2_0); la build Max requiere 11,00 GiB mas Engram. El conjunto Core + Q1_0 suma 12,71 GiB de disco.
- Hardware de referencia: Apple Mac mini M6 con 16 GB de memoria unificada y Metal 4 (`recommendedMaxWorkingSetSize = 16240,35 MB`), con `-ngl 99 --no-host -fa on -ctk q8_0 -ctv q8_0 -ot per_layer_token_embd=CPU`.
- GPU consumer: cabe en GPUs con 16 GB de VRAM si se descarga la tabla Engram a CPU; en GPUs de 24 GB (RTX 4090, RTX 3090) podria mantenerse parte del Engram en VRAM, aunque no se documentan pruebas.
- GPU de datacenter: A100 y H100 no se mencionan en la model card; su uso requeriria validacion propia.
- Opciones de despliegue: llama.cpp (version `d317870` con plantilla Metal `ne20_12`), con soporte de `--override-kv qwen4exp.expert_used_count=int:12` y `--ple` para la tabla Engram. No se confirma compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: 67-71 t/s de generacion en servidor y 70,95 t/s con MTP en Mac mini M6; no hay datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros totales/activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Kenzan-Qwen4-35B-A3B-PinGrid Core | 35,9B / ~3B (top-10 horneado) | no disponible | GGUF | Apache 2.0 | PPL 6,7623 (k=10); 10,02 GiB + Engram |
| Kenzan-Qwen4-35B-A3B-PinGrid Max | 35,9B / ~3B | no disponible | GGUF | Apache 2.0 | PPL 6,6604 (k=12); 11,00 GiB + Engram |
| UD-IQ2_XXS (comunidad) | 35,9B / ~3B | no disponible | GGUF | Apache 2.0 | PPL 6,8180 (k=10); 11,06 GiB con Engram IQ4_NL |
| Qwen/Qwen4-35B-A3B (base) | 35,9B / ~3B | no disponible | safetensors | Apache 2.0 | Referencia BF16; sin datos de PPL en la informacion |

No se dispone de comparaciones con otras familias de modelos del mismo tamano en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base Qwen4-35B-A3B no figura en los canales publicos habituales de Qwen segun la informacion disponible; conviene verificar su procedencia antes de usarlo en produccion.
- La model card incluye afirmaciones no verificables de forma independiente (dominancia Pareto estricta, primer Q1_0/Q2_0 Engram sub-4-bit, 100% en BFCL-Lite-60) que deben contrastarse con evaluaciones propias.
- La tabla de perplejidad de la model card esta truncada en el extracto disponible; no se pueden reproducir todos los valores citados.
- El ajuste de `expert_used_count` a 12 requiere el kernel Metal `ne20_12` incluido por el autor; con llama.cpp estandar solo se garantiza el valor horneado de 10.
- La salida multilingue limpia solo se confirma con top-12; con top-8 o top-10 puede degradarse en idiomas distintos del ingles.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones de factualidad ni de sesgos.
- No se especifican limitaciones de contexto ni de idioma por falta de datos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el modelo base ni sobre las cuantizaciones.
- El rendimiento medido corresponde exclusivamente a Apple Silicon con Metal 4; no hay datos para CUDA, ROCm ni CPU pura.

## Enlaces

- Hugging Face: https://huggingface.co/kabcnd/Kenzan-Qwen4-35B-A3B-PinGrid-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Donaciones del autor (Ko-fi): https://ko-fi.com/kabcpc
