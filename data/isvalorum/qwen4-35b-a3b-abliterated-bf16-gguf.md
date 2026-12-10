# IsValorum/Qwen4-35B-A3B-Abliterated-BF16-GGUF

## Resumen

Qwen4-35B-A3B-Abliterated-BF16-GGUF es una versión modificada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario IsValorum. Se trata de un artefacto en formato GGUF de precisión BF16 (882 tensores, 40 bloques) obtenido tras aplicar una "abliteración" direccional sobre los pesos nativos BF16 del modelo base, es decir, una intervención quirúrgica sobre el flujo residual destinada a reducir la tasa de rechazos (refusals) del modelo. El resultado declarado es una reducción de rechazos de aproximadamente el 80 % (20 % de activaciones de palabras clave residuales frente al 75 % de la línea base) con una divergencia KL de 0,1515.

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35 000 millones de parámetros nominales y 3 000 millones activos por token, con capacidades multimodales (pipeline image-text-to-text) y una arquitectura que, según los metadatos del autor, incorpora componentes híbridos: atención lineal, estados SSM tipo DeltaNet, hiperconexiones (hc_*) y embeddings NGRAM (ple). El repositorio safetensors reporta 55 518 065 792 parámetros totales reales, un dato que conviene contrastar con la denominación comercial "35B-A3B".

La relevancia de esta ficha es doble: por un lado, documenta un caso práctico de modificación de comportamiento mediante abliteración sobre un modelo grande y multimodal; por otro, sirve como referencia de despliegue en llama.cpp de un MoE de gran tamaño en BF16 (111 GB de pesos), lo que exige hardware de gama muy alta o cuantizaciones derivadas de menor huella.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención + atención lineal + SSM DeltaNet, hiperconexiones, embeddings NGRAM) |
| Parámetros totales | 55 518 065 792 (safetensors del repo); denominación comercial 35B |
| Parámetros activos | 3B (según nombre A3B); no disponible el desglose exacto por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (este artefacto); cuantizaciones derivadas publicadas en la familia VAL-APEX (MiniPlus V3, NanoPlus V3, MicroPlus V3) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |
| Tamaño del artefacto | 111 092 612 416 bytes (103,46 GiB) |
| SHA256 | a26933cbf94a362f80ddf04515730dbe51853e4792f96b010cc3e2341f625759 |
| Tensores / bloques | 882 tensores, 40 bloques (sin MTP) |
| Modalidad | image-text-to-text (multimodal) |
| Repositorio | 111,1 GB |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina capas de atención estándar con atención lineal y estados de espacio de estados (SSM) tipo DeltaNet, además de hiperconexiones y embeddings NGRAM, según los nombres de tensores preservados en la abliteración (`attn.o_proj`, `linear_attn.out_proj`, `hc_*`, `ple`/NGRAM, estados DeltaNet). Es un MoE con 256 expertos enrutados, de los que solo se activa una fracción por token (3B activos sobre 35B nominales). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La modificación de este artefacto es una abliteración direccional aplicada con el motor Heretic (MPOA, modificador quirúrgico conservador del flujo residual) sobre los pesos BF16 nativos antes de la exportación a GGUF. El alcance quirúrgico se limita a `attn.o_proj` y `linear_attn.out_proj` (pico 2,07, suelo 1,07) y a `mlp.down_proj` (0,01–0,06); los 256 expertos enrutados, las hiperconexiones, los embeddings NGRAM, los estados SSM y los routers quedan intactos. Se aplicó normalización de filas y ortogonalización completa de la dirección. El resultado declarado es una reducción de rechazos del ~80 % con KL de 0,1515.

## Capacidades

- Generación de texto conversacional multi-turno (tag conversational en el repo).
- Procesamiento multimodal image-text-to-text (entrada de imágenes junto con texto).
- Razonamiento y matemáticas: capacidades heredadas del modelo base Qwen4, no cuantificadas en la información disponible.
- Generación de código: presumible por la familia Qwen, sin datos específicos en esta ficha.
- Tool calling / function calling: no disponible en la información proporcionada.
- Razonamiento multi-paso y agentes: no disponible en la información proporcionada.
- Multilingüismo: no disponible; el repo no declara lista de idiomas.
- Modo thinking: no disponible en la información proporcionada.
- Comportamiento sin rechazos: la abliteración reduce los rechazos prácticos en ~80 %, lo que habilita respuestas a peticiones que el modelo base rechazaría.

## Casos de uso

