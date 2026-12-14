# barozp/Qwen3.8-27B-Opus-Distill-v2-MTPLX-3bit

## Resumen

Qwen3.8-27B-Opus-Distill-v2-MTPLX-3bit es un empaquetado cuantizado a 3 bits del fine-tune de razonamiento Opus de Qwen3.8-27B (v2), publicado por el usuario barozp en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversión del checkpoint BF16 original a un formato optimizado para decodificación especulativa sobre Apple Silicon mediante la herramienta MTPLX. El repositorio ocupa 13,56 GB e incluye el tronco del modelo cuantizado a 3 bits junto con la cabeza MTP (multi-token prediction) del propio modelo, mantenida en BF16.

La relevancia de esta ficha radica en que ilustra una tendencia práctica: la distribución de modelos grandes en formatos altamente comprimidos y especializados por hardware. En este caso, el objetivo declarado es acelerar la generación en un Apple M5 Pro de 24 GB de memoria unificada, pasando de 21,4 a 34,8 tokens por segundo con profundidad de borrador 2, lo que supone una mejora de 1,63x. El modelo base deriva de Qwen3.8-27B, una arquitectura etiquetada como qwen3_5 en los tags del repositorio, con capacidades multimodales (image-text-to-text) y de razonamiento.

Es importante subrayar que la model card no documenta comparaciones de calidad frente al BF16 de origen (no hay KL divergence ni perplejidad), y que las métricas de benchmarks presentadas corresponden al modelo fuente en BF16, no a este empaquetado de 3 bits. Por tanto, esta ficha debe leerse como una evaluación del artefacto de cuantización y su rendimiento en inferencia, no como una validación de la fidelidad del modelo comprimido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiqueta qwen3_5) con cabeza MTP para decodificacion especulativa; torre de vision separada |
| Parametros totales | no disponible (el recuento del Hub figura como no verificado; no se debe inferir del tamano de pesos) |
| Parametros activos | no aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit affine con group size 64 en el tronco; cabeza MTP en BF16; torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); incluye mtp.safetensors y model-vision.safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de la familia Qwen3.8, etiquetado como qwen3_5 en los metadatos, con una torre de vision que habilita el pipeline image-text-to-text. Sobre esa base, el autor aplicó un fine-tune de razonamiento estilo Opus (v2), del cual no se detallan en la informacion disponible ni el volumen de tokens de entrenamiento, ni la composicion del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifica la innovacion arquitectonica concreta mas alla de la cabeza MTP, que es una caracteristica del modelo base y no una modificacion introducida por esta conversión.

