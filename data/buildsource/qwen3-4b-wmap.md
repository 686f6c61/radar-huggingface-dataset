# buildsource/Qwen3-4B-WMap

## Resumen

Qwen3-4B-WMap es una reempaquetación bit-exacta de los pesos BF16 originales de Qwen/Qwen3-4B, publicada por el usuario buildsource en Hugging Face el 16 de diciembre de 2026. El modelo base, desarrollado por Alibaba Cloud / Qwen Team, es un transformer denso de 4.000 millones de parámetros con soporte declarado para inglés, portugués y chino. La propuesta de este repositorio no es un nuevo modelo, sino un formato de distribución: la compilación reversible `.wmap` mediante el códec WXE1, que utiliza empaquetado de exponentes y kernels fusionados en Rust + CUDA.

La relevancia de esta ficha reside en la estrategia de compresión sin pérdida: el autor declara una reducción del tamaño en disco de 7,51 GiB a 5,29 GiB (-29,53%) y de la VRAM residente de pesos de 7,67 GiB a 5,33 GiB (-28,81%), manteniendo cero diferencias de bits en 774.192 llamadas verificadas por SHA-256. Esto permite ejecutar el modelo con contexto de 2048 tokens en GPUs de 12 GB que con el formato BF16 estándar agotan la memoria (OOM), y acelera la decodificación de 40,73 tok/s (PyTorch Eager) a 63,11 tok/s (+55,0%), con un pico de 97,47 tok/s (2,39×) usando decodificación especulativa con `spec-k=7`.

