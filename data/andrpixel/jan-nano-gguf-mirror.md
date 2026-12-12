# AndrPixel/Jan-nano-GGUF-mirror

## Resumen

Este repositorio es un espejo no oficial (mirror) del fichero `jan-nano-4b-Q4_K_M.gguf` publicado originalmente por Menlo en el repositorio `Menlo/Jan-nano-gguf`. No se trata de un modelo nuevo ni de un reentrenamiento: es una copia byte a byte del cuantizado Q4_K_M del modelo Jan-nano de 4B parametros, publicada por el usuario AndrPixel con fines de prueba de su aplicacion "Мой сервер с ИИ". El SHA-256 del fichero coincide con el del original en la revision `d6d76c0f231790347688a7047bbcad4871194d7e`, segun declara la model card.

El modelo subyacente, Jan-nano, es un modelo conversacional de aproximadamente 4.022 millones de parametros (4B) distribuido en formato GGUF y cuantizado a Q4_K_M, lo que reduce el peso del repositorio a unos 2,5 GB. La licencia declarada es Apache 2.0, heredada del repositorio original. La relevancia de este mirror es limitada: sirve como artefacto de replicacion y verificacion de integridad, no como fuente canonica del modelo.

Dado que la informacion disponible se limita a los metadatos del mirror y a la model card del mismo, numerosos datos tecnicos del modelo original (arquitectura exacta, composicion del dataset, idiomas, benchmarks) no estan documentados en esta ficha y se marcan como no disponibles. Para cualquier uso en produccion debe acudirse siempre al repositorio original de Menlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Jan-nano de Menlo; arquitectura no documentada en la informacion proporcionada) |
| Parametros totales | 4.022.468.096 (aprox. 4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado en este mirror) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`jan-nano-4b-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Jan-nano en la documentacion proporcionada. El mirror unicamente reproduce el fichero GGUF cuantizado en Q4_K_M, un esquema de cuantizacion por bloques de llama.cpp que mezcla precisiones (tipicamente Q4_K para la mayoria de tensores y Q6_K para algunos criticos), orientado a inferencia en CPU y GPU de gama media. No hay datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas del modelo original.

El unico dato verificable tecnicamente es la integridad del artefacto: la model card declara que el SHA-256 del fichero es `c345a1c0eda29e56c73c4c4c00035f28470e649cf4f551dea80a7baffe79a798`, identico al del fichero original en la revision indicada. Esto garantiza que el mirror no introduce modificaciones en los pesos.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` del repositorio y el pipeline de uso previsto (aplicacion de servidor de IA) apuntan a un uso como modelo de chat.
- Inferencia local via GGUF: compatible con runtimes de llama.cpp y derivados (Ollama, LM Studio, koboldcpp, etc.), lo que permite ejecucion en CPU y GPU consumer.
- Capacidades especificas de razonamiento, codigo, matematicas, tool calling, agentes o vision: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible; no se declaran idiomas en los metadatos del mirror.

## Casos de uso

- Pruebas de integridad y replicacion: el mirror permite verificar el SHA-256 del fichero original y reproducir despliegues en entornos aislados donde no se quiera depender del repositorio canonico.
- Despliegue local de un chatbot ligero: al ser un GGUF Q4_K_M de ~2,5 GB, puede cargarse en un servidor domestico o en un portatil para prototipos de asistente conversacional sin conexion.
- Evaluacion de runtimes de inferencia: util para comparar rendimiento entre llama.cpp, Ollama y otros motores sobre un mismo artefacto de 4B cuantizado.
- Entornos con conectividad restringida: al estar espejado, puede descargarse desde una infraestructura alternativa si el repositorio original no es accesible.
- Docencia y laboratorios: modelo de tamano manejable para practicas de cuantizacion, despliegue y medida de latencia en hardware consumer.
- Integracion en pipelines de CI que validen artefactos: el hash publicado permite incluir una comprobacion automatica de que el fichero descargado es el esperado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-3,5 GB con el fichero Q4_K_M (2,5 GB de pesos mas overhead de contexto y cache KV); el valor exacto depende de la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, etc.); en GPUs profesionales (A100, H100) el modelo queda sobredimensionado y solo tiene sentido en escenarios de multiplexacion.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada moderna con 6 GB o mas; tambien es viable en CPU pura con 8 GB de RAM o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa general, por lo que requeririan conversion a safetensors.
- Latencia y throughput: no disponibles; no se han publicado mediciones en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Jan-nano 4B (este mirror, Q4_K_M) | ~4B | no disponible | Apache 2.0 | GGUF | Mirror no oficial |
| Menlo/Jan-nano-gguf (original) | ~4B | no disponible | Apache 2.0 | GGUF | Repositorio oficial |
| Alternativas de ~4B cuantizadas (p. ej. familias Qwen, Llama, Phi) | ~3-4B | variable segun modelo | variable | GGUF | no disponible en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones del modelo original que permitan una comparacion cuantitativa rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Este repositorio no es una publicacion oficial: el autor del mirror no es el desarrollador del modelo ni el titular de los derechos; cualquier uso en produccion debe referenciar el repositorio original de Menlo.
- Solo se publica una unica cuantizacion (Q4_K_M); no hay versiones en otros tamanos ni pesos completos en safetensors en este mirror.
- No se documentan idiomas soportados, longitud de contexto ni capacidades especificas, lo que impide garantizar su idoneidad para tareas concretas.
- Riesgo de alucinacion y sesgos: inherente a los modelos de lenguaje; no hay informacion sobre el proceso de alineacion del modelo base que permita evaluar su magnitud.
- La licencia Apache 2.0 se hereda del original, pero conviene verificar el fichero `LICENSE` en la revision exacta del repositorio canonico antes de un uso comercial.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni de validacion independiente.
- La fecha de creacion indicada (2026-12-12) es posterior a la fecha actual y debe tratarse con cautela como posible error de metadatos.

## Enlaces

- Mirror en Hugging Face: https://huggingface.co/AndrPixel/Jan-nano-GGUF-mirror
- Repositorio original del modelo cuantizado: https://huggingface.co/Menlo/Jan-nano-gguf
- Revision referenciada del original: `d6d76c0f231790347688a7047bbcad4871194d7e`
