# buildsource/Qwen3-4B-WMAP

## Resumen

Qwen3-4B-WMAP es una recompilación sin pérdida (lossless) del modelo Qwen/Qwen3-4B de Alibaba Cloud, publicada por el usuario buildsource. No se trata de un modelo nuevo ni de un ajuste fino: el repositorio solo empaqueta los pesos BF16 originales en el formato propietario `.wmap`, empleando el códec de empaquetado de exponentes WXE1 y kernels fusionados en Rust + CUDA. El autor afirma que el resultado es bit-exacto y reversible, verificable mediante SHA-256, con un tamaño en disco un 29,53 % menor y un uso de VRAM un 28,81 % menor que el original en BF16.

La relevancia de esta ficha radica en que propone una alternativa de despliegue con menor huella de memoria y mayor velocidad de decodificación sin recurrir a cuantización con pérdida. El modelo subyacente es un transformer de 4B parámetros con soporte multilingüe (inglés, portugués y chino) y licencia Apache-2.0. La información disponible procede exclusivamente de la model card y los metadatos de Hugging Face; no se han publicado datos de benchmarks de precisión del modelo base en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3-4B); empaquetado en formato `.wmap` con codec WXE1 |
| Parametros totales | 4B (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 4096 tokens en el ejemplo de servicio (`--max-seq 4096`); el modelo base Qwen3-4B soporta contextos mayores, no detallados en la ficha |
| Tipos de cuantizacion | BF16 sin pérdida (lossless); no se mencionan otras cuantizaciones |
| Idiomas soportados | Inglés (en), portugués (pt), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.wmap` (WXE1); restaurable a Safetensors bit-exacto mediante `wmap restore` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3-4B, un transformer de 4B parámetros desarrollado por Alibaba Cloud / Qwen Team. Esta ficha no aporta información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no se detallan aquí.

La innovación técnica de este repositorio es el formato `.wmap` con el codec WXE1, que empaqueta los exponentes de los pesos BF16 y utiliza kernels fusionados en Rust + CUDA. El autor reporta que estos kernels superan a cuBLAS BF16 en las 7/7 proyecciones por capa (363,53 µs frente a 437,74 µs en L2 fría, +20,4 %), con 0 diferencias de bits en 774.192 llamadas. La integridad se verifica por SHA-256 y el proceso es reversible: `wmap restore` reconstruye los Safetensors originales. También se menciona decodificación especulativa (`--spec-k`) como opción de servicio.

## Capacidades

- Generación de texto en inglés, portugués y chino.
- Razonamiento y generación de código (el autor cita un caso de refactorización de código con 160/160 IDs exactos).
- Soporte de contexto largo: el ejemplo de servicio usa `--max-seq 4096`; el autor reporta 60,34 tok/s en L=2048 con 3,23 GiB de VRAM libre en una GPU de 12 GB.
- Servicio mediante API compatible con OpenAI y Ollama en `http://127.0.0.1:11434/` a través de WMap Studio.
- Decodificación especulativa configurable (`--spec-k`).
- No se mencionan tool calling, function calling, capacidades de agente, visión ni audio en la información disponible.

## Casos de uso

- Despliegue en GPU de 12 GB: el autor reporta que el original Qwen3-4B BF16 hace OOM en contexto L=2048 en una GPU de 12 GB, mientras que la versión `.wmap` mantiene 60,34 tok/s con 3,23 GiB libres. Adecuado para equipos con VRAM limitada.
- Inferencia de código en local: el caso de refactorización con `spec-k=7` alcanza 97,47 tok/s (2,39× frente a 40,73 tok/s del original), útil para asistentes de código en estación de trabajo.
- Servicio compatible con OpenAI/Ollama: `wmap serve` expone la API en el puerto 11434, lo que permite integrarlo en aplicaciones existentes que ya consumen esas interfaces sin reescribir el cliente.
- Verificación de integridad en producción: `wmap verify` comprueba SHA-256 bit-exacto, útil en pipelines donde se exige reproducibilidad de pesos.
- Restauración a Safetensors: `wmap restore` permite volver al formato original cuando se necesita compatibilidad con herramientas que no soportan `.wmap`.
- Evaluación comparativa de rendimiento: los kernels fusionados permiten medir latencia p95 (16,12 ms frente a 23,97 ms del original con Graph) para decidir si conviene migrar el despliegue.
- Aplicaciones multilingües en inglés, portugués y chino: generación de texto en esos tres idiomas con el modelo base Qwen3-4B.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (comparativa del propio empaquetado, no de precisión en tareas):

| Metrica | Qwen3-4B BF16 (PyTorch) | Qwen3-4B-WMAP |
|---|---:|---:|
| Tamano en disco | 7,51 GiB | 5,29 GiB (-29,53 %) |
| VRAM de pesos residentes | 7,67 GiB | 5,33 GiB (-28,81 %) |
| Decode (L=512, greedy) | 40,73 tok/s (Eager) · 42,65 (Graph) | 63,11 tok/s (+55,0 % vs Eager) |
| Latencia p95 (L=512) | 25,46 ms (Eager) · 23,97 ms (Graph) | 16,12 ms (-32,7 % vs Graph) |
| Contexto largo (L=2048, spec-k=0) | OOM en GPU de 12 GB | 60,34 tok/s (3,23 GiB libres) |
| Refactorización de código (spec-k=7) | 40,73 tok/s | 97,47 tok/s (2,39×, 160/160 IDs exactos) |
| 7 proyecciones por capa (L2 fría) | 437,74 µs (cuBLAS BF16) | 363,53 µs (+20,4 %) |
| Fidelidad numérica | Referencia | 0 diffs de bits (774.192 llamadas), SHA-256 100 % |

No se han publicado en la información disponible resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K u otros) para el modelo base ni para esta versión.

