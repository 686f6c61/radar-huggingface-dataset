# empero-ai/OpenFrontier-4B-Qwen3.5-DPO-GGUF

## Resumen

OpenFrontier-4B-Qwen3.5-DPO-GGUF es la version cuantizada en formato GGUF de OpenFrontier-4B-Qwen3.5-DPO, un modelo de 4.205.751.296 parametros derivado de Qwen3.5-4B tras fine-tuning supervisado (SFT) y optimizacion por preferencias directas (DPO) sobre el dataset OpenFrontier-10K (aimar00/OpenFrontier-10K). Lo desarrolla Empero y su proposito es experimental: medir el efecto de una publicacion viral de datos sobre un modelo ya abliterado (sin rechazos).

El modelo es un release de investigacion en ingles, sin entrenamiento de seguridad adicional, pensado para ejecutarse en llama.cpp y runtimes compatibles. Su relevancia radica en servir como estudio reproducible de SFT+DPO sobre datos abiertos y de cuantizacion GGUF (Q2_K, Q4_K_M, Q8_0 y BF16) con mediciones de perplejidad y acierto en preguntas simples.

El autor advierte explicitamente que el modelo rinde peor en matematicas que su modelo fuente: 333 de 500 en MATH-500 frente a 449 del original, por lo que no se recomienda para tareas matematicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B; no se detalla mas) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama-server usa -c 16384 |
| Tipos de cuantizacion | Q2_K, Q4_K_M, Q8_0, BF16 |
| Idiomas soportados | ingles (en) |
| Licencia | empero-research-license-1.0 (uso no comercial en investigacion) |
| Formato de pesos | GGUF (llama.cpp, commit 358311e5) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B y se entreno en dos fases sobre OpenFrontier-10K: primero fine-tuning supervisado (SFT) y despues DPO (direct preference optimization). El checkpoint fuente está abliterado, es decir, se le han eliminado los rechazos, y no se añadio entrenamiento de seguridad. Los archivos GGUF se generaron con llama.cpp; Q4_K_M y Q2_K usan una matriz de importancia construida a partir de texto de Wikipedia y ejemplos del dataset.

La model card indica que las respuestas abren con un bloque de razonamiento delimitado por etiquetas think, que debe reservarse espacio y eliminarse antes de mostrar la salida al usuario final. El template de chat está embebido en el archivo GGUF.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento en modo thinking: cada respuesta incluye un bloque delimitado por etiquetas think.
- SFT y DPO sobre un dataset de investigacion (OpenFrontier-10K); el autor no documenta capacidades de tool calling ni de uso de agentes.
- Debe ejecutarse con llama.cpp (commit 358311e5) u Ollama/LM Studio cargando el archivo directamente.
- El archivo GGUF contiene solo el modelo de texto; la vision requiere un proyector (`mmproj-model-f16.gguf`) de huihui-ai/Huihui-Qwen3.5-4B-abliterated, combinacion no probada por el autor.
- Soporte de endpoints compatibles (tag endpoints_compatible) segun los metadatos del Hub.

## Casos de uso

- Investigacion de alineacion y DPO: reproducir el estudio del autor sobre el efecto de un dataset viral (OpenFrontier-10K) en un modelo de 4B, comparando SFT frente a SFT+DPO con las metricas publicadas (MATH-500, cuestionarios de 4 preguntas y perplejidad).
- Estudio de cuantizacion GGUF: comparar Q2_K, Q4_K_M, Q8_0 y BF16 en perplejidad y acierto para elegir el compromiso calidad/tamano en entornos con memoria limitada.
- Evaluacion de eliminacion de rechazos (abliteration): el modelo hereda un checkpoint abliterado y sin entrenamiento de seguridad añadido, útil para medir sesgos o comportamiento en entornos controlados de laboratorio.
- Prototipado de razonamiento con etiquetas think en local: probar pipelines que separan el bloque de razonamiento de la respuesta final para tareas de analisis reproducibles.
- Generacion de texto en ingles de uso interno: con 4.2B parametros y ventana configurable a 16K en llama-server, es viable para tareas de redaccion o extraccion controlada en entornos de investigacion.
- Banco de pruebas para futuros experimentos de licencia: al ser un release bajo licencia no comercial, sirve como referencia para estudiar condiciones de uso en modelos abiertos.

