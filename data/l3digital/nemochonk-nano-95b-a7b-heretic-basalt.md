# L3Digital/NemoChonk-Nano-95B-A7B-Heretic-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-Heretic-Basalt es un empaquetado en formato nativo MXFP4 para el motor de inferencia Basalt del modelo NemoChonk-Nano-95B-A7B-Heretic, una edicion "uncensored" (con ablacion de rechazos) de Mistral 5 Nano Preview de Mistral AI. El modelo original tiene 95.000 millones de parametros totales con aproximadamente 7.000 millones activos por token (arquitectura MoE), soporta entrada de texto e imagen y una ventana de contexto de 1.048.576 tokens.

El pack lo publica L3Digital como conversion independiente, sin respaldo de Mistral AI ni del autor del modelo base (synthetic0x). Contiene el modelo completo en un unico archivo de 59.214.119.852 bytes (55,15 GiB), incluyendo la torre de vision Pixtral y el drafter MTP de Mistral para decodificacion especulativa. Requiere Basalt 0.9.0 o superior, la primera version que ejecuta Mistral 5 Nano.

Su relevancia radica en que ofrece una alternativa de despliegue compacta y de un solo archivo para un modelo MoE multimodal de gran contexto, con expertos enrutados almacenados en MXFP4 sin modificar respecto al checkpoint de Mistral, y con verificacion byte a byte documentada por el autor del pack.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa, mezclador DeltaProduct, torre de vision Pixtral y drafter MTP |
| Parametros totales | 95B (95.000 millones) |
| Parametros activos | ~7B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (159 tensores), BF16 (253 tensores), F32 (636 tensores) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta "other") |
| Formato de pesos | Basalt pack format version 2 (.basalt, 8 secciones, un unico archivo) |
| Tamano del archivo | 59.214.119.852 bytes (55,15 GiB) |
| SHA-256 | 0db48769d2a3e3c9fe044bca52d565d01890fab4025a6038349cfd82ca057409 |
| Motor requerido | Basalt 0.9.0 o superior |
| Modelo base | synthetic0x/NemoChonk-Nano-95B-A7B-Heretic |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura combina 28 capas MoE mas un bloque MTP, con 512 expertos por capa (14.848 expertos en total, 3.342.336 bytes cada uno, 49.627.004.928 bytes en conjunto). Ademas de los expertos enrutados, el modelo incluye atencion dispersa con indexador, expertos compartidos, MLPs densos, proyecciones del mezclador DeltaProduct, proyeccion de entrada MTP, torre de vision Pixtral con merger y adapter, y cabeza de salida. El modelo razona siempre antes de responder.

El pack conserva los expertos enrutados exactamente como los publico Mistral (bits MXFP4 sin repackear). Los 1.048 tensores no-expertos se almacenan asi: 159 en MXFP8 (94 redondeados una vez desde BF16 bajo las escalas del checkpoint, 65 bajo la menor escala potencia de dos por cada 32 valores), 253 en BF16 tal cual y 636 en F32 (normas, convoluciones cortas, terminos de decaimiento, logits del flujo residual y sesgos de router). La edicion Heretic de synthetic0x modifica 73 de los 60.861 tensores del modelo base (53 proyecciones de escritura mas 20 escalas MXFP8 recalculadas), sin tocar ningun experto enrutado. El drafter MTP es el original de Mistral: 2.033 de sus 2.081 tensores son byte-identicos a la release oficial y los 48 restantes coinciden en hash.

