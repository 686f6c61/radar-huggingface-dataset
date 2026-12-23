# mlboydaisuke/edge-llm-bench-files

## Resumen

`mlboydaisuke/edge-llm-bench-files` no es un modelo de lenguaje en sentido estricto, sino un repositorio de ficheros GGUF cuantizados creados para el proyecto [edge-llm-bench](https://github.com/john-rocky/edge-llm-bench), una herramienta de benchmarking que compara runtimes de inferencia en el borde (edge) ejecutando el mismo modelo con ficheros que almacenan cada grupo de pesos al mismo número de bits. El autor, mlboydaisuke, publica cuantizaciones Q4_0 (con variantes de embedding y head en Q8_0 o Q4_0) de una lista heterogénea de modelos base de distintos desarrolladores.

El repositorio agrupa cuantizaciones de modelos tan dispares como Qwen3-4B, Qwen3.5-4B, Qwen3.5-9B, Qwen3.8-27B, Gemma-4-26B-A4B-it, Ministral-3-8B-Instruct-2512, Granite-4.2-3B, LFM2.5-1.2B-Instruct/Thinking, G9v3-3B y otros, con un tamaño total de 85,5 GB. Los metadatos del Hub indican 2.988.656.640 parámetros de pesos completos, aunque esa cifra corresponde a un fichero concreto y no al conjunto del repositorio.

Su relevancia es práctica: permite reproducir comparativas de rendimiento entre runtimes (llama.cpp, etc.) sin sesgos introducidos por diferencias de cuantización entre motores, algo útil para quien despliega LLMs en CPU, móviles o dispositivos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de cuantizaciones GGUF de múltiples modelos base; arquitectura heredada de cada modelo origen) |
| Parámetros totales | 2.988.656.640 según metadatos del Hub (corresponde a un fichero concreto; el repo agrupa modelos de ~1B a ~27B) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo base de cada fichero) |
| Tipos de cuantización | Q4_0 en cuerpo; embedding y head en Q8_0 o Q4_0 según fichero; tensores pequeños (normas) en F32 |
| Idiomas soportados | No disponibles |
| Licencia | Per-file (licencia heredada de cada modelo base: Apache-2.0 en la mayoría, LFM Open License v1.0 para los LFM2.5) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Este repositorio no entrena ningún modelo: redistribuye cuantizaciones GGUF derivadas de modelos base publicados por terceros (Qwen, Google, Mistral, IBM Granite, LiquidAI, NVIDIA, OpenBMB, ai9stars, ccore). Cada fichero se genera a partir de una revisión concreta del modelo origen, documentada en la model card con el hash de revisión y un `HOW_MADE.md` por carpeta que describe el proceso de cuantización.

La innovación metodológica del proyecto edge-llm-bench es fijar el número de bits por grupo de pesos de forma consistente entre runtimes: cuerpo en Q4_0, embeddings y head en Q8_0 o Q4_0 según el fichero, y tensores pequeños como las capas de normalización en F32. De este modo, las diferencias de throughput o latencia observadas entre motores de inferencia reflejan la implementación del runtime y no artefactos de cuantización distinta. En algunos ficheros (Gemma-4-26B-A4B-it) el router de expertos se mantiene en F32, y en varios se elimina el encoder de visión o audio para dejar solo texto.

## Capacidades

- Generación de texto y conversación: los ficheros derivados de modelos `-Instruct` o `-it` conservan la capacidad conversacional del modelo base.
- Razonamiento: los ficheros derivados de variantes `-Thinking` (LFM2.5-1.2B-Thinking) mantienen el modo de razonamiento del modelo origen, con etiquetas think.
- Código: los ficheros derivados de modelos coder (Qwen3.5-4B-3D-Coder) conservan la capacidad de generación de código del origen.
- Multilingüismo: depende del modelo base; no se documenta en esta ficha.
- Visión y audio: explícitamente ausentes en varios ficheros (Qwen3.5-4B, Qwen3.5-9B, Ministral-3-8B, Gemma-4-26B-A4B-it), que se publican solo como texto, sin encoder de visión ni audio.
- Tool calling y agentes: no documentado en este repositorio; depende del modelo base.
- Ejecución en CPU: probado con llama.cpp b12986 sobre Linux x86-64 en CPU.

## Casos de uso

- Benchmarking de runtimes de inferencia en el borde: descargar un fichero GGUF concreto y ejecutarlo con llama.cpp, MLC, Ollama u otro motor para comparar throughput y latencia con condiciones de cuantización idénticas entre motores.
- Validación de pipelines de cuantización: usar los ficheros como referencia reproducible para comprobar que una nueva versión de una herramienta de cuantización produce pesos equivalentes a los publicados.
- Despliegue en dispositivos con recursos limitados: los ficheros de modelos de 1B a 4B en Q4_0 caben en memoria de móviles, Raspberry Pi o mini-PC sin GPU y permiten inferencia local.
- Selección de modelo para una tarea concreta: comparar en el mismo hardware varios modelos base (Qwen3-4B frente a Granite-4.2-3B, por ejemplo) con cuantización homogénea para decidir cuál desplegar.
- Reproducción de experimentos académicos: fijar el fichero GGUF y la revisión del modelo base para que los resultados de una evaluación sean reproducibles bit a bit.
- Pruebas de regresión en CI: integrar `llama-cli` con un fichero pequeño (por ejemplo LFM2.5-1.2B-Instruct) en un pipeline para detectar degradaciones de calidad o de rendimiento tras actualizar el runtime.
- Evaluación de modelos con modo de razonamiento en el borde: comparar LFM2.5-1.2B-Instruct frente a LFM2.5-1.2B-Thinking con la misma cuantización para medir el coste del modo thinking en dispositivos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio está diseñado precisamente para producir esas comparativas mediante la herramienta edge-llm-bench, pero los números no se incluyen en la model card.