## Benchmarks y rendimiento

La model card no reporta MMLU, HumanEval ni otros benchmarks estandar. Los datos proporcionados son mediciones propias del autor:

| Metrica | Q2_K | Q4_K_M | Q8_0 | BF16 | Fuente |
|---|---:|---:|---:|---:|---|
| Tamano | 1.974 GB | 2.741 GB | 4.482 GB | 8.424 GB | Medido en decimal GB |
| Perplejidad (muestra Wikipedia) | 13.52 | 11.08 | 10.89 | 10.89 | Comparar solo con BF16 |
| Acierto en 4 preguntas simples | 4 de 4 | 4 de 4 | 3 de 4 | 4 de 4 | Un intento por pregunta |

Adicionalmente, en MATH-500 (500 problemas) el checkpoint SFT obtiene 333 aciertos frente a 449 del modelo fuente (p &lt; 0.001). En 128 problemas, este checkpoint DPO obtiene 79 aciertos frente a 81 del SFT. Estas mediciones se tomaron sobre el checkpoint bf16, no sobre los GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2 GB en Q2_K, ~2.8 GB en Q4_K_M, ~4.5 GB en Q8_0 y ~8.5 GB en BF16, segun los tamanos de archivo reportados (mas overhead de contexto).
- GPU recomendadas: cualquier GPU capaz de alojar el archivo elegido; el autor no recomienda modelos concretos.
- Cabe en GPU de consumo: si, Q4_K_M (2.741 GB) y Q8_0 (4.482 GB) encajan en GPUs de 6-8 GB; BF16 requiere 12 GB o mas.
- Opciones de despliegue: llama.cpp (commit 358311e5 probado), Ollama y LM Studio cargando el archivo directamente. Se recomienda `llama-server -m <archivo> --jinja -c 16384 --temp 0.6 --top-p 0.95 --top-k 50`.
- Latencia y throughput: no disponibless; el autor solo reporta acierto y perplejidad de los archivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OpenFrontier-4B-Qwen3.5-DPO-GGUF | 4.205.751.296 | no disponible (uso 16384 en ejemplo) | empero-research-license-1.0 (no comercial) | Hugging Face, GGUF |
| Qwen3.5-4B (modelo fuente) | no disponible en la model card | no disponible | no disponible en la model card | Hugging Face |
| huihui-ai/Huihui-Qwen3.5-4B-abliterated | no disponible en la model card | no disponible | Apache-2.0 | Hugging Face, incluye proyector de vision |

El autor indica que el modelo fuente de 4B obtiene 449/500 en MATH-500 frente a 333 del checkpoint SFT derivado, lo que convierte al original en la opcion para tareas matematicas. El checkpoint abliterado fuente esta disponible bajo Apache-2.0 segun la model card.

## Limitaciones y advertencias

- Licencia Empero Research License v1.0: solo uso no comercial en investigacion; el uso comercial requiere licencia separada con Empero (hello@empero.org).
- El modelo está abliterado y sin entrenamiento de seguridad: no desplegar sin evaluacion y salvaguardas propias.
- Rendimiento matematico reducido: 333/500 frente a 449/500 del modelo fuente en MATH-500.
- Solo inglés; no se declara soporte multilingue.
- Cada respuesta incluye etiquetas think; debe eliminarse el bloque para usuarios finales y reservarse tokens para el razonamiento.
- La combinacion con el proyector de vision no esta probada por el autor.
- Los datos de perplejidad solo son comparables con la fila BF16; el autor advierte que su bateria de 4 preguntas no es un benchmark.
- Tamano de repo 17.6 GB; los tamanos de archivo son decimales (1 GB = 1.000.000.000 bytes).
- Usar los parametros de muestreo recomendados (temp 0.6, top-p 0.95, top-k 50); con los de Qwen el SFT cae de 333 a 239/500.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/empero-ai/OpenFrontier-4B-Qwen3.5-DPO-GGUF
- Modelo base (checkpoint DPO): https://huggingface.co/empero-ai/OpenFrontier-4B-Qwen3.5-DPO
- Dataset: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Modelo abliterado fuente: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-abliterated
- Qwen3.5-4B original: https://huggingface.co/Qwen/Qwen3.5-4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Web de Empero: https://empero.org
- Licencia: LICENSE (en el repositorio del modelo)
