# Chungulus/Qwen4-35B-A3B-Uncensored-MLX-5bit-Group128

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-5bit-Group128 es una conversión cuantizada a 5 bits con agrupación de 128 (Group128) del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario Chungulus. Está empaquetada en formato MLX, el framework de Apple para ejecutar modelos de forma nativa en chips de la serie M (M1, M2, M3, M4), y conserva tanto el codificador de visión como el borrador MTP (multi-token prediction) nativo incluido en el directorio mtp-drafter/. El pipeline declarado es image-text-to-text, por lo que el modelo acepta entradas multimodales de imagen y texto.

El modelo subyacente es un Qwen4 con arquitectura MoE (mixture of experts) de la familia A3B, lo que indica aproximadamente 35.000 millones de parámetros totales con unos 3.000 millones activos por token. Sin embargo, el inventario real de safetensors del repositorio reporta 55.964.637.075 parámetros totales, cifra que incluye el codificador de visión y el borrador MTP además del tronco del modelo. La cuantización a 5 bits reduce el peso del repositorio a 39,1 GB.

La relevancia de esta ficha es doble: por un lado, permite ejecutar un modelo multimodal de gran tamaño en hardware Apple Silicon sin GPU dedicada; por otro, la variante "Uncensored" del modelo base implica un ajuste sin las restricciones de alineación habituales, lo que exige precaución en despliegues de producción. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con codificador de visión y borrador MTP |
| Parametros totales | 55.964.637.075 (según safetensors del repo; incluye visión y MTP) |
| Parametros activos | Aproximadamente 3.000 millones (según nomenclatura A3B; no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits con Group128 (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con config.json que registra los ajustes de cuantización |

## Arquitectura y entrenamiento

El modelo base es un Qwen4 con arquitectura MoE de tipo A3B, es decir, un transformer con capas de mezcla de expertos donde solo una fracción de los parámetros se activa por token (alrededor de 3.000 millones de un total nominal de 35.000 millones). Esta conversión conserva el codificador de visión, por lo que mantiene la capacidad image-text-to-text, e incluye el borrador MTP nativo en el subdirectorio mtp-drafter/, lo que sugiere soporte para decodificación especulativa o multi-token prediction durante la generación.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La variante "Uncensored" del modelo base implica que el ajuste se realizó sin las restricciones de alineación habituales, aunque no se detalla la metodología. La cuantización aplicada es de 5 bits con agrupación de 128, un esquema que reduce el peso a 39,1 GB manteniendo una precisión razonable para inferencia en hardware Apple.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imágenes junto con texto (pipeline image-text-to-text), gracias al codificador de visión conservado.
- Decodificación multi-token prediction (MTP) mediante el borrador incluido en mtp-drafter/, orientada a acelerar la generación.
- Capacidades de código y matemáticas: no confirmadas explícitamente en la información, pero esperables en la familia Qwen4.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponibles en la información.
- Modo thinking: no disponible en la información.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y la cuantización a 5 bits permiten ejecutar un modelo multimodal de gran tamaño en chips M-series sin GPU dedicada, usando mlx_vlm.generate con el flag trust-remote-code.
- Asistentes conversacionales multimodales: el modelo puede recibir imágenes y texto en la misma conversación, útil para tareas de descripción de imágenes, respuesta a preguntas visuales o asistencia sobre capturas de pantalla.
- Prototipado rápido de aplicaciones de visión-lenguaje: al conservar el codificador de visión, sirve para validar pipelines image-text-to-text antes de escalar a infraestructura con GPU.
- Investigación sobre modelos sin alineación: la variante Uncensored permite estudiar el comportamiento de modelos sin restricciones de seguridad, siempre en entornos controlados y con las salvaguardas adecuadas.
- Aceleración de generación con MTP: el borrador incluido en mtp-drafter/ permite experimentar con decodificación especulativa para reducir la latencia en hardware Apple.
- Evaluación de cuantización: el esquema 5-bit Group128 sirve para medir la degradación de calidad frente al modelo base en tareas de razonamiento y visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: el repositorio ocupa 39,1 GB, por lo que se necesita al menos esa cantidad de memoria unificada disponible; en la práctica, se recomienda un Mac con 48 GB o más para dejar margen al contexto y al codificador de visión.
- GPU recomendadas: hardware Apple Silicon (M1 Pro/Max/Ultra, M2 Pro/Max/Ultra, M3 Pro/Max, M4 Pro/Max). No está pensado para GPU NVIDIA ni AMD, ya que el formato es MLX.
- ¿Cabe en GPU de consumo? No en el sentido tradicional: requiere memoria unificada de Apple Silicon; no es compatible con CUDA.
- Opciones de despliegue: MLX-VLM con soporte Qwen4 (rama específica indicada en la model card), usando python -m mlx_vlm.generate. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chungulus/Qwen4-35B-A3B-Uncensored-MLX-5bit-Group128 | ~56.000 M totales (incl. visión y MTP) | no disponible | MLX safetensors 5-bit | Apache 2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | ~35.000 M nominales | no disponible | safetensors sin cuantizar | no disponible | Hugging Face |
| Otros modelos Qwen4 A3B cuantizados | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- La variante "Uncensored" implica ausencia de alineación de seguridad: puede generar contenido inapropiado, ofensivo o peligroso. No es apta para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la falta de datos de benchmarks que permitan calibrar su fiabilidad.
- La cuantización a 5 bits puede degradar la calidad respecto al modelo base, especialmente en tareas de razonamiento complejo y en el procesamiento de imágenes.
- Requiere el flag trust-remote-code, lo que implica ejecutar código del repositorio; conviene auditar los archivos antes de usarlo en producción.
- El tokenizer original depende de Python del checkpoint fuente fijado, lo que puede complicar la reproducibilidad en otros entornos.
- Solo es ejecutable en hardware Apple Silicon mediante MLX; no hay soporte para CUDA, vLLM ni llama.cpp en este repositorio.
- No se dispone de información sobre idiomas soportados, longitud de contexto ni rendimiento en benchmarks, lo que limita la evaluación previa a un despliegue.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por un modelo sin alinear recae en el desplegador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-MLX-5bit-Group128
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Revisión del modelo base referenciada: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/5b438b32b6332ddaafd8ce9a61ff52c86c2dfcff
- MLX-VLM con soporte Qwen4: https://github.com/Blaizzy/mlx-vlm/tree/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
