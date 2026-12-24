# much1na/ultrabert-h1024-6L-pruned

## Resumen

`much1na/ultrabert-h1024-6L-pruned` es un derivado podado de `dmis-lab/UltraBERT-380M`, un modelo encoder tipo BERT orientado a tareas de `fill-mask` y comprension de lenguaje en ingles. El autor ha reducido la profundidad de la red de 24 a 6 capas, conservando las capas [3, 7, 11, 15, 19, 23], lo que reduce el encoder a 132 millones de parametros frente a los 380 millones nominales del modelo original.

El resultado es un checkpoint ligero (184,5 millones de parametros totales segun los metadatos del Hub, repositorio de 0,7 GB) distribuido en `safetensors` con codigo personalizado (`custom_code`) y licencia Apache 2.0. La propuesta es util para entornos con recursos limitados que necesiten una alternativa mas rapida y pequena para representaciones contextuales o prediccion de tokens enmascarados.

La relevancia de este modelo es acotada: se trata de un experimento de podado estructural sin reentrenamiento posterior ("Not retrained after pruning"), lo que implica degradacion de calidad frente al modelo base y lo posiciona como una pieza de investigacion o prototipado, no como un sustituto de produccion del UltraBERT original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (UltraBERT), podado de 24 a 6 capas |
| Parametros totales | 184.562.688 (metadatos del Hub); el autor indica 132M en el encoder |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card no lo especifica) |
| Tipos de cuantizacion | no disponible (pesos en `safetensors`, sin GGUF publicado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` |
| Modelo base | `dmis-lab/UltraBERT-380M` |
| Capas conservadas | [3, 7, 11, 15, 19, 23] |
| Tarea (`pipeline_tag`) | `fill-mask` |

## Arquitectura y entrenamiento

El modelo es un encoder transformer derivado de UltraBERT-380M mediante podado de capas (*layer pruning*): se eliminan 18 de las 24 capas del encoder original y se mantienen las capas 3, 7, 11, 15, 19 y 23. Segun la model card, el encoder resultante tiene 132 millones de parametros y no se ha reentrenado ni destilado tras el podado, por lo que los pesos conservados son los del checkpoint base sin ajuste para compensar la perdida de profundidad.

No se dispone de informacion sobre el corpus de entrenamiento del modelo base en los datos proporcionados: ni numero de tokens, ni composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detalla ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.). La innovacion de este checkpoint es unicamente la seleccion de capas, que prioriza un tamano reducido sobre la fidelidad al modelo original.

## Capacidades

- Prediccion de tokens enmascarados (`fill-mask`) en ingles.
- Representaciones contextuales de secuencias de texto, aprovechables para clasificacion, extraccion de caracteristicas o similitud semantica.
- Comprension lectora y tareas de lenguaje natural propias de un encoder BERT-like.
- Inferencia en CPU con coste reducido gracias al recorte de profundidad.
- Soporte de `custom_code` en `transformers` (requiere `trust_remote_code=True`).
- No dispone de generacion autoregresiva, tool calling, capacidades de agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Prototipado rapido de pipelines de `fill-mask` en entornos de desarrollo con pocos recursos, usando el modelo como banco de pruebas antes de pasar al UltraBERT-380M completo.
- Clasificacion de texto en ingles mediante extraccion de embeddings del encoder podado, apropiada para tareas internas donde la latencia y la huella de memoria pesan mas que la precision maxima.
- Busqueda semantica y recuperacion de documentos en ingles a pequena escala, aprovechando que el modelo cabe en una GPU de consumo y puede desplegarse en CPU.
- Experimentos academicos de investigacion sobre podado de encoders, comparando el rendimiento del checkpoint sin reentrenamiento frente al modelo base.
- Deteccion de texto mal formado o tareas auxiliares de preprocesado linguistico en ingles (correccion de tokens, completado de plantillas) en pipelines de bajo presupuesto.
- Servicio de completado de plantillas en herramientas de edicion o juego en ingles, donde el coste por peticion debe ser minimo.
- Evaluacion de robustez de codigo personalizado (`custom_code`) en `transformers`, ya que el modelo sirve para probar la carga con `trust_remote_code=True` antes de integrar otros checkpoints similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta metricas de MMLU, GLUE, SQuAD ni de la tarea `fill-mask`, ni compara el checkpoint podado con el modelo base. Tampoco se han encontrado datos de latencia o throughput en los metadatos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,7-0,8 GB (184,5 millones de parametros a 4 bytes); en FP16/BF16 alrededor de 0,4 GB, mas las activaciones segun la longitud de secuencia.
- Cabe sin problemas en GPUs de consumo como la RTX 3060, RTX 4060 o RTX 4090, y en la mayoria de GPUs integradas o CPU con los requisitos de memoria adecuados.
- Opciones de despliegue compatibles: `transformers` con `trust_remote_code=True` (imprescindible por el `custom_code`), `text-embeddings-inference` para embeddings, y `optimum`/ONNX si se exporta manualmente. No se proporcionan pesos GGUF ni scripts para `llama.cpp` u Ollama.
- Latencia y throughput: no disponibles en los datos proporcionados. A efectos practicos, un encoder de 6 capas con 132M de parametros en el encoder sera sensiblemente mas rapido que el UltraBERT-380M original, pero no hay mediciones publicadas del checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `much1na/ultrabert-h1024-6L-pruned` | 184,5M totales (132M encoder, 6 capas) | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| `dmis-lab/UltraBERT-380M` | 380M (24 capas) | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face (modelo base) |
| BERT-base (`bert-base-uncased`) | 110M (12 capas) | 512 tokens estandar | referencias publicadas de GLUE/SQuAD ampliamente conocidas | Apache 2.0 | amplia disponibilidad, ecosistema maduro |
| DistilBERT (variante base) | 66M (6 capas) | 512 tokens estandar | publicacion original con metricas GLUE | Apache 2.0 | muy extendido, soporte en multiples frameworks |

La comparativa directa con UltraBERT-380M es la mas relevante: mismo encoder y mismo autor base, pero con un 65 % menos de capas y sin ajuste posterior. Frente a BERT-base, el checkpoint podado comparte tamano aproximado de encoder (132M frente a 110M) y profundidad de 6 capas, pero no cuenta con un ecosistema de fine-tuning tan consolidado ni con benchmarks publicados. DistilBERT ofrece un compromiso similar en profundidad con la ventaja de un proceso de destilacion documentado que este checkpoint no incluye.

## Limitaciones y advertencias

- El modelo no se ha reentrenado tras el podado, por lo que la calidad de sus representaciones sera inferior a la del UltraBERT-380M original; la magnitud de la degradacion no esta medida.
- Solo soporta ingles; el uso con otros idiomas (incluido castellano) no esta garantizado.
- La tarea soportada es `fill-mask`; no es un modelo generativo y no debe usarse con APIs de generacion de `transformers`.
- Requiere `trust_remote_code=True` por el uso de `custom_code`, lo que implica ejecutar codigo del autor; conviene revisar los ficheros Python del repositorio antes de usarlo.
- No hay cuantizaciones publicadas (`GGUF`, `AWQ`, `GPTQ`), lo que limita el despliegue optimizado y la compatibilidad con herramientas de servidor.
- El checkpoint tiene 0 descargas y 0 likes en el Hub, sin senales de mantenimiento ni soporte comunitario.
- Riesgo de alucinacion no aplicable a un modelo de `fill-mask`, pero si existe el riesgo de predicciones erroneas en tareas de completado o extraccion; no hay validacion publicada para produccion.
- Aunque la licencia Apache 2.0 permite uso comercial, la falta de evaluacion del modelo y el requisito de codigo personalizado introducen riesgos operativos y de mantenimiento.
- No se especifica la longitud de contexto maxima; no asumir valores superiores a los de UltraBERT-380M sin verificarlo en la configuracion del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/much1na/ultrabert-h1024-6L-pruned
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
- Repositorio de calculo de referencias de Ultrabet (no disponible en la informacion proporcionada; solo se conoce la URL del modelo base).
