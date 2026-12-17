# buildsource/Qwen4-35B-A3B-WMAP

## Resumen

Qwen4-35B-A3B-WMAP es un paquete de pesos en formato `.wmap` (WXE1) que reempaqueta de forma reversible y sin perdida el modelo multimodal Qwen4-35B-A3B de Qwen Team (Alibaba Cloud). El modelo base es un Mixture of Experts (MoE) de 35.000 millones de parametros totales con 3.000 millones activos, complementado con 20.000 millones de parametros en un modulo N-gram PLE, 2.000 millones en un modulo MTP (multi-token prediction) y un encoder de vision ViT de 27 bloques. La tarea declarada es image-text-to-text y los idiomas soportados son ingles, portugues y chino.

La relevancia de este paquete no esta en una mejora de calidad, sino en el almacenamiento y la inferencia: el repositorio ocupa 74,30 GiB frente a los 105,84 GiB de los 33 shards safetensors originales (un 29,80 % menos, 31,54 GiB ahorrados) sin alterar un solo bit de los pesos. Se distribuye con un motor de inferencia propio, WMap, escrito en Rust con kernels CUDA, que permite ejecutar el modelo en BF16 puro en una unica GPU de consumo mediante una cache LRU dinamica de expertos, algo inviable con los safetensors originales, que requieren mas de 106 GiB de VRAM.

