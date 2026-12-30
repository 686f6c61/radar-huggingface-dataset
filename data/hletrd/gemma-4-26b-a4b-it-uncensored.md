# hletrd/gemma-4-26B-A4B-it-Uncensored

## Resumen

Gemma-4-26B-A4B-it-Uncensored es una variante "abliterated" y sin censura del modelo multimodal google/gemma-4-26B-A4B-it, publicada por el usuario hletrd en Hugging Face el 24 de diciembre de 2026. El modelo base es un transformer de tipo mixture-of-experts (MoE) de la familia Gemma 4 de Google, con 25.805.936.206 parámetros totales y aproximadamente 4B parámetros activos por token (según indica el sufijo A4B), pensado para tareas de imagen-texto-a-texto (image-text-to-text) y conversación.

La modificacion aplicada por hletrd consiste en un proceso de abliteration (eliminacion de direcciones de rechazo en los pesos) para reducir los sesgos de seguridad y las negativas a responder del modelo base, orientandolo a casos de uso donde se requiere menor filtrado editorial. Se publica bajo licencia Apache 2.0, con pesos en formato safetensors y compatibilidad con transformers y vLLM, si bien el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

Su relevancia actual radica en que ofrece una alternativa sin censura sobre una arquitectura MoE multimodal reciente, con un coste de inferencia reducido al activar solo una fraccion de los parametros, aunque con las advertencias habituales de los modelos abliterated (posible degradacion de capacidades, alucinaciones y riesgos de contenido).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, transformer, basada en google/gemma-4-26B-A4B-it |
| Parametros totales | 25.805.936.206 (~25,8B) |
| Parametros activos | ~4B (inferido del sufijo A4B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tipo de modelo | Image-text-to-text (multimodal) |
| Libreria | transformers |
| Modelo base | google/gemma-4-26B-A4B-it |
| Acceso | Restringido (gated) |
| Tamano del repositorio | 51,6 GB |
| Descargas / likes | 98 descargas, 0 likes (a 29-12-2026) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un modelo de la familia Gemma 4 con arquitectura de mezcla de expertos (MoE): dispone de ~25,8 mil millones de parametros totales, de los cuales se activan aproximadamente 4 mil millones por token, lo que reduce el coste computacional en inferencia respecto a un modelo denso del mismo tamano. La variante es multimodal (image-text-to-text), de modo que acepta imagenes y texto como entrada y genera texto como salida. El modelo original esta asociado a la referencia arXiv:2607.02770, aunque no se dispone de detalles del articulo en la informacion proporcionada.

Sobre el proceso de entrenamiento del base (numero de tokens, composicion del dataset, uso de RLHF/DPO, datos multimodales, etc.) no hay informacion disponible en la ficha. La modificacion de hletrd es un proceso de abliterated/uncensored, consistente en identificar y eliminar direcciones de activacion asociadas al rechazo en los pesos del modelo para reducir la tendencia a declinar peticiones; no se documentan en la informacion disponible los datos, hiperparametros ni el impacto cuantificado de esta modificacion sobre las capacidades del modelo.

## Capacidades

- Generacion de texto conversacional multi-turno en formato chat (pipeline conversational / image-text-to-text).
- Comprension de imagenes y texto combinados (entrada multimodal), generando descripciones, respuestas o analisis basados en las imagenes proporcionadas.
- Razonamiento y respuesta a instrucciones generales heredados del modelo base Gemma 4 (no se documentan capacidades especificas como tool calling, agentes o thinking mode en la informacion disponible).
- Reduccion de negativas y filtros de seguridad respecto al base, gracias a la abliteration aplicada (comportamiento menos restrictivo, con las advertencias correspondientes).
- Compatibilidad con transformers y con servidores de inferencia tipo vLLM (etiqueta vllm en el repositorio).
- Idiomas soportados: no disponible (no se listan en los metadatos).
- No se documentan de forma explicita capacidades de codigo, matematicas, audio u otras modalidades; deben considerarse no verificadas en esta variante.

## Casos de uso

- **Analisis de imagenes con texto libre**: el modelo puede recibir una imagen y una pregunta y devolver una descripcion o analisis sin las restricciones del base; util para prototipado de aplicaciones de vision-language en entornos de investigacion.
- **Generacion de contenido creativo sin filtros editoriales**: para guiones, ficcion o narrativa donde el filtrado del base resulta limitante, la variante abliterated reduce las negativas a responder.
- **Asistente conversacional multimodal en prototipos internos**: integrado via transformers o vLLM, permite conversaciones multi-turno con imagenes en demos y pruebas de concepto de I+D.
- **Investigacion sobre seguridad y alineacion**: comparar respuestas del modelo base frente a la variante abliterated permite estudiar como se distribuyen las direcciones de rechazo y el efecto de eliminarlas.
- **Evaluacion de MoE multimodal en inferencia local o en servidor**: al activar ~4B parametros por token, es una opcion para probar modelos MoE multimodales en hardware con VRAM limitada frente a modelos densos de 25B.
- **Etiquetado y descripcion de imagenes en pipelines de datos**: generacion de descripciones textuales de imagenes para datasets internos, donde una politica de contenido laxa puede simplificar el proceso (con revision posterior obligatoria).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada (inferencia)**: con pesos safetensors de ~25,8B parametros en precision nativa, el repo ocupa 51,6 GB, por lo que la carga completa en BF16 requiere del orden de 52-56 GB de VRAM (pesos + overhead de activaciones). En cuantizacion de 8 bits se estima ~26-30 GB, y en 4 bits ~14-18 GB (estimaciones orientativas; no se publican ficheros GGUF ni AWQ/GPTQ en el repositorio).
- **GPU recomendadas**: A100 80GB o H100 80GB para precision completa; A100 40GB o L40S 48GB para cuantizacion 8 bits; multiples consumer GPUs o una RTX 4090 24GB solo con cuantizacion agresiva (4 bits) y posible offload.
- **Consumer GPU**: no cabe en precision nativa en ninguna consumer GPU actual; con cuantizacion 4 bits podria entrar en una RTX 4090 24GB con margen limitado, siempre que se generen los pesos cuantizados (no disponibles en el repo).
- **Despliegue**: transformers (libreria declarada) y vLLM (etiqueta vllm); llama.cpp, Ollama y TGI no se mencionan y requeririan conversion propia.
- **Latencia y throughput**: no disponibles en la informacion proporcionada; al ser MoE con ~4B activos se espera un throughput superior al de un denso de 25,8B, pero sin mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/gemma-4-26B-A4B-it-Uncensored | ~25,8B / ~4B (MoE) | no disponible | Si (image-text-to-text) | Apache 2.0 | Gated, 98 descargas |
| google/gemma-4-26B-A4B-it (base) | ~25,8B / ~4B (MoE) | no disponible | Si (image-text-to-text) | Apache 2.0 | Modelo oficial de Google en Hugging Face |
| Otras variantes abliterated de Gemma | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Alucinaciones**: como el base, no dispone de mecanismos de verificacion fact; el proceso de abliteration puede aumentar la probabilidad de respuestas no fundamentadas o inventadas.
- **Sesgos**: la eliminacion selectiva de direcciones de rechazo puede alterar el equilibrio en temas sensibles; no se han publicado evaluaciones de sesgo sobre esta variante.
- **Degradacion de capacidades**: la abliteration suele reducir ligeramente el rendimiento en tareas de razonamiento e instruccion; no hay benchmarks que cuantifiquen este efecto en esta version.
- **Contenido de riesgo**: al estar orientada a eliminar negativas, puede generar contenido inapropiado o no seguro; se requiere revision humana en produccion y cumplimiento normativo si se despliega a usuarios.
- **Idiomas y contexto**: no disponibles; no se puede garantizar soporte de idiomas distintos del ingles ni la ventana de contexto real del base.
- **Licencia**: Apache 2.0 permitiria uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-26B-A4B-it, del que depende (licencias de acceso gated y terminos de uso de Google).
- **Disponibilidad limitada**: repositorio gated con 98 descargas y sin likes; no es un modelo ampliamente validado por la comunidad.
- **Formato**: solo safetensors; no hay versiones cuantizadas oficiales, por lo que el despliegue en consumer GPU exige trabajo adicional de conversion.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Referencia arXiv asociada en los tags: https://arxiv.org/abs/2607.02770
