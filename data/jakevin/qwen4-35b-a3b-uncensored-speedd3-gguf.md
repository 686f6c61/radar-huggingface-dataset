# Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF

## Resumen

Qwen4-35B-A3B-uncensored-SpeedD3-GGUF es una cuantizacion GGUF de precision mixta del modelo abliterado Jakevin/Qwen4-35B-A3B-uncensored, que a su vez deriva del Qwen/Qwen4-35B-A3B original. El autor, Jakevin, ha aplicado una tecnica propia denominada Speed-D3 orientada a reducir el ancho de banda de memoria durante la decodificacion, combinando asignaciones de cuantizacion diferenciadas por tipo de tensor (q2_k, q3_k, q4_k, q5_k, q6_k y Q8_0) con una compresion agresiva de la tabla de embeddings n-gram de 20B parametros, que pasa de Q8_0 (21,76 GB) a Q2_0 (5,76 GB).

El modelo es un transformer MoE con backbone hibrido que incorpora DeltaNet, Hyper-Connections, atencion QSA, expertos compartidos y una cabeza MTP NextN nativa para decodificacion especulativa. El resultado es un paquete de 22,40 GB que reduce el tamano total un 43,4% respecto a la variante d3mckp de referencia (39,60 GB) manteniendo el head MTP para acelerar la generacion.

