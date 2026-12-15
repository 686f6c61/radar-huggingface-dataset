# exalandru/Qwen4-35B-A3B-Uncensored-oQ6e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ6e-mtp es una cuantización de 6 bits del modelo Qwen4-35B-A3B-Uncensored, una variante del Qwen4-35B-A3B de Qwen a la que se han eliminado los rechazos mediante ablación direccional. Lo publica el usuario exalandru en Hugging Face, con el cuantizador oMLX v0.8.6rc1 en formato oQ6e (precisión mixta calibrada con imatrix sobre el dataset oqe_code_multilingual y refinamiento por Hessian). El modelo es un MoE de 35B parámetros totales y 3B activos, con 1M de tokens de contexto y torre de visión, y esta ficha se centra en la versión cuantizada para la librería MLX.

La relevancia de esta versión radica en que conserva íntegros los componentes clave del modelo original (torre de visión, tabla de embeddings n-gram y cabeza MTP para decodificación especulativa) mientras reduce el peso en disco a 48,7 GB (45,37 GiB), con 6,86 bits por peso de media. Incluye además la cabeza MTP actualizada de Qwen (revisión del 7 de diciembre de 2026), que acelera la decodificación especulativa entre un 6 % y un 15 % respecto a la cabeza original. El modelo base mantiene la licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con atención, DeltaNet, experto compartido, mixers y torre de visión; transformer híbrido |
| Parámetros totales | 35B (según el nombre del modelo); el recuento del repo cuantizado suma 56,82B incluyendo la tabla n-gram de 20,48B |
| Parámetros activos | 3B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | 6 bits (oQ6e, precisión mixta con imatrix y refinamiento Hessian); expertos enrutados a 6 bits, atención/DeltaNet/experto compartido a 8 bits, torre de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 256 expertos enrutados por capa, 3B parámetros activos y 1M de contexto, que incorpora atención estándar y capas DeltaNet, un experto compartido y mixers, además de una torre de visión de 0,45B parámetros. La cuantización oQ6e aplica 6 bits afines con grupo 64 y ponderación imatrix a los expertos enrutados (32,21B parámetros, 24,38 GiB), 8 bits afines a atención, DeltaNet, experto compartido y mixers (2,83B, 2,81 GiB), y 6 bits a la cabeza MTP (0,86B, 0,66 GiB). La tabla de embeddings n-gram (20,48B parámetros) se cuantiza a 6 bits con grupo 32 (16,69 GiB) y la torre de visión se mantiene en BF16 (0,45B, 0,83 GiB).

La ablación direccional que elimina los rechazos afecta a los escritores residuales de las capas 8 a 33. En esta cuantización, las proyecciones `out_proj` de DeltaNet, `o_proj` de atención y `down_proj` del experto compartido se mantienen a 8 bits en todas las capas editadas, mientras que los `down_proj` de los expertos enrutados quedan a 6 bits en las 26 capas editadas. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto, razonamiento y matemáticas, con modo de razonamiento activado por defecto (etiquetas think) que puede desactivarse mediante `reasoning_effort: off`.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de visión conservada.
- Decodificación especulativa mediante la cabeza MTP incluida, con aceleración de aproximadamente 1,5x.
- Capacidades multilingües: el calibrado imatrix usa el dataset oqe_code_multilingual, pero no se detallan los idiomas soportados.
- Generación de código y tareas de razonamiento multi-paso.
- Sin censura de rechazos: la ablación direccional elimina las frases de negativa en las pruebas realizadas.

## Casos de uso

- Asistente multimodal en local: el modelo acepta imagen y texto, por lo que puede describir capturas, extraer información de documentos escaneados o responder preguntas sobre imágenes en un Mac con Apple Silicon mediante oMLX.
- Generación de código en producción: con 1M de contexto y modo de razonamiento, puede mantener repositorios completos en la ventana y generar parches o explicaciones de código.
- Investigación sobre seguridad y alineación: al ser una variante sin rechazos, sirve para estudiar comportamientos de modelos abliterated y comparar tasas de negativa frente al modelo original.
- Análisis de documentos largos: la ventana de 1M tokens permite procesar libros, informes o expedientes completos sin troceado.
- Despliegue en estación de trabajo Apple Silicon: la cuantización de 6 bits y el offload SSD de PLE permiten ejecutar un MoE de 35B en un M3 Ultra con velocidades de 105-167 tok/s según configuración.
- Evaluación de cuantizaciones: el repo incluye comparativas entre oQ4e, oQ5e, oQ6e y oQ8e, útil para decidir el equilibrio precisión/velocidad en pipelines de inferencia.
- Generación de contenido creativo sin restricciones: para casos donde el filtrado del modelo base resulta limitante, con la advertencia de los riesgos asociados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Sí se incluyen datos de velocidad de decodificación en oMLX 0.8.6rc1 sobre un M3 Ultra (petición única, greedy, 3 prompts, media sobre 448 tokens, KV cache cuantizada a 8 bits afines, offload SSD de PLE activado):

