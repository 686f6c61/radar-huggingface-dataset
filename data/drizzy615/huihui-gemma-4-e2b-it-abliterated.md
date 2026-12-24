# Drizzy615/Huihui-gemma-4-E2B-it-abliterated

## Resumen

Huihui-gemma-4-E2B-it-abliterated es una variante "abliterated" (sin mecanismos de rechazo) del modelo multimodal google/gemma-4-E2B-it, publicada por el usuario Drizzy615 en Hugging Face y atribuida en la model card al proyecto huihui-ai. El modelo base es un Gemma 4 de la familia E2B (etiqueta "E2B" en el nombre, sin datos oficiales de arquitectura en la informacion disponible), con pipeline any-to-any, lo que indica capacidad de entrada y salida multimodal (texto e imagen).

La modificacion consiste en una ablacion de las direcciones de rechazo mediante la tecnica "remove-refusals-with-transformers", una implementacion sin TransformerLens que elimina la tendencia del modelo a negarse a responder. Segun la model card, tanto el modo con razonamiento (thinking) como el modo sin razonamiento han sido abliterados, aunque las primeras 10 capas se han dejado intactas, lo que puede provocar rechazos residuales.

Su relevancia es acotada: se trata de un experimento de investigacion con 0 descargas y 0 likes en el momento de la consulta, pensado para entornos controlados y no para produccion ni aplicaciones comerciales de cara al publico, segun las propias advertencias del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, pipeline any-to-any); detalles de capas y atencion no disponibles |
| Parametros totales | 5.123.178.051 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; existe version Ollama (huihui_ai/gemma-4-abliterated:e2b) con cuantizacion no especificada |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (libreria transformers); repo de 10,3 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base google/gemma-4-E2B-it, un modelo multimodal de la familia Gemma 4 con pipeline any-to-any, es decir, capaz de procesar y generar contenido en mas de una modalidad (texto e imagen segun las etiquetas image-text-to-text). No se dispone de informacion sobre el numero de capas, el mecanismo de atencion, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo etapas de RLHF o DPO en el modelo base.

La innovacion tecnica de esta variante es la ablacion de rechazos: se identifican y eliminan las direcciones en el espacio de activaciones asociadas a respuestas de negativa, mediante el metodo remove-refusals-with-transformers, que no requiere TransformerLens. La model card indica que se han abliterado tanto el modo thinking como el modo no-thinking, y que las 10 primeras capas no se han modificado, lo que puede dejar rechazos residuales. No se documenta ningun reentrenamiento adicional ni ajuste fino posterior a la ablacion.

## Capacidades

- Generacion de texto y conversacion multi-turno en el modelo base; capacidades concretas de razonamiento y matematicas no documentadas.
- Procesamiento multimodal de imagen y texto (pipeline any-to-any, etiqueta image-text-to-text).
- Modo con razonamiento (thinking) y modo sin razonamiento, ambos segun la model card abliterados.
- Reduccion significativa de rechazos: el modelo tiende a responder a peticiones que el base rechazaria, con rechazos residuales posibles por las 10 primeras capas intactas.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados en el Hub).

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve para estudiar como la ablacion de direcciones de rechazo afecta al comportamiento del modelo, comparando respuestas con y sin ablacion en las mismas peticiones y midiendo la tasa de rechazo residual atribuible a las 10 primeras capas.
- Evaluacion de tecnicas de red-teaming: al eliminar los filtros de rechazo, permite generar conjuntos de respuestas no censuradas para analizar sesgos, toxicidad y riesgos de contenido sensible en un entorno controlado.
- Pruebas de robustez de pipelines de moderacion: se puede usar como generador adversarial para validar que los clasificadores de contenido de una aplicacion detectan salidas inapropiadas antes de llegar al usuario.
- Experimentos academicos de interpretabilidad: la comparacion entre el base y la variante abliterada permite localizar que capas y direcciones de activacion codifican el comportamiento de rechazo, dado que las 10 primeras capas se mantienen intactas.
- Prototipado de asistentes multimodales en sandbox: gracias al pipeline any-to-any, permite probar flujos de imagen-texto en entornos de desarrollo aislados, sin exposicion a usuarios finales.
- Despliegue local con Ollama para pruebas: la model card ofrece la etiqueta huihui_ai/gemma-4-abliterated:e2b, lo que facilita ejecutar el modelo en una maquina de desarrollo para experimentos reproducibles sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5.123 millones de parametros, en FP16/BF16 se necesitan aproximadamente 10-11 GB solo para pesos, mas overhead de contexto y activaciones; en cuantizacion 8 bits, unos 5-6 GB; en 4 bits, unos 3-4 GB. Estimaciones calculadas a partir del numero de parametros, no publicadas por el autor.
- GPU recomendadas: A100, H100 o L40S para inferencia en precision completa y lotes grandes; RTX 4090 (24 GB) o RTX 3090 para FP16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas de 8-12 GB con cuantizacion 8 o 4 bits; en 24 GB cabe en FP16.
- Opciones de despliegue: transformers (libreria declarada), Ollama (etiqueta huihui_ai/gemma-4-abliterated:e2b con version reciente de Ollama), y cualquier runtime compatible con safetensors; vLLM, llama.cpp o TGI no estan documentados para esta variante.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-gemma-4-E2B-it-abliterated (este) | 5.123 M | no disponible | Si (any-to-any) | apache-2.0 | Hugging Face (0 descargas), Ollama |
| google/gemma-4-E2B-it (base) | no disponible en la informacion | no disponible | Si | Gemma 4 (apache-2.0 segun metadatos) | Hugging Face oficial de Google |
| huihui_ai/gemma-4-abliterated:e2b (Ollama) | mismo modelo empaquetado | no disponible | Si | apache-2.0 | Ollama |

No se dispone de datos de benchmarks ni de otros modelos abliterados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Filtrado de seguridad muy reducido: el modelo puede generar contenido sensible, controvertido o inapropiado; el propio autor recomienda revision manual de las salidas.
- No apto para todos los publicos: salidas potencialmente inapropiadas en entornos publicos, para menores o en aplicaciones que requieran alta seguridad.
- Rechazos residuales: las 10 primeras capas no se abliteraron, por lo que algunas peticiones pueden seguir siendo rechazadas.
- Uso recomendado solo en investigacion, pruebas o entornos controlados; el autor desaconseja su uso directo en produccion o en aplicaciones comerciales de cara al publico.
- Responsabilidad legal y etica del usuario: el contenido generado puede conllevar riesgos legales o eticos y huihui.ai declara no asumir responsabilidad por las consecuencias.
- Sin garantias de seguridad por defecto: el modelo no ha pasado optimizacion de seguridad rigurosa.
- Riesgo de alucinacion y sesgos: no documentados para esta variante; al ser una modificacion del base, hereda los del modelo original, que no se detallan en la informacion disponible.
- Contexto, idiomas y cuantizaciones no documentados, lo que limita la planificacion de despliegues en produccion.
- Repositorio con 0 descargas y 0 likes y creado en 2026-12-24: sin validacion de la comunidad ni mantenimiento demostrado.

## Enlaces

- Hugging Face: https://huggingface.co/Drizzy615/Huihui-gemma-4-E2B-it-abliterated
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio de la tecnica de ablacion: https://github.com/Sumandora/remove-refusals-with-transformers
- Version Ollama: https://ollama.com/huihui_ai/gemma-4-abliterated:e2b
- Ollama (releases): https://github.com/ollama/ollama/releases/
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Ko-fi del autor: https://ko-fi.com/huihuiai