El autor del empaquetado es buildsource, y el modelo base pertenece a Qwen Team bajo licencia Apache-2.0. El repositorio se publico el 16 de diciembre de 2026 y, en el momento de la consulta, registra 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (35B MoE A3B + 20B N-gram PLE + 2B MTP + ViT de 27 bloques) |
| Parametros totales | 35.000 millones (MoE) + 20.000 millones (N-gram PLE) + 2.000 millones (MTP); encoder ViT no cuantificado en la informacion |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | 8.192 tokens (`max-seq 8192`); validado en 2.782+ tokens con el indexador QSA |
| Tipos de cuantizacion | BF16 puro sin cuantizacion (lossless, bit-exact); formato propietario `.wmap` / WXE1 |
| Idiomas soportados | Ingles (en), portugues (pt), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.wmap` (WXE1), 33 shards, 1.466 tensores; restaurable a safetensors con SHA-256 identico |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina un backbone MoE de 35.000 millones de parametros con 3.000 millones activos por token, un modulo N-gram PLE (probablemente positional/parametric language embedding) de 20.000 millones de parametros, un modulo MTP de 2.000 millones para decodificacion especulativa nativa y un encoder de vision ViT de 27 bloques con RoPE 3D (3D M-RoPE) para entrada multimodal. El paquete WMAP no modifica ningun peso: los 33 shards son SHA-256 identicos al restaurar, por lo que toda la informacion de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no esta disponible en la documentacion proporcionada.

La innovacion tecnica del paquete reside en el motor de ejecucion WMap, escrito en Rust con kernels CUDA y sin dependencias de Python. Incluye una cache LRU dinamica de expertos MoE que mantiene solo 3,06 GiB densos en VRAM y carga los expertos bajo demanda, un indexador QSA para contexto largo en GPU, carga perezosa del encoder de vision (0,20 s de carga, 280 ms de codificacion, 0 VRAM permanente) y decodificacion especulativa nativa mediante el modulo MTP (`--spec-k 1`). El servidor expone APIs compatibles con Ollama, OpenAI y MCP, ademas de SQLite para persistencia.

## Capacidades

- Generacion de texto y razonamiento en ingles, portugues y chino.
- Procesamiento multimodal image-text-to-text mediante el encoder ViT de 27 bloques con RoPE 3D.
- Decodificacion especulativa nativa con el modulo MTP (hasta 27,2 tok/s sostenidos en una GPU de consumo).
- Cache de prefijos para multiples conversaciones (TTFT de 0,86 s frente a 18,39 s en prefill en frio, 21,5 veces mas rapido).
- Contexto largo validado hasta 2.782+ tokens con ventana maxima de 8.192 tokens.
- Servidor con APIs compatibles con Ollama, OpenAI y MCP, y UI web (WMap Studio).
- Restauracion bit-exacta a safetensors originales verificable con SHA-256.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, documentos escaneados) gracias al encoder ViT y a la cache de prefijos, que reduce el TTFT a 0,86 s en conversaciones recurrentes con hasta 8.192 tokens de contexto.
- Analisis de documentos e imagenes en produccion: con 3.000 millones de parametros activos y carga perezosa del encoder de vision (0,20 s, 0 VRAM permanente), es adecuado para pipelines de extraccion de informacion de facturas, tickets o formularios en ingles, portugues o chino.
- Despliegue en estaciones de trabajo con GPU de consumo: al requerir solo 3,06 GiB densos mas cache LRU de expertos, permite ejecutar un MoE de 35B en BF16 puro en GPUs consumer donde los safetensors originales hacen OOM (>106 GiB).
- Servidor local compatible con OpenAI y Ollama: el motor WMap expone endpoints compatibles, lo que facilita sustituir backends existentes en aplicaciones que ya consumen esas APIs sin reescribir el cliente.
- Asistentes con contexto largo en entornos con RAM limitada: la cache de prefijos de 4x RAM y el indexador QSA en GPU permiten reutilizar contextos de hasta 8.192 tokens entre peticiones sin duplicar VRAM.
- Archivado y distribucion de pesos: la restauracion bit-exacta verificable con SHA-256 (33/33 shards identicos) hace del formato `.wmap` una opcion para almacenar y transportar el modelo con un 29,80 % menos de disco manteniendo integridad criptografica.
- Investigacion reproducible en BF16: al no alterar ningun bit, los resultados de benchmarks del modelo original se reproducen de forma identica, util para validar pipelines de evaluacion sin degradacion por cuantizacion.

## Benchmarks y rendimiento

Los datos disponibles comparan el modelo original en safetensors BF16 con el paquete WMAP en el motor Rust + CUDA. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; la model card afirma que todas las puntuaciones del modelo base se conservan identicamente al no haber cuantizacion.

| Metrica | Original Qwen4-35B-A3B BF16 (safetensors) | WMap `.wmap` (Rust + CUDA) |
|---|---:|---:|
| Tamano en disco (33 shards, 1.466 tensores) | 105,84 GiB | 74,30 GiB (-29,80 % / -31,54 GiB) |
| BF16 puro en una GPU de consumo | OOM (>106 GiB VRAM) | 3,06 GiB densos + cache LRU dinamica de expertos |
| Decodificacion sostenida (`--prewarm --spec-k 1`) | No ejecutable en BF16 puro | Hasta 27,2 tok/s (DMA PCIe de 2 streams + MTP nativo) |
| Latencia al primer token (prefill en caliente) | No disponible | 558,6 ms (59x mas rapido que streaming en frio) |
| Cache de prefijos multi-conversacion (4x RAM) | 18,39 s prefill en frio | 0,86 s TTFT (21,5x mas rapido, 0 VRAM extra) |
| Contexto largo (indexador QSA en GPU) | No disponible | Validado en 2.782+ tokens (`max-seq 8192`) |
| Vision multimodal nativa (ViT + 3D M-RoPE) | No disponible | 0 VRAM permanente (carga perezosa 0,20 s, codificacion 280 ms) |
| Fidelidad numerica y de pesos | Referencia BF16 | 0 bits de diferencia, 33/33 shards SHA-256 identicos |

## Requisitos de hardware

- VRAM estimada para inferencia: 3,06 GiB densos mas cache LRU de expertos MoE configurable (`--expert-cache 1220` en el ejemplo de la model card); el encoder de vision no ocupa VRAM permanente (carga perezosa de 0,20 s).
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; la model card indica que funciona en GPUs NVIDIA de consumo, frente a los mas de 106 GiB de VRAM que exige el modelo original en BF16.
- Cabe en GPU de consumo: si, segun la model card, con el motor WMap y la cache LRU de expertos; no se enumeran modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: motor WMap (Rust + CUDA) con servidor integrado que expone APIs compatibles con Ollama, OpenAI y MCP, ademas de WMap Studio (UI web en `http://127.0.0.1:11434/`). No se mencionan vLLM, llama.cpp ni TGI en la documentacion proporcionada.
- Latencia y throughput estimados: hasta 27,2 tok/s sostenidos con `--prewarm --spec-k 1`; 558,6 ms de latencia al primer token en prefill en caliente; 0,86 s de TTFT con cache de prefijos; 280 ms de codificacion de imagen.
- Almacenamiento: 74,30 GiB para el bundle `.wmap` (frente a 105,84 GiB en safetensors).
- Plataformas del instalador: paquete `.deb` para Ubuntu/Debian, instalador grafico `.exe` para Windows, y archivos `.tar.gz`/`.zip`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de benchmarks de calidad del modelo base Qwen4-35B-A3B ni de alternativas en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-WMAP (este paquete) | 35B MoE (3B activos) + 20B PLE + 2B MTP + ViT | 8.192 tokens | Hasta 27,2 tok/s en GPU de consumo; sin benchmarks de calidad publicados | Apache-2.0 | Hugging Face, 74,30 GiB, motor WMap Rust + CUDA |
| Qwen4-35B-A3B (original, safetensors) | 35B MoE (3B activos) + 20B PLE + 2B MTP + ViT | 8.192 tokens | Requiere >106 GiB VRAM en BF16 puro | Apache-2.0 | Hugging Face, 105,84 GiB, safetensors |
| Otras alternativas MoE de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El paquete depende de un motor de inferencia propietario (WMap, Rust + CUDA); no es directamente cargable con vLLM, llama.cpp, Ollama estandar ni TGI, lo que limita la portabilidad frente a safetensors o GGUF.
- El modelo base solo declara soporte para ingles, portugues y chino; no se documenta cobertura de otros idiomas, incluido el castellano.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- No hay resultados de benchmarks de calidad publicados en la informacion disponible; las afirmaciones de "100 % de precision oficial preservada" son del autor y no estan respaldadas por tablas de evaluacion en la documentacion proporcionada.
- El contexto maximo es de 8.192 tokens, inferior al de muchos modelos actuales de su categoria; el contexto largo validado en la practica es de 2.782+ tokens.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y se publico en diciembre de 2026; se trata de un empaquetado muy reciente con poca validacion externa.
- La licencia Apache-2.0 permite uso comercial, pero el uso en produccion esta condicionado a la madurez y soporte del motor WMap, desarrollado por un tercero (buildsource) distinto del autor del modelo base.
- El modelo base es un MoE con cache de expertos bajo demanda; el rendimiento puede degradarse si la cache LRU no esta dimensionada correctamente para la carga de trabajo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/buildsource/Qwen4-35B-A3B-WMAP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Releases del motor WMap: https://github.com/build-source/wmap/releases
- Repositorio del motor WMap: https://github.com/build-source/wmap
- Script de instalacion Linux: https://raw.githubusercontent.com/build-source/wmap/main/scripts/install-release.sh
- Script de instalacion Windows: https://raw.githubusercontent.com/build-source/wmap/main/scripts/install-release.ps1
- Benchmark comparativo (SVG): https://huggingface.co/buildsource/Qwen4-35B-A3B-WMAP/resolve/main/benchmark_qwen4_wmap.svg
- Demo en video (WMap Studio): https://huggingface.co/buildsource/Qwen4-35B-A3B-WMAP/resolve/main/demo_wmap_studio.mp4
