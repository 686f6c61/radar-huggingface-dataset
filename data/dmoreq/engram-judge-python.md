# DMoreQ/engram-judge-python

## Resumen

engram-judge-python (etiquetado internamente como `engram/python-6l`) es un bi-encoder basado en ModernBERT desarrollado por DMoreQ para la deteccion de duplicados semanticos en codigo Python. El modelo resuelve un problema muy concreto: decidir si dos fragmentos de codigo Python implementan la misma funcion, lo que permite detectar reinvencion de codigo en bases de codigo grandes, pipelines de revision o sistemas de busqueda de similitud local.

La arquitectura es un transformer ModernBERT compacto de 6 capas, 384 dimensiones ocultas y 6 cabezas de atencion, con mean pooling sobre las representaciones del encoder. Con 26,8 millones de parametros y un peso en disco de 53,7 MB en f16, esta disenado para ejecutarse integramente en local a traves de la herramienta `engram-judge`, sin dependencias de Python en tiempo de inferencia, sin red y sin daemon.

Su relevancia actual radica en el enfoque "offline-first" y en el modelo de despliegue por checkpoint por lenguaje: este repositorio es la entrada `python` de un registro de lenguajes, de modo que anadir soporte para Rust o JavaScript implica anadir un checkpoint hermano, no reentrenar este. La licencia Apache 2.0 facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT bi-encoder, 6 capas, 384 hidden, 6 cabezas, mean pooling |
| Parametros totales | 26.866.560 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16 (pesos publicados); otras cuantizaciones no disponibles |
| Idiomas soportados | codigo Python (el campo `language` de la model card indica `code`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), tokenizer byte-level BPE en `tokenizer/tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un bi-encoder ModernBERT de 6 capas con 384 dimensiones ocultas, 6 cabezas de atencion y mean pooling para producir un unico embedding por fragmento de codigo. El vocabulario es de 50.368 tokens con tokenizacion byte-level BPE, compartido con la base `2g` de la familia. La configuracion del encoder se publica en `encoder/config.json` y el tokenizer en `tokenizer/tokenizer.json`.

El entrenamiento se realizo exclusivamente sobre pares de codigo Python. La model card menciona un control de 1.200 pasos entrenado sobre una mezcla antigua de Java y Python, lo que sugiere que el modelo actual se entreno sobre un dataset especifico de Python y se comparo contra ese control. No se detallan el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El repositorio incluye un `recipe.json` con el umbral de decision ajustado sobre el split de desarrollo de Python (0,52 segun el ejemplo de configuracion) y un `lazy.json` con la etiqueta del checkpoint que lee `eg-judge`.

## Capacidades

- Deteccion de duplicados semanticos en Python: decide si dos fragmentos de codigo implementan la misma funcion.
- Generacion de embeddings de codigo Python para busqueda de similitud local.
- Ejecucion completamente offline: no requiere Python en tiempo de inferencia, ni red, ni daemon.
- Integracion con la herramienta `engram-judge` mediante un registro de lenguajes y umbrales por lenguaje.
- Capacidad de veto tipado (P2) aplicado en la evaluacion, segun la model card.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo de clasificacion/embedding, no generativo.
- No soporta vision, audio ni modo thinking.
- Multilingue en codigo: limitado a Python; Rust, JavaScript, TypeScript, Java y C# quedan fuera del alcance y requieren checkpoints hermanos.

## Casos de uso

- Deteccion de reinvencion de codigo en monorepos: dado un fragmento nuevo, comparar contra el indice de funciones existentes para evitar duplicar utilidades ya implementadas.
- Revision de pull requests: integrar el bi-encoder en un bot de CI que marque PRs que introducen funciones equivalentes a otras ya presentes en el repositorio.
- Busqueda semantica de codigo interno: indexar funciones Python y ofrecer busqueda por similitud sin salir de la maquina del desarrollador, gracias a los 161 MB de RSS pico y 0,09 s de arranque en frio.
- Deduplicacion de bases de codigo heredadas: procesar repositorios antiguos para identificar funciones duplicadas antes de una migracion o refactorizacion.
- Filtrado de datasets de entrenamiento: eliminar pares duplicados en corpus de codigo Python usados para entrenar otros modelos.
- Herramientas de asistencia local en el editor: sugerir al desarrollador funciones existentes equivalentes antes de que escriba una nueva, con latencia p50 de 21,4 ms por par en Apple Metal.
- Auditoria de licencias y copia: detectar fragmentos de codigo que replican funciones de terceros en un codebase propio.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Slice | Lenguaje | F1 | AUC |
|---|---|---:|---:|
| S1 semantic duplicate | Python | 0,9600 | 0,9872 |
| S4 near-miss | Python | no disponible | 0,3738 |
| S4 near-miss | Rust (control de regresion) | no disponible | 0,5213 |

Puntos de referencia en los mismos slices segun el autor: el modelo `2g` de 10 capas obtiene 0,9208 de F1 en Python S1 (AUC 0,9824); un control de 1.200 pasos entrenado sobre la mezcla antigua Java+Python obtiene 0,9275. El pooled 5-fold sobre dev+test (200 positivos) situa a este modelo en +3,22 F1 sobre `2g`, con intervalo de confianza al 95% de [+0,70, +5,98].

Rendimiento medido (Apple Metal, batch 1):

| Metrica | Valor |
|---|---|
| p50 | 21,4 ms por par |
| p95 | 27,3 ms por par |
| RSS pico | 161 MB |
| Arranque en frio | 0,09 s |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el peso en disco es de 53,7 MB en f16 y el RSS pico medido es de 161 MB, por lo que cabe en cualquier GPU consumer moderna.
- GPU recomendadas: no se especifican; la medicion oficial se realizo en Apple Metal (Apple Silicon). Cualquier GPU con soporte de inferencia en f16 es suficiente.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer actual, dado el tamano del modelo.
- Opciones de despliegue: la via oficial es `engram-judge` (`eg-judge`) con descarga via `hf download` y registro en `~/.engram/judge/models/index.json`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: p50 de 21,4 ms por par y p95 de 27,3 ms en Apple Metal con batch 1; arranque en frio de 0,09 s y RSS pico de 161 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 Python S1 | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| engram-judge-python (este) | 26,9 M | no disponible | 0,9600 | Apache 2.0 | Hugging Face |
| engram `2g` (10 capas) | no disponible | no disponible | 0,9208 | no disponible | misma familia |
| Control Java+Python (1.200 pasos) | no disponible | no disponible | 0,9275 | no disponible | referencia interna del autor |
| `owl-int4` multi-lenguaje (sustituido) | no disponible | no disponible | no disponible | no disponible | release anterior |

No se dispone de comparaciones con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance limitado a Python: Rust, JavaScript, TypeScript, Java y C# estan explicitamente fuera de alcance; para esos lenguajes hay que servir un checkpoint hermano o el `owl-int4` multi-lenguaje, ya sustituido.
- Rendimiento bajo en near-miss: AUC de 0,3738 en S4 near-miss para Python, lo que indica poca capacidad para distinguir funciones parecidas pero no equivalentes.
- El control de regresion en Rust obtiene AUC 0,5213, cercano al azar, lo que confirma que el modelo no generaliza a otros lenguajes.
- El F1 de 0,96 es un dato declarado por el autor y no verificado de forma independiente (`verified: false` en el model-index).
- No es un modelo generativo: no produce texto, no razona, no soporta tool calling ni agentes; usarlo fuera de tareas de similitud/clasificacion no es adecuado.
- Riesgo de falsos positivos en funciones con estructura similar pero semantica distinta; el umbral de decision (0,52) debe validarse en el dominio de despliegue.
- No se documentan sesgos especificos ni evaluaciones de robustez ante codigo ofuscado o generado.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las dependencias de `engram-judge` y los terminos del registro de lenguajes.
- El modelo fue creado en diciembre de 2026 y no registra descargas ni likes, por lo que carece de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/DMoreQ/engram-judge-python
- Repositorio de la herramienta: https://github.com/dmoreq/engram-judge
