# mradermacher/Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel-i1-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel-i1-GGUF es una cuantizacion en formato GGUF realizada por mradermacher sobre el modelo de ajuste fino feng-ai-1022/Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel. Se trata de una variante derivada de la familia Qwen4, de arquitectura Mixture of Experts (MoE) con un total de 35 mil millones de parametros y 3 mil millones activos segun la nomenclatura del identificador, orientada a escritura creativa, novela en chino e ingles, y con el filtrado de seguridad atenuado o eliminado.

La relevancia de esta publicacion reside en el uso de cuantizaciones con imatrix (metodo i1) que permiten ejecutar un modelo MoE de 35B en equipos de consumo, ofreciendo rangos desde ficheros IQ1_S de 19,9 GB hasta cuantizaciones de mayor calidad, ademas de cuantizaciones estaticas disponibles en un repositorio hermano. El modelo esta etiquetado como not-for-all-adultos y dispone de licencia Apache 2.0.

Esta ficha se centra en la cuantizacion GGUF publicada por mradermacher, no en el modelo base original de Qwen, dado que la informacion disponible corresponde a este repositorio derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Qwen4 (tags: qwen4, moe, lora, sft) |
| Parametros totales | 35B segun nomenclatura del ID (no verificado) |
| Parametros activos | 3B segun nomenclatura del ID (no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, entre otras indicadas en los comentarios de la model card |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones con imatrix), pensadas para llama.cpp |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia Qwen4 con arquitectura Mixture of Experts. El identificador indica 35B de parametros totales y 3B activos por token, lo cual concuerda con el patron de las variantes MoE de la serie Qwen. Los tags del repositorio indican que el ajuste fino original se realizo mediante LoRA y SFT (supervised fine-tuning), partiendo de un modelo base de la familia Qwen4 al que posteriormente se aplicaron tecnicas de "uncensoring" o "abliteration" para reducir los rechazos de contenido sensible, segun la nomenclatura del identificador y del modelo base citado.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, composicion del dataset, proceso de RLHF o DPO, ni sobre innovaciones tecnicas especificas mas alla del uso de imatrix para las cuantizaciones. La model card indica tambien que este es un modelo de vision, con ficheros mmproj disponibles en el repositorio de cuantizaciones estaticas. No se ha declarado acceso publico a los detalhes completos de entrenamiento del modelo base feng-ai-1022.

## Capacidades

- Generacion de texto creativo en chino e ingles, con enfoque en novela y escritura narrativa (tags: creative-writing, chinese-novel).
- Conversacion multi-turno (tag: conversational).
- Modo think implicito segun los tags del modelo base, si bien la model card de la cuantizacion no lo detalla.
- Capacidad de vision referenciada en la model card ("This is a vision model - mmproj files ... will be in the static repository").
- Soporte de integracion con llama.cpp y servidores compatibles con el formato GGUF.
- Comportamiento "uncensored": se reduce el rechazo de contenido mediante ablacion/ajuste, adecuado para contestar sin restricciones en contextos creativos.
- Compatibilidad con endpoints (tag: endpoints_compatible), lo que indica que puede servirse mediante APIs compatibles con OpenAI.
- No se confirman capacidades de tool calling, razonamiento matematico o agentes multi-paso por falta de informacion explicita en el repositorio.

## Casos de uso

- Generacion de novela en chino: el modelo esta afinado especificamente para narracion en lengua zh y permite mantener personajes y estilo a lo largo de capitulos extensos, aprovechando la arquitectura MoE para reducir el coste computacional en cada token generado.
- Escritura creativa sin filtros en ingles: adecuado para autores que necesitan generar ficcion adulta o contenido sensible donde los modelos alineados convencionales introducen rechazos o autocensura, dado el proceso de ablacion aplicado al modelo base.
- Traduccion literaria zh-en de tono coloquial o adulto: la combinacion de un modelo bilingue entrenado en novelas chinas y con censura atenuada permite traducciones mas naturales en generos que otros modelos rechazan.
- Asistente de rol en local: con cuantizaciones Q4_K_S o IQ4_XS (34,8 GB y 31,1 GB respectivamente) puede ejecutarse en equipos con 48-64 GB de RAM/VRAM y servir conversaciones de personaje a largas sesiones, ofreciendo privacidad al no depender de APIs en la nube.
- Experimentacion en investigacion sobre alineacion: investigadores que estudian el efecto de ablacion o de reduccion de salvaguardas pueden comparar este modelo frente al modelo base Qwen4 para medir cambios en coherencia y calidad.
- Prototipado de herramientas creativas offline: integrado via llama.cpp u Ollama con un fichero de 25-35 GB, sirve para demos de generacion narrativa en escritorio sin conexion.
- Evaluacion de cuantizaciones imatrix: el repositorio incluye ficheros en todo el rango de bits y un imatrix para generar cuantizaciones propias, util para medir el impacto de la precision en tareas creativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio de cuantizacion no reporta metricas de MMLU, HumanEval, GSM8K ni evaluaciones comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (los tamanos provienen de la tabla de ficheros de la model card):
  - i1-IQ1_S: 19,9 GB
  - i1-IQ1_M: 20,7 GB
  - i1-IQ2_XXS / XS / S / M: entre 21,9 y 24,1 GB
  - i1-IQ3_XXS / XS / S / M: entre 26,0 y 27,8 GB
  - i1-IQ4_XS: 31,1 GB
  - i1-Q4_K_S: 34,8 GB (etiquetado como "optimal size/speed/quality")
  - ficheros superiores no enumerados en el fragmento disponible de la tabla.
