# kutup-project/Qwen4-35B-A3B-abliterated-Quark-MXFP4-FP8Attn-FP8PLE

## Resumen

Qwen4-35B-A3B-abliterated-Quark-MXFP4-FP8Attn-FP8PLE es una version cuantizada y "abliterated" (sin censura) del modelo Qwen/Qwen4-35B-A3B, publicada por kutup-project. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 40.654.219.923 parametros totales en el repositorio y aproximadamente 3.000 millones de parametros activos por token, segun indica el sufijo A3B. El modelo base pertenece a la familia Qwen4 y soporta la tarea image-text-to-text, lo que implica capacidades multimodales de vision y lenguaje.

La relevancia de esta publicacion radica en su pipeline de cuantizacion: utiliza el formato Quark de AMD (amd-quark) con pesos MXFP4 (formato de punto flotante de 4 bits del estandar OCP Microscaling) y capas de atencion y embeddings posicionales (PLE) en FP8, orientado especificamente a GPUs AMD de arquitectura RDNA4 (gfx1201). Ademas, el modelo ha sido sometido a un proceso de abliteration para eliminar los mecanismos de rechazo y censura, lo que lo hace atractivo para investigacion sobre alineamiento, seguridad y comportamiento de modelos abiertos.

La licencia es Apache 2.0 y el acceso esta restringido (gated), requiriendo aceptar condiciones en Hugging Face. El repositorio ocupa 44,4 GB, con un total de 32 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer multimodal, tipo qwen4_moe |
| Parametros totales | 40.654.219.923 |
| Parametros activos | aproximadamente 3.000 millones (segun nombre A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (pesos), FP8 (atencion y PLE) via AMD Quark |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts (MoE) de tipo transformer, identificada en los tags como `qwen4_moe`. Con 40.654 millones de parametros totales y unos 3.000 millones activos por token, el modelo aplica enrutamiento disperso para reducir el coste computacional en inferencia manteniendo una capacidad de representacion equivalente a un modelo denso de mayor tamano. El pipeline declarado es image-text-to-text, lo que confirma la presencia de un codificador visual junto al decodificador de lenguaje.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras fases de post-entrenamiento en el modelo base. La informacion proporcionada tampoco detalla innovaciones tecnicas especificas del modelo base. Lo que si se documenta es el proceso de cuantizacion posterior: el repositorio aplica cuantizacion MXFP4 a los pesos mediante la herramienta AMD Quark, manteniendo las capas de atencion y los embeddings PLE en FP8, una combinacion optimizada para GPUs AMD RDNA4 (gfx1201). Adicionalmente, el modelo ha sido sometido a abliteration, una tecnica que modifica los pesos para eliminar direcciones de activacion asociadas a rechazos, partiendo del modelo orcarouter/Qwen4-35B-A3B-abliterated.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text): el modelo acepta imagenes y texto como entrada.
- Procesamiento de lenguaje natural con arquitectura MoE de gran capacidad y bajo coste por token.
- Capacidad de vision por computador integrada (descripcion de imagenes, VQA, OCR segun el pipeline declarado).
- Comportamiento sin censura (uncensored) derivado del proceso de abliteration: el modelo no aplica los mecanismos de rechazo del modelo base alineado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar el efecto de la abliteration comparando su comportamiento con el modelo base Qwen4-35B-A3B, analizando que direcciones de activacion controlan los rechazos y como afecta a la utilidad general.
- Despliegue en hardware AMD RDNA4: la cuantizacion MXFP4 con FP8 en atencion y PLE esta optimizada para GPUs gfx1201 (RDNA4), lo que permite ejecutar un modelo MoE de 40.000 millones de parametros en tarjetas de consumo o estaciones de trabajo AMD con menor huella de memoria que en FP16.
- Procesamiento multimodal de documentos: al soportar image-text-to-text, puede emplearse para extraer informacion de imagenes, capturas o documentos escaneados en pipelines de automatizacion documental.
- Generacion de contenido sin restricciones editoriales: util en entornos de investigacion donde se necesita estudiar la generacion de texto sin los filtros de rechazo del modelo alineado, por ejemplo en analisis de sesgos o estudios de robustez.
- Evaluacion comparativa de cuantizaciones: el repositorio sirve como referencia para medir la perdida de calidad de MXFP4 frente a FP16/FP8 en un modelo MoE multimodal, util para equipos que disenan pipelines de cuantizacion con AMD Quark.
- Servido via endpoints compatibles: el tag `endpoints_compatible` indica que puede desplegarse en infraestructuras de inferencia compatibles con la API de Hugging Face, util para prototipado rapido de aplicaciones multimodales.
- Base para fine-tuning experimental: al estar bajo Apache 2.0 y en formato safetensors, puede adaptarse con LoRA o QLoRA para tareas especificas de vision-lenguaje en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 44,4 GB en disco con pesos MXFP4/FP8; la VRAM necesaria en inferencia sera del orden de 40-45 GB para cargar los pesos completos, mas overhead de activaciones y cache KV (no disponible con precision).
- GPU recomendadas: el modelo esta explicitamente orientado a GPUs AMD RDNA4 (gfx1201), como la serie Radeon RX 9000. En el ecosistema NVIDIA, una A100 80GB o H100 permitirian cargar los pesos, aunque la cuantizacion MXFP4 esta pensada para el stack de AMD.
- Cabe en consumer GPU: previsiblemente si en GPUs AMD RDNA4 con 48 GB o superior; en GPUs consumer de 24 GB no cabe en una sola tarjeta sin offloading o cuantizacion adicional.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles con Hugging Face; vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-Quark-MXFP4-FP8Attn-FP8PLE | 40,65B totales / ~3B activos | no disponible | Apache 2.0 | Cuantizado MXFP4/FP8, abliterated, acceso gated |
| Qwen/Qwen4-35B-A3B (base) | 40,65B totales / ~3B activos | no disponible | Apache 2.0 (segun modelo base) | Modelo original alineado, sin cuantizacion Quark |
| orcarouter/Qwen4-35B-A3B-abliterated | 40,65B totales / ~3B activos | no disponible | no disponible | Version abliterated sin cuantizar, origen de esta ficha |

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo alineado, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado; no es apto para produccion orientada al publico sin filtros adicionales.
- La cuantizacion MXFP4 introduce perdida de precision frente a FP16/FP8, con posible degradacion en tareas de razonamiento y vision; no se han publicado evaluaciones que cuantifiquen esta perdida.
- La cuantizacion esta optimizada para AMD RDNA4 (gfx1201); en otras arquitecturas puede requerir conversiones adicionales o no funcionar de forma nativa.
- El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar, lo que puede limitar la reproducibilidad automatica en CI/CD.
- No se dispone de informacion sobre idiomas soportados, longitud de contexto ni sesgos conocidos del modelo base.
- El numero de descargas (32) y likes (0) es muy bajo, por lo que no existe validacion comunitaria extensa del comportamiento real del modelo.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento sin censura traslada al usuario la responsabilidad legal y etica sobre las salidas generadas.

## Enlaces

- Hugging Face: https://huggingface.co/kutup-project/Qwen4-35B-A3B-abliterated-Quark-MXFP4-FP8Attn-FP8PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo abliterated de origen: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
