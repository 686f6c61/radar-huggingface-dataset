# dakeldani/qwen4-35b-a3b-filibustero

## Resumen

`dakeldani/qwen4-35b-a3b-filibustero` es una publicacion de la comunidad (autor `dakeldani`) que redistribuye el modelo base `Qwen/Qwen4-35B-A3B` en formatos cuantizados y compatibles con `llama.cpp`, con pesos tambien en `safetensors`. El identificador sugiere una arquitectura MoE (Mixture of Experts) de 35B parametros totales y aproximadamente 3B activos, aunque no se ha publicado model card con detalles de arquitectura o entrenamiento en la informacion disponible.

El modelo resuelve el problema de ejecutar un LLM de gran tamano en hardware con VRAM limitada: al ser MoE con ~3B parametros activos, el coste de inferencia por token se acerca al de un modelo denso de 3B mientras conserva la capacidad representacional de 35B. Su relevancia practica es la distribucion de checkpoints GGUF y safetensors listos para servidores de inferencia local y pipelines `llama.cpp`.

No se han publicado datos de contexto, composicion de entrenamiento, benchmarks ni idiomas soportados en la informacion proporcionada. La licencia declarada es Apache 2.0, pero el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según tags y nomenclatura `a3b`); estructura interna no disponible |
| Parametros totales | 56.376.690.560 (metadatos Hub); ~35B segun nombre `35b` |
| Parametros activos | ~3B (segun nomenclatura `a3b`); no confirmado en documentacion |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado (`quantized`, libreria `llama.cpp`); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y safetensors |

## Arquitectura y entrenamiento

Los tags (`moe`, `base_model:Qwen/Qwen4-35B-A3B`, `base_model:quantized:Qwen/Qwen4-35B-A3B`) indican que se trata de una conversion cuantizada de un MoE derivado de Qwen, con enrutado disperso a expertos y un numero reducido de parametros activos por token. El repositorio incluye pesos GGUF para `llama.cpp` y safetensors.

No hay informacion sobre el numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO, tecnicas de atencion lineal, decodificacion especulativa ni detalles del proceso de cuantizacion aplicado por el autor. El tamano del repositorio (911,5 GB) sugiere la inclusion de multiples variantes de cuantizacion, pero no se detallan en la informacion disponible.

## Capacidades

- Generacion de texto en pipeline `text-generation`.
- Razonamiento y codigo presumiblemente heredados del modelo base Qwen (no verificable sin model card).
- Compatibilidad con inferencia en `llama.cpp` mediante pesos GGUF.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling, function calling, agentes, multilingue, vision, audio o modos de razonamiento (etiquetas think): no disponible en la informacion.

## Casos de uso

- Despliegue local en estaciones de trabajo: un MoE con ~3B activos permite generar tokens a coste computacional de un modelo pequeño aunque ocupe VRAM de 35B-56B, adecuado para entornos con una unica GPU de gama alta.
- Servicio de inferencia con `llama.cpp` en CPU+GPU: los archivos GGUF permiten ejecutar el modelo con offload parcial de capas a CPU cuando la VRAM no alcanza para el total de parametros.
- Prototipado de aplicaciones de generacion de texto: al estar orientado a `text-generation`, puede integrarse en servidores compatibles con OpenAI (tag `endpoints_compatible`) para pruebas de concepto.
- Distribucion interna de modelos cuantizados: el repo agrupa varios pesos en formato GGUF, util como espejo comunitario del checkpoint base para equipos con acceso restringido por la puerta de Hugging Face.
- Evaluacion comparativa de cuantizaciones: al contener cuantizaciones derivadas del mismo base, sirve para medir degradacion de calidad frente a los pesos originales.
- Integracion en pipelines de investigacion sobre MoE: util para estudiar el comportamiento de enrutado de expertos y el impacto de la cuantizacion en modelos con muchos parametros totales y pocos activos.
- Nota: la falta de model card obliga a validar capacidades (tool calling, contexto, idiomas) antes de cualquier uso en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 56.376.690.560 parametros, en FP16 se requeririan ~113 GB; en cuantizacion 4-bit ~28-32 GB; en niveles 2-3 bit ~14-21 GB (estimacion teorica, no confirmada por el autor).
- GPU recomendadas: para pesos sin cuantizar, configuraciones multi-GPU (A100 80GB, H100 80GB). Para cuantizaciones 4-bit, una RTX 4090 (24 GB) puede ser insuficiente para 56B completos; se recomienda offload a CPU o GPUs de 48-80 GB.
- Compatibilidad con consumer GPU: depende de la cuantizacion elegida; con GGUF de baja precision y offload parcial a CPU es posible en equipos con 16-24 GB de VRAM.
- Opciones de despliegue: `llama.cpp` (soporte declarado por la libreria), Ollama o llama-server; vLLM/TGI no confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| dakeldani/qwen4-35b-a3b-filibustero | 56,4B totales (~3B activos) | no disponible | Apache 2.0 | Gated en HF | Cuantizacion comunitaria, GGUF + safetensors |
| Qwen/Qwen4-35B-A3B (base) | ~35B (segun nombre) | no disponible | no disponible | no disponible | Referenciado como modelo base |
| Alternativas MoE de rango similar | no disponible | no disponible | no disponible | no disponible | Sin datos verificables en la informacion |

## Limitaciones y advertencias

- No existe model card: se desconocen idiomas, contexto, datos de entrenamiento y tecnicas de alineacion.
- Riesgo de alucinacion no evaluado por el autor; tampoco hay benchmarks publicados.
- La cuantizacion puede degradar calidad respecto al modelo base original.
- El acceso es gated: requiere aceptar condiciones en Hugging Face, lo que puede impedir descargas automatizadas en CI/CD.
- Aunque la licencia es Apache 2.0, las condiciones de acceso al modelo base Qwen pueden anadir restricciones que deben verificarse antes de uso comercial.
- Incoherencia aparente entre el nombre (`35b`) y los parametros totales reportados (56,4B); conviene confirmar la arquitectura real consultando los archivos del repositorio.
- El tamano del repositorio (911,5 GB) implica requisitos de almacenamiento muy elevados; no apto para entornos con disco limitado.
- Sesgos conocidos: no disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dakeldani/qwen4-35b-a3b-filibustero
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen4-35B-A3B