La aportacion tecnica de este repositorio es el proceso de cuantizacion realizado con `mtplx forge build`, usando la receta `body_bits=3`, `body_group_size=64`, `body_mode=affine` y `mtp_policy=keep_bf16`. El tronco se comprime a 3 bits, mientras que la cabeza MTP (0,85 GB) y la torre de vision (0,92 GB, 333 tensores) se conservan en BF16. El contrato MTP emplea `base_hidden_variant=post_norm`, `hidden_variant=post_norm` y `concat_order=embedding_hidden`. La conversión se hizo desde los safetensors BF16, no desde un GGUF, lo que preserva mejor la fidelidad de los pesos originales. El resultado permite que MTPLX realice borrador y verificacion de tokens dentro de un unico proceso MLX.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat propia del modelo base.
- Razonamiento explicito: el modelo base incorpora modo de pensamiento (thinking), aunque en las pruebas de velocidad se desactivo; la model card menciona las etiquetas think como parte del formato de salida.
- Capacidades multimodales de entrada: el pipeline es image-text-to-text y se incluye una torre de vision en BF16, aunque la entrada de imagenes a traves de MTPLX no fue probada.
- Generacion de codigo: la suite de pruebas de velocidad empleada es `long-code-uncapped`, lo que sugiere uso orientado a codigo.
- Decodificacion especulativa mediante la cabeza MTP del propio modelo, con aceptacion de borradores del 83,7% y 65,1% en las dos primeras posiciones con profundidad 2.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente en la model card.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el caso de uso principal y documentado. Un desarrollador con un Mac de 24 GB de memoria unificada puede ejecutar un modelo de 27B (segun la denominacion) en 3 bits con MTPLX, obteniendo 34,8 tok/s en lugar de 21,4 tok/s sin borrador. Es adecuado porque el empaquetado esta construido y verificado especificamente en un M5 Pro.
- Asistencia de codigo en el editor: la suite de pruebas usada es de codigo largo, y la decodificacion especulativa acelera la generacion de bloques extensos. Se integraria como backend local de un plugin de autocompletado o generacion de funciones, aceptando el coste de calidad de la cuantizacion a 3 bits.
- Prototipado de razonamiento con modo thinking: el fine-tune v2 mejora GPQA-Diamond de 0,2323 a 0,4697 en el modelo fuente BF16, por lo que el modelo es adecuado para tareas de pregunta-respuesta cientifica en entornos de desarrollo, siempre que se valide la calidad tras la cuantizacion.
- Procesamiento de documentos con imagen: al incluir torre de vision en BF16, podria emplearse para image-text-to-text, aunque la model card advierte que la entrada de imagenes via MTPLX no fue probada, por lo que requeriria validacion previa.
- Experimentacion con decodificacion especulativa: investigadores que estudien tecnicas de drafting y verificacion pueden usar este repositorio como referencia reproducible, con profundidades 1, 2 y 3 y tasas de aceptacion medidas.
- Despliegue de bajo consumo en estaciones de trabajo: al ocupar 13,56 GB en disco y caber en 24 GB de memoria unificada, sirve para entornos sin GPU dedicada, como portatiles de gama alta o equipos de desarrollo con macOS.
- Evaluacion comparativa de cuantizaciones: util para medir el equilibrio velocidad-calidad frente a las variantes MLX 4-bit y 8-bit del mismo autor, aunque la model card no aporta esas comparaciones.

## Benchmarks y rendimiento

Las metricas de calidad disponibles corresponden al modelo fuente en BF16, no a este empaquetado de 3 bits. Se obtuvieron con `lm-evaluation-harness`, 0-shot, loglikelihood, plantilla de chat desactivada y `--limit 500` por tarea.

| Tarea | Metrica | Base | v2 | Delta |
|---|---|---:|---:|---:|
| wikitext | perplejidad por palabra (menor es mejor) | 8,4335 | 8,3788 | -0,055 |
| mmlu | acc | 0,8494 | 0,8476 | -0,002 |
| hellaswag | acc_norm | 0,7420 | 0,7500 | +0,008 |
| arc_challenge | acc_norm | 0,5880 | 0,6220 | +0,034 |
| gpqa_diamond | acc_norm | 0,2323 | 0,4697 | +0,237 |

Rendimiento de generacion en Apple M5 Pro (18 nucleos CPU, 20 nucleos GPU, 24 GB), macOS 27.0, MTPLX 2.9.1, un prompt de `long-code-uncapped`, hasta 512 tokens nuevos, temperatura 1,0, top-p 0,95, top-k 20, thinking off, semilla 0:

| Profundidad | tok/s | Respecto a profundidad 0 | Aceptacion por posicion |
|---|---:|---:|---|
| 0 (sin borrador) | 21,4 | 1,00x | - |
| 1 | 32,5 | 1,52x | 88,8% |
| 2 | 34,8 | 1,63x | 83,7% / 65,1% |
| 3 | 26,3 | 1,23x | 69,6% / 42,7% / 26,9% |

MTPLX recomienda profundidad 2 (`mtp_depth_wins`) y no rechazo ninguna profundidad. La comprobacion de calidad es sintactica, sobre un unico prompt de codigo, y no mide fidelidad al modelo fuente.

## Requisitos de hardware