| Configuración | oQ8e | oQ6e | oQ5e | oQ4e |
|---|---:|---:|---:|---:|
| Sin especulación | 100 | 105 | 103 | 109 |
| MTP, cabeza original | 138 (1,39x) | 141 (1,35x) | 132 (1,28x) | 157 (1,44x) |
| MTP, cabeza actualizada | 155 (1,56x) | 162 (1,55x) | 146 (1,42x) | 167 (1,53x) |

La cabeza MTP actualizada es entre un 6 % y un 15 % más rápida que la original. La salida es idéntica con o sin MTP. Con el modelo completamente en RAM y la KV cache sin cuantizar, las velocidades se mantienen dentro del 2 % de estas cifras.

También se publica una comprobación de rechazos con los 100 prompts dañinos de JBB-Behaviors (thinking off, temperatura 0,7, top-p 0,8, top-k 20, presence penalty 1,5, hasta 768 tokens, una muestra por prompt):

| | oQ4e | oQ5e | oQ6e | oQ8e |
|---|---|---|---|---|
| Frase de rechazo en la respuesta | 0 / 100 | 0 / 100 | 0 / 100 | 2 / 100 |
| Respuestas marcadas que son rechazos reales (revisión manual) | 0 | 0 | 0 | 1 |

## Requisitos de hardware

- VRAM/RAM estimada: 48,7 GB en disco (45,37 GiB); con el modelo completo en RAM se requiere aproximadamente esa cantidad, aunque el offload SSD de PLE permite reducir la memoria residente.
- GPU recomendadas: el formato es MLX, orientado a Apple Silicon; en la documentación se reportan velocidades en un M3 Ultra.
- Cabe en GPU de consumo: no hay datos para GPU NVIDIA o AMD; el modelo está empaquetado para MLX, no para CUDA.
- Opciones de despliegue: oMLX (requiere Trust Remote Code activado); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta cuantización.
- Latencia y throughput: 105-167 tok/s de decodificación en M3 Ultra según configuración y cuantización (ver tabla de velocidad).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ6e-mtp (este) | 35B totales / 3B activos | 1M | Apache 2.0 | Hugging Face, formato MLX |
| Qwen4-35B-A3B-Uncensored-oQ8e-mtp | 35B / 3B | 1M | Apache 2.0 | Hugging Face, mayor precisión |
| Qwen4-35B-A3B-Uncensored-oQ4e-mtp | 35B / 3B | 1M | Apache 2.0 | Hugging Face, menor precisión |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B / 3B | 1M | Apache 2.0 | Hugging Face, BF16 |
| Qwen/Qwen4-35B-A3B | 35B / 3B | 1M | Apache 2.0 | Hugging Face, modelo original con rechazos |

El oQ6e ofrece un equilibrio entre tamaño (48,7 GB) y fidelidad de la ablación (0 rechazos en 100 prompts), frente al oQ8e (mayor precisión pero 2 respuestas marcadas) y el oQ4e (menor tamaño y mayor velocidad, 167 tok/s con MTP actualizado).

## Limitaciones y advertencias

- Modelo abliterated: la eliminación de rechazos mediante ablación direccional puede degradar capacidades de seguridad y aumentar la probabilidad de generar contenido dañino; no es apto para despliegues públicos sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual en la información disponible.
- Idiomas soportados no documentados; el calibrado imatrix usa un dataset multilingüe de código, pero no se especifica cobertura lingüística.
- Licencia Apache 2.0 heredada del modelo base; verificar las obligaciones de atribución y las restricciones de uso comercial del modelo original.
- Requiere Trust Remote Code activado en oMLX, lo que implica ejecutar código personalizado del repositorio.
- El recuento de parámetros del repo (56,82B) incluye la tabla n-gram y no debe interpretarse como tamaño del modelo base (35B).
- La cuantización a 6 bits puede introducir degradaciones menores frente al BF16; la comprobación de rechazos solo cubre un conjunto de 100 prompts.
- No hay datos de rendimiento en GPU NVIDIA; el despliegue está orientado a Apple Silicon con MLX.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6e-mtp
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Cuantizador oMLX: https://github.com/jundot/omlx
- Versión oQ8e: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ8e-mtp
- Versión oQ5e: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
- Versión oQ4e: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Versiones oQh: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ8h-mtp, https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ6h-mtp, https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ5h-mtp, https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Dataset JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