La relevancia de esta ficha radica en que documenta un caso de optimizacion extrema de ancho de banda para despliegue local de un MoE de gran tamano, con mediciones reales de perplejidad, divergencia KL y throughput en Apple M4 Pro. No obstante, se trata de una publicacion con cero descargas y cero likes en el momento de la consulta, sin benchmarks estandar de capacidad (MMLU, HumanEval, GSM8K) y con la etiqueta "uncensored"/"abliterated", lo que restringe su uso a investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con DeltaNet, Hyper-Connections, atencion QSA, expertos compartidos y cabeza MTP NextN |
| Parametros totales | 56.376.690.560 (56,38 B) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3 B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible (el ejemplo de lanzamiento usa `-c 8192`) |
| Tipos de cuantizacion | GGUF de precision mixta: q2_k, q3_k, q4_k, q5_k, q6_k, Q8_0 y Q2_0 para la tabla PLE |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura combina un backbone denso con capas MoE de expertos enrutados. Segun la model card, los expertos enrutados representan solo ~14,5% del trafico de memoria por token en decodificacion, mientras que los pesos densos del backbone (DeltaNet, Hyper-Connections, LM Head, QSA y experto compartido) consumen mas del 80%. El modelo incorpora una tabla de embeddings n-gram de 20B parametros (`per_layer_token_embd`) que solo lee 16 filas por token, lo que motivo su compresion a Q2_0. La cabeza `blk.40` NextN MTP se conserva intacta para decodificacion especulativa con un solo modelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO en el modelo original. La variante abliterada se genero mediante abliteration en la capa 20 con alpha 1,5, un procedimiento de edicion de pesos que reduce los rechazos de seguridad. La innovacion tecnica destacable es la asignacion MCKP (multiple-choice knapsack problem) de tipos de cuantizacion por tensor, junto con la preservacion del head MTP para decodificacion especulativa nativa.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento multi-paso y conversaciones multi-turno (tag `conversational`).
- Capacidades de vision mediante el proyector `mmproj-BF16.gguf` incluido en el repositorio.
- Decodificacion especulativa nativa mediante la cabeza MTP NextN (`--spec-type draft-mtp`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Reduccion de rechazos de seguridad por abliteration (uso declarado como solo investigacion).
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo abliterado permite estudiar el comportamiento de un MoE cuando se eliminan las capas de rechazo, comparando respuestas frente al Qwen4-35B-A3B original en entornos controlados.
- Despliegue local en hardware de gama alta de consumo: con 22,40 GB en GGUF y soporte de llama.cpp, puede ejecutarse en equipos con 24-32 GB de memoria unificada o VRAM, como el Apple M4 Pro usado en las mediciones del autor.
- Evaluacion de tecnicas de cuantizacion: sirve como caso de estudio de asignacion MCKP por tensor y de compresion de tablas de embeddings de gran tamano, con metricas de perplejidad y divergencia KL ya publicadas.
- Generacion de texto bilingue ingles-chino: util para prototipos de traduccion o generacion en esos dos idiomas, aunque sin soporte documentado de castellano.
- Procesamiento de imagenes con el proyector de vision: el `mmproj-BF16.gguf` permite tareas multimodales basicas en pipelines de llama.cpp.
- Aceleracion de inferencia con decodificacion especulativa: la cabeza MTP integrada permite medir el impacto del draft-mtp en throughput (hasta 55,49 tok/s con 84,6% de aceptacion en M4 Pro) para estudiar tecnicas de aceleracion.
- Experimentacion con servidores compatibles con endpoints: el tag `endpoints_compatible` facilita integrarlo en infraestructuras de servicio tipo OpenAI API mediante llama-server.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en Apple M4 Pro con llama.cpp b12973, sobre WikiText-2 (chunks 0-19, `-c 512`) frente a la referencia abliterada Q8_0 (PPL 7,2751):

| Metrica | d3mckp (39,60 GB) | SpeedD3-Q2PLE (22,40 GB) |
|---|---|---|
| Perplejidad (PPL) | 7,4802 | 7,8961 |
| KL media vs Q8_0 | 0,1312 | 0,2450 |
| Same Top-1 | 86,26% | 81,72% |
| llama-bench pp512 / tg128 | 564,94 / 43,34 tok/s | 557,46 / 48,75 tok/s |
| llama-server decode sin MTP | 43,19 tok/s | 48,57 tok/s (+12,5%) |
| llama-server decode con MTP | 55,57 tok/s (86,8% aceptacion) | 55,49 tok/s (84,6% aceptacion) |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: ~22,40 GB para los pesos en GGUF, mas overhead de contexto y cache KV; con contexto de 8192 tokens conviene disponer de 24-32 GB.
- GPU recomendadas: no especificadas por el autor; por tamano, encajan A100 40 GB, H100, RTX 4090 (24 GB, al limite) y Apple Silicon con memoria unificada de 32 GB o superior.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con contexto moderado y en equipos Apple M4 Pro/Max con 32 GB o mas.
- Opciones de despliegue: llama.cpp (requiere b12973 o superior, rama `qwen4exp`) mediante `llama-server` o `llama-cli`; no se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput: en Apple M4 Pro, 557,46 tok/s en prefill (pp512) y 48,75 tok/s en generacion (tg128) sin MTP; 55,49 tok/s con draft-mtp y 84,6% de aceptacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF | 56,38 B totales | no disponible | Apache-2.0 | GGUF (22,40 GB) | Objeto de esta ficha; PPL 7,8961 |
| Jakevin d3mckp (referencia del autor) | 56,38 B totales | no disponible | Apache-2.0 | GGUF (39,60 GB) | PPL 7,4802; mayor calidad, menor velocidad |
| Qwen/Qwen4-35B-A3B (original) | 56,38 B totales | no disponible | Apache-2.0 | safetensors | Modelo base sin abliteration; alineado en seguridad |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: los rechazos de seguridad se han reducido deliberadamente, por lo que puede generar contenido inapropiado; el autor lo declara "research use only".
- Perdida de calidad medible: la perplejidad sube de 7,2751 (Q8_0) a 7,8961 y la coincidencia Top-1 cae a 81,72%, con KL media de 0,2450 frente a la referencia.
- La compresion Q2_0 de la tabla PLE de 20B parametros puede degradar la calidad en tareas que dependan de esos embeddings.
- Solo idiomas ingles y chino; no hay soporte documentado de castellano.
- Longitud de contexto no especificada; el ejemplo de lanzamiento usa 8192 tokens, lo que limita casos de contexto largo.
- Requiere llama.cpp b12973 o superior (rama `qwen4exp`), lo que restringe la compatibilidad con otras herramientas de inferencia.
- Sin benchmarks estandar de capacidad publicados, lo que impide comparar su rendimiento real en tareas como codigo o matematicas.
- Repositorio con cero descargas y cero likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero la naturaleza abliterada del modelo puede implicar riesgos legales y reputacionales en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Modelo base (GGUF abliterado): https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
