# infosave/Qwen3.6-35B-A3Bcmf

## Resumen

Qwen3.6-35B-A3Bcmf es una cuantización en formato CMF (layout `q4tp`) del modelo base Qwen/Qwen3.6-35B-A3B, publicada por el usuario infosave. Se trata de un modelo de lenguaje de arquitectura MoE (mixture of experts) con 35,51 mil millones de parámetros totales, pensado para generación de texto y ejecutable mediante el runtime `cortiq` (escrito en Rust) con un único archivo de 18,7 GB mapeado en memoria (mmap), que puede ejecutarse en CPU, GPU o memoria unificada (UMA) a partir de los mismos bytes.

La relevancia de esta conversión radica en que conserva la cabeza de predicción multi-token (MTP, un bloque MoE completo de 35,51B parámetros totales), algo que la mayoría de conversiones descartan. El layout `q4tp` emplea tiles de 4 bits con escalas por fila predichas, lo que reduce el tamaño aproximadamente un 7 % respecto a un q4 por tiles convencional con calidad casi idéntica. El modelo base tiene una ventana de contexto no especificada en la información disponible, pero el autor documenta pruebas con prompts de 4096 tokens y contexto de 16 384 tokens mediante atención aproximada O(1).

La ficha describe tanto las características del modelo base (arquitectura, capacidades) como las particularidades de esta cuantización CMF y su runtime, que condicionan el despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 40 capas (10 de atención completa + 30 GatedDeltaNet lineal), 256 expertos enrutados top-8 + experto compartido, head_dim 256, vocab 248 320 |
| Parametros totales | 35,51B (incluye la cabeza MTP, 1 bloque MoE) |
| Parametros activos | No disponible de forma explícita (top-8 de 256 expertos enrutados + experto compartido) |
| Longitud de contexto | No disponible en la información proporcionada (se documentan pruebas con prompts de 4096 tokens y contexto de 16 384 tokens con atención O(1) aproximada) |
| Tipos de cuantizacion | q4tp (tiles de 4 bits con escalas por fila predichas) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (tanto el modelo base como el contenedor CMF y el runtime cortiq) |
| Formato de pesos | CMF (archivo único `qwen36-35b-a3b-q4tp.cmf`, 18 678 996 782 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura híbrida de 40 capas que combina 10 capas de atención completa con 30 capas de GatedDeltaNet (atención lineal), lo que reduce el coste computacional en contextos largos. La capa MoE dispone de 256 expertos enrutados con selección top-8 más un experto compartido, y un vocabulario de 248 320 tokens con head_dim de 256. El modelo incluye una cabeza de predicción multi-token (MTP) compuesta por un bloque MoE completo, que esta conversión CMF preserva íntegramente.

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La innovación técnica destacable de esta publicación es el formato CMF `q4tp`: tiles de 4 bits con escalas por fila predichas que reducen el tamaño del archivo aproximadamente un 7 % respecto a un q4 por tiles convencional, manteniendo una perplejidad idéntica dígito a dígito (3,852 sobre el texto de referencia) tanto en CPU como en el grafo completo en GPU. El runtime `cortiq` soporta carga dinámica de expertos, permitiendo repartir capas entre GPU y host según el presupuesto de VRAM disponible, además de decodificación especulativa mediante la cabeza MTP y atención aproximada O(1) para contexto largo.

## Capacidades

- Generación de texto autoregresiva con arquitectura MoE de 35,51B parámetros totales.
- Razonamiento y matemáticas: capacidades esperadas del modelo base Qwen3.6, aunque no se documentan benchmarks específicos en la información disponible.
- Generación de código: no documentada explícitamente en la model card, pero esperable en la familia Qwen3.6.
- Predicción multi-token (MTP): la cabeza MTP conservada permite decodificación especulativa y aceleración de la generación.
- Contexto largo: soporte de atención lineal GatedDeltaNet en 30 de las 40 capas, con modo de atención aproximada O(1) (`--o1 all`) que mantiene 53,8 tok/s a contexto de 16 384 tokens.
- Servidor compatible con OpenAI: `cortiq serve` expone una API compatible con clientes tipo Cline/Roo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no documentado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Inferencia en equipos con VRAM limitada: gracias a la carga dinámica de expertos de `cortiq` (0.5.48+), el modelo puede ejecutarse con tan solo 4 GB de VRAM (26,9 tok/s, 4/40 capas en GPU) hasta 24 GB o más (122,4 tok/s, grafo completo), lo que permite desplegar un MoE de 35,51B en tarjetas consumer.
- Servidor local compatible con OpenAI: `cortiq serve` expone una API compatible con clientes como Cline o Roo, adecuada para asistentes de código y automatización local sin depender de servicios en la nube.
- Procesamiento de contexto largo: con `--o1 all` y `CMF_O1_GPU=1`, el modelo mantiene 53,8 tok/s a contexto de 16 384 tokens (frente a 37,8 tok/s con atención exacta), útil para resumen de documentos extensos, análisis de repositorios o conversaciones multi-turno largas.
- Despliegue en CPU de servidor: en un servidor de 48 núcleos alcanza 32,6 tok/s, lo que permite servir el modelo en entornos sin GPU para tareas de generación por lotes o prototipado.
- Ejecución en Apple Silicon: en un Apple M4 Air de 24 GB rinde 18,2 tok/s con `CMF_THREADS=8` (pre-0.5.50; se espera aproximadamente el doble con versiones posteriores), adecuado para uso local en portátiles.
- Aceleración de prompt ingest: con CUDA en una RTX A5000 de 24 GB alcanza 2905 tok/s de ingesta de prompt (4096 tokens en 1,4 s hasta el primer token), lo que hace viable la interacción con prompts largos en tiempo real.
- Evaluación e investigación de cuantización: el archivo permite reproducir la conversión con `cortiq convert --model Qwen/Qwen3.6-35B-A3B --quant q4tp`, útil para estudiar el impacto de q4tp y de la preservación de la cabeza MTP en la calidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí reporta métricas de rendimiento del runtime `cortiq`:

| Hardware | Backend | Decode (tok/s) | Prompt ingest (tok/s) |
|---|---|---|---|
| RTX A5000 24 GB | CUDA | 145,2 (0.8.88) | 2905 (4096 tokens, 0.8.92) |
| RTX A5000 24 GB | Vulkan | 104,6–105,2 | 890–1124 (3,6–4,6 s hasta primer token) |
| RTX PRO 6000 Blackwell | Vulkan | 122,4 (0.5.49) | 99 (`CMF_BATCH_K=32`) |
| Servidor 48 núcleos | CPU | 32,6 (0.5.50) | 33 |
| Apple M4 Air 24 GB | CPU | 18,2 (`CMF_THREADS=8`, pre-0.5.50) | — |

Escalado por VRAM en RTX PRO 6000 (cortiq 0.5.50, presupuesto limitado a lo que cada tarjeta detectaría automáticamente):

| VRAM | 4 GB | 6 GB | 8 GB | 12 GB | 16 GB | 24 GB+ |
|---|---|---|---|---|---|---|
| tok/s | 26,9 | 38,3 | 43,6 | 58,8 | 86,9 | 122,4 (grafo completo) |
| Capas en GPU | 4/40 | 9/40 | 14/40 | 24/40 | 34/40 | todas |

La perplejidad es idéntica (3,852 sobre el texto de referencia) en todos los escalones de VRAM, en CPU y en el grafo completo. Con `--o1 all` + `CMF_O1_GPU=1` se mantienen 53,8 tok/s a contexto de 16 384 tokens, frente a 37,8 tok/s con atención exacta.

## Requisitos de hardware

- VRAM mínima: 4 GB para ejecución parcial (4/40 capas en GPU, 26,9 tok/s); 24 GB o más para el grafo completo (122,4 tok/s en RTX PRO 6000).
- GPU recomendadas: RTX A5000 24 GB (145,2 tok/s con CUDA), RTX PRO 6000 Blackwell (122,4 tok/s con Vulkan), RTX 5090 (64,5 tok/s con kernels antiguos; no se reporta cifra con kernels 0.5.43+).
- Cabe en GPU consumer: sí, desde 4 GB de VRAM mediante carga dinámica de expertos; en tarjetas de 8 GB (43,6 tok/s) y 12 GB (58,8 tok/s) el rendimiento es utilizable.
- CPU: 32,6 tok/s en servidor de 48 núcleos; 18,2 tok/s en Apple M4 Air 24 GB (pre-0.5.50).
- Opciones de despliegue: exclusivamente el runtime `cortiq` (0.5.42+ para cargar el archivo; 0.5.43+ para los kernels rápidos; 0.5.48+ para detección automática de VRAM). Backends CUDA (feature de compilación `--features cuda`, requiere driver NVIDIA y CUDA 12.x) y Vulkan. Servidor compatible con OpenAI mediante `cortiq serve`. No se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia: primer token en 1,4 s para un prompt de 4096 tokens en RTX A5000 con CUDA (2905 tok/s de ingesta), frente a 3,6–4,6 s con Vulkan.
- Memoria: archivo único de 18,7 GB mapeado en memoria; el pico de disco durante la conversión es igual al tamaño del archivo de salida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3Bcmf (esta ficha) | 35,51B totales (MoE top-8 de 256 + compartido, incluye MTP) | No disponible (pruebas hasta 16 384 tokens con O(1)) | 145,2 tok/s en RTX A5000 CUDA; 32,6 tok/s en CPU 48 núcleos | Apache-2.0 | Hugging Face, runtime cortiq |
| Qwen/Qwen3.6-35B-A3B (base) | 35,51B totales | No disponible | No disponible en la información proporcionada | Apache-2.0 | Hugging Face |
| Otras cuantizaciones q4 convencionales del mismo base | 35,51B totales | No disponible | No disponible | Apache-2.0 | No disponible |

La comparativa con alternativas de otros autores no está disponible en la información proporcionada. La diferencia documentada frente a conversiones previas del mismo modelo base es que las versiones de `cortiq convert` anteriores a 0.5.42 descartan los tensores `mtp.*` y producen un archivo más pequeño y distinto.

## Limitaciones y advertencias

- Dependencia estricta del runtime: el archivo solo es cargable con `cortiq` 0.5.42 o superior; las versiones 0.5.41 y anteriores no pueden cargarlo (su loader es anterior a las cabezas MTP MoE y su grafo GPU rechaza el layout q4tp). Para el rendimiento reportado se requiere 0.5.43+.
- La atención O(1) (`--o1 all`) es una aproximación y no ofrece garantía de paridad bit a bit; en prompts muy largos la decodificación greedy puede elegir una continuación distinta pero coherente en empates de probabilidad por orden de coma flotante.
- La salida en GPU es idéntica token a token a la de CPU en contexto corto, pero no se garantiza en contextos muy largos con atención aproximada.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican las advertencias habituales de un modelo de lenguaje de 35,51B.
- Idiomas soportados: no disponibles; no se puede confirmar el soporte multilingüe del modelo base a partir de esta ficha.
- Licencia Apache-2.0: permite uso comercial, pero los pesos derivan de la release de Qwen y permanecen bajo sus términos Apache-2.0; el contenedor CMF y el runtime `cortiq` también son Apache-2.0 (ver LICENSE y PATENTS.md del repositorio).
- El modelo base no documenta en esta ficha datos de entrenamiento, benchmarks de calidad ni longitud de contexto oficial, lo que limita la evaluación rigurosa antes de llevarlo a producción.
- El tamaño del repositorio (18,7 GB) y el requisito de mmap implican necesidades de disco y memoria considerables incluso en configuraciones parciales en GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Qwen3.6-35B-A3Bcmf
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio CMF: https://github.com/infosave2007/cmf
- Documentación de ejecución Qwen3.6 MoE: https://github.com/infosave2007/cmf/blob/master/docs/QWEN36_MOE.md
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
