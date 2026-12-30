# Jundot/Qwen4-35B-A3B-oQ2.5h-mtp

## Resumen

Qwen4-35B-A3B-oQ2.5h-mtp es una cuantizacion mixta de Qwen/Qwen4-35B-A3B, un modelo vision-lenguaje de arquitectura MoE desarrollado por Qwen y cuantizado por el usuario Jundot con la herramienta oQ (oMLX). El checkpoint resultante combina el modelo de lenguaje (35B totales, 3B activos), el codificador de vision, una cabeza de prediccion multi-token (MTP) y una tabla de embeddings n-gram de 20B, empaquetados en el formato trellis oQh v2.

El nivel de cuantizacion es oQ2.5h, con una media efectiva de 3,320 bits por peso (excluyendo la tabla n-gram) o 3,926 bits por peso para el checkpoint completo, y un tamano total de disco de 27,883 GB (25,968 GiB). Su relevancia actual radica en que permite ejecutar un modelo MoE de 35B con capacidad multimodal en entorno Apple Silicon mediante MLX, reduciendo la divergencia KL respecto al modelo BF16 un 60-64% en comparacion con el nivel oQe equivalente.

El modelo solo es cargable en oMLX 0.8.6rc2 o superior y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-lenguaje (Gated DeltaNet + Qwen Sparse Attention, Gated Residual) con cabeza MTP |
| Parametros totales | 35,038 B en el LM (56,823 B en el checkpoint completo, incluyendo n-gram y MTP) |
| Parametros activos | 3 B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis 2,5 bits, trellis 3 bits, trellis 6 bits, affine 4 bits (grupo 64), affine 8 bits (grupo 64 y 128), BF16; media efectiva 3,320 bits/peso (sin n-gram) o 3,926 bits/peso (total) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), formato oQh trellis v2 |
| Tamano del repositorio | 27,9 GB |
| Peso en memoria (SSD N-gram Offload activado) | 15,1 GB / 14,0 GiB |
| Tamano de la tabla n-gram | 12,8 GB |
| Libreria | mlx |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen/Qwen4-35B-A3B, un modelo MoE vision-lenguaje que combina Gated DeltaNet con Qwen Sparse Attention (QSA) y utiliza Gated Residual streams. El modelo base tiene 35B parametros totales con 3B activos, e incluye el modelo de lenguaje, una cabeza de prediccion multi-token (MTP) de 859M de pesos logicos, el codificador de vision (447M de pesos logicos) y una tabla de embeddings n-gram de 20,48B de pesos logicos.

La cuantizacion se realizo con oQ (oMLX) en el formato oQh trellis v2, que almacena la mayoria de los pesos como codigos trellis en lugar de niveles equiespaciados para conservar mas calidad por bit. El planificador de oQ elige los bits a nivel de tensor. La distribucion de bits incluye 17,717B de pesos en trellis 2,5 bits (escala por fila), 14,496B en trellis 3 bits, 1,439B en trellis 6 bits, 1,413B en affine 8 bits (grupo 64), 805M en affine 4 bits (grupo 64) y 470M en BF16. La tabla n-gram se cuantiza a affine 4 bits con grupo 32 (11,921 GiB). No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si el modelo base se alineo con RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, heredada del modelo base Qwen4-35B-A3B.
- Capacidades multimodales de imagen a texto (pipeline_tag: image-text-to-text) gracias al codificador de vision incluido.
- Prediccion multi-token (MTP) para decodificacion especulativa.
- Ventaja adicional por la tabla de embeddings n-gram para revision de generacion en oMLX con SSD N-gram Offload.
- Capacidades de generacion de codigo, matematicas y agentes: no disponibles explicitamente en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Idiomas: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion multimodal en Apple Silicon: el checkpoint permite ejecutar un modelo MoE de 35B con vision y texto en equipos Mac con MLX, con un consumo en memoria de 15,1 GB si se activa SSD N-gram Offload, lo que lo hace viable en Mac Studio y MacBook Pro de gama alta.
- Evaluacion de tecnicas de cuantizacion: util como referencia para comparar el formato oQh trellis frente a oQe en terminos de divergencia KL y rendimiento en tareas Aya y codigo Python.
- Prototipado de pipelines imagen-texto: el codificador de vision y la cabeza MTP lo habilitan para tareas de descripcion de imagenes y razonamiento multimodal en entornos de desarrollo MLX.
- Generacion de codigo con decodificacion multi-token: la cabeza MTP puede acelerar la generacion especulativa en entornos MLX, util en tareas de autocompletado y generacion de scripts Python.
- Revision de generacion en servidores con poca RAM: la tabla n-gram de 12,8 GB puede permanecer en SSD en oMLX, permitiendo servir el modelo sin cargarla en memoria.
- Benchmarking de calidad de cuantizaciones low-bit: util para replicar las metricas KL del autor (Aya, 304 documentos en 7 idiomas; codigo, 64 documentos Python) y validar que el nivel oQ2.5h mantiene una divergencia de 0,186 en Aya y 0,0159 en codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye metricas de divergencia KL frente al modelo BF16 en oMLX:

