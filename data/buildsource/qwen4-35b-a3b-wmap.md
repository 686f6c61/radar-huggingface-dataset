# buildsource/Qwen4-35B-A3B-WMAP

## Resumen

Qwen4-35B-A3B-WMAP es un paquete del modelo Qwen4-35B-A3B de Alibaba Cloud / Qwen Team, republicado por el usuario buildsource en un formato propietario denominado `.wmap` (WXE1) que permite ejecutar los pesos completos en BF16 sin cuantizacion. El modelo base es un Mixture-of-Experts (MoE) multimodal de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos (A3B), acompanado de un modulo N-gram PLE de 20.000 millones de parametros, un modulo MTP de 2.000 millones y un codificador de vision ViT de 27 bloques.

La relevancia de esta distribucion radica en que reduce el tamano en disco un 29,80 % (de 105,84 GiB a 74,30 GiB) de forma reversible y sin perdida de bits: los 33 shards conservan SHA-256 identico al restaurar los safetensors originales. Ademas, el motor `wmap` escrito en Rust y CUDA permite ejecutar el modelo en una GPU de consumo mediante una cache LRU dinamica de expertos, en lugar de requerir mas de 106 GiB de VRAM como el BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con ViT de 27 bloques, modulo N-gram PLE y MTP |
| Parametros totales | 35B (MoE) + 20B (N-gram PLE) + 2B (MTP); 1.466 tensores en 33 shards |
| Parametros activos | Aproximadamente 3B (A3B) |
| Longitud de contexto | Hasta 8.192 tokens (`max-seq 8192`); validado en 2.782+ tokens con QSA Indexer |
| Tipos de cuantizacion | BF16 sin cuantizar (formato `.wmap` reversible y lossless, no es cuantizacion) |
| Idiomas soportados | Ingles (en), portugues (pt), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.wmap` (WXE1); restaurable a safetensors bit a bit |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Se le anaden un modulo N-gram PLE de 20.000 millones de parametros, un modulo MTP (multi-token prediction) de 2.000 millones y un codificador de vision ViT de 27 bloques con RoPE 3D (3D M-RoPE) para procesamiento multimodal de imagen y texto. El contexto maximo soportado es de 8.192 tokens, con un indexador QSA que se ejecuta en GPU.

Esta distribucion no modifica los pesos: el motor `wmap` (Rust + CUDA) recompila el modelo en un formato comprimido reversible que conserva los 1.466 tensores sin alterar ningun bit. En la comparacion BF16 realizada, 3 de 4 respuestas cortas coincidieron exactamente con llama.cpp, aunque la equivalencia de precision en un rango mas amplio no ha sido verificada. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni tecnicas de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en ingles, portugues y chino.
- Procesamiento multimodal imagen-texto: codificacion de imagenes mediante ViT de 27 bloques con carga perezosa (0,20 s) y codificacion de 280 ms.
- Soporte de contexto largo con indexador QSA en GPU (validado a 2.782+ tokens, max-seq 8.192).
- Decodificacion especulativa configurable (`--spec-k`) y precarga de expertos (`--prewarm`).
- Cache de prefijos entre conversaciones multiples (4x RAM) con 0,86 s de TTFT frente a 18,39 s en frio.
- Servidor compatible con Ollama, OpenAI y MCP, con persistencia SQLite y UI web (WMap Studio).
- Ejecucion nativa en GPU de consumo mediante cache LRU dinamica de expertos MoE.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas gracias al codificador ViT y a la cache de prefijos, que reduce el TTFT a 0,86 s en conversaciones recurrentes sin consumo adicional de VRAM.
- Asistente de vision por computador en produccion: con carga perezosa de 0,20 s y 280 ms de codificacion, es adecuado para pipelines que alternan consultas de texto e imagen sin mantener el ViT residente en VRAM.
- Despliegue en estaciones de trabajo con GPU de consumo: gracias a la cache LRU de expertos y a los 3,06 GiB densos, puede ejecutarse en una RTX 4070 con 26,74 tok/s, algo inviable con el BF16 original que requiere mas de 106 GiB.
- Servidor local compatible con OpenAI/Ollama: el motor `wmap serve` expone una API compatible con OpenAI, Ollama y MCP, lo que permite integrarlo en aplicaciones existentes sin reescribir clientes.
- Procesamiento de documentos largos en chino, portugues o ingles: con contexto de hasta 8.192 tokens y QSA Indexer en GPU, es util para resumen y extraccion sobre documentos extensos en los tres idiomas soportados.
- Investigacion y evaluacion reproducible: al ser un formato reversible con verificacion SHA-256 de los 33 shards, permite distribuir y verificar pesos BF16 exactos sin riesgo de deriva por cuantizacion.
- Generacion asistida con decodificacion especulativa: el flag `--spec-k` permite ajustar el numero de tokens especulativos para equilibrar latencia y throughput segun la carga.

## Benchmarks y rendimiento

| Metrica | Qwen4-35B-A3B BF16 original (safetensors) | WMap `.wmap` (Rust + CUDA) |
|---|---:|---:|
| Tamano en disco (33 shards, 1.466 tensores) | 105,84 GiB | 74,30 GiB (-29,80 % / -31,54 GiB) |
| BF16 puro en GPU de consumo | OOM (requiere >106 GiB VRAM) | 3,06 GiB densos + cache LRU dinamica MoE |
| Decodificacion (`--prewarm --spec-k 0`) | llama.cpp BF16: 15,30 tok/s (otro offload y protocolo) | 26,74 tok/s en RTX 4070 |
| Latencia del primer token (prefill caliente) | no disponible | 558,6 ms (59x mas rapido que streaming en frio) |
| Cache de prefijos multi-conversacion (4x RAM) | 18,39 s prefill en frio | 0,86 s TTFT (21,5x mas rapido, 0 VRAM extra) |
| Contexto largo (QSA Indexer en GPU) | no disponible | Validado a 2.782+ tokens (`max-seq 8192`) |
| Vision multimodal nativa (ViT + 3D M-RoPE) | no disponible | 0 VRAM permanente (carga perezosa 0,20 s, codificacion 280 ms) |
| Fidelidad numerica y de pesos | BF16 de referencia | 0 diferencias de bit, 33/33 shards SHA-256 identicos |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 3,06 GiB para pesos densos mas una cache LRU dinamica de expertos MoE configurable (`--expert-cache 1220` en el ejemplo de lanzamiento). El BF16 original requiere mas de 106 GiB.
- GPU recomendadas: RTX 4070 validada en el benchmark (26,74 tok/s). No se especifican otras GPU en la informacion disponible.
- Cabe en GPU de consumo: si, validado en RTX 4070.
- Opciones de despliegue: motor `wmap` (Rust + CUDA) con servidor integrado compatible con Ollama, OpenAI y MCP, y UI web WMap Studio en `http://127.0.0.1:11434/`. Instalacion mediante `.deb` (Ubuntu/Debian), `.exe` (Windows), `.tar.gz`/`.zip` o script de una linea.
- Latencia y throughput: 26,74 tok/s de decodificacion en RTX 4070; 558,6 ms de TTFT con prefill caliente; 0,86 s de TTFT con cache de prefijos; 280 ms de codificacion de imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-WMAP | 35B MoE (aprox. 3B activos) + 20B PLE + 2B MTP | 8.192 tokens | 26,74 tok/s en RTX 4070; 74,30 GiB en disco | Apache-2.0 | Hugging Face (buildsource) |
| Qwen4-35B-A3B (BF16 original) | 35B MoE (aprox. 3B activos) + 20B PLE + 2B MTP | no disponible | llama.cpp BF16: 15,30 tok/s; requiere >106 GiB VRAM; 105,84 GiB en disco | Apache-2.0 | Hugging Face (Qwen) |
| llama.cpp BF16 (referencia de comparacion) | 35B MoE | no disponible | 15,30 tok/s con otro offload y protocolo | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La equivalencia de precision frente al BF16 original solo se ha comprobado en una comparacion corta: 3 de 4 respuestas coincidieron con llama.cpp; la equivalencia en un rango mas amplio no esta verificada.
- El modelo base esta entrenado y orientado a ingles, portugues y chino; el rendimiento en castellano no esta documentado.
- El formato `.wmap` es propietario y requiere el motor `wmap` (Rust + CUDA); no es compatible directamente con vLLM, TGI, llama.cpp ni Ollama nativos, aunque el servidor expone APIs compatibles con Ollama y OpenAI.
- El contexto maximo es de 8.192 tokens; las tareas que requieran ventanas mayores no estan soportadas.
- El rendimiento medido (26,74 tok/s) corresponde a una RTX 4070 con `--prewarm --spec-k 0`; otras configuraciones o GPU pueden variar.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible, pero son inherentes a los modelos de lenguaje de este tipo.
- La licencia Apache-2.0 permite uso comercial, pero el motor `wmap` tiene su propia licencia no especificada en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/buildsource/Qwen4-35B-A3B-WMAP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor wmap: https://github.com/build-source/wmap
- Releases de wmap: https://github.com/build-source/wmap/releases
- Script de instalacion Linux: https://raw.githubusercontent.com/build-source/wmap/main/scripts/install-release.sh
- Script de instalacion Windows: https://raw.githubusercontent.com/build-source/wmap/main/scripts/install-release.ps1
- Benchmark del motor: https://github.com/build-source/wmap/blob/main/reports/BENCHMARK_WMAP_2_5_0.md
- Benchmark visual: https://huggingface.co/buildsource/Qwen4-35B-A3B-WMAP/resolve/main/benchmark_qwen4_wmap.svg
- Demo en video: https://huggingface.co/buildsource/Qwen4-35B-A3B-WMAP/resolve/main/demo_wmap_studio.mp4
