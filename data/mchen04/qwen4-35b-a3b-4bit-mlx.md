# mchen04/Qwen4-35B-A3B-4bit-MLX

## Resumen

Qwen4-35B-A3B-4bit-MLX es una cuantización de 4 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario mchen04 y empaquetada específicamente para Apple Silicon mediante la librería MLX y el framework mlx-vlm. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.484 millones de parámetros totales y capacidades multimodales de texto e imagen (pipeline image-text-to-text). Esta versión concreta reduce los pesos a 4 bits (group size 64) manteniendo todos los expertos del modelo original, sin poda.

La característica técnica más destacable de este checkpoint es la gestión de la tabla PLE (n-gram) del modelo base: en lugar de cargarla en memoria de GPU cableada, se almacena en un fichero externo mapeado en memoria (`ple-store.json`, 11,92 GiB), de modo que los pesos residentes quedan en 19,19 GiB. Esto permite ejecutar un modelo de 35B en un Mac con solo 24 GiB de RAM unificada usando el cargador de memoria acotada incluido (`run_bounded.py`), con un pico de memoria MLX de 9,70 GiB.

El interés actual de esta ficha es práctico: demuestra que es posible servir localmente un modelo MoE multimodal de 35B en hardware de consumo Apple (M4 Mac mini, 24 GiB) con licencia Apache-2.0, a costa de un throughput de decodificación bajo (en torno a 3-4 tokens por segundo) y de un ecosistema de inferencia limitado al stack MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal texto-imagen; familia qwen4_moe |
| Parametros totales | 35.484.178.323 (35,48B) |
| Parametros activos | no disponible (modelo base A3B, activación no especificada en la información disponible) |
| Longitud de contexto | no disponible (los benchmarks cubren hasta 4096 tokens de prompt) |
| Tipos de cuantizacion | 4 bits MLX (group size 64); familia completa en BF16, 8, 6 y 4 bits, y variantes REAP128/REAP192 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con store externo mmap `ple-store.json` para la tabla PLE |
| Tamano del repo | 33,4 GB (31,15 GiB en disco; pesos residentes 19,19 GiB; PLE externo 11,92 GiB) |
| Bits efectivos por peso | 4,645 (residente); 4,775 (incluyendo PLE) |
| Libreria de inferencia | mlx / mlx-vlm |
| Revision del modelo base | Qwen/Qwen4-35B-A3B@849378c8db0d4537b7c6731738147378729d8920 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.484 millones de parámetros totales y capacidades multimodales (procesa texto e imagen, pipeline image-text-to-text). La información disponible no detalla el número de parámetros activos por token, la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; estos datos corresponden a la model card del modelo base, que no se ha proporcionado.

La aportación técnica de este checkpoint es la cuantización y el empaquetado para Apple Silicon: pesos a 4 bits con group size 64, sin poda (se conservan todos los expertos), y una innovación de gestión de memoria relevante. La tabla PLE (n-gram) del modelo se externaliza a un fichero mmap (`ple-store.json`) referenciado desde `text_config.ple_storage`, de forma que no ocupa memoria de GPU cableada. El repositorio incluye scripts de reproducción (`reproduce.py` con modos `infer` y `verify-rebuild`) y un directorio `recipe/` para reconstruir y verificar la cuantización.

## Capacidades

- Generación de texto y respuesta a preguntas en formato conversacional (evaluado con 9/10 en QA de texto held-out).
- Comprensión de imágenes y respuesta sobre ellas (image-text-to-text; 4/4 en QA de visión held-out).
- Razonamiento multimodal combinando prompt textual e imagen (`--image path/to/image.png` en el cargador incluido).
- Ejecución en modo greedy determinista (`temperature=0.0`) verificada en los benchmarks.
- Capacidades de tool calling, function calling, agentes y razonamiento multi-paso: no disponibles en la información proporcionada (dependen del modelo base).
- Cobertura multilingüe: no disponible.
- Modo thinking u otras capacidades especiales: no disponibles en la información proporcionada.

## Casos de uso

- Asistente local de preguntas y respuestas sobre documentos e imágenes en un Mac de 24 GiB: el cargador `run_bounded.py` con `--cache-gib 10` permite mantener el modelo en memoria acotada y responder consultas multimodales sin conexión a servicios externos.
- Análisis de capturas de pantalla o diagramas en flujos de trabajo de escritorio: la variante conserva la torre de visión (4/4 en QA de visión) y acepta imágenes junto al prompt, lo que sirve para extraer información de figuras o interfaces.
- Prototipado e investigación en Apple Silicon: útil para validar pipelines mlx-vlm, comparar cuantizaciones (4/6/8 bits, REAP) y medir latencia real en hardware de consumo antes de invertir en GPU dedicada.
- Evaluación de modelos MoE multimodales en entornos con restricciones de privacidad: al ejecutarse íntegramente en local, los datos de texto e imagen no salen del equipo.
- Docencia y demostraciones de cuantización: el repositorio incluye recetas de reconstrucción y verificación (`reproduce.py --mode verify-rebuild`) que permiten ilustrar el impacto de la cuantización en perplejidad y calidad.
- Generación de texto por lotes de baja urgencia: con 3-4 tokens/s de decodificación, es adecuado para tareas asíncronas (resúmenes, clasificación, respuestas cortas) más que para interacción en tiempo real.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en un Apple M4 Mac mini con 24 GiB de RAM unificada (macOS 26.2, Python 3.12.13, mlx 0.32.5, mlx-vlm 0.8.2, transformers 5.26.0), decodificación greedy:

