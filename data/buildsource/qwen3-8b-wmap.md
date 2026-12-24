# buildsource/Qwen3-8B-WMAP

## Resumen
Qwen3-8B-WMAP es una recompilación sin pérdida de Qwen/Qwen3-8B (8B parámetros, familia Qwen3 de Alibaba Cloud, licencia Apache-2.0) publicada por buildsource el 16 de diciembre de 2026. No modifica los pesos originales: los empaqueta en el formato propietario `.wmap` (códec WXE1 de empaquetado de exponentes) mediante kernels fusionados en Rust y CUDA, con verificación reversible bit a bit por SHA-256.

Su relevancia práctica es de infraestructura, no de calidad de modelo: reduce el tamaño en disco un 29,13 % (de 15,26 GiB a 10,81 GiB) y la VRAM de pesos un 34,5 % (hasta ~9,99 GiB), manteniendo el modelo en BF16 puro sin cuantización. Esto permite ejecutar Inferencia residente with CUDA Graph en GPUs de 16 GB o más, o en modo híbrido VRAM + RAM fijada (pinned) en GPUs de escritorio de 12 GB, donde el BF16 nativo cae por OOM.

La semántica del modelo es, por tanto, la de Qwen3-8B: generación de texto y razonamiento multilingüe (en, pt, zh), con la ventaja añadida de una verificación de integridad criptográfica y la opción de restaurar a safetensors originales en cualquier momento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-8B, base Qwen/Qwen3-8B); empaquetado WMap con códec WXE1 sobre pesos BF16 |
| Parametros totales | ~8 mil millones (heredados de Qwen3-8B; no se indica desglose) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el comando de ejemplo usa `--max-seq 4096`; el modelo base Qwen3-8B soporta ventanas superiores, pero no se detalla) |
| Tipos de cuantizacion | No aplica: el paquete es BF16 sin pérdida; no se publican versiones cuantizadas |
| Idiomas soportados | Inglés (en), portugués (pt), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.wmap` (5 shards, 399 tensores, 10,81 GiB); restaurable a `safetensors` originales; alternativa `GGUF` no disponible |

## Arquitectura y entrenamiento
El modelo base es Qwen3-8B, un transformer denso de ~8B parámetros entrenado por Alibaba Cloud / Qwen Team. Este repositorio **no reentrena ni modifica los pesos**: es un repaqueteado del modelo en BF16. La innovación técnica se concentra en la capa de almacenamiento y ejecución:

- Códec **WXE1** de empaquetado de exponentes, que comprime la representación manteniendo reversibilidad sin pérdida.
- Kernels fusionados en **Rust + CUDA** que descomprimen sobre la marcha durante el forward pass.
- `embed_tokens` no atado (untied) mantenido en RAM con `mmap` y copia cero, lo que reduce la VRAM ocupada por pesos a ~9,99 GiB.
- Verificación SHA-256 bit a bit de los 5 shards (tasa reportada de 0,77 GiB/s).
- Capacidad de restauración exacta a safetensors (`wmap restore`).
- Modo híbrido VRAM + RAM fijada con DMA automático para GPUs de 12 GB.
- Decodificación especulativa opcional en el servidor (`--spec-k 4`).

No se documentan en esta información datos de entrenamiento adicional (tokens, composición del dataset, RLHF/DPO) más allá de los propios del modelo base Qwen3-8B, que no se reproducen aquí.

## Capacidades
- Generación de texto en inglés, portugués y chino.
- Razonamiento y resolución de tareas de lenguaje general, heredados de Qwen3-8B.
- Ejecución de BF16 completo sin cuantizar, lo que evita la degradación típica de cuantizaciones agresivas.
- Servicio mediante API compatible con Ollama y OpenAI, expuesta por `wmap serve`.
- Verificación de integridad criptográfica de pesos (SHA-256) y restauración a safetensors.
- Ejecución en GPU de 12 GB mediante modo híbrido VRAM + RAM fijada.
- Decodificación especulativa opcional (`--spec-k`) para reducir latencia de decodificación.
- Interfaz gráfica (WMap Studio) y CLI sin dependencias de Python.
- Tool calling / function calling: no se documenta de forma explícita en esta información; depende del modelo base y del servidor.

## Casos de uso
- **Despliegue de BF16 completo en GPUs de escritorio de 12 GB**: escenarios donde safetensors BF16 de Qwen3-8B provoca OOM; el modo híbrido VRAM + pinned RAM con DMA permite inferencia a 6,16 tok/s.
- **Servidores de inferencia con huella de VRAM reducida**: ~9,99 GiB de pesos permiten convivir con otros procesos en GPUs de 16 GB o 24 GB, liberando VRAM para KV cache o mayor longitud de contexto.
- **Distribución y cacheado de modelos**: el tamaño de 10,81 GiB (-29,13 %) reduce costes de almacenamiento y transferencia en registries privados o CDNs internos.
- **Entornos con requisitos de integridad**: la verificación SHA-256 bit a bit es adecuada para pipelines regulados donde se debe demostrar que los pesos no se han alterado.
- **Migración reversible**: `wmap restore` permite volver a safetensors bit-exactos para integrar el modelo en pilas existentes (vLLM, TGI) cuando el runtime WMap no esté disponible.
- **Estaciones de trabajo sin stack Python**: la instalación vía paquete `.deb`/`.exe` y el servidor compatible con OpenAI permiten servir el modelo en máquinas Windows o Ubuntu con mínima configuración.
- **Evaluación de pipelines con `mmap` de arranque rápido**: tiempo de carga de 2,82 s sin restauración, útil para pruebas iterativas y ajuste de parámetros de servicio.
- **Procesamiento por lotes con latencia de prefill conocida**: con `L=512` se reportan 1.402,7 tok/s de prefill y TTFT de 365,0 ms, datos que permiten dimensionar colas de trabajo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica explícitamente que las mediciones cubren las entradas probadas y no garantizan precisión idéntica en cualquier benchmark. Los datos de rendimiento de infraestructura sí están publicados:

| Metrica | Qwen3-8B BF16 (safetensors) | Qwen3-8B-WMAP |
|---|---:|---:|
| Tamano en disco (5 shards, 399 tensores) | 15,26 GiB | 10,81 GiB (-29,13 %, 4,45 GiB menos) |
| VRAM de pesos (`embed_tokens` en RAM) | 15,26 GiB | ~9,99 GiB (-34,5 %) |
| Ejecución en GPU de 12 GB (BF16 puro) | OOM | Modo híbrido DMA operativo |
| Ejecución en GPU de 16+ GB | BF16 estándar | 100 % residente + CUDA Graph |
| Tiempo de carga (`mmap`) | — | 2,82 s |
| Throughput de prefill (`L=512`) | — | 1.402,7 tok/s (TTFT 365,0 ms) |
| Decode híbrido (12 GB, 27/36 VRAM + 9 pinned) | OOM | 6,16 tok/s |
| Verificación SHA-256 | Referencia | 5/5 shards bit a bit (0,77 GiB/s) |

## Requisitos de hardware
- **VRAM de pesos**: ~9,99 GiB en BF16 residente (con `embed_tokens` en RAM). El repositorio ocupa 11,6 GB en disco en total.
- **GPU de 16 GB o superior**: ejecución 100 % residente con CUDA Graph (p. ej. RTX 4060 Ti 16 GB, RTX 4080/4090, A100, H100, L40S).
- **GPU de 12 GB de escritorio**: ejecución mediante modo híbrido VRAM + RAM fijada (27/36 en VRAM, 9 en RAM fijada); decodificación a 6,16 tok/s.
- **GPU de menos de 12 GB**: no se documenta soporte; se desconoce el comportamiento.
- **Límite práctico de memoria del sistema**: el modo híbrido requiere RAM fijada (pinned) y suficiente memoria host; no se indican cifras concretas.
- **Opciones de despliegue**: runtime `wmap` (Rust + CUDA) con WMap Studio, CLI (`wmap serve`), API compatible con Ollama y OpenAI en `http://127.0.0.1:11434/`. Formatos GGUF, vLLM y TGI no se mencionan; la restauración a safetensors permite usar pilas que acepten ese formato.
- **Latencia y throughput**: prefill 1.402,7 tok/s con TTFT de 365,0 ms para `L=512`; decode de 6,16 tok/s en modo híbrido de 12 GB; no se da throughput residente de decodificación en 16+ GB.
- **Instalación**: paquete `.deb` para Ubuntu/Debian, instalador gráfico `.exe` para Windows, `tar.gz`/`zip` o scripts de línea única; requiere GPU CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Peso en disco | Notas |
|---|---|---|---|---|---|---|
| Qwen3-8B-WMAP (este) | ~8B | No disponible | `.wmap` (BF16) | Apache-2.0 | 10,81 GiB | Inferencia BF16 completa sin OOM en GPU de 12 GB vía modo híbrido |
| Qwen3-8B (original) | ~8B | No disponible | `safetensors` (BF16) | Apache-2.0 | 15,26 GiB | Requiere >16 GiB de VRAM para BF16 completo en GPU |
| Qwen3-8B cuantizado (GGUF/4-bit) | ~8B | No disponible | GGUF | Apache-2.0 | No disponible | Cuantización con pérdida; no comparable en precisión |
| Otros 8B BF16 en safetensors (p. ej. Llama-3-8B) | ~8B | No disponible | `safetensors` | No disponible | No disponible | Tampoco caben en 12 GB sin cuantizar; no son reempaquetados lossless |