- GPU recomendadas: no disponible de forma explicita, pero por tamano serian aplicables tarjetas con 24 GB o mas (RTX 3090, RTX 4090, RTX 5090) para cuantizaciones IQ2/iQ3, y A6000, A100, H100 o configuraciones multi-GPU para cuantizaciones Q4 o superiores.
- Cabe en GPU de consumo: si, con cuantizaciones IQ1 a IQ3 en tarjetas de 24 GB o superiores; las cuantizaciones Q4 y Q5 requieren GPUs profesionales o configuraciones duales.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama y servidores endpoints compatibles con OpenAI (tag endpoints_compatible). vLLM y TGI no estan confirmados para GGUF, aunque vLLM soporta algunos GGUF.
- Latencia y throughput: no disponible. La arquitectura MoE con 3B activos sugiere velocidad favorable por token frente a un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel-i1-GGUF (este) | 35B totales / 3B activos (no verificado) | no disponible | zh, en | Apache 2.0 | GGUF (imatrix) | no disponible |
| feng-ai-1022/Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel | 35B totales / 3B activos (no verificado) | no disponible | zh, en | Apache 2.0 | transformers (safetensors, no confirmado) | no disponible |
| mradermacher/Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel-GGUF (cuantizaciones estaticas) | 35B totales / 3B activos (no verificado) | no disponible | zh, en | Apache 2.0 | GGUF (sin imatrix) | no disponible |
| Modelos densos de ~32B de la familia Qwen | ~32B | no disponible | multi | Apache 2.0 (segun otras versiones) | dependiente del repo | no disponible |

La comparativa con modelos de la misma categoria (35B MoE creativos sin censura) queda limitada por la ausencia de datos de benchmark. El repositorio estatico hermano del mismo autor es la comparacion mas directa y util para valorar el efecto de las cuantizaciones imatrix frente a las estaticas.

## Limitaciones y advertencias

- El modelo esta etiquetado como not-for-all-adultos y ha sido sometido a ablacion/uncensoring: puede generar contenido sensible, ofensivo o inapropiado sin rechazo, lo que exige controles aguas abajo en cualquier despliegue publico.
- Los ficheros de baja precision (IQ1, IQ2) son descritos por el autor como "for the desperate" o "very low quality", con degradacion perceptible de calidad.
- La ablacion puede reducir la calidad general, la coherencia y la capacidad de seguir instrucciones; no hay benchmarks que lo cuantifiquen.
- La model card es escueta: no se documenta el proceso de entrenamiento, los datos ni los posibles sesgos.
- Es un modelo de vision solo si se descargan los ficheros mmproj desde el repositorio estatico; el repositorio i1 no incluye ficheros mmproj propios.
- El recuento de parametros (35B/3B) no ha sido verificado por Hugging Face; no debe inferirse VRAM ni tamano de pesos a partir de el mas alla de los tamanos de fichero listados.
- Licencia Apache 2.0: permite uso comercial, pero el contenido que genere no esta auditado y puede incumplir normas de terceros o de la UE/DSA si se despliega publicamente.
- Contexto maximo no declarado; no apto para escenarios que exijan ventanas muy largas sin validacion previa.
- Solo idiomas zh y en documentados; el rendimiento en castellano no esta garantizado.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel-i1-GGUF
- Repositorio estatico hermano: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel-GGUF
- Modelo base: https://huggingface.co/feng-ai-1022/Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel
- Pagina de vista general del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel-i1-GGUF
- README de referencia del autor para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