El repositorio tiene 5,7 GB, 0 descargas y 0 likes en el momento de la consulta, y se distribuye bajo licencia Apache-2.0 heredada del modelo base. No debe confundirse con una cuantización: no hay pérdida de precisión numérica, solo una representación alternativa del mismo tensor BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3-4B) |
| Parametros totales | 4.000 millones (4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens en el ejemplo de servicio (`--max-seq 4096`); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | No aplica: formato BF16 sin perdida (lossless); no se ofrecen variantes cuantizadas en este repositorio |
| Idiomas soportados | Ingles (en), portugues (pt), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.wmap` (contenedor WXE1, empaquetado de exponentes BF16 reversible); restaurable a Safetensors exactos mediante `wmap restore` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B, un transformer denso de 4.000 millones de parámetros publicado por el equipo Qwen de Alibaba Cloud. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada en este repositorio. La model card del reempaquetado no los reproduce.

La innovación técnica de este repositorio es el códec **WXE1** y su formato de contenedor `.wmap`: un esquema de empaquetado de exponentes sobre los pesos BF16 que, según el autor, es 100% reversible y bit-exacto, verificado por SHA-256. Los kernels de inferencia están escritos en Rust con aceleración CUDA y se declaran más rápidos que cuBLAS BF16 en las 7/7 proyecciones por capa (363,53 µs frente a 437,74 µs en condiciones de L2 fría, +20,4%). El binario `wmap` incluye decodificación especulativa configurable (`--spec-k`), verificación de integridad (`wmap verify`), restauración a Safetensors (`wmap restore`) y un servidor compatible con las APIs de Ollama y OpenAI. No hay ajuste fino (finetune) sobre el modelo base: los pesos son los originales sin modificar.

## Capacidades

- Generación de texto en inglés, portugués y chino.
- Razonamiento y matemáticas heredados de Qwen3-4B (capacidades del modelo base; no se aportan benchmarks en este repositorio).
- Generación y refactorización de código: el autor reporta una prueba de refactorización con `spec-k=7` que alcanza 97,47 tok/s con 160/160 IDs exactos.
- Servicio local con API compatible con OpenAI y Ollama en `http://127.0.0.1:11434/`, lo que habilita integración directa con clientes existentes.
- Decodificación especulativa configurable (`spec-k`) para aumentar el throughput en tareas de código.
- Verificación de integridad de pesos mediante SHA-256 y restauración exacta a Safetensors.
- Contexto de servicio configurable hasta 4096 tokens (`--max-seq 4096`); el ejemplo documenta contexto de 2048 tokens con 60,34 tok/s y 3,23 GiB de VRAM libre.
- Modo "thinking" y tool calling: no confirmados en la información proporcionada para esta variante; dependen del modelo base Qwen3-4B.

## Casos de uso

- **Inferencia local en GPU de 12 GB con contexto largo**: con el formato BF16 estándar el modelo agota la memoria a 2048 tokens (OOM reportado); la versión `.wmap` ejecuta esa configuración a 60,34 tok/s con 3,23 GiB libres. Es el caso de uso diferencial del repositorio.
- **Asistente de código en el portátil o estación de trabajo**: la refactorización con decodificación especulativa (`spec-k=7`) alcanza 97,47 tok/s, unas 2,39 veces más que PyTorch Eager, lo que hace viable la edición interactiva de código en hardware de gama media.
- **Servidor local compatible con OpenAI para aplicaciones existentes**: `wmap serve` expone la API en el puerto 11434, de modo que herramientas que ya hablan con OpenAI u Ollama pueden apuntar al endpoint local sin cambios de código.
- **Pipeline de CI/CD con verificación de integridad**: `wmap verify` comprueba SHA-256 de los pesos antes de cada ejecución, lo que permite auditar que el artefacto servido en producción es exactamente el modelo original.
- **Distribución de modelos en entornos con ancho de banda o disco limitados**: el bundle ocupa 5,29 GiB frente a 7,51 GiB del BF16 original (-29,53%), lo que reduce el coste de almacenamiento y transferencia en réplicas de inferencia.
- **Prototipado multilingüe en inglés, portugués y chino**: el modelo cubre las tres lenguas declaradas y puede servir de base para pruebas de generación y análisis en esos idiomas sin salir del entorno local.
- **Restauración y migración a otros runtimes**: `wmap restore` devuelve Safetensors bit-exactos, permitiendo usar el mismo modelo en vLLM, TGI o Transformers cuando se necesite otra pila de servicio.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan el modelo original en PyTorch BF16 con la versión `.wmap` sobre hardware no especificado (GPU de 12 GB en la prueba de contexto largo):

| Metrica | Qwen3-4B BF16 (PyTorch) | WMap `.wmap` (Rust + CUDA) |
|---|---:|---:|
| Tamano en disco | 7,51 GiB | 5,29 GiB (-29,53%) |
| VRAM residente de pesos | 7,67 GiB | 5,33 GiB (-28,81%, 2,21 GiB liberados) |
| Decodificacion (`L=512`, greedy) | 40,73 tok/s (Eager) · 42,65 (Graph) | 63,11 tok/s (+55,0% frente a Eager) |
| Latencia p95 por token (`L=512`) | 25,46 ms (Eager) · 23,97 ms (Graph) | 16,12 ms (-32,7% frente a Graph) |
| Contexto largo (`L=2048`, `spec-k=0`) | OOM en GPU de 12 GB | 60,34 tok/s (3,23 GiB de VRAM libre) |
| Refactorizacion de codigo (`spec-k=7`) | 40,73 tok/s | 97,47 tok/s (2,39×, 160/160 IDs exactos) |
| 7 proyecciones por capa (L2 frio) | 437,74 µs (cuBLAS BF16) | 363,53 µs (+20,4% frente a cuBLAS) |
| Fidelidad numerica y restauracion | Referencia | 0 diferencias de bits (774.192 llamadas) · 100% SHA-256 |

No se han publicado en la información disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) para esta variante ni para el modelo base en este repositorio. El propio autor advierte que las mediciones de kernel cubren las entradas probadas y no garantizan la misma precisión en todos los benchmarks.

## Requisitos de hardware