No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO. La ablacion de rechazos (refusal ablation) es la tecnica que da lugar a la variante Heretic.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento previo obligatorio antes de cada respuesta.
- Comprension de imagenes (pipeline image-text-to-text) mediante torre de vision Pixtral.
- Procesamiento de contexto extremadamente largo: hasta 1.048.576 tokens.
- Eficiencia MoE: solo ~7B de parametros activos por token sobre 95B totales.
- Decodificacion especulativa nativa mediante el drafter MTP incluido en el pack.
- Comportamiento sin rechazos (uncensored/abliterated) por la edicion Heretic.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no especificados).

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar libros tecnicos, informes o contratos de hasta 1 millon de tokens junto con figuras y diagramas, gracias a la ventana de 1.048.576 tokens y la torre de vision Pixtral.
- Investigacion sobre seguridad y alineacion: al ser una variante con ablacion de rechazos, sirve para estudiar el comportamiento de modelos sin filtros de negativa en entornos controlados de laboratorio.
- Despliegue en un solo archivo con Basalt: el pack unico de 55,15 GiB simplifica la distribucion y el arranque del modelo en infraestructura propia, sin archivos separados de drafter o proyector.
- Generacion asistida con decodificacion especulativa: el drafter MTP integrado permite acelerar la generacion en el motor Basalt, util en aplicaciones interactivas de baja latencia.
- Procesamiento multimodal por lotes: clasificacion, extraccion de informacion y resumen de imagenes y texto combinados en pipelines offline donde el coste por token importa mas que la latencia.
- Experimentacion con arquitecturas MoE de gran escala: el pack permite a investigadores evaluar un MoE de 95B/7B activos con atencion dispersa y mezclador DeltaProduct en hardware de una sola GPU de gama alta o varias consumer, segun cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las pruebas de este pack siguen en ejecucion y que la seccion de benchmarks se completara a medida que terminen.

## Requisitos de hardware

- VRAM estimada para inferencia: el pack ocupa 55,15 GiB en disco; en memoria necesita al menos ~56-60 GiB para cargar los pesos completos, mas overhead de KV cache (que crece con el contexto, hasta 1M de tokens).
- GPU recomendadas: no disponible de forma explicita; por tamano, encaja en A100 80GB, H100 80GB o H200, y en configuraciones multi-GPU consumer.
- Cabe en consumer GPU: no en una sola GPU consumer de 24 GB por el tamano del pack; seria necesario repartir entre varias GPUs (por ejemplo, 3x RTX 4090 de 24 GB) o usar variantes mas cuantizadas no disponibles en esta informacion.
- Opciones de despliegue: exclusivamente Basalt 0.9.0 o superior (formato .basalt version 2). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La decodificacion especulativa via drafter MTP deberia mejorar el throughput, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Heretic-Basalt (este) | 95B | ~7B | 1.048.576 | mistral-5-ecosystem-open-weight-license | Pack Basalt MXFP4, 55,15 GiB |
| synthetic0x/NemoChonk-Nano-95B-A7B-Heretic | 95B | ~7B | 1.048.576 | no disponible | Safetensors consolidado |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B | ~7B | 1.048.576 | no disponible | Release oficial de Mistral |
| jesdga/Mistral-5-Nano-Basalt | 95B | ~7B | 1.048.576 | no disponible | Pack Basalt del modelo stock |

Los tres primeros comparten arquitectura y tamano; las diferencias son el formato (pack Basalt frente a safetensors) y la edicion Heretic (ablacion de rechazos). El pack de jesdga corresponde al modelo stock sin la edicion Heretic. No hay datos de benchmarks comparativos disponibles.

## Limitaciones y advertencias

- La edicion Heretic elimina los rechazos del modelo; puede generar contenido inapropiado o danino y no es adecuada para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no hay evaluaciones publicadas para esta variante; el modo de razonamiento previo no elimina el riesgo.
- Idiomas soportados no documentados; no se puede asumir un rendimiento multilingue concreto.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones que deben revisarse antes de uso comercial; la model card la etiqueta como "other".
- Conversion independiente no respaldada por Mistral AI ni por synthetic0x; no hay garantia de soporte oficial.
- Dependencia estricta de Basalt 0.9.0 o superior; no hay ruta de despliegue documentada en otros motores.
- El contexto de 1M tokens implica un consumo de KV cache muy elevado que puede limitar el contexto efectivo en hardware con poca VRAM.
- La edicion Heretic modifica 73 tensores; aunque el autor del pack verifico la integridad byte a byte, el comportamiento de la variante ablacionada puede diferir del modelo base en tareas sensibles.
- No hay benchmarks publicados, por lo que no se puede validar el rendimiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/L3Digital/NemoChonk-Nano-95B-A7B-Heretic-Basalt
- Modelo base (Heretic): https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Modelo stock de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Pack Basalt del modelo stock: https://huggingface.co/jesdga/Mistral-5-Nano-Basalt
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentacion del layout del pack: https://github.com/jesdga95/basalt/blob/v0.9.0/docs/model-file/mistral5.md
- Documentacion de precision: https://github.com/jesdga95/basalt/blob/v0.9.0/docs/precision/mistral5.md
