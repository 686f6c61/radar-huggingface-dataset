# antirez/qwen4-35b-a3b-gguf

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Alibaba Qwen, distribuido bajo licencia Apache 2.0. La ficha que nos ocupa no es el modelo original, sino una conversión a formato GGUF realizada por el desarrollador Salvatore Sanfilippo (antirez) para su motor de inferencia DwarfStar. Esta conversión es relevante porque permite ejecutar un modelo MoE de gran tamano en hardware de consumo y estaciones de trabajo, incluyendo Apple Silicon (Metal), CUDA y ROCm.

El modelo base combina 40 capas troncales con una capa MTP (multi-token prediction) y una tabla n-gram en BF16 de 38,15 GiB que DwarfStar lee desde disco segun necesidad. Aunque la nomenclatura "35B-A3B" sugiere 35 mil millones de parametros totales y 3 mil millones activos, el repositorio safetensors declara 56.376.690.560 parametros totales, un dato que conviene verificar contra la model card original de Qwen.

La conversion ofrece dos variantes: una con los expertos enrutados cuantizados a Q4_K (60,86 GiB de descarga, 22,71 GiB de pesos sin la tabla n-gram) y otra integramente en BF16 (105,07 GiB de descarga, 66,92 GiB de pesos). El interes practico reside en que la variante Q4_K reduce el peso de los pesos a un tercio manteniendo el resto de tensores en BF16 sin perdida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con capa MTP y tabla n-gram BF16 |
| Parametros totales | 56.376.690.560 (segun safetensors del repo); la nomenclatura indica 35B |
| Parametros activos | 3B (segun nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (solo expertos enrutados: gate, up, down) y BF16 integro |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: Q4_K-Routed-BF16 y BF16) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas MoE, segun se deduce de la nomenclatura A3B y de la descripcion de los tensores cuantizados (expertos enrutados con proyecciones gate, up y down). El modelo incorpora una capa MTP (multi-token prediction), una tecnica de decodificacion especulativa que permite predecir varios tokens por paso y acelerar la generacion. Ademas, incorpora una tabla n-gram en BF16 de 38,15 GiB que DwarfStar puede leer desde disco o mantener en RAM con el flag `--ngrams-in-ram`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en la informacion proporcionada. La conversion de antirez no altera los pesos mas alla de la cuantizacion Q4_K de los expertos enrutados en la variante pequena; el resto de tensores son copias byte a byte de la conversion BF16.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento multi-paso y decodificacion especulativa mediante la capa MTP.
- Ejecucion en multiples backends: Metal (Apple Silicon), CUDA y ROCm, segun pruebas del autor en M5 Max, DGX Spark y Gorgon Halo.
- Carga selectiva de la tabla n-gram desde disco para reducir requisitos de RAM.
- Soporte de `--mtp` en ambos ficheros sin descarga adicional.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo Apple Silicon: la variante Q4_K (22,71 GiB de pesos sin tabla n-gram) cabe en un Mac Studio o MacBook Pro de gama alta con memoria unificada de 64 GB o mas, permitiendo ejecutar un MoE de gran tamano sin GPU dedicada.
- Despliegue en DGX Spark con CUDA: el autor valida el modelo en este hardware, lo que lo hace adecuado para prototipos de investigacion en entornos con memoria unificada y soporte CUDA.
- Servicio conversacional de baja latencia: la capa MTP y la decodificacion especulativa reducen el coste por token generado, util para chatbots con requisitos de throughput.
- Experimentacion con cuantizacion selectiva: la variante Q4_K-Routed-BF16 sirve como caso de estudio de cuantizacion parcial (solo expertos enrutados) manteniendo el resto en BF16, util para investigar el impacto en calidad.
- Evaluacion comparativa de motores de inferencia: al estar empaquetado para DwarfStar, permite comparar este motor frente a llama.cpp, vLLM u Ollama con el mismo checkpoint.
- Investigacion sobre tablas n-gram en decodificacion: el diseno de tabla n-gram en disco/RAM es un caso practico para estudiar tecnicas de prediccion de tokens asistida por n-gramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para la variante Q4_K-Routed-BF16: 60,86 GiB de descarga total; 22,71 GiB de pesos sin la tabla n-gram; la tabla n-gram son 38,15 GiB adicionales que pueden residir en disco o en RAM con `--ngrams-in-ram`.
- VRAM/RAM para la variante BF16: 105,07 GiB de descarga total; 66,92 GiB de pesos sin la tabla n-gram.
- Memoria adicional para contexto y buffers de runtime (no cuantificada en la informacion disponible).
- GPU validadas por el autor: M5 Max (Metal), DGX Spark (CUDA) y Gorgon Halo (ROCm).
- GPU consumer: la variante Q4_K podria caber en GPUs con 24-48 GB si se mantiene la tabla n-gram en disco, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: DwarfStar (motor oficial de esta conversion); otros motores como llama.cpp, vLLM u Ollama no se mencionan como soportados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B (A3B) | no disponible | Apache 2.0 | safetensors | Hugging Face (Qwen) |
| antirez/qwen4-35b-a3b-gguf (Q4_K) | 56,37B totales segun safetensors | no disponible | Apache 2.0 | GGUF | Hugging Face (antirez) |
| antirez/qwen4-35b-a3b-gguf (BF16) | 56,37B totales segun safetensors | no disponible | Apache 2.0 | GGUF | Hugging Face (antirez) |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Discrepancia de parametros: la nomenclatura indica 35B, pero el safetensors del repo declara 56.376.690.560 parametros; conviene verificar contra la model card original de Qwen antes de dimensionar hardware.
- La tabla n-gram de 38,15 GiB domina el espacio en disco y puede dominar la RAM si se usa `--ngrams-in-ram`; sin ese flag, la lectura desde disco puede aumentar la latencia.
- Solo se documenta soporte en DwarfStar; no hay confirmacion de compatibilidad con llama.cpp, vLLM u Ollama.
- La variante Q4_K cuantiza unicamente los expertos enrutados; el impacto en calidad frente al BF16 no se cuantifica en la informacion disponible.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingue sin evaluacion.
- Licencia Apache 2.0 permite uso comercial, pero al ser una conversion de terceros conviene revisar los terminos del modelo base Qwen4-35B-A3B.
- El repositorio tiene 0 likes y 2257 descargas en el momento de la consulta; es una conversion reciente (diciembre de 2026) sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/antirez/qwen4-35b-a3b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint original referenciado: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Repositorio DwarfStar: https://github.com/antirez/ds4
- Guia Qwen4 en DwarfStar: https://github.com/antirez/ds4/blob/main/docs/QWEN4_35B.md
