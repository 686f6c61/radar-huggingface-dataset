# inferencerlabs/Qwen4-35B-A3B-MLX-Q9s

## Resumen

Qwen4-35B-A3B-MLX-Q9s es una cuantización de 9 bits del modelo Qwen4-35B-A3B, publicada por inferencerlabs para su uso con la librería MLX de Apple. El modelo base es un transformer de tipo mixture-of-experts (MoE) desarrollado por el equipo Qwen (Alibaba), con 35 mil millones de parámetros totales y aproximadamente 3 mil millones de parámetros activos por token, lo que lo sitúa en la categoría de modelos MoE de activación dispersa orientados a eficiencia en inferencia. Esta versión concreta está pensada para ejecutarse en hardware Apple Silicon (chips M-series) mediante MLX, y el autor reporta velocidades de aproximadamente 59 tokens por segundo en un M3 Ultra, elevándose a unos 90 tokens por segundo con decodificación especulativa multi-token (MTP) activada.

La ficha corresponde a un artefacto de cuantización, no al modelo original: el repositorio contiene pesos en formato safetensors con cuantización de 9 bits (Q9), con los n-gramas transmitidos desde almacenamiento para reducir la huella de memoria. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada imagen y texto, aunque la model card no detalla la arquitectura de visión. El tamaño del repositorio es de 72,7 GB.

Es relevante ahora porque permite desplegar un modelo MoE multimodal de 35B en equipos de sobremesa con Apple Silicon, con una pérdida de precisión mínima respecto al modelo base según las métricas de perplejidad y accuracy de tokens reportadas por el autor. La licencia no está disponible en la información proporcionada, lo que constituye una limitación importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), según tag `qwen4_moe` |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | ~3B (según sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 9 bits (Q9s); la model card reporta además variantes Q3, Q4, Q5, Q6, Q8 |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería MLX) |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 72,7 GB |
| Librería | mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura mixture-of-experts: de los 35B parámetros totales, aproximadamente 3B se activan por token, lo que reduce el coste computacional por inferencia manteniendo una capacidad de representación propia de un modelo de mayor tamaño. El tag `qwen4_moe` confirma la familia arquitectónica, y el pipeline image-text-to-text indica que el modelo acepta entradas multimodales de imagen y texto, si bien la model card no especifica el codificador visual ni la composición del dataset de entrenamiento.

La información sobre datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO) no está disponible en la documentación proporcionada. La innovación técnica destacable de esta ficha es la cuantización a 9 bits realizada con una versión modificada de MLX, junto con la transmisión de n-gramas desde almacenamiento para reducir la memoria residente, y el soporte de MTP (multi-token prediction) para decodificación especulativa, que según el autor eleva el throughput de ~59 a ~90 tokens/s en M3 Ultra.

## Capacidades

- Generación de texto conversacional y multimodal (image-text-to-text) según el pipeline declarado.
- Procesamiento de entradas de imagen y texto combinadas.
- Razonamiento y generación de código: la model card menciona una prueba específica de "Coding" con MTP a ~90 tokens/s.
- Decodificación especulativa mediante MTP (multi-token prediction), activable en los controles de inferencia del motor Inferencer.
- Capacidades multilingües: limitadas al inglés según el campo de idiomas (`en`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de código en local sobre Apple Silicon: el modelo puede generar y completar código en un M3 Ultra a ~90 tokens/s con MTP activado, lo que permite integrarlo en editores o terminales sin depender de la nube.
- Análisis de capturas de pantalla y diagramas: al ser image-text-to-text, puede describir o razonar sobre imágenes adjuntas en flujos de documentación técnica o soporte.
- Prototipado de agentes conversacionales en estaciones de trabajo Mac: la cuantización Q9 mantiene una accuracy de tokens del 97,80% respecto al base, adecuada para pruebas de concepto con calidad cercana al modelo completo.
- Procesamiento por lotes de documentación con imágenes: el formato MLX y los 72,7 GB de pesos permiten ejecución local en equipos con memoria unificada amplia, útil para pipelines internos sin exposición de datos.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas de perplejidad y accuracy por nivel de cuantización (Q3 a Q9), lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantización en modelos MoE multimodales.
- Desarrollo y depuración de aplicaciones MLX: sirve como referencia práctica para integraciones con la librería MLX y el motor Inferencer v2.5.7.
- Investigación sobre decodificación especulativa: permite medir el efecto de MTP en throughput sobre hardware Apple concreto.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K). Sí reporta métricas de fidelidad de cuantización respecto al modelo base:

| Cuantizacion (bpw) | Perplejidad | Accuracy de tokens | Missed divergence |
|---|---|---|---|
| Q3 | 168,0 | 43,45% | 72,57% |
| Q4 | 1,33593 | 91,65% | 17,28% |
| Q5 | 1,23437 | 95,05% | 17,28% |
| Q6 | 1,21875 | 96,65% | 12,03% |
| Q8 | 1,21875 | 97,65% | 9,92% |
| Q9 | 1,20312 | 97,80% | 9,60% |
| Base | 1,20312 | 100% | 0,000% |

Rendimiento de inferencia reportado por el autor en M3 Ultra:

| Configuracion | Throughput | Memoria |
|---|---|---|
| 500 tokens, sin MTP | ~59 tokens/s | ~40,4 GiB |
| 500 tokens (coding), con MTP | ~90 tokens/s | ~40,9 GiB |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~40,4 GiB para inferencia de 500 tokens sin MTP y ~40,9 GiB con MTP, según el autor.
- Hardware probado: Apple M3 Ultra (memoria unificada). No se reportan pruebas en otras GPU.
- GPU consumer: no hay datos de ejecución en RTX 4090 u otras GPU NVIDIA; el formato MLX está orientado a Apple Silicon, por lo que no cabe esperar compatibilidad directa con CUDA.
- Despliegue: librería MLX y motor Inferencer v2.5.7 (referenciado por el autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~59 tokens/s sin MTP y ~90 tokens/s con MTP en M3 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-Q9s (esta ficha) | 35B | ~3B | no disponible | no disponible | safetensors MLX Q9 |
| Qwen4-35B-A3B (base) | 35B | ~3B | no disponible | no disponible | safetensors |
| Otras cuantizaciones del mismo base (Q3–Q8) | 35B | ~3B | no disponible | no disponible | safetensors MLX |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada; la comparativa se limita a las variantes de cuantización del mismo modelo base.

## Limitaciones y advertencias

- La licencia no está disponible, lo que impide confirmar si el uso comercial está permitido; debe verificarse en el repositorio del modelo base antes de cualquier despliegue en producción.
- El campo de idiomas declara únicamente inglés; el rendimiento en castellano no está garantizado ni documentado.
- La cuantización Q9 introduce una pérdida medible: 97,80% de accuracy de tokens y 9,60% de missed divergence respecto al base, con perplejidad idéntica a la del base en los datos reportados.
- El modelo está empaquetado para MLX y Apple Silicon; no es directamente portable a CUDA sin reconversión.
- La model card incluye un descargo de responsabilidad del autor de la cuantización, que no es el creador del modelo original y no garantiza la exactitud de las salidas.
- Riesgo de alucinación y sesgos: no documentado en la información proporcionada.
- Longitud de contexto no especificada, lo que dificulta planificar casos de uso con ventanas largas.
- El repositorio tiene 618 descargas y 1 like en el momento de la consulta, con validación comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/inferencerlabs/Qwen4-35B-A3B-MLX-Q9s
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Vídeos de demostración: https://youtube.com/xcreate
- Motor de inferencia Inferencer: https://inferencer.com
- Librería MLX: https://github.com/ml-explore/mlx
