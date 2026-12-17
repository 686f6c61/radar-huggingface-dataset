# buildsource/Qwen3-4B-WMAP

## Resumen

Qwen3-4B-WMAP es una reempaquetación sin pérdida del modelo Qwen3-4B de Alibaba Cloud / Qwen Team en el formato propietario `.wmap` (códec WXE1), desarrollada por buildsource. No se trata de un modelo nuevo ni de un fine-tune: los pesos BF16 originales se compilan de forma reversible y bit-exacta, de modo que la salida numérica es idéntica al Qwen3-4B original (0 diferencias de bit en 774.192 llamadas a kernels fusionados) mientras se reduce el tamaño en disco y en VRAM.

El interés de esta variante es de infraestructura, no de capacidades: emplea kernels fusionados en Rust + CUDA que superan a cuBLAS BF16 en las 7 proyecciones por capa, con un 29,53 % menos de espacio en disco (5,29 GiB frente a 7,51 GiB) y un 28,81 % menos de VRAM residente (5,33 GiB frente a 7,67 GiB). Según la model card, el decode greedy a L=512 pasa de 40,73 tok/s (PyTorch eager) a 63,11 tok/s, y con decodificación especulativa (`spec-k=7`) alcanza 97,47 tok/s (2,39×).

El modelo subyacente es Qwen3-4B, un transformer denso de 4.000 millones de parámetros con contexto nativo de 32.768 tokens (extensible a 131.072 mediante YaRN) y modo de razonamiento ("thinking") activable. La licencia es Apache-2.0 y el repo ocupa 5,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizacion sin perdida en formato `.wmap` (codec WXE1) |
| Parametros totales | 4.000 millones (Qwen3-4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; extensible a 131.072 con YaRN |
| Tipos de cuantizacion | BF16 sin perdida (bit-exact); no se ofrecen cuantizaciones con perdida en este repo |
| Idiomas soportados | Ingles, portugues, chino (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.wmap` (bundle WXE1); restaurable a safetensors BF16 con `wmap restore` |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B, un transformer denso con atención estándar y modo de razonamiento integrado. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; esos datos corresponden a la model card original de Qwen3-4B, no incluida aquí.

La innovación de esta variante es puramente de formato y runtime: el códec WXE1 empaqueta los exponentes de los pesos BF16 de forma reversible, y los kernels fusionados en Rust + CUDA ejecutan las proyecciones de cada capa con 0 diferencias de bit respecto a PyTorch/cuBLAS BF16. La model card reporta que las 7 proyecciones por capa son un 20,4 % más rápidas que cuBLAS BF16 en frío (363,53 µs frente a 437,74 µs) y que la restauración a safetensors verifica el 100 % de los hashes SHA-256. También soporta decodificación especulativa (`spec-k`), que en el benchmark de refactorización de código alcanza 97,47 tok/s con 160/160 IDs exactos.

## Capacidades

- Generación de texto en inglés, portugués y chino.
- Razonamiento paso a paso mediante modo "thinking" (etiquetas think) activable, heredado de Qwen3.
- Generación de código y matemáticas (capacidades del Qwen3-4B base).
- Soporte de tool calling / function calling (heredado de Qwen3).
- Capacidades de agente y razonamiento multi-paso (heredadas de Qwen3).
- Decodificación especulativa acelerada (`spec-k`) integrada en el runtime `wmap`.
- Verificación de integridad bit-exacta (SHA-256) y restauración a safetensors.
- Servidor compatible con API OpenAI y Ollama en `http://127.0.0.1:11434/` mediante `wmap serve`.
- No incluye visión ni audio.

## Casos de uso

- Despliegue en GPU de 12 GB con contexto largo: según la model card, el Qwen3-4B original hace OOM a L=2048 en una GPU de 12 GB, mientras que la variante WMAP sirve esa longitud a 60,34 tok/s con 3,23 GiB de VRAM libre, gracias al 28,81 % de ahorro en pesos residentes.
- Inferencia de código en producción con baja latencia: el runtime soporta tool calling y decodificación especulativa (`spec-k=7`), alcanzando 97,47 tok/s en tareas de refactorización con 160/160 IDs exactos, adecuado para pipelines de CI/CD o asistentes de código.
- Servicio local compatible con OpenAI y Ollama: `wmap serve` expone la API en el puerto 11434, lo que permite sustituir un backend Ollama existente sin cambiar clientes ni integraciones.
- Evaluación reproducible de modelos: al ser bit-exacto respecto a PyTorch BF16, sirve para reproducir resultados de benchmarks de Qwen3-4B con menor huella de memoria y sin deriva numérica.
- Entornos con almacenamiento limitado: el bundle ocupa 5,29 GiB frente a 7,51 GiB del safetensors BF16 (-29,53 %), útil para distribuir el modelo en imágenes de contenedor o nodos con disco reducido.
- Verificación de integridad en cadena de suministro: `wmap verify` comprueba el 100 % de los hashes SHA-256 y `wmap restore` recupera los safetensors originales, lo que facilita auditorías de artefactos de modelo.
- Atención al cliente multi-turno en portugués, inglés o chino: el contexto de 32.768 tokens (extensible a 131.072 con YaRN) permite conversaciones largas con historial extenso.

## Benchmarks y rendimiento

Datos publicados en la model card (Original Qwen3-4B BF16 en PyTorch/cuBLAS frente a WMap `.wmap` con Rust + CUDA):

| Metrica | Qwen3-4B BF16 (PyTorch) | Qwen3-4B-WMAP |
|---|---:|---:|
| Tamano en disco | 7,51 GiB | 5,29 GiB (-29,53 %) |
| VRAM residente de pesos | 7,67 GiB | 5,33 GiB (-28,81 %, 2,21 GiB liberados) |
| Decode (L=512, greedy) | 40,73 tok/s (Eager) · 42,65 (Graph) | 63,11 tok/s (+55,0 % vs Eager) |
| Latencia p95 por token (L=512) | 25,46 ms (Eager) · 23,97 ms (Graph) | 16,12 ms (-32,7 % vs Graph) |
| Contexto largo (L=2048, spec-k=0) | OOM en GPU de 12 GB | 60,34 tok/s (3,23 GiB VRAM libre) |
| Refactorizacion de codigo (spec-k=7) | 40,73 tok/s | 97,47 tok/s (2,39×, 160/160 IDs exactos) |
| 7 proyecciones por capa (L2 frio) | 437,74 µs (cuBLAS BF16) | 363,53 µs (+20,4 % vs cuBLAS) |
| Fidelidad numerica | Referencia | 0 diferencias de bit (774.192 llamadas), 100 % SHA-256 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible; al ser bit-exacto, los resultados de Qwen3-4B original serían aplicables, pero no se aportan cifras en este repositorio.

## Requisitos de hardware

- VRAM estimada para pesos: 5,33 GiB en BF16 sin pérdida (frente a 7,67 GiB del original).
- GPU recomendadas: no se especifican modelos concretos en la información disponible; el benchmark se realizó en una GPU de 12 GB (el original hace OOM a L=2048 en esa misma GPU y WMAP no).
- Cabe en GPU de consumo de 12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070) con contexto largo; en GPUs de 8 GB no hay datos publicados.
- Opciones de despliegue: runtime `wmap` (Rust + CUDA) con `wmap serve`, que expone API OpenAI y Ollama en el puerto 11434; también `wmap studio` como interfaz web. No se mencionan vLLM, llama.cpp ni TGI para este formato.
- Latencia y throughput: 63,11 tok/s en decode greedy a L=512, p95 de 16,12 ms por token, 60,34 tok/s a L=2048 y 97,47 tok/s con `spec-k=7` en refactorización de código.
- Requiere CUDA; no se indica soporte para CPU, ROCm ni Metal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Rendimiento relativo |
|---|---|---|---|---|---|
| Qwen3-4B (original) | 4.000 M | 32.768 (131.072 con YaRN) | safetensors BF16, PyTorch/cuBLAS | Apache-2.0 | Referencia: 40,73 tok/s (L=512 eager), 7,51 GiB en disco |
| Qwen3-4B-WMAP | 4.000 M | 32.768 (131.072 con YaRN) | `.wmap` WXE1, Rust + CUDA | Apache-2.0 | 63,11 tok/s (L=512), 5,29 GiB en disco, 0 diferencias de bit |
| Qwen3-4B en GGUF (Q4_K_M) | 4.000 M | 32.768 | GGUF, llama.cpp | Apache-2.0 | No disponible en la información proporcionada; cuantización con pérdida |

No se dispone de datos de otros modelos comparables (por ejemplo, Llama 3.2 3B o Gemma 3 4B) en la información proporcionada.

## Limitaciones y advertencias

- El formato `.wmap` es propietario de buildsource y requiere su runtime `wmap` (Rust + CUDA); no es compatible con vLLM, llama.cpp, TGI ni transformers estándar sin restaurar antes a safetensors.
- Dependencia de CUDA: no se documenta soporte para CPU, ROCm ni Apple Silicon.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 16 de diciembre de 2026) sin validación independiente de la comunidad.
- Las cifras de rendimiento provienen únicamente de la model card del autor; no hay benchmarks de terceros que las confirmen.
- Los benchmarks publicados son de velocidad y fidelidad numérica, no de calidad de tarea (MMLU, HumanEval, GSM8K); no se aportan resultados de calidad.
- Al heredar Qwen3-4B, comparte sus sesgos y su riesgo de alucinación; no se documentan mitigaciones específicas en este repositorio.
- Cobertura de idiomas limitada a inglés, portugués y chino según la model card; el rendimiento en castellano no está documentado.
- Aunque la licencia es Apache-2.0, el uso comercial del runtime `wmap` depende de los términos del proyecto build-source/wmap, no detallados en la información disponible.
- La decodificación especulativa (`spec-k`) solo se ha validado en el benchmark de refactorización de código; su comportamiento en otras tareas no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/buildsource/Qwen3-4B-WMAP
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio del runtime: https://github.com/build-source/wmap
- Releases del runtime: https://github.com/build-source/wmap/releases
- Script de instalación Linux: https://raw.githubusercontent.com/build-source/wmap/main/scripts/install-release.sh
- Script de instalación Windows: https://raw.githubusercontent.com/build-source/wmap/main/scripts/install-release.ps1
- Benchmark (SVG): https://huggingface.co/buildsource/Qwen3-4B-WMAP/resolve/main/benchmark_qwen3_4b_wmap.svg
