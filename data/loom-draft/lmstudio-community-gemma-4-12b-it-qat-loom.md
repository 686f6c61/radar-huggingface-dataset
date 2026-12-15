# loom-draft/lmstudio-community-gemma-4-12B-it-QAT-loom

## Resumen

`loom-draft/lmstudio-community-gemma-4-12B-it-QAT-loom` es un paquete de runtime para AMD Loom generado a partir del checkpoint GGUF `lmstudio-community/gemma-4-12B-it-QAT-GGUF` (concretamente el fichero `gemma-4-12B-it-QAT-Q4_0.gguf`), que a su vez deriva del modelo Gemma 4 12B instruct con cuantizacion consciente de cuantizacion (QAT). El paquete lo publica el usuario `loom-draft` y contiene programas `.loom` y un `model.json` generados con la herramienta `loom-port` (commit `40c6eb6cf9`), sin intervencion de un LLM en el bucle de generacion.

El objetivo del paquete no es ofrecer un modelo nuevo, sino un formato de despliegue alternativo para hardware AMD (en concreto Strix Halo, gfx1151) que sirve el mismo checkpoint GGUF a traves de `loom-serve` con una API compatible con OpenAI (`/v1/chat/completions`). Es relevante ahora porque el ecosistema Loom esta en fase de borrador: los programas se compilan contra una revision concreta de ROCm/hrx-system (`4804a0259e`) y no son servibles todavia con la version publicada de hrx-loom 0.3.0 ni con Lemonade sin recompilar.

