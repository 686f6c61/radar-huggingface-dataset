# mradermacher/drifter-GGUF

## Resumen

`mradermacher/drifter-GGUF` es la version cuantizada en formato GGUF del modelo base `superbird-labs/drifter`, publicada por el usuario mradermacher. El modelo original cuenta con aproximadamente 772,8 millones de parametros y esta orientado a tareas conversacionales en ingles. Esta ficha se centra en la distribucion GGUF, que facilita la ejecucion en hardware de consumo mediante llama.cpp y derivados.

La relevancia de esta publicacion radica en que ofrece un abanico amplio de cuantizaciones (desde Q2_K hasta f16, pasando por IQ4_XS y Q8_0) junto con ficheros `mmproj` para un componente multimodal, lo que permite desplegar el modelo en equipos con recursos muy limitados. Se trata de una contribucion de cuantizacion estatica, sin versiones ponderadas o imatrix disponibles en el momento de la publicacion.

Dado que la model card del repositorio GGUF no detalla arquitectura, datos de entrenamiento ni licencia, buena parte de los apartados tecnicos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 772.845.888 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (derivado de transformers) |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura del modelo base `superbird-labs/drifter`. Los metadatos del Hub indican que el modelo original esta en formato transformers y que la cuantizacion se ha realizado con `convert_type: hf` y `quantize_version: 2`, con `output_tensor_quantised: 1`. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La presencia de ficheros `mmproj` (multi-modal supplement) sugiere que el modelo base incorpora algun componente multimodal, aunque la model card no describe su naturaleza ni su funcionamiento. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, segun los tags `conversational` y el campo `language: en`.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Posible soporte multimodal, inferido de la existencia de ficheros `mmproj-Q8_0` y `mmproj-f16` en el repositorio, aunque no se detalla que modalidad cubre.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento (etiquetas think).
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Prototipado local de chatbots en ingles: al ser un modelo de ~773 M de parametros con cuantizaciones desde 0,5 GB, permite levantar un asistente conversacional en un portatil sin GPU dedicada mediante llama.cpp u Ollama.
- Evaluacion de modelos pequenos en pipelines de investigacion: util para comparar el impacto de distintas cuantizaciones (Q2_K frente a Q8_0) sobre la calidad de las respuestas en tareas conversacionales.
- Integracion en aplicaciones de escritorio con recursos limitados: el tamano reducido de las cuantizaciones Q4_K_M (0,6 GB) facilita empaquetar el modelo dentro de herramientas de escritorio que requieran inferencia offline.
- Pruebas de concepto con componente multimodal: los ficheros `mmproj` permiten experimentar con entrada multimodal en entornos donde no se dispone de GPU de gran capacidad, aunque la modalidad concreta no esta documentada.
- Servicio de generacion de texto de baja latencia en CPU: con cuantizaciones Q4_K_S o Q4_K_M marcadas como "fast, recommended", el modelo es adecuado para tareas de generacion breve en entornos sin acelerador.
- Base para fine-tuning o destilacion: al estar disponible en formato GGUF y derivar de un modelo transformers, puede servir como referencia para experimentos de ajuste en dominios concretos en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (Q2_K) y 1,7 GB (f16) solo para los pesos; hay que sumar la memoria del contexto y, en su caso, el fichero `mmproj` (0,2-0,3 GB).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM puede ejecutar las cuantizaciones Q4_K_M o Q8_0; para f16 se recomienda al menos 3-4 GB. No se requieren A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1650, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los tags `endpoints_compatible` sugieren compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/drifter-GGUF | 772,8 M | no disponible | no disponible | GGUF | Cuantizaciones multiples, posible multimodal |
| superbird-labs/drifter | 772,8 M | no disponible | no disponible | transformers | Modelo base original |
| Alternativas de ~700 M-1 B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado ni documentado.
- La licencia no esta especificada en la model card, por lo que no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo base `superbird-labs/drifter` antes de usarlo en produccion.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad ni de riesgo de alucinacion.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; la propia model card marca Q3_K_M como "lower quality".
- No hay cuantizaciones ponderadas o imatrix disponibles en el momento de la publicacion, lo que puede limitar la calidad respecto a versiones futuras.
- La arquitectura, el contexto maximo y los datos de entrenamiento son desconocidos, lo que dificulta evaluar su idoneidad para tareas de razonamiento complejo o contextos largos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/drifter-GGUF
- Modelo base: https://huggingface.co/superbird-labs/drifter
- Pagina de descargas del autor: https://hf.tst.eu/model#drifter-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
