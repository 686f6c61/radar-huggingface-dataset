# abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw-SNAP-GGUF

## Resumen

Gemma-4-12B-it-FITQ2-3.5bpw-SNAP-GGUF es una distribucion cuantizada en formato GGUF, empaquetada por abliter8-ai, que deriva del checkpoint Gemma-4-12B-it-FITQ2-3.5bpw. El paquete exponen los pesos en cuatro shards GGUF pensados para su carga con builds de llama.cpp que incluyan soporte para la arquitectura gemma4. El modelo original pertenece a la familia Gemma 4 de 12B en variante instruct, y el sufijo "abliter8" sugiere una variante con el mecanismo de rechazo atenuado (abliteration), aunque la model card no lo detalla.

La relevancia de este checkpoint es practica: ofrece un empaquetado SNAP-GGUF de un modelo de ~12.913.983.536 parametros con pesos nativos que ocupan 12,796 GiB, incluyendo 338 tensores en F32 y 330 en Q8_0. Se trata de un export de texto Q8_0 orientado a entornos con memoria limitada, aunque el propio autor advierte de que las prestaciones en Snapdragon y el margen de memoria no se han medido.

No hay informacion publicada sobre la licencia, idiomas, pipeline ni resultados de benchmarks en la documentacion disponible. El repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de Gemma 4 de 12B; build de llama.cpp con soporte gemma4) |
| Parametros totales | 12.913.983.536 (segun metadatos del Hub) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (export de texto), con 338 tensores en F32 y 330 en Q8_0; el nombre indica una asignacion padre de 3,5 bpw en el checkpoint base |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF en 4 shards (SNAP-GGUF), con archivo SHA256SUMS para verificacion |

## Arquitectura y entrenamiento

No se han publicado datos sobre la arquitectura interna ni sobre el proceso de entrenamiento en la informacion disponible. El checkpoint se distribuye como cuantizacion Q8_0 de un export de texto derivado de Gemma-4-12B-it-FITQ2-3.5bpw, empaquetado en cuatro shards GGUF (incluyendo el archivo principal `Gemma-4-12B-it-SNAP-GGUF-00001-of-00004.gguf`). Los pesos nativos ocupan 12,796 GiB y el autor advierte de que la codificacion nativa puede alterar la calidad respecto al checkpoint padre.

El autor indica que las puntuaciones de perplejidad y KL del checkpoint padre aplican solo a ese checkpoint, no necesariamente a este empaquetado. La prueba de carga documentada se realizo con el loader de CPU de llama.cpp sobre x86-64: leyo todos los shards y devolvio el token 62 para la generacion greedy de "37 + 25". No consta informacion sobre datos de entrenamiento, tokens, composicion del dataset, RLHF/DPO ni innovaciones tecnicas concretas.

## Capacidades

- Generacion de texto conversacional en un modelo instruct de la familia Gemma 4.
- Formato y pipeline de chat, segun los tags `conversational` y `endpoints_compatible`.
- Carga mediante llama.cpp con soporte gemma4 y verificacion de integridad con `sha256sum -c SHA256SUMS`.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling o agentes: no documentadas en la informacion disponible.
- Capacidades multilingues: no documentadas (idiomas no disponibles).
- Modos especiales (thinking, vision, audio): no documentados.

## Casos de uso

- Inferencia local en x86-64 con llama.cpp: el paquete esta pensado para cargarse con un build de llama.cpp con soporte gemma4, verificando antes los shards con SHA256SUMS.
- Despliegue en entornos con GPU de consumo mediante offload parcial: el formato GGUF y la cuantizacion Q8_0 facilitan la ejecucion en hardware ajustado, aunque el tamano nativo de 12,796 GiB exige planificacion de memoria.
- Automatizacion conversacional de texto: el tag `conversational` y su origen instruct permiten integrarlo en flujos de chat de un solo turno o multiturno basicos.
- Pruebas de integracion en pipelines de CI/CD: la verificacion por SHA256SUMS y el uso de un unico formato en cuatro shards simplifican la distribucion reproducible de artefactos.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir el impacto de la codificacion Q8_0 frente al checkpoint FITQ2-3.5bpw original en tareas de generacion.
- Experimentacion en investigacion sobre modelos con rechazo atenuado: el prefijo `abliter8` sugiere una variante apta para estudiar el comportamiento del modelo en tareas de seguridad, aunque no hay documentacion especifica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento documentado es una comprobacion de generacion greedy en CPU sobre x86-64: el loader leyo los cuatro shards y devolvio 62 para "37 + 25". No hay mediciones de velocidad, memoria ni latencia en Snapdragon.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos nativos ocupan 12,796 GiB; hay que sumar buffers de runtime y cache KV (no cuantificados en la documentacion).
- GPU recomendadas: no disponibles en la informacion.
- GPU de consumo: no confirmado; con 12,796 GiB de pesos no cabe completo en GPUs de 12 GB sin offload parcial o cuantizacion adicional. Modelos con 16 GB o mas podrian alojarlo, pero no hay validacion publicada.
- Opciones de despliegue: llama.cpp con soporte gemma4 (unica ruta documentada). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que la velocidad en Snapdragon y el margen de memoria siguen sin medirse.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-12B-it-FITQ2-3.5bpw-SNAP-GGUF | 12.913.983.536 | No disponible | GGUF (Q8_0, 4 shards) | No disponible | Variante SNAP-GGUF del checkpoint FITQ2-3.5bpw |
| Gemma-4-12B-it-FITQ2-3.5bpw | No disponible | No disponible | No disponible | No disponible | Checkpoint padre citado en la model card |

No se dispone de datos de rendimiento, licencia ni contexto para establecer una comparativa con otras familias de modelos de 12B.

## Limitaciones y advertencias

- La model card advierte de que la codificacion nativa (mezcla de F32 y Q8_0) puede alterar la calidad; las metricas de perplejidad y KL del checkpoint padre no son extrapolables a este empaquetado.
- No hay resultados de benchmarks, mediciones de velocidad ni de consumo de memoria; el rendimiento real en produccion no esta validado.
- La licencia no esta indicada en la informacion disponible, lo que impide confirmar permisos de uso comercial.
- Los idiomas soportados no estan documentados.
- La longitud de contexto no esta documentada, por lo que no se recomienda planificar flujos de contexto largo sin validacion.
- Debe mantenerse la integridad de los cuatro shards y verificarlos con SHA256SUMS antes del despliegue.
- El prefijo `abliter8` sugiere un modelo con mecanismo de rechazo atenuado; conviene evaluar su comportamiento en dominios sensibles antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw-SNAP-GGUF
- Checkpoint base: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw
- No se han encontrado otros enlaces (papers, repositorios o demos) en la informacion disponible.