| Metrica | Valor |
|---|---|
| Tamano en disco | 31,15 GiB |
| Pesos residentes | 19,19 GiB |
| PLE externo | 11,92 GiB |
| Bits efectivos por peso (residente) | 4,645 |
| Bits efectivos por peso (incl. PLE) | 4,775 |
| Perplejidad held-out (seed 42) | 3,885 |
| QA de texto held-out | 9/10 (90,0%) |
| QA de visión held-out | 4/4 (100,0%) |
| Pico de memoria MLX | 9,70 GiB |

Rendimiento por longitud de contexto (1 warmup + 3 ejecuciones cronometradas, `max_tokens=64`):

| Contexto | Tokens de prompt | Prompt tok/s mediana (min-max) | Decode tok/s mediana (min-max) | Tokens generados | Pico memoria MLX | Errores |
|---|---|---|---|---|---|---|
| 128 | 153 | 5,7 (5,6-5,8) | 3,8 (3,1-3,8) | 64 | 8,29 GiB | 0 |
| 1024 | 1002 | 22,6 (22,4-22,7) | 3,1 (3,0-3,1) | 64 | 8,88 GiB | 0 |
| 4096 | 3912 | 36,5 (34,0-40,6) | 3,5 (3,2-3,6) | 64 | 9,70 GiB | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada: los pesos residentes ocupan 19,19 GiB; con el cargador acotado el pico medido es de 9,70 GiB en un Mac de 24 GiB. En modo `mlx-vlm` estándar se necesita RAM suficiente para los 19,19 GiB residentes más la caché KV.
- GPU recomendadas: Apple Silicon (M4 Mac mini de 24 GiB verificado; presumiblemente M-series con memoria unificada suficiente). No hay datos de ejecución en A100, H100 ni RTX 4090, ya que el formato es MLX y no CUDA.
- Cabe en GPU de consumo: sí, en Apple Silicon de consumo; no aplica a GPUs NVIDIA/AMD por el formato MLX.
- Opciones de despliegue: mlx-vlm (versión fijada en el commit f7fcdbe), cargador `run_bounded.py` incluido, y scripts `reproduce.py`/`recipe/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación de 3,1-3,8 tok/s y prefill de 5,7-36,5 tok/s según contexto, medidos en M4 de 24 GiB; el throughput crece con la longitud del prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-4bit-MLX (esta ficha) | 35,48B (MoE) | no disponible | 4 bits MLX | Apache-2.0 | Apple Silicon, 24 GiB verificado |
| Qwen4-35B-A3B-8bit-MLX (mismo autor) | 35,48B (MoE) | no disponible | 8 bits MLX | Apache-2.0 | Apple Silicon; 35,48 GiB residentes |
| Qwen4-35B-A3B-REAP192-4bit-MLX (mismo autor) | 35,48B base, podado REAP192 | no disponible | 4 bits MLX | Apache-2.0 | Apple Silicon; 14,96 GiB residentes |
| Qwen/Qwen4-35B-A3B (modelo base) | 35,48B (MoE) | no disponible | BF16 | Apache-2.0 | GPU de datacenter |

La comparación con alternativas de otros fabricantes (por ejemplo, modelos MoE multimodales de tamaño similar) no está disponible en la información proporcionada. Dentro de la propia familia, la variante 8 bits ofrece mayor fidelidad a costa de más memoria, y las variantes REAP reducen parámetros mediante poda con distinto equilibrio calidad/memoria.

## Limitaciones y advertencias

- Rendimiento de decodificación bajo: 3,1-3,8 tok/s en M4 de 24 GiB, insuficiente para interacción conversacional fluida en tiempo real.
- Ecosistema restringido: solo funciona con el stack MLX/mlx-vlm en Apple Silicon; no es desplegable en vLLM, llama.cpp, Ollama o TGI, ni en GPUs NVIDIA.
- Versiones fijadas: el quickstart exige mlx 0.32.5, transformers 5.26.0, huggingface_hub 2.5.0 y un commit concreto de mlx-vlm, lo que limita la portabilidad y la reproducibilidad futura.
- La gestión de la tabla PLE como store externo mmap añade complejidad operativa (fichero `ple-store.json` de 11,92 GiB que debe acompañar a los pesos).
- Perplejidad held-out de 3,885 y QA de 9/10 en texto: la cuantización a 4 bits introduce degradación respecto al modelo base, no cuantificada en la información disponible.
- Sesgos conocidos, riesgo de alucinación y limitaciones idiomáticas: no disponibles en la información proporcionada; deben consultarse en la model card del modelo base.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de las dependencias (mlx-vlm) antes de producción.
- Las variantes de 1 y 2 bits no se publicaron por falta de soporte o colapso de calidad (PPL ~1000, 0/10 en QA de texto), lo que indica que 4 bits es el límite práctico inferior de esta familia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mchen04/Qwen4-35B-A3B-4bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Colección Qwen4-35B-A3B (MLX): https://huggingface.co/collections/mchen04/qwen4-35b-a3b-mlx-6b16ecd034f32c704f590b79
- Variante BF16: https://huggingface.co/mchen04/Qwen4-35B-A3B-BF16-MLX
- Variante 8 bits: https://huggingface.co/mchen04/Qwen4-35B-A3B-8bit-MLX
- Variante 6 bits: https://huggingface.co/mchen04/Qwen4-35B-A3B-6bit-MLX
- Variante REAP192 8 bits: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-8bit-MLX
- Variante REAP192 6 bits: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-6bit-MLX
- Variante REAP192 4 bits: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-4bit-MLX
- Variante REAP128 6 bits: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP128-6bit-MLX
- Variante REAP128 4 bits: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP128-4bit-MLX
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
