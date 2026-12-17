# buildsource/Qwen3-8B-WMAP

## Resumen

Qwen3-8B-WMAP es una reempaquetación sin pérdida de los pesos BF16 originales de Qwen/Qwen3-8B, publicada por el usuario buildsource. No se trata de un nuevo modelo entrenado ni de una cuantización: los pesos se almacenan en el formato propietario `.wmap` (códec WXE1 de empaquetado de exponentes) con kernels fusionados en Rust y CUDA, y se pueden restaurar bit a bit a los safetensors originales verificados por SHA-256.

El objetivo es reducir el espacio en disco un 29,13% (de 15,26 GiB a 10,81 GiB) y la VRAM ocupada por pesos en GPU un 34,5% (de 15,26 GiB a unos 9,99 GiB) manteniendo la precisión BF16 sin cuantizar. Además, mantiene `embed_tokens` sin atar en RAM con `mmap` de copia cero y permite ejecución híbrida VRAM + RAM fijada en GPUs de 12 GB donde el BF16 nativo produce OOM.

Es relevante porque demuestra una vía de compresión sin pérdida para modelos grandes en BF16, útil cuando no se quiere asumir la degradación de una cuantización agresiva (Q4, Q5) pero el hardware no permite cargar el modelo completo en VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), pesos BF16 sin cuantizar |
| Parametros totales | 8B (heredados de Qwen/Qwen3-8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (la CLI de ejemplo usa `--max-seq 4096`) |
| Tipos de cuantizacion | No aplica: el formato `.wmap` es BF16 sin pérdida; no se ofrecen variantes cuantizadas |
| Idiomas soportados | Inglés (en), portugués (pt), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.wmap` (códec WXE1, 5 shards, 399 tensores); restaurable a safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3-8B, un transformer decoder-only de 8.000 millones de parámetros entrenado por el equipo Qwen de Alibaba Cloud. Esta ficha no aporta información sobre el proceso de entrenamiento original (número de tokens, composición del dataset, RLHF/DPO), por lo que esos datos deben consultarse en la model card de Qwen/Qwen3-8B.

La innovación de este repositorio es exclusivamente de formato y runtime: el códec WXE1 empaqueta los exponentes de los pesos BF16 para reducir el tamaño en disco y en VRAM sin modificar ningún bit de los valores. Los kernels fusionados en Rust y CUDA realizan la descompresión al vuelo durante la carga y la inferencia. El repositorio incluye verificación SHA-256 por shard (5/5 shards verificados bit a bit a 0,77 GiB/s) y una operación `wmap restore` que reconstruye los safetensors originales con integridad verificada. El runtime soporta decodificación especulativa (`--spec-k 4` en el ejemplo de CLI), CUDA Graph para ejecución 100% residente en VRAM y modo híbrido automático VRAM + RAM fijada con DMA para GPUs de 12 GB.

## Capacidades

- Generación de texto en inglés, portugués y chino, heredadas de Qwen3-8B.
- Razonamiento y modo de pensamiento (etiquetas think) propios de la familia Qwen3.
- Generación de código y matemáticas, según las capacidades del modelo base.
- Ejecución en BF16 sin cuantizar con precisión idéntica al original (verificación SHA-256 bit a bit).
- Modo híbrido VRAM + RAM fijada para GPUs de 12 GB donde el BF16 nativo produce OOM.
- Ejecución 100% residente en VRAM con CUDA Graph en GPUs de 16 GB o más.
- Decodificación especulativa configurable mediante `--spec-k`.
- Servidor compatible con APIs de Ollama y OpenAI (`wmap serve` en el puerto 11434).
- Interfaz gráfica WMap Studio y CLI multiplataforma (Linux, Windows).
- Restauración reversible a safetensors originales.

## Casos de uso

- Ejecución de Qwen3-8B en BF16 en GPUs de 12 GB: el modo híbrido automático (27/36 bloques en VRAM y 9 en RAM fijada) permite inferencia a 6,16 tok/s donde el formato safetensors nativo falla por OOM.
- Servicio local compatible con OpenAI y Ollama: `wmap serve` expone el modelo en `http://127.0.0.1:11434/`, lo que permite conectar clientes existentes (SDKs de OpenAI, herramientas de agentes, interfaces de chat) sin reescribir integraciones.
- Despliegue en estaciones de trabajo con 16 GB o más de VRAM: el modelo cabe íntegramente en VRAM con CUDA Graph, con un prefill de 1.402,7 tok/s a L=512 y TTFT de 365 ms, adecuado para asistentes interactivos de baja latencia.
- Almacenamiento y distribución de pesos: el ahorro de 4,45 GiB en disco (de 15,26 a 10,81 GiB) reduce el coste de almacenamiento y el tiempo de transferencia en réplicas locales o en cachés de modelos.
- Verificación de integridad en pipelines de despliegue: `wmap verify` comprueba SHA-256 de los 5 shards antes de servir el modelo, útil en entornos donde se requiere garantizar que los pesos no se han alterado.
- Flujos de trabajo que exigen BF16 exacto: cuando una cuantización Q4/Q5 degrada tareas sensibles (código, matemáticas, razonamiento), este formato ofrece el mismo resultado numérico que el original con menor huella de memoria.
- Restauración y auditoría: `wmap restore` regenera los safetensors originales bit a bit, lo que permite auditar que el empaquetado no ha modificado los pesos.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan el original Qwen3-8B BF16 (safetensors) con la versión WMap:

| Metrica | Original Qwen3-8B BF16 | WMap `.wmap` |
|---|---:|---:|
| Tamano en disco (5 shards, 399 tensores) | 15,26 GiB (15.622,6 MiB) | 10,81 GiB (-29,13%, 4,45 GiB ahorrados) |
| VRAM de pesos en GPU (`embed_tokens` en RAM) | 15,26 GiB | ~9,99 GiB (-34,5%) |
| Ejecución en GPU de 12 GB (BF16 puro) | OOM | Ejecuta mediante DMA híbrido automático |
| Ejecución en GPU de 16+ GB (BF16 puro) | BF16 estándar | 100% residente en VRAM + CUDA Graph |
| Tiempo de carga (`mmap`, sin restauración) | No disponible | 2,82 s |
| Throughput de prefill (L=512, BF16) | No disponible | 1.402,7 tok/s (TTFT 365,0 ms) |
| Decodificación híbrida (GPU de 12 GB compartida) | OOM | 6,16 tok/s (27/36 en VRAM + 9 en RAM fijada) |
| Verificación SHA-256 bit a bit | Referencia | 5/5 shards verificados (0,77 GiB/s) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible; la model card solo afirma que la precisión oficial se preserva bit a bit.

## Requisitos de hardware

- VRAM para inferencia: unos 9,99 GiB de pesos en GPU en BF16 sin cuantizar, con `embed_tokens` en RAM.
- GPU de 16 GB o más (por ejemplo, RTX 4080/4090 de 16-24 GB, A100, H100): ejecución 100% residente en VRAM con CUDA Graph.
- GPU de 12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070): ejecución mediante modo híbrido automático VRAM + RAM fijada con DMA; se reportan 6,16 tok/s en decodificación.
- GPUs con menos de 12 GB: no se documenta soporte en la información disponible.
- Despliegue: runtime `wmap` (Rust + CUDA) distribuido como `.deb`, `.exe`, `.tar.gz`/`.zip` o instalador de una línea; servidor con APIs de Ollama y OpenAI en el puerto 11434; WMap Studio como interfaz gráfica.
- Latencia y throughput: prefill de 1.402,7 tok/s a L=512 con TTFT de 365 ms; carga por `mmap` en 2,82 s; decodificación híbrida de 6,16 tok/s en GPU de 12 GB.
- No se documenta integración con vLLM, llama.cpp o TGI; el único runtime soportado en la información disponible es `wmap`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-WMAP | 8B | No disponible (ejemplo con `--max-seq 4096`) | `.wmap` BF16 sin pérdida (10,81 GiB) | Apache-2.0 | Hugging Face + runtime `wmap` |
| Qwen/Qwen3-8B (original) | 8B | No disponible en esta ficha | safetensors BF16 (15,26 GiB) | Apache-2.0 | Hugging Face, ampliamente soportado (vLLM, llama.cpp, TGI, Ollama) |
| Qwen3-8B en GGUF Q4_K_M | 8B | No disponible en esta ficha | GGUF cuantizado (~5 GiB) | Apache-2.0 | Hugging Face, llama.cpp, Ollama |