## Requisitos de hardware

- VRAM estimada: 5,33 GiB de pesos residentes según el autor; el ejemplo de servicio usa `--max-seq 4096`, por lo que la VRAM total dependerá del contexto y del KV cache.
- GPU recomendadas: no se especifican modelos concretos; el autor menciona una GPU de 12 GB como referencia para el caso de contexto largo.
- Cabe en GPU de consumo: sí, según el dato de 12 GB; no se detallan modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: `wmap serve` (WMap Studio Web UI + Ollama + API OpenAI), instalable en Linux (`.deb`, script de una línea) y Windows (`.exe`, script de PowerShell); también `.tar.gz`/`.zip`. No se mencionan vLLM, llama.cpp ni TGI.
- Latencia y throughput: 63,11 tok/s en decode L=512 greedy; p95 de 16,12 ms; 97,47 tok/s con `spec-k=7` en refactorización de código; 60,34 tok/s en L=2048.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-WMAP | 4B | Hasta 4096 en el ejemplo de servicio | 63,11 tok/s decode L=512; 5,29 GiB en disco | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-4B (original) | 4B | No detallado en esta ficha | 40,73 tok/s Eager; 7,51 GiB en disco | Apache-2.0 | Hugging Face |
| Otras alternativas de 4B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción ni de validación independiente.
- El autor advierte que las comparativas de kernels y rendimiento cubren las entradas probadas y no establecen una precisión idéntica en todos los benchmarks.
- El formato `.wmap` es propietario y requiere el binario `wmap` (Rust + CUDA); no es compatible con vLLM, llama.cpp, Ollama estándar ni TGI sin restauración previa a Safetensors.
- La restauración a Safetensors es posible, pero añade un paso operativo y consume espacio en disco adicional.
- No se han publicado benchmarks de precisión del modelo base en esta ficha; el rendimiento en tareas reales no está cuantificado aquí.
- Idiomas soportados limitados a inglés, portugués y chino según los metadatos; no se declara soporte de español.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; son los propios del modelo base Qwen3-4B.
- La licencia Apache-2.0 permite uso comercial, pero el formato `.wmap` y las herramientas `wmap` tienen su propia licencia y condiciones no detalladas en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/buildsource/Qwen3-4B-WMAP
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio `wmap`: https://github.com/build-source/wmap
- Releases de `wmap`: https://github.com/build-source/wmap/releases
- Script de instalación Linux: https://raw.githubusercontent.com/build-source/wmap/main/scripts/install-release.sh
- Script de instalación Windows: https://raw.githubusercontent.com/build-source/wmap/main/scripts/install-release.ps1
- Benchmark SVG: https://huggingface.co/buildsource/Qwen3-4B-WMAP/resolve/main/benchmark_qwen3_4b_wmap.svg