- **VRAM estimada para pesos**: 5,33 GiB en el runtime `.wmap` (frente a 7,67 GiB en BF16 PyTorch). Con contexto de 2048 tokens el consumo total deja 3,23 GiB libres en una GPU de 12 GB.
- **GPU de referencia de las mediciones**: el autor indica que la prueba de contexto largo (`L=2048`) se ejecutó en una GPU de 12 GB que con BF16 sufre OOM; el modelo concreto no se especifica en la información disponible.
- **GPU recomendadas**: cualquier GPU con al menos 8-12 GB de VRAM para el modelo en `.wmap` con contexto moderado; GPU de 16 GB o superior para contexto de 4096 tokens y margen de cabecera.
- **¿Cabe en GPU de consumo?** Sí: con 5,33 GiB de pesos residentes cabe en GPUs de 8 GB (con margen reducido y contexto corto), 12 GB (caso documentado) y 16 GB o más. Se requiere CUDA, según los tags del repositorio (`cuda`).
- **Opciones de despliegue**: servidor propio `wmap serve` con APIs compatibles con Ollama y OpenAI en el puerto 11434; WMap Studio Web UI; restauración a Safetensors (`wmap restore`) para usar con vLLM, TGI o Transformers; no hay soporte documentado para llama.cpp ni GGUF.
- **Latencia y throughput medidos**: 16,12 ms p95 por token a `L=512`; 63,11 tok/s greedy a `L=512`; 97,47 tok/s en refactorización de código con `spec-k=7`; 60,34 tok/s a `L=2048`.
- **Requisitos de instalación**: binario `wmap` para Ubuntu/Debian (`.deb`), Windows (`.exe`), `.tar.gz`/`.zip` o instalador de una línea; no requiere Python ni compilación según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B (original, PyTorch BF16) | 4B | No disponible en la informacion | Safetensors BF16 | Apache-2.0 | Hugging Face, vLLM, Transformers, llama.cpp (cuantizaciones GGUF de terceros) |
| Qwen3-4B-WMap (este repositorio) | 4B | 4096 en servicio (ejemplo) | `.wmap` (WXE1, lossless) | Apache-2.0 | Hugging Face + binario `wmap` |
| Qwen3-4B en GGUF cuantizado (p. ej. Q4_K_M, de terceros) | 4B | No disponible en la informacion | GGUF | Apache-2.0 (derivada) | Hugging Face, llama.cpp, Ollama |

La diferencia diferencial frente al original es el formato: `.wmap` reduce disco y VRAM sin pérdida y acelera los kernels, pero exige el binario `wmap` (Rust + CUDA) y no es compatible con las pilas estándar sin restaurar a Safetensors. Frente a las cuantizaciones GGUF de terceros, que también reducen el tamaño pero con pérdida de precisión, `.wmap` mantiene cero diferencias de bits verificadas por SHA-256. No se dispone de comparativas de calidad de salida (benchmarks de tareas) en la información proporcionada.

## Limitaciones y advertencias

- **No es un modelo nuevo**: es una reempaquetación de Qwen3-4B. Cualquier sesgo, alucinación o limitación de conocimiento del modelo base se hereda íntegramente.
- **Dependencia del runtime `wmap`**: solo se puede ejecutar con el binario del autor (Rust + CUDA). No hay soporte documentado de vLLM, TGI, llama.cpp, Ollama nativo ni Transformers sin restaurar antes a Safetensors.
- **Solo CUDA y BF16**: no hay rutas CPU-only ni variantes cuantizadas; se requiere GPU NVIDIA con CUDA.
- **Confianza en las cifras del autor**: los benchmarks proceden de la model card y el propio autor advierte que las comparativas de kernel cubren las entradas probadas y no garantizan la misma precisión en todos los benchmarks. No se especifica la GPU de referencia ni la metodología completa.
- **Licencia**: Apache-2.0 permite uso comercial con atribución; se incluye el fichero `LICENSE` del modelo base. Cualquier redistribución debe mantener aviso de licencia y atribución a Alibaba Cloud / Qwen Team.
- **Idiomas limitados**: solo inglés, portugués y chino declarados; el rendimiento en castellano no está evaluado en la información proporcionada.
- **Madurez del proyecto**: repositorio con 0 descargas y 0 likes en la consulta, creado el 16 de diciembre de 2026. Conviene tratar el formato `.wmap` como experimental hasta contar con adopción independiente.
- **Contexto**: el ejemplo de servicio usa `--max-seq 4096`; no se detalla si el modelo mantiene calidad plena en ese límite.
- **Riesgo de alucinación**: no mitigado ni evaluado en este repositorio; aplica el riesgo estándar de modelos de 4B en generación abierta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/buildsource/Qwen3-4B-WMap
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio y releases del runtime `wmap`: https://github.com/build-source/wmap
- Releases (binarios): https://github.com/build-source/wmap/releases
- Script de instalación Linux: https://raw.githubusercontent.com/build-source/wmap/main/scripts/install-release.sh
- Script de instalación Windows: https://raw.githubusercontent.com/build-source/wmap/main/scripts/install-release.ps1
- Gráfica de benchmark del repositorio: https://huggingface.co/buildsource/Qwen3-4B-WMAP/resolve/main/benchmark_qwen3_4b_wmap.svg
