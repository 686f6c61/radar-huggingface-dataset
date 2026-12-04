# d9beuD/Qwen4-35B-A3B-oQ4-mtp

## Resumen

Qwen4-35B-A3B-oQ4-mtp es una cuantización de precisión mixta en formato MLX del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario d9beuD mediante la herramienta oQ (oMLX v0.8.5). Se trata de un modelo de arquitectura MoE (mezcla de expertos) con capacidades multimodales de entrada imagen-texto, cuantizado mayoritariamente a 4 bits (94,9% de los parámetros) con un tamaño efectivo de ~4,96 bits por peso. El resultado ocupa unos 35 GB en disco y está pensado para ejecutarse en Macs con memoria unificada de 48 GB o superior.

El modelo conserva el cabezal de predicción multi-token (MTP) del modelo base, lo que habilita decodificación especulativa, y mantiene tanto el codificador de visión como la tabla de embeddings N-gram. La cuantización se realizó con un mapa de sensibilidad por capas medido sobre otra cuantización previa (oQ4e) en lugar del checkpoint bf16 completo, ya que este último no cabe en memoria en una Mac de 128 GB.

Su relevancia radica en hacer viable en hardware de consumo Apple Silicon un modelo MoE multimodal de gran tamaño con licencia Apache 2.0. Sin embargo, requiere oMLX v0.8.5 o superior, ya que las librerías estándar mlx-lm y mlx-vlm todavía no soportan la arquitectura qwen4_moe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (transformer MoE multimodal, con cabezal MTP) |
| Parametros totales | 56.823.261.843 (~56,8 B) |
| Parametros activos | no disponible (el nombre indica A3B, ~3 B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ nivel 4: 4 bits por defecto, mixta (8-bit 4,2%, 6-bit 0,9%, 4-bit 94,9%); group size 64 (algunos modulos 32 o 128); ~4,96 bits por peso efectivos |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (dtype bfloat16 en pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) de tipo transformer con capacidades multimodales de entrada imagen-texto. La cuantización preserva el codificador de visión, la tabla de embeddings N-gram y un cabezal de predicción multi-token (mtp_num_hidden_layers: 1), que permite decodificación especulativa para acelerar la generación. El tokenizador es el oficial de Qwen4 (tokenization_qwen4.py, encoding_qwen4.py, tiktoken.model), que requiere cargarse con trust_remote_code=True.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO). La cuantización se realizó con oQ (oMLX v0.8.5) usando un mapa de sensibilidad por capas medido sobre d9beuD/Qwen4-35B-A3B-oQ4e-mtp con 128 muestras de 256 tokens del conjunto de calibración code_multilingual, en lugar del checkpoint bf16 completo, que no cabe en memoria en una Mac de 128 GB. Esta elección metodológica puede introducir desviaciones respecto a una calibración sobre el modelo original.

## Capacidades

- Generación de texto y razonamiento en el modelo base (capacidades específicas no detalladas en la información disponible).
- Entrada multimodal imagen-texto (pipeline image-text-to-text; codificador de visión incluido).
- Decodificación especulativa mediante cabezal MTP conservado.
- Soporte de tool calling / function calling: no confirmado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Mac Apple Silicon: el modelo está diseñado para ejecutarse en oMLX v0.8.5 o superior en equipos con al menos 48 GB de memoria unificada, lo que permite desplegar un MoE multimodal de ~56,8 B de parámetros en hardware de consumo sin GPU dedicada.
- Prototipado de aplicaciones multimodales: al incluir codificador de visión, puede procesar imágenes junto con texto para tareas de descripción, extracción de información o respuesta a preguntas sobre imágenes, siempre que la aplicación se ejecute sobre oMLX.
- Aceleración de generación con decodificación especulativa: el cabezal MTP permite reducir la latencia en entornos oMLX, útil para aplicaciones interactivas donde el tiempo de respuesta es crítico.
- Evaluación de cuantizaciones de precisión mixta: sirve como referencia para comparar el impacto de oQ nivel 4 frente al modelo bf16 en tareas de código multilingüe, dado que el conjunto de calibración fue code_multilingual.
- Desarrollo y pruebas de pipelines de chat con tokenizador Qwen4: útil para validar integraciones con trust_remote_code=True y el template Jinja de Qwen antes de pasar a producción.
- Investigación sobre MoE multimodal en hardware limitado: permite estudiar el comportamiento de un MoE de gran tamaño con cuantización agresiva en un único equipo, sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: ~35 GB de pesos; se recomienda una Mac con más de 35 GB de memoria unificada (el autor sugiere 48 GB como mínimo).
- GPU recomendadas: Apple Silicon con memoria unificada (el autor menciona Macs de 48 GB y de 128 GB); no se indica compatibilidad con GPU NVIDIA.
- Cabe en GPU de consumo: sí, en Apple Silicon de gama alta con 48 GB o más de memoria unificada; no se confirma para GPUs de consumo NVIDIA.
- Opciones de despliegue: oMLX v0.8.5 o superior (motor Qwen4 con texto, imagen y decodificación especulativa MTP). mlx-lm y mlx-vlm estándar no soportan esta arquitectura todavía.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4-mtp | ~56,8 B (MoE) | no disponible | MLX safetensors 4-bit mixto | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B (base) | ~56,8 B (MoE) | no disponible | bf16 | Apache 2.0 | Hugging Face |
| d9beuD/Qwen4-35B-A3B-oQ4e-mtp | no disponible | no disponible | MLX safetensors | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Compatibilidad restringida: solo funciona en oMLX v0.8.5 o superior; mlx-lm y mlx-vlm estándar no soportan la arquitectura qwen4_moe.
- Requiere trust_remote_code=True para cargar el tokenizador Qwen4 personalizado, lo que implica ejecutar código del repositorio.
- La calibración de sensibilidad se midió sobre otra cuantización (oQ4e) y no sobre el checkpoint bf16, lo que puede degradar la calidad respecto a una calibración ideal.
- Al ser una cuantización a 4 bits, cabe esperar pérdida de precisión frente al modelo base, especialmente en tareas sensibles a la cuantización; no se han publicado evaluaciones que lo cuantifiquen.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria del artefacto.
- El tamaño de 35 GB limita su uso a equipos con memoria unificada amplia; no es apto para Macs de 16 o 24 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización de referencia para calibración: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4e-mtp
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