- Memoria: el repositorio ocupa 13,56 GB en disco; la model card lo ejecuta en un Apple M5 Pro con 24 GB de memoria unificada. La VRAM exacta de inferencia no esta disponible.
- GPU compatibles: el formato es MLX, por lo que el destino son chips de Apple (series M). No se documenta soporte para GPU NVIDIA o AMD en este repositorio.
- GPU de consumo: cabe en un Mac con 24 GB de memoria unificada, segun la verificacion del autor. No hay datos para configuraciones de menor memoria.
- Despliegue: MTPLX (herramienta especifica para decodificacion especulativa en MLX). Para otros entornos existen las variantes del mismo autor en BF16 safetensors (transformers), GGUF (llama.cpp) y FP8 (sglang, transformers).
- Latencia y throughput: 21,4 tok/s sin borrador y 34,8 tok/s con profundidad 2 en el hardware citado, con un unico prompt y muestreo a temperatura 1,0. Son cifras de una muestra pequena y no extrapolables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este repositorio (MTPLX 3-bit) | no disponible | no disponible | 3-bit + MTP BF16 | Apache 2.0 | Decodificacion especulativa en MLX |
| barozp/Qwen3.8-27B-Opus-Distill-v2-MLX-4bit | no disponible | no disponible | 4-bit | Apache 2.0 | Sin cabeza MTP; vision incluida (mlx-vlm) |
| barozp/Qwen3.8-27B-Opus-Distill-v2-MLX-8bit | no disponible | no disponible | 8-bit | Apache 2.0 | Sin cabeza MTP; vision incluida |
| caslca/Qwen3.8-27B-Opus-Distill-v2-mlx-uniform-4bit | no disponible | no disponible | 4-bit uniforme | no disponible | Tercero; no comparado con este repositorio |
| barozp/Qwen3.8-27B-Opus-Distill-v2 (BF16) | no disponible | no disponible | BF16 | Apache 2.0 | Fuente de referencia para calidad |

La model card indica que no se encontro otra build MTPLX de este fine-tune en el Hub a 14 de diciembre de 2026, y que no se compararon velocidad ni calidad con las alternativas listadas. No hay datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Calidad no medida: no se comparo este empaquetado de 3 bits con su fuente BF16 mediante KL divergence ni perplejidad. La verificacion de MTPLX es sintactica y sobre un unico prompt de codigo, con resultados calificados de no concluyentes en la mayoria de profundidades por alcanzar el limite de 512 tokens.
- Benchmarks no representativos del artefacto: la tabla de MMLU, HellaSwag, ARC y GPQA corresponde al modelo fuente en BF16. No debe atribuirse a este repositorio.
- GPQA-Diamond se midio por loglikelihood con thinking off, de modo que el modelo base puntua cerca del azar (25%). No es comparable con la cifra publicada por Qwen, medida con thinking on y otro harness.
- Muestra de velocidad muy reducida: un solo prompt, 512 tokens, temperatura 1,0. Otros prompts y la salida con thinking daran cifras distintas.
- Vision no validada: la torre de vision se incluye en BF16, pero la entrada de imagenes a traves de MTPLX no se probo.
- Dependencia de hardware y software: el formato MLX y la herramienta MTPLX limitan el despliegue a Apple Silicon y a la version concreta de MTPLX empleada (2.9.1).
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; la cuantizacion agresiva a 3 bits puede degradar la coherencia en tareas de razonamiento largo, aspecto que no se ha medido.
- Idiomas y contexto: sin datos publicados, por lo que no se puede garantizar comportamiento multilingue ni una ventana de contexto concreta.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen y del fine-tune intermedio, ya que la model card no detalla obligaciones de atribucion adicionales.
- Recuento de parametros no verificado: el Hub advierte que el conteo no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de la denominacion "27B".

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-MTPLX-3bit
- Modelo fuente BF16: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2
- Variante GGUF con mmproj: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-GGUF
- Variante FP8: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-FP8
- Variante MLX 4-bit: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-MLX-8bit
- Variante MTPLX 4-bit: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-MTPLX-4bit
- Variante MLX 4-bit de terceros: https://huggingface.co/caslca/Qwen3.8-27B-Opus-Distill-v2-mlx-uniform-4bit
- Herramienta MTPLX: https://github.com/youssofal/MTPLX
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
