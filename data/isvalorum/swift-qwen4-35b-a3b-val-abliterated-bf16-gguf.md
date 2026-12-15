# IsValorum/Swift-Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF

## Resumen

Swift-Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF es una cuantizacion en formato GGUF, en precision BF16, del modelo base ukisai/Swift-Qwen4-35B-A3B, preparada por el usuario IsValorum. Se trata de un artefacto de la familia VAL-APEX orientado a llama.cpp, con la particularidad de que incorpora una "abliteracion" (eliminacion selectiva de mecanismos de rechazo) aplicada sobre 32 tensores concretos mediante un transplante de delta direccional desde el modelo Qwen4-35B-A3B-VAL-Abliterated-BF16.

El modelo pertenece a la categoria Qwen4 y emplea una arquitectura hibrida que combina atencion y capas SSM (se identifican tensores `ssm_out` y `attn_output`), con un total de 55.518.065.792 parametros declarados en los metadatos del Hub y un pipeline `image-text-to-text`, lo que indica capacidades multimodales de entrada de imagen y texto. El nombre comercial indica 35B-A3B, sugerente de una arquitectura Mixture-of-Experts con aproximadamente 3 mil millones de parametros activos, aunque este dato no esta confirmado en la informacion disponible.

Su relevancia actual radica en que ofrece una version BF16 de referencia con comportamiento de rechazo reducido, pensada para despliegues locales en llama.cpp, junto con variantes cuantizadas mas ligeras (MiniPlus V3, NanoPlus V3, MicroPlus V3) de entre 9,94 y 14,39 GiB para entornos con menos VRAM. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida transformer + SSM (tensores `attn_output`, `ssm_out`, `ffn_down_shexp`; 40 bloques, 882 tensores, sin MTP) |
| Parametros totales | 55.518.065.792 (metadatos Hub); nombre comercial 35B-A3B |
| Parametros activos | No disponible (el nombre sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (este repo); variantes cuantizadas MiniPlus V3, NanoPlus V3 y MicroPlus V3 en repos hermanos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es hibrida: combina bloques de atencion con bloques de tipo SSM (state space model), segun se deduce de la presencia de tensores `attn_output` y `ssm_out` en los 32 tensores modificados. El artefacto contiene 40 bloques y 882 tensores en precision BF16, sin incluir MTP (multi-token prediction). El pipeline declarado es `image-text-to-text`, por lo que el modelo acepta imagenes y texto como entrada.

El proceso de entrenamiento del modelo base ukisai/Swift-Qwen4-35B-A3B no se detalla en la informacion proporcionada: no se especifican numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable de este artefacto es la "abliteracion" mediante transplante de delta direccional: `W_swift + (W_ablit - W_base)` aplicado sobre 32 tensores (7 `attn_output`, 20 `ssm_out`, 5 `ffn_down_shexp`). El archivo principal usa `alpha = 1.0`; existe un parche en el repositorio (`patches/swift_ablit_32_a1p6_bf16.gguf`, 474 MB) que actualiza esos 32 tensores a `alpha = 1.6` para eliminar rechazos residuales, con verificacion SHA-256 por tensor.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Procesamiento multimodal de imagen y texto (`image-text-to-text`).
- Razonamiento con etiquetas think (el autor menciona razonamiento compacto y comprobaciones logicas preservadas tras la abliteracion).
- Comportamiento de rechazo reducido gracias a la abliteracion (alpha 1.0 en el archivo principal, alpha 1.6 mediante parche).
- Compatibilidad con endpoints y llama.cpp.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en llama.cpp: el formato GGUF permite ejecutar el modelo en estaciones de trabajo con GPU consumer o servidores sin necesidad de infraestructura de inferencia propietaria, usando el binario de llama.cpp directamente.
- Investigacion sobre abliteracion y seguridad: el artefacto sirve para estudiar el efecto de la eliminacion de mecanismos de rechazo sobre 32 tensores concretos y comparar alpha 1.0 frente a alpha 1.6 con el parche incluido.
- Evaluacion de modelos hibridos SSM/atencion: util para comparar el rendimiento de arquitecturas hibridas frente a transformers puros en tareas de razonamiento y generacion.
- Asistentes conversacionales sin filtros estrictos: en entornos controlados donde se requiere menor tasa de rechazos, el modelo puede gestionar dialogos multi-turno, aunque la longitud de contexto no esta documentada.
- Procesamiento de imagenes con descripcion textual: al declarar pipeline `image-text-to-text`, puede emplearse para tareas de captioning o preguntas sobre imagenes, siempre que se valide el comportamiento real.
- Base para cuantizaciones ligeras: los repos hermanos MiniPlus V3, NanoPlus V3 y MicroPlus V3 (9,94 a 14,39 GiB) permiten desplegar el modelo en GPUs con 12-16 GB de VRAM para prototipado y pruebas.
- Referencia BF16 para validacion: el archivo de 103,46 GiB sirve como referencia de precision para medir la degradacion de las variantes cuantizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para el archivo BF16 principal: aproximadamente 103,46 GiB solo de pesos, mas overhead de contexto y KV cache; requiere GPUs de clase servidor (A100 80GB en configuracion multi-GPU, H100 80GB, o similar).
- Variantes ligeras: MiniPlus V3 (14,39 GiB), NanoPlus V3 (11,58 GiB) y MicroPlus V3 (9,94 GiB) caben en GPUs consumer de gama alta como RTX 4090 (24 GB) o RTX 3090 (24 GB), y las dos ultimas potencialmente en GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponible.
- Parche alpha 1.6: requiere descargar 474 MB adicionales y ejecutar `patch_gguf.py` (solo biblioteca estandar de Python 3).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF (este) | 55,5B (35B-A3B nominal) | No disponible | GGUF BF16 | Apache 2.0 | Abliterado, hibrido SSM+atencion |
| ukisai/Swift-Qwen4-35B-A3B (base) | 55,5B | No disponible | No disponible | Apache 2.0 | Modelo upstream sin abliterar |
| Swift-Qwen4-35B-A3B VAL-APEX MiniPlus V3 | No disponible | No disponible | GGUF | Apache 2.0 | Variante cuantizada de 14,39 GiB, alpha 1.6 |
| Swift-Qwen4-35B-A3B VAL-APEX MicroPlus V3 | No disponible | No disponible | GGUF | Apache 2.0 | Variante cuantizada de 9,94 GiB, alpha 1.6 |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina mecanismos de rechazo de forma deliberada; el modelo puede generar contenido que otros modelos rechazarian, lo que supone un riesgo en produccion y requiere moderacion externa.
- El archivo principal usa alpha 1.0 y, segun el autor, deja rechazos duros residuales; se recomienda aplicar el parche alpha 1.6 para un comportamiento mas consistente.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de calidad; no se puede garantizar un rendimiento multilingue.
- Riesgo de alucinacion no evaluado; no hay benchmarks publicados.
- La longitud de contexto no esta documentada, lo que impide planificar despliegues con ventanas largas.
- El tamano del repo (111,6 GB) y del archivo BF16 (103,46 GiB) hacen inviable su ejecucion en hardware consumer sin usar las variantes cuantizadas.
- El modelo base es un artefacto experimental de la comunidad (qwen4exp, swift-qwen4); la estabilidad y el soporte a largo plazo no estan garantizados.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento tras la abliteracion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Licencia: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
- Variante MiniPlus V3 (base): https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Variante MiniPlus V3 (abliterada): https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Variante NanoPlus V3 (base): https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Variante NanoPlus V3 (abliterada): https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Variante MicroPlus V3 (base): https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF
- Variante MicroPlus V3 (abliterada): https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