La diferencia clave frente al original es el ahorro de disco y VRAM sin pérdida; frente a una cuantización GGUF, WMAP conserva la precisión BF16 exacta a cambio de un mayor tamaño y de depender de un runtime específico.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto reciente y poco validado por la comunidad.
- Depende de un runtime propietario (`wmap`, Rust + CUDA) distribuido fuera de Hugging Face; no es compatible con vLLM, llama.cpp, TGI ni Ollama de forma nativa (solo expone APIs compatibles).
- El formato `.wmap` no es un estándar abierto documentado en la información disponible; la portabilidad a otras herramientas requiere ejecutar `wmap restore`.
- Los benchmarks publicados miden tamaño, carga y throughput, pero no incluyen evaluaciones de calidad (MMLU, HumanEval, GSM8K); la afirmación de "cero pérdida" se apoya en la verificación SHA-256 de los pesos, no en evaluaciones de tareas.
- La información sobre sesgos, riesgo de alucinación y limitaciones idiomáticas del modelo base no está incluida en esta ficha; debe consultarse la model card de Qwen/Qwen3-8B.
- La licencia Apache-2.0 permite uso comercial, pero el runtime `wmap` se distribuye por separado y su licencia no se detalla en la información disponible.
- El modo híbrido en GPU de 12 GB reduce el throughput a 6,16 tok/s, insuficiente para muchas cargas interactivas en producción.
- El contexto máximo soportado no se especifica; el ejemplo de CLI usa `--max-seq 4096`.

## Enlaces

- Hugging Face: https://huggingface.co/buildsource/Qwen3-8B-WMAP
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del runtime: https://github.com/build-source/wmap
- Releases del runtime: https://github.com/build-source/wmap/releases
- Script de instalación Linux: https://raw.githubusercontent.com/build-source/wmap/main/scripts/install-release.sh
- Script de instalación Windows: https://raw.githubusercontent.com/build-source/wmap/main/scripts/install-release.ps1
- Benchmark (SVG): https://huggingface.co/buildsource/Qwen3-8B-WMAP/resolve/main/benchmark_qwen3_8b_wmap.svg