La ventaja diferencial de Qwen3-8B-WMAP es ejecutar BF16 exacto en GPUs donde el formato nativo no cabe; su desventaja es la dependencia del runtime propietario `wmap` y la ausencia de formatos estándar (GGUF, safetensors directamente utilizables).

## Limitaciones y advertencias
- **Verificación de precisión**: el propio autor aclara que las comparativas de kernels y las mediciones de rendimiento cubren las entradas probadas y **no garantizan precisión idéntica en cualquier benchmark**. La integridad bit a bit de los pesos está verificada por SHA-256, pero no el comportamiento del código de decodificación en todos los casos.
- **Naturaleza subóptima para portabilidad**: el formato `.wmap` no es estándar; para usar vLLM, TGI o llama.cpp hay que restaurar los safetensors originales, lo que elimina la ventaja de tamaño.
- **Runtime joven y métricas limitadas**: 0 descargas y 0 "likes" en el momento de la ficha; el proyecto `wmap` no tiene historial público disponible en esta información.
- **Rendimiento de decodificación bajo en modo híbrido**: 6,16 tok/s en GPU de 12 GB es insuficiente para producciones interactivas; el modo está pensado para viabilidad, no para baja latencia.
- **Idiomas**: solo se declaran en, pt y zh; el comportamiento en castellano no está validado por el autor.
- **Sesgos y alucinación**: no hay evaluación específica publicada para este paquete; hereda los sesgos del modelo base Qwen3-8B, que no se detallan aquí.
- **Restricciones de licencia**: Apache-2.0 permite uso comercial y redistribución siempre que se conserve la licencia y la atribución; los derechos de los pesos originales pertenecen a Alibaba Cloud / Qwen Team.
- **Coste de memoria del sistema**: el modo híbrido usa RAM fijada (9 unidades en la configuración reportada de 27/36+9), lo que puede degradar el rendimiento de otros procesos si no hay memoria suficiente.
- **Configuración de servidor**: la longitud de contexto del ejemplo es 4096; no se documenta el máximo real soportado en este formato.
- **Etiquetas think**: el modelo base Qwen3 soporta etiquetas think, pero en esta información no se detalla su tratamiento en el runtime WMap.

## Enlaces
- Hugging Face: https://huggingface.co/buildsource/Qwen3-8B-WMAP
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del runtime: https://github.com/build-source/wmap
- Releases del runtime: https://github.com/build-source/wmap/releases
- Script de instalación (Linux): https://raw.githubusercontent.com/build-source/wmap/main/scripts/install-release.sh
- Script de instalación (Windows): https://raw.githubusercontent.com/build-source/wmap/main/scripts/install-release.ps1
- Gráfica de benchmark: https://huggingface.co/buildsource/Qwen3-8B-WMAP/resolve/main/benchmark_qwen3_8b_wmap.svg
