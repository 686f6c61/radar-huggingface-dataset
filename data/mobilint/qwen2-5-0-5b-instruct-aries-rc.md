# mobilint/Qwen2.5-0.5B-Instruct-aries-rc

## Resumen

Qwen2.5-0.5B-Instruct-aries-rc es una compilacion del modelo Qwen2.5-0.5B-Instruct de Qwen (Alibaba) preparada por Mobilint para su acelerador NPU aries-rc. No se trata de un modelo nuevo entrenado desde cero, sino de una adaptacion cuantizada y compilada del checkpoint original de 0.5B parametros para que pueda ejecutarse sobre hardware especifico mediante el runtime qb y la libreria transformers-mblt.

El modelo resuelve el problema de llevar un LLM de instrucciones compacto a inferencia en NPU, con cuantizacion mixta (4 y 8 bits en pesos, 8 y 16 bits en activaciones) y un formato de pesos propietario (decoder.mxq) que carga el runtime de Mobilint. Se mantiene la licencia Apache 2.0 del modelo base y la atribucion a Qwen.

Es relevante porque demuestra la tendencia de compilar modelos abiertos para aceleradores dedicados alternativos a GPU, permitiendo despliegues de bajo consumo en edge o sistemas embebidos. La ventana de contexto de inferencia declarada por el runtime es de 1024 tokens (maxSequenceLength) con una cache maxima de 16384.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), compilada para NPU aries-rc |
| Parametros totales | 136.134.656 (metadatos del Hub; el modelo base Qwen2.5-0.5B se denomina comercialmente 0.5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens en runtime (maxSequenceLength); cache maxima 16384 (maxCacheLength) |
| Tipos de cuantizacion | Pesos: 4 bits (ffn.down, ffn.gate, ffn.up, head, key, output, query) y 8 bits (router, value); activaciones: 8 bits (head, key, query, router, value) y 16 bits (ffn.down, ffn.gate, ffn.up, output) |
| Idiomas soportados | No disponible en los metadatos del Hub (heredados del modelo base Qwen2.5) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y decoder.mxq (formato compilado de Mobilint) |

## Arquitectura y entrenamiento

El modelo es una adaptacion del Qwen2.5-0.5B-Instruct de Qwen, un transformer decoder-only denso con 136.134.656 parametros segun los metadatos del Hub. Mobilint no ha entrenado el modelo: ha tomado un checkpoint concreto del modelo base (`Qwen/Qwen2.5-0.5B-Instruct@7ae557604adf67be50417f59c2c2f167def9a775`) y lo ha cuantizado y compilado para su NPU aries-rc.

La cuantizacion es mixta y especifica por proyeccion: matrices de atencion y FFN en 4 bits con activaciones de 8 o 16 bits segun la proyeccion, y router y value en 8 bits. El artefacto compilado `decoder.mxq` (unos 300 MB) contiene los kernels optimizados para aries-rc, con tres modos de nucleos precompilados (`single`, `global4`, `global8`) y tamanos de chunk de prefill de 128, 256 y 512 tokens respectivamente. El batch de ejecucion del runtime es 1. No se dispone de informacion sobre datos de entrenamiento ni tecnicas de alineacion adicionales, ya que el autor solo documenta la procedencia y el proceso de compilacion.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredado de Qwen2.5-0.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones en un tamano de 0.5B, con capacidad limitada en tareas complejas.
- Generacion de codigo y matematicas basicas (capacidades heredadas del modelo base, sin benchmarks publicados en esta release).
- Ejecucion en hardware NPU aries-rc mediante runtime qb y transformers-mblt.
- Compatibilidad con el pipeline `text-generation` de transformers y con vLLM mediante `vllm-mblt`.
- Batch de ejecucion fijo en 1 (sin soporte documentado para batching dinamico en este release).

## Casos de uso

- Asistentes conversacionales en dispositivo: el modelo puede gestionar dialogos de un solo turno o multi-turno cortos en entornos edge sobre NPU aries-rc, aprovechando su tamano reducido y la ventana de 1024 tokens.
- Clasificacion y etiquetado en tiempo real: al ser un modelo instruct pequeno y ejecutable en NPU, es adecuado para tareas de extraccion de entidades o categorizacion de texto en el borde, donde la latencia prima sobre la calidad maxima.
- Autocompletado y formulacion de respuestas cortas: generacion de sugerencias o respuestas concisas en interfaces de usuario embebidas donde no cabe un modelo mayor por consumo energetico.
- Prototipos de pipelines RAG ligeros: con 1024 tokens de contexto, puede usarse para responder preguntas sobre fragmentos cortos previamente recuperados, ideal en entornos sin GPU.
- Pruebas de integracion de NPU: sirve como modelo de referencia para validar el stack transformers-mblt y vllm-mblt en aries-rc antes de portar modelos mayores.
- Automatizacion de tareas de generacion de texto en dispositivos de bajo consumo: resumen de notas cortas, redaccion de mensajes o generacion de titulos en sistemas embebidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo esta compilado exclusivamente para la NPU Mobilint aries-rc, con un qb Runtime y driver compatibles; no esta previsto para inferencia en GPU estandar en este release.
- No se especifican requisitos de VRAM ni de memoria convencional, ya que la ejecucion depende de la NPU y su memoria asociada.
- No aplica cuantizacion adicional en tiempo de ejecucion: los artefactos ya estan cuantizados (decoder.mxq, ~300 MB; safetensors, ~545 MB).
- Opciones de despliegue: transformers con `transformers-mblt`, o vLLM con `vllm-mblt` (ambos requieren `trust_remote_code=True`).
- No se documentan latencias ni throughput; el runtime fija batch=1 y chunk de prefill de 128/256/512 tokens segun el modo de nucleos (`single`, `global4`, `global8`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/Qwen2.5-0.5B-Instruct-aries-rc | 136.134.656 | 1024 (runtime) | safetensors + decoder.mxq | apache-2.0 | HF (0 descargas) |
| Qwen/Qwen2.5-0.5B-Instruct | ~0.5B | 32768 (nativo) | safetensors | apache-2.0 | HF (modelo base) |
| Otros modelos de 0.5B | 0.5B | no disponible | no disponible | no disponible | no disponible |

La comparativa mas directa es con el modelo base Qwen2.5-0.5B-Instruct: la version aries-rc sacrifica ventana de contexto (1024 frente a 32768) y anade dependencia de hardware, a cambio de ejecucion optimizada en NPU.

## Limitaciones y advertencias

- Ejecucion restringida a la NPU Mobilint aries-rc con un runtime qb y drivers compatibles; no es portable a GPU ni CPU convencionales.
- Ventana de contexto muy reducida (1024 tokens) en comparacion con el modelo base Qwen2.5-0.5B-Instruct.
- Al tratarse de un modelo de 0.5B cuantizado, el riesgo de alucinacion es elevado y la calidad en razonamiento complejo es limitada.
- La cuantizacion mixta (4/8 bits) puede degradar la precision frente al checkpoint original; no se han publicado evaluaciones que lo cuantifiquen.
- Sin datos de uso ni descargas (0 descargas, 0 likes en el momento de la ficha), lo que indica poca validacion comunitaria.
- La licencia apache-2.0 se hereda del modelo base y el autor no concede derechos adicionales.
- Requiere `trust_remote_code=True` en transformers y vLLM, lo que implica ejecutar codigo del repositorio.
- Batch fijo de 1 en el runtime, lo que limita el throughput en escenarios de servidor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/Qwen2.5-0.5B-Instruct-aries-rc
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Checkpoint referenciado: `Qwen/Qwen2.5-0.5B-Instruct@7ae557604adf67be50417f59c2c2f167def9a775`