El repositorio tiene 0 descargas, 0 likes y un tamano de 0.0 GB en el momento de la consulta, y la propia model card advierte de que las mediciones de rendimiento y las puertas de correccion para Strix Halo aun no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete solo describe el runtime Loom; el modelo base es Gemma 4 12B) |
| Parametros totales | 12B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_0 (checkpoint GGUF de origen); el paquete Loom se describe como "q4_0-unquantized" en el identificador de modelo |
| Idiomas soportados | no disponible |
| Licencia | MIT (segun metadatos del repo y model card) |
| Formato de pesos | GGUF en el modelo base; paquete Loom con `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `model.json`, `info.json` y `REPORT.md` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo Gemma 4 12B (tipo de transformer, atencion, datos de entrenamiento, tokens vistos, uso de RLHF/DPO, etc.). Lo unico que se indica es que el checkpoint de origen es `gemma-4-12B-it-QAT-GGUF`, es decir, una variante instruct con cuantizacion consciente de cuantizacion (QAT) en formato Q4_0, y que el paquete Loom se genera a partir de ese GGUF sin modificarlo.

La innovacion tecnica del paquete es el propio pipeline de generacion: `loom-port` traduce el checkpoint GGUF a programas `.loom` y un fichero `weights.loom` que `loom-serve` ejecuta sobre ROCm/hrx-system, con opciones de runtime como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). La model card indica que el paquete se compilo contra ROCm/hrx-system `4804a0259e` con backports de runtime de loom-port, y que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia sin recompilar `loom-serve` desde el mismo commit de loom-port.

## Capacidades

- Generacion de texto y conversacion mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia: 1 peticion simultanea.
- Tool calling: estado "not determined" en la model card (no confirmado).
- Razonamiento / modo thinking: estado "not determined" (no confirmado).
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no soportada por Loom, aunque el modelo upstream si la tiene.
- Muestreo (temperature, top_k, seed, etc.): estado "not determined".
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servir Gemma 4 12B en hardware AMD Strix Halo (gfx1151) mediante `loom-serve`: el paquete esta pensado para ejecutar el checkpoint Q4_0 en Ryzen AI Max+ 395 con ROCm, ofreciendo una alternativa a llama.cpp en ese hardware concreto.
- Integracion con Lemonade: la model card documenta `lemonade pull loom-draft/lmstudio-community-gemma-4-12B-it-QAT-loom` como via de despliegue, una vez que la version de hrx-loom incluya la revision necesaria.
- Chat local con contexto largo: con 40.960 tokens por peticion y 4.096 de salida maxima, el modelo puede atender conversaciones multi-turno o analisis de documentos extensos en local, siempre que el runtime Loom este correctamente compilado.
- Evaluacion comparativa de runtimes: el paquete incluye `REPORT.md` y `info.json` con el procedimiento de medicion y las puertas de correccion (kernel_tests, golden, compare, kl, vision, consistency, spec, agent, agent_think_off, sampling, logits, decision), lo que lo hace util para comparar Loom frente a llama.cpp sobre el mismo GGUF.
- Pruebas de pipelines de generacion de codigo: el modelo base es instruct y el paquete expone una API OpenAI; los desarrolladores pueden conectar clientes existentes (por ejemplo, SDK de OpenAI) apuntando a `http://127.0.0.1:8080/v1/chat/completions`.
- Prototipado de agentes multi-turno: aunque el estado de tool calling y thinking es "not determined", las puertas `agent` y `agent_think_off` existen en el esquema de verificacion, por lo que el paquete esta preparado para validar bucles de tool calling cuando se midan.
- Investigacion de portabilidad de formatos: util para quienes estudian la traduccion de GGUF a programas `.loom` y quieren reproducir el pipeline de `loom-port` con un modelo de 12B cuantizado en Q4_0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para Strix Halo (gfx1151) "not yet re-measured" y que todas las puertas de correccion aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de rendimiento (tokens/s, latencia) en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Al tratarse de un checkpoint Q4_0 de 12B, el peso en memoria deberia situarse en el entorno de los 7-8 GB, pero la informacion proporcionada no lo confirma.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es el objetivo declarado del paquete. Para otras GPU no hay datos.
- GPU de consumo: no disponible; el paquete esta orientado a un APU/GPU AMD concreto, no a GPU NVIDIA consumer.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), Lemonade (`lemonade pull ...`), y compilacion manual de `loom-serve` desde el commit `40c6eb6cf9` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este paquete.
- Latencia y throughput: no disponibles. La model card remite a `REPORT.md` para el procedimiento de medicion, pero no incluye valores en el texto proporcionado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/lmstudio-community-gemma-4-12B-it-QAT-loom` | 12B | 40.960 tokens por peticion | MIT | Paquete Loom (`.loom`, `weights.loom`) sobre `loom-serve` | 0 descargas, 0 likes; runtime en borrador |
| `lmstudio-community/gemma-4-12B-it-QAT-GGUF` | 12B | no disponible en la informacion | no disponible en la informacion | GGUF (Q4_0) | Modelo base referenciado en la model card |
| Gemma 4 12B instruct (upstream) | 12B | no disponible en la informacion | no disponible en la informacion | no disponible | Mencionado como origen; soporta imagen y audio |

La comparativa se limita a estos tres elementos porque la informacion proporcionada no incluye datos de otros modelos de la misma categoria (por ejemplo, otros 12B cuantizados en Q4_0) ni sus cifras de rendimiento.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra ROCm/hrx-system `4804a0259e` y no son servibles con hrx-loom 0.3.0 ni con Lemonade publicados; es necesario compilar `loom-serve` desde el commit `40c6eb6cf9` de loom-port.
- Sin mediciones: la model card indica que todas las puertas de correccion y el rendimiento en Strix Halo estan "not yet re-measured"; no hay evidencia registrada de que las salidas coincidan con llama.cpp.
- Funcionalidades sin determinar: tool calling, reasoning/thinking y muestreo figuran como "not determined".
- Modalidades no soportadas por Loom: imagen y audio no estan disponibles en este paquete aunque el modelo upstream si las tenga.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el 2026-12-15; no hay evidencia de uso en produccion.
- La licencia declarada es MIT, pero la informacion no detalla si eso cubre los pesos del modelo base ni posibles restricciones adicionales del upstream.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en el material proporcionado; al ser un modelo de 12B cuantizado en Q4_0, es esperable la perdida de precision propia de la cuantizacion, pero no hay datos que lo cuantifiquen aqui.
- Los resultados de busqueda web proporcionados corresponden a Loom (la herramienta de grabacion de video) y a Loom (marca de ropa francesa), no al runtime Loom de AMD; no son relevantes para esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-gemma-4-12B-it-QAT-loom
- Modelo base (GGUF): https://huggingface.co/lmstudio-community/gemma-4-12B-it-QAT-GGUF
- Herramienta de generacion loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Sistema ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade Server (instalacion): https://lemonade-server.ai/docs/guide/install/