| Nivel | Tamano oQe / oQh | Aya KL (oQe -> oQh) | Codigo KL (oQe -> oQh) |
|---|---|---|---|
| oQ2 | 13,09 GB / 13,18 GB | 0,525 -> 0,206 (-61%) | 0,0455 -> 0,0205 (-55%) |
| oQ2.5 | 13,62 GB / 13,68 GB | 0,469 -> 0,186 (-60%) | 0,0438 -> 0,0159 (-64%) |
| oQ3 | 16,68 GB / 16,77 GB | 0,182 -> 0,106 (-42%) | 0,0179 -> 0,00912 (-49%) |
| oQ4 | 21,01 GB / 21,00 GB | 0,0869 -> 0,0672 (-23%) | 0,00963 -> 0,00673 (-30%) |
| oQ6 | 29,19 GB / 29,02 GB | 0,0448 -> 0,0435 (-3%) | 0,0049 -> 0,0044 (-10%) |

Los tamano excluyen la tabla n-gram y la cabeza MTP. Aya son 304 documentos en 7 idiomas y codigo son 64 documentos Python, con modo think desactivado. La decodificacion en oQh es unos pocos por ciento mas lenta que en oQe. La longitud de contexto no se especifica.

## Requisitos de hardware

- Peso en memoria con SSD N-gram Offload activado: 15,1 GB / 14,0 GiB, sin contar KV cache ni buffers de ejecucion.
- Tamano total del repositorio: 27,9 GB (25,968 GiB); la tabla n-gram ocupa 12,800 GB y el LM 13,679 GB.
- Entorno de ejecucion: exclusivamente Apple Silicon con MLX; requiere oMLX 0.8.6rc2 o superior (las versiones anteriores no pueden cargarlo).
- GPU recomendadas para Mac: equipos con al menos 16 GB de memoria unificada para el modo con N-gram Offload (14,0 GiB de pesos mas KV cache y buffers); Mac Studio y MacBook Pro de gama alta con 32-64 GB son el escenario esperado. No se especifican GPUs NVIDIA (A100, H100, RTX 4090): el formato oQh solo es cargable en oMLX, por lo que estas no aplican.
- Opciones de despliegue: oMLX 0.8.6rc2+; otras engines MLX solo pueden cargar oQe, no oQh. vLLM, llama.cpp, Ollama y TGI no estan soportados.
- Latencia y throughput: no disponibles numericamente. La decodificacion es unos pocos por ciento mas lenta que en oQe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jundot/Qwen4-35B-A3B-oQ2.5h-mtp | 35B totales / 3B activos (LM); 56,8B checkpoint | no disponible | Aya KL 0,186; codigo KL 0,0159 | Apache 2.0 | MLX (oMLX 0.8.6rc2+) |
| Jundot Qwen4-35B-A3B oQ2.5e (oQe) | 35B / 3B | no disponible | Aya KL 0,469; codigo KL 0,0438 (mismo nivel oQ2.5) | Apache 2.0 | Cualquier engine MLX |
| Qwen/Qwen4-35B-A3B | 35B / 3B | no disponible | BF16 de referencia | Apache 2.0 | Hugging Face |
| Jundot Qwen4-35B-A3B oQ3h | 35B / 3B | no disponible | Aya KL 0,106; codigo KL 0,00912 | Apache 2.0 | MLX (oMLX) |

Alternativas de otros autores en la misma categoria (MoE vision-lenguaje de 35B con cuantizacion low-bit): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Restriccion de compatibilidad: solo se carga en oMLX 0.8.6rc2 o superior; las versiones anteriores de oMLX no pueden cargarlo y otros engines MLX no soportan el formato oQh trellis v2.
- Seguridad: en oMLX 0.8.6rc2 es necesario activar Trust Remote Code, ya que el tokenizer y el chat rendering ejecutan codigo Python distribuido en el repositorio; oMLX 0.8.6 y posteriores cargan ese codigo sin esta opcion.
- Divergencia respecto al BF16: la KL de 0,186 en Aya y 0,0159 en codigo implica una perdida medible de calidad frente al modelo original, aceptable en uso general pero no despreciable en tareas sensibles.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; no hay evaluaciones de exactitud en tareas factuales.
- Sesgos: no disponibles; no se ha documentado evaluacion de sesgos del checkpoint ni del modelo base.
- Idiomas: no disponibles en la informacion proporcionada; la evaluacion KL cubre 7 idiomas en el conjunto Aya, pero no se listan.
- Contexto: la longitud de contexto no se especifica en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion; el autor indica que sigue la del modelo base Qwen/Qwen4-35B-A3B, aunque no se han revisado las condiciones adicionales de ese modelo base.
- Latencia: la decodificacion en oQh es unos pocos por ciento mas lenta que en oQe, lo que debe considerarse en despliegues de generacion especulativa con MTP.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ2.5h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- oQ (oMLX, repositorio): https://github.com/jundot/omlx
- Pull request de oQh trellis format v2: https://github.com/jundot/omlx/pull/6211
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- :paper, blog y demos: no disponibles en la informacion proporcionada.