## Requisitos de hardware

- VRAM estimada: depende del fichero. Como referencia orientativa, un modelo de ~1B en Q4_0 ocupa del orden de 0,7-1 GB; uno de ~4B, del orden de 2,5-3 GB; uno de ~9B, del orden de 5-6 GB; uno de ~27B, del orden de 15-17 GB. Cifras aproximadas, no publicadas en la model card.
- GPU recomendadas: no especificadas. El repositorio se probó en CPU x86-64 con llama.cpp b12986; los ficheros pequeños (1B-4B) son aptos para GPU de consumo (RTX 3060, RTX 4090) y para CPU; los de 9B y 27B requieren GPU con más memoria (RTX 4090 de 24 GB o superior para el de 27B en Q4_0).
- Cabe en GPU de consumo: sí para los ficheros de 1B a 9B; el de 27B en Q4_0 entra ajustado en 24 GB.
- Opciones de despliegue: llama.cpp (probado), y en general cualquier runtime compatible con GGUF (Ollama, llama-cpp-python, MLC, etc.), aunque el proyecto solo documenta llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | edge-llm-bench-files | Repositorio GGUF oficial del modelo base (p. ej. Qwen/Qwen3-4B-GGUF) | Cuantizaciones comunitarias genéricas (TheBloke, bartowski) |
|---|---|---|---|
| Naturaleza | Colección de cuantizaciones para benchmarking entre runtimes | Cuantizaciones oficiales del modelo | Cuantizaciones comunitarias con múltiples métodos |
| Consistencia de bits por grupo | Sí, fijada explícitamente por fichero | No garantizada entre métodos | Variable |
| Cobertura de modelos | Múltiples familias (Qwen, Gemma, Granite, LFM, Mistral, etc.) | Un solo modelo | Uno o varios modelos |
| Licencia | Per-file, heredada del modelo base | La del modelo base | La del modelo base |
| Documentación del proceso | `HOW_MADE.md` por carpeta y revisión fijada | Variable | Variable |

## Limitaciones y advertencias

- No es un modelo entrenado: no debe citarse como modelo propio ni atribuirse capacidades que no herede del modelo base de cada fichero.
- Licencia per-file: cada fichero hereda la licencia de su modelo origen (Apache-2.0 en la mayoría, LFM Open License v1.0 para los LFM2.5). Es obligatorio revisar el fichero `LICENSE` de cada carpeta antes de uso comercial.
- Los metadatos de parámetros (2.988.656.640) corresponden a un fichero concreto, no al conjunto del repositorio; no deben usarse como cifra global.
- Varios ficheros eliminan el encoder de visión o audio (Qwen3.5-4B, Qwen3.5-9B, Ministral-3-8B, Gemma-4-26B-A4B-it): no son aptos para tareas multimodales aunque el modelo base original sí lo sea.
- El router de expertos de Gemma-4-26B-A4B-it se mantiene en F32, lo que aumenta el tamaño del fichero respecto a una cuantización pura Q4_0.
- No se documentan idiomas soportados ni sesgos; deben consultarse en la model card del modelo base correspondiente.
- Riesgo de alucinación: heredado del modelo base; no hay evaluación específica en este repositorio.
- El repositorio ocupa 85,5 GB; la descarga selectiva de un solo fichero es la práctica recomendada.
- Solo se documenta compatibilidad probada con llama.cpp b12986 en Linux x86-64; otros runtimes no están verificados por el autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/edge-llm-bench-files
- Herramienta edge-llm-bench: https://github.com/john-rocky/edge-llm-bench
- Modelos base referenciados (selección):
  - https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
  - https://huggingface.co/Qwen/Qwen3-4B
  - https://huggingface.co/Qwen/Qwen3.8-27B
  - https://huggingface.co/Qwen/Qwen3-1.7B
  - https://huggingface.co/Qwen/Qwen3.5-4B
  - https://huggingface.co/Qwen/Qwen3.5-9B
  - https://huggingface.co/ai9stars/G9v3-3B
  - https://huggingface.co/ibm-granite/granite-4.2-3b
  - https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512
  - https://huggingface.co/google/gemma-4-26B-A4B-it
  - https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
  - https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
  - https://huggingface.co/LiquidAI/LFM2.5-2.6B
  - https://huggingface.co/openbmb/MiniCPM5-1B
  - https://huggingface.co/openbmb/MiniCPM5-2B
  - https://huggingface.co/ibm-granite/granite-4.2-8b
  - https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
