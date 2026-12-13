# Jeandl/Cathy-AMDEC-12B-v2

## Resumen

Cathy-AMDEC-12B-v2 es un modelo de lenguaje publicado en Hugging Face por el usuario Jeandl bajo licencia Apache 2.0. Por el nombre se deduce que se trata de un modelo de aproximadamente 12.000 millones de parametros y que la denominacion "v2" indica una segunda iteracion de una familia previa ("Cathy-AMDEC"). No obstante, la model card publicada no contiene ninguna descripcion tecnica: se reduce a la declaracion de licencia, sin informacion sobre arquitectura, datos de entrenamiento, idiomas o capacidades.

El repositorio presenta cero descargas y cero "likes" en el momento de la consulta, y fue creado y actualizado en la misma marca temporal (2026-12-13T08:15:57Z), lo que sugiere una publicacion sin mantenimiento posterior ni validacion por parte de la comunidad. No se dispone de pipeline declarado ni de etiquetas que indiquen la tarea (text-generation, conversational, etc.).

Dada la ausencia total de documentacion tecnica, esta ficha se limita a reflejar los metadatos disponibles y marca explicitamente como "no disponible" cualquier dato que no pueda verificarse. Cualquier evaluacion de sus capacidades reales requeriria descargar los pesos y ejecutar pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 12B (inferido del nombre; no confirmado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no se listan archivos en la informacion proporcionada) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo. La model card no especifica si se trata de un transformer denso, un modelo de mezcla de expertos (MoE), una arquitectura hibrida o cualquier otra variante. Tampoco se detalla el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF, DPO o ajuste supervisado, ni innovaciones tecnicas como atencion lineal, decodificacion especulativa o modos de razonamiento extendido.

El unico dato estructural inferible es el tamano de 12B que aparece en el identificador del repositorio, y que la version "v2" implica una revision respecto a una entrega anterior. Se desconoce si esa revision afecta a los datos de entrenamiento, al ajuste fino o a la configuracion de inferencia.

## Capacidades

- No se documenta ninguna capacidad especifica en la model card.
- Se desconoce si soporta generacion de texto general, razonamiento, codigo o matematicas.
- No hay informacion sobre soporte de tool calling o function calling.
- No hay informacion sobre uso en agentes o razonamiento multi-paso.
- No se declaran capacidades multilingues ni idiomas concretos.
- No se mencionan modos especiales (thinking mode, vision, audio, etiquetas think).

## Casos de uso

No es posible recomendar casos de uso concretos sin documentacion tecnica ni resultados de evaluacion. Los siguientes escenarios son planteamientos genericos condicionados a que las pruebas propias confirmen las capacidades del modelo:

- Experimentacion e investigacion: serviria como base para estudiar el comportamiento de un modelo de 12B sin documentar, comparando sus salidas con las de modelos de referencia de tamano similar bajo la misma licencia permisiva.
- Ajuste fino especifico de dominio: al estar bajo Apache 2.0, podria emplearse como punto de partida para fine-tuning supervisado en tareas acotadas, siempre que la calidad base del modelo se valide previamente.
- Generacion de texto asistida en prototipos: integrable en demos internas para redaccion o resumen, sujeto a una evaluacion manual de calidad y a la medicion de alucinaciones.
- Evaluacion comparativa de modelos: util como candidato adicional en pruebas de benchmark internas frente a modelos de 12B-13B conocidos.
- Destilacion o generacion de datos sinteticos: podria explorarse como generador de datos para entrenar modelos mas pequenos, condicionado a la calidad verificada de sus salidas.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su uso comercial, aunque la falta de documentacion obliga a auditorias propias antes de llevarlo a produccion.

En todos los casos, la ausencia de model card, de benchmarks y de validacion por la comunidad implica que cualquier uso en produccion requeriria una evaluacion exhaustiva previa por parte del equipo adoptante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo denso de 12B, en FP16 se requeririan aproximadamente 24 GB de VRAM solo para los pesos, mas el espacio para el KV cache; en cuantizacion de 8 bits, alrededor de 12-13 GB; en 4 bits, alrededor de 7-8 GB. Estas cifras son estimaciones genericas y no estan confirmadas para este modelo.
- GPU recomendadas: no disponibles. Para FP16 serian necesarias GPUs de clase A100 40 GB, H100 o similares, o bien varias consumer de gama alta.
- Cabe en GPU consumer: probablemente en RTX 3090/4090 (24 GB) con cuantizacion de 8 o 4 bits, si el formato de pesos lo permite; no confirmado.
- Opciones de despliegue: no disponibles. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, ni se listan formatos GGUF o safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No es posible establecer una comparativa fiable sin datos de arquitectura, contexto ni rendimiento del modelo. Como referencia de categoria, se listan modelos de tamano comparable, pero la comparacion con Cathy-AMDEC-12B-v2 queda pendiente de evaluacion propia:

| Modelo | Parametros | Contexto | Licencia | Documentacion |
|---|---|---|---|---|
| Cathy-AMDEC-12B-v2 | 12B (inferido) | no disponible | Apache 2.0 | Practicamente inexistente |
| Mistral-Nemo-Base-2407 | 12B | 128k | Apache 2.0 | Completa |
| Gemma 2 9B | 9B | 8k | Gemma license | Completa |
| Qwen2.5-14B | 14B | 128k | Apache 2.0 (mayoria de variantes) | Completa |

Los datos de los modelos de referencia corresponden a sus model cards publicas; no se dispone de resultados de Cathy-AMDEC-12B-v2 para comparar rendimiento.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no se documentan arquitectura, datos de entrenamiento, idiomas ni limitaciones conocidas.
- Riesgo elevado de alucinacion y comportamiento impredecible al no existir evaluaciones publicadas ni validacion por la comunidad.
- Cero descargas y cero interacciones: el modelo no ha sido probado de forma publica, por lo que no hay evidencia de calidad.
- Sesgos desconocidos: al no detallarse la composicion del dataset, no es posible anticipar sesgos de genero, idioma, cultura o dominio.
- Idiomas no declarados: se desconoce si el modelo funciona correctamente en castellano o en otros idiomas distintos del ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, pero el adoptante asume toda la responsabilidad sobre el comportamiento del modelo y sobre posibles reclamaciones derivadas de sus salidas.
- Fecha de publicacion futura en los metadatos (2026-12-13), lo que puede indicar un error de marcado o una publicacion programada; conviene verificar la integridad del repositorio antes de descargar pesos.
- Antes de cualquier uso en produccion seria imprescindible auditar los pesos, verificar su procedencia y ejecutar una bateria propia de evaluaciones de calidad, seguridad y sesgo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jeandl/Cathy-AMDEC-12B-v2
- No se han encontrado papers, blogs, repositorios de codigo ni demos asociados en la informacion disponible.
