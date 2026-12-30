# Jundot/Qwen4-35B-A3B-oQ3h-mtp

## Resumen

Qwen4-35B-A3B-oQ3h-mtp es un checkpoint cuantizado en formato oQh trellis (oQh v2) del modelo Qwen/Qwen4-35B-A3B, desarrollado por el usuario Jundot y distribuido bajo licencia Apache 2.0. El modelo base es un mixture-of-experts (MoE) multimodal de tipo vision-language con 35.038B parametros logicos en el language model y 3B parametros activos, al que se anaden un modulo de prediccion multi-token (MTP) de 0.859B y una tabla de embeddings n-gram de 20.480B. La cuantizacion oQh emplea codigos trellis en lugar de niveles equiespaciados y un planificador de precision mixta (oQ) para asignar bits por tensor.

El checkpoint esta pensado para oMLX 0.8.6rc2 o posterior y no es cargable por versiones anteriores ni por motores MLX genericos, ya que el formato trellis es especifico de oMLX. La eficiencia efectiva es de 3.997 bits/peso sin contar la tabla n-gram y de 4.358 bits/peso sobre el total del checkpoint, con un tamano en disco de 30.958 GB / 28.832 GiB. La relevancia actual reside en que consigue reducir la divergencia KL respecto al modelo BF16 entre un 42 % y un 49 % frente a la cuantizacion oQe en el mismo nivel de 3 bits, con un coste de decodificacion solo unos pocos por ciento mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE vision-language con Gated DeltaNet, Qwen Sparse Attention (QSA), Gated Residual streams y head MTP |
| Parametros totales | 56.823B logicos en el checkpoint (35.038B en el language model, 20.480B en la tabla n-gram, 0.859B en el head MTP, 0.447B en vision); el modelo base declara 35B con 3B activos |
| Parametros activos | 3,000,000,000 (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh trellis 3-bit, 3.5-bit, 4-bit y 6-bit, mas affine 4-bit (grupo 64), affine 6-bit (grupo 64), affine 8-bit (grupos 64 y 128), BF16 y I64; nivel global oQ3 con media efectiva de 3.997 bits/peso (sin n-gram) y 4.358 bits/peso (total) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | MLX safetensors en formato oQh trellis v2; requiere oMLX 0.8.6rc2 o superior |

## Arquitectura y entrenamiento

El modelo base combina un backbone de mezcla de expertos con Gated DeltaNet (capa de atencion lineal de estado recurrente) y Qwen Sparse Attention (QSA), todo atravesado por Gated Residual streams. Se acompana de un codificador de vision de 0.447B, de un head de prediccion multi-token (MTP) de 0.859B y de una tabla de embeddings n-gram de 20.480B que puede mantenerse en SSD mediante la opcion SSD N-gram Offload de oMLX, leyendo solo las filas necesarias para cada token.

No se dispone de datos sobre el numero de tokens de preentrenamiento, la composicion del dataset, el proceso de alineacion (RLHF/DPO) ni el esquema exacto de entrenamiento del modelo base. La innovacion tecnica destacable del checkpoint es la cuantizacion oQh trellis: en lugar de cuantizar con niveles uniformes, almacena la mayoria de los pesos como codigos trellis, con un planificador oQ que decide la precision por tensor. El reparto resultante incluye 11.338 % de pesos en trellis 3-bit, 31.179 % en trellis 3.5-bit, 14.172 % en trellis 4-bit y 36.042 % en la tabla n-gram cuantizada a affine 4-bit con grupo 32. El head MTP permite decodificacion especulativa nativa.

## Capacidades

- Generacion de texto y razonamiento multimodal: pipeline declarado image-text-to-text, con codificador de vision de 0.447B.
- Capacidad de razonamiento segun el modelo base Qwen4-35B-A3B; el checkpoint no publica evaluaciones especificas, pero la model card cita mediciones con "thinking off" en los conjuntos Aya y codigo Python.
- Generacion de codigo (evaluada con 64 documentos Python en la comparativa KL).
- Multilinguismo parcial: la evaluacion Aya cubre 304 documentos en 7 idiomas, aunque la ficha de idiomas del modelo esta marcada como no disponible.
- Prediccion multi-token (MTP) para decodificacion especulativa.
- Embeddings n-gram de alto rendimiento con descarga selectiva desde SSD.
- Soporte de tool calling, function calling y agentes: no disponible explicitamente en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones Apple Silicon: el checkpoint esta disenado para oMLX y permite ejecutar un MoE multimodal de 35B con 3B activos en memoria unificada, usando la opcion SSD N-gram Offload para mantener 12.8 GB de tabla n-gram en disco y reducir el uso de RAM a 18.2 GB / 16.9 GiB.
- Asistencia visual sobre documentos: el pipeline image-text-to-text admite entrada de imagen y texto, adecuado para describir capturas, extraer informacion de formularios o resumir graficos.
- Generacion de codigo asistida con contexto largo: el modelo se evalua en un conjunto de 64 documentos Python en KL divergence, lo que indica que esta pensado para tareas de codigo en entornos con poca memoria.
- Prototipado de agentes multimodales en un solo equipo: al combinar vision, MTP para acelerar la generacion y un formato comprimido de 4.358 bits/peso, es viable iterar sobre flujos de agentes en una sola maquina sin infraestructura de GPU de centro de datos.
- Evaluacion comparativa de cuantizaciones: la propia model card ofrece metricas KL frente a BF16 en los niveles oQ2 a oQ6, lo que convierte al checkpoint en referencia para estudios de degradacion por cuantizacion en MoE multimodales.
- Aplicaciones multilingues: pese a que la lista oficial de idiomas no esta disponible, la evaluacion Aya cubre 7 idiomas, por lo que el modelo puede usarse como base para tareas de traduccion o resumen en esos idiomas, siempre con validacion previa.
- Razonamiento con decodificacion especulativa: el head MTP incluido en el checkpoint permite acelerar la generacion autoregresiva en escenarios de baja latencia interactiva, aceptando el coste adicional de una decodificacion ligeramente mas lenta que en oQe.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.); los unicos datos cuantitativos son de divergencia KL frente al modelo BF16 en oMLX, con thinking desactivado y sin contar n-gram ni head MTP:

| Nivel | Tamano oQe / oQh | Aya KL (oQe -> oQh) | Code KL (oQe -> oQh) |
|---|---|---|---|
| oQ2 | 13.09 GB / 13.18 GB | 0.525 -> 0.206 (-61 %) | 0.0455 -> 0.0205 (-55 %) |
| oQ2.5 | 13.62 GB / 13.68 GB | 0.469 -> 0.186 (-60 %) | 0.0438 -> 0.0159 (-64 %) |
| oQ3 | 16.68 GB / 16.77 GB | 0.182 -> 0.106 (-42 %) | 0.0179 -> 0.00912 (-49 %) |
| oQ4 | 21.01 GB / 21.00 GB | 0.0869 -> 0.0672 (-23 %) | 0.00963 -> 0.00673 (-30 %) |
| oQ6 | 29.19 GB / 29.02 GB | 0.0448 -> 0.0435 (-3 %) | 0.0049 -> 0.0044 (-10 %) |

## Requisitos de hardware

- VRAM/ memoria unificada: 18.2 GB / 16.9 GiB de pesos en memoria con SSD N-gram Offload activado, sin contar KV cache ni buffers de runtime. Con la tabla n-gram de 12.8 GB cargada en memoria se anaden aproximadamente 12 GB adicionales.
- GPU recomendadas: no disponibles; el checkpoint es especifico de MLX y oMLX, por lo que el hardware objetivo es Apple Silicon con memoria unificada.
- Consumer GPU: no existe soporte declarado para GPU NVIDIA o AMD, ni formatos GGUF o safetensors estandar compatibles con llama.cpp o vLLM.
- Opciones de despliegue: exclusivamente oMLX 0.8.6rc2 o posterior; en 0.8.6rc2 es necesario activar Trust Remote Code porque el tokenizador y el chat rendering ejecutan codigo Python incluido en el repositorio.
- Latencia y throughput: la model card indica que la decodificacion oQh es un "pocos por ciento" mas lenta que la de oQe en el mismo nivel, sin cifras absolutas disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3h-mtp (este) | 56.823B logicos en checkpoint (35B LM + 20B n-gram + 0.859B MTP + 0.447B vision) | no disponible | MLX safetensors oQh trellis v2 | Apache 2.0 | Hugging Face, solo oMLX 0.8.6rc2+ |
| Qwen4-35B-A3B (modelo base) | 35B totales, 3B activos | no disponible | safetensors | Apache 2.0 | Hugging Face |
| Otros niveles oQe del mismo modelo base (oQ2-oQ6) | 35B LM, sin n-gram ni MTP | no disponible | MLX safetensors estandar | Apache 2.0 | Compatible con cualquier motor MLX que soporte la arquitectura |
| Alternativas de otros MoE multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Formato no portable: el checkpoint oQh trellis v2 solo se carga en oMLX 0.8.6rc2 o posterior; no funciona en versiones anteriores de oMLX ni en otros motores MLX.
- Seguridad: en oMLX 0.8.6rc2 es obligatorio activar Trust Remote Code, ya que el tokenizador y el chat rendering ejecutan codigo Python suministrado dentro del repositorio.
- Huella en disco y memoria: el repositorio ocupa 31.0 GB y los pesos en memoria son 18.2 GB / 16.9 GiB sin KV cache; obviar SSD N-gram Offload anade el coste de la tabla de 12.8 GB.
- Degradacion por cuantizacion: incluso en el nivel oQ3, la divergencia KL frente a BF16 es de 0.106 en Aya y 0.00912 en codigo; para tareas sensibles a la precision conviene subir a oQ4 u oQ6.
- Sin benchmarks academicos publicados: no hay datos de MMLU, HumanEval, GSM8K ni similares, ni resultados especificos de vision, tool calling o agentes.
- Idiomas: la lista oficial esta marcada como no disponible; la cobertura real solo puede inferirse parcialmente de los 7 idiomas del conjunto Aya.
- Licencia Apache 2.0: no hay restricciones adicionales para uso comercial, pero se hereda cualquier condicion del modelo base.
- Sesgos y alucinacion: al tratarse de un modelo de 35B con 3B activos cuantizado a ~4 bits, no se han publicado analisis de sesgos ni tasas de alucinacion; conviene validar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ3h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