- Investigación sobre alineación y rechazos: el artefacto permite estudiar empíricamente cómo una intervención direccional sobre el flujo residual (abliteración) altera la tasa de rechazos con un coste medido de KL de 0,1515, sirviendo como referencia reproducible en estudios de seguridad y steerability.
- Evaluación comparativa de robustez: al mantener intactos routers, expertos y estados SSM, es útil para aislar el efecto de la modificación sobre `attn.o_proj` y `mlp.down_proj` frente al modelo base, en experimentos controlados de comportamiento.
- Despliegue local con llama.cpp: el formato GGUF permite ejecutar el modelo en llama.cpp y en runners compatibles, útil para prototipado en entornos sin infraestructura de servido propietaria.
- Generación de datos sintéticos sin filtros de rechazo: en pipelines de aumento de datos donde los rechazos del modelo base interrumpen la generación, esta variante reduce la fricción, siempre con revisión humana posterior.
- Base para cuantizaciones de menor huella: el artefacto se declara explícitamente como base para cuantización, y la familia VAL-APEX publica tiers MiniPlus (14,39 GiB), NanoPlus (11,58 GiB) y MicroPlus (9,94 GiB) que permiten desplegar en hardware más modesto.
- Experimentación multimodal: al conservar el pipeline image-text-to-text, puede emplearse en pruebas de descripción de imágenes y diálogo sobre imágenes en entornos de investigación.
- Referencia de reproducibilidad: el SHA256 y el recuento de tensores permiten verificar la integridad del artefacto en despliegues automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de la abliteración: tasa de no rechazo ~80 % (20,0 % de activaciones de palabras clave residuales frente al 75,0 % de la línea base), divergencia KL de 0,1515 y pico quirúrgico de 2,07 en `attn.o_proj` / `linear_attn.out_proj`.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~103,5 GiB solo de pesos, más overhead de contexto y caché KV; en la práctica se requiere un nodo multi-GPU.
- GPU recomendadas para BF16: 2× H100 80 GB, 2× A100 80 GB o 4× A100 40 GB; no cabe en una sola GPU de 80 GB.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 en BF16; para consumer se deben usar los tiers cuantizados de la familia VAL-APEX (MicroPlus 9,94 GiB, NanoPlus 11,58 GiB, MiniPlus 14,39 GiB).
- Opciones de despliegue: llama.cpp (formato nativo GGUF), runners compatibles con GGUF; el repo declara endpoints_compatible.
- Latencia y throughput: no disponibles en la información proporcionada.
- Almacenamiento: el repo ocupa 111,1 GB; el fichero GGUF son 111 092 612 416 bytes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-BF16-GGUF (este) | 55,5B reales / 3B activos | no disponible | image-text-to-text | Apache 2.0 | GGUF BF16 | Abliterado, ~80 % menos rechazos, KL 0,1515 |
| Qwen/Qwen4-35B-A3B (base) | 55,5B reales / 3B activos | no disponible | image-text-to-text | Apache 2.0 | safetensors | Sin modificar; línea base de rechazos 75 % |
| Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF | derivado del mismo base | no disponible | image-text-to-text | Apache 2.0 | GGUF cuantizado | 9,94 GiB, apto para hardware modesto |
| Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF | derivado del mismo base | no disponible | image-text-to-text | Apache 2.0 | GGUF cuantizado | 14,39 GiB, mayor fidelidad que MicroPlus |

No se dispone de datos de benchmarks que permitan comparar rendimiento cualitativo con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La abliteración elimina barreras de rechazo: el modelo responderá a peticiones que el base rechazaría, incluidas potencialmente solicitudes dañinas; no debe exponerse sin filtros externos en producción orientada al público.
- La divergencia KL de 0,1515 indica un cambio medible en la distribución de salida; puede degradar sutilmente la calidad en tareas sensibles aunque el autor declare que routers, expertos y SSM quedan intactos.
- Riesgo de alucinación: no cuantificado en la información disponible; es un riesgo inherente a los LLM y no se mitiga con la abliteración.
- Idiomas soportados no declarados en el repo; no se puede garantizar cobertura multilingüe.
- Longitud de contexto no disponible; planificar el despliegue sin asumir una ventana concreta.
- Licencia Apache 2.0 permite uso comercial, pero la modificación de comportamiento puede entrar en conflicto con políticas de uso aceptable de la organización que la despliegue; revisar términos del modelo base.
- El artefacto es BF16 de 111 GB: inviable en hardware de consumo sin cuantizar; los tiers VAL-APEX introducen pérdida adicional de precisión no cuantificada en esta ficha.
- "No tensor map attached": la model card indica que los mapas de tensores solo se publican con los tiers cuantizados, lo que dificulta la auditoría del artefacto BF16.
- El dato de 55,5B parámetros reales frente a la denominación "35B" exige verificar el dimensionado de memoria antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/Qwen4-35B-A3B-Abliterated-BF16-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fuente abliterada BF16: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF
- Tier MiniPlus V3 base: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Tier MiniPlus V3 abliterado: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Tier NanoPlus V3 base: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Tier NanoPlus V3 abliterado: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Tier MicroPlus V3 base: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF
- Tier MicroPlus V3 abliterado: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
