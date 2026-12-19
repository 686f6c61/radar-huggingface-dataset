# kineticforge/Particle-Muse-Glimmer-1.5-30B-GGUF

## Resumen

Particle-Muse-Glimmer-1.5-30B-GGUF es una cuantizacion comunitaria en formato GGUF del modelo de texto Muse Glimmer 1.5 30B de Meta, publicada por el usuario kineticforge bajo el preset Q3_K_M. El objetivo es reducir el peso en disco y la memoria necesaria para inferencia local: el archivo ocupa 13,68 GB (12,74 GiB), 2,01 GB menos que la version INT4 GGUF de Meta, a cambio de una precision menor cuyo coste de calidad no ha sido medido en benchmarks completos.

El modelo base es un transformer de texto de aproximadamente 27.854.794.240 parametros (unos 27,85B), orientado a conversacion y generacion de codigo, con soporte de modo de razonamiento configurable mediante etiquetas think y un esfuerzo de razonamiento ajustable entre `low` y `high`. La ficha se centra en el artefacto cuantizado: no es un modelo nuevo ni afinado, sino una conversion directa desde BF16 con llama.cpp build b12977.

Su relevancia practica es que permite ejecutar un modelo de ~28B en equipos con 16 GB de memoria unificada o GPUs de consumo con 16 GB o mas de VRAM, usando llama.cpp y una API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles internos no disponibles) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como limite oficial; la prueba de referencia uso una asignacion de 65.536 tokens y el ejemplo de ejecucion 8.192 |
| Tipos de cuantizacion | GGUF Q3_K_M (preset mixto de tipos de tensor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con politica de uso de Meta adicional) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Muse Glimmer 1.5 30B (tipo de atencion, capas, dimensiones, uso de MoE o no). Lo que si se documenta es el proceso de cuantizacion: cada archivo se construyo directamente desde la conversion BF16 fijada en el repositorio ggml-org/Muse-Glimmer-1.5-30B-GGUF (commit 4d7120d7c9272fb8b6a99856c30d1a551dcbc2aa) usando llama.cpp b12977 y el preset de precision mixta Q3_K_M. No hubo fine-tuning. El autor verifico nombres de tensor, formas, tokenizador y plantilla de chat contra la fuente.

El preset Q3_K_M combina distintos tipos de tensor (los conteos exactos estan en los archivos de mediciones del repo). La model card menciona que el modelo base admite decodificacion especulativa mediante un asistente DFlash y vision mediante un proyector, ambos descargas separadas que no han sido probadas con estas cuantizaciones. El modo de razonamiento se controla con `reasoning_effort` (`low` o `high`) y consume parte del contexto disponible.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Jinja.
- Razonamiento configurable mediante etiquetas think y parametro `reasoning_effort` (`low` para respuestas rapidas, `high` para codigo y tareas complejas).
- Generacion de codigo: la prueba de referencia incluye una funcion Python que debe encontrar el segundo valor distinto mas grande sin modificar la entrada en siete casos.
- Salida JSON estricta: la prueba exige claves exactas y nombres ordenados sin prosa adicional.
- Matematicas basicas: la prueba pide una fraccion exacta.
- Servidor con API compatible con OpenAI (`/v1`) mediante `llama-server`.
- Vision y decodificacion especulativa: soportadas por el modelo base segun Meta, pero requieren descargas separadas (proyector y asistente DFlash) y no estan verificadas con estas cuantizaciones.
- Tool calling y agentes multi-paso: no disponible en la informacion proporcionada; las pruebas se hicieron sin herramientas.
- Idiomas: no disponible.

## Casos de uso

- Chat local en equipos de 16 GB: el archivo Q3_K_M de 12,74 GiB deja margen para contexto y otras aplicaciones en Mac con 16 GB de memoria unificada o GPUs con 16 GB de VRAM, usando `llama-server` con `-ngl 999` y flash attention.
- Asistencia de programacion en local: con `reasoning_effort` en `high` el modelo resuelve tareas de codigo como la funcion Python de la prueba de referencia; encaja en flujos de desarrollo sin enviar codigo a la nube.
- Generacion de JSON estructurado para integraciones: la prueba de JSON estricto (claves exactas, nombres ordenados, sin prosa) indica que puede usarse para producir respuestas parseables en pipelines internos.
- Servidor compatible con OpenAI para prototipos: `llama-server` expone `/v1`, de modo que clientes que ya hablan con la API de OpenAI pueden apuntar a `http://127.0.0.1:8080/v1` sin cambios de codigo.
- Razonamiento con presupuesto de contexto amplio: la configuracion probada asigna 65.536 tokens con caches K y V en FP16 y flash attention, adecuada para conversaciones largas o analisis de documentos extensos, teniendo en cuenta que el razonamiento consume contexto.
- Despliegue en estaciones de trabajo con RTX 5090: el autor midio 89,6 tok/s de decodificacion y 15,05 GiB de pico de GPU con un solo slot, lo que permite uso interactivo de un solo usuario con baja latencia.
- Evaluacion comparativa de cuantizaciones: util para equipos que quieran medir el coste de calidad de Q3_K_M frente al INT4 de Meta antes de adoptar una cuantizacion en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta tres comprobaciones de sanidad por archivo y mediciones de rendimiento en una RTX 5090 con Linux:

| Metrica | Valor (Q3_K_M, RTX 5090) |
|---|---|
| Tamano de archivo | 13,68 GB (12,74 GiB) |
| Pico de uso de GPU | 15,05 GiB |
| Velocidad de decodificacion | 89,6 tok/s |
| Tokens generados (3 pruebas) | 2.685 |
| Tiempo de peticion (3 pruebas) | 30,3 s |

| Comprobacion | Resultado |
|---|---|
| Probabilidad condicional (fraccion exacta) | pass |
| Funcion Python (segundo mayor distinto, 7 casos) | pass |
| JSON estricto | pass |

Condiciones de medida: `reasoning_effort` alto, asignacion de contexto de 65.536 tokens, caches K y V en FP16, flash attention, un slot, sin herramientas ni drafting, tope de salida de 10.000 tokens incluyendo razonamiento. La velocidad es tokens generados totales divididos por tiempo de decodificacion; el tiempo de peticion incluye procesamiento de prompt y generacion y excluye la carga del modelo. El autor advierte que estas pruebas detectan exports rotos pero no permiten rankear modelos.

## Requisitos de hardware

- VRAM estimada: 15,05 GiB de pico medido en GPU con contexto de 65.536 tokens y caches FP16; con contexto de 8.192 el uso sera menor.
- GPU recomendadas: RTX 5090 (medida de referencia); cualquier GPU con 16 GB o mas de VRAM deberia poder cargar el archivo con margen limitado.
- Equipos Apple Silicon: el autor indica que 16 GB de memoria unificada es un objetivo de tamano, pero al compartirse con macOS el espacio real para conversacion depende de la longitud del contexto.
- Opciones de despliegue: llama.cpp build b12977 o posterior con soporte de Muse Glimmer; `llama-server` con `-ngl 999 -fa on -np 1 -c 8192 --jinja`; endpoint OpenAI-compatible en `/v1`. No se mencionan vLLM, Ollama ni TGI.
- Parametros de muestreo recomendados: temperature 1.0, top-p 0.95, top-k 64, min-p 0.
- Latencia y throughput: 89,6 tok/s de decodificacion en RTX 5090 con un slot; 30,3 s para tres peticiones cortas con hasta 10.000 tokens de salida cada una.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Particle-Muse-Glimmer-1.5-30B Q3_K_M | ~27,85B | 65.536 en pruebas (8.192 en ejemplo) | 89,6 tok/s en RTX 5090; 3/3 pruebas de sanidad | Apache 2.0 + politica de uso de Meta | GGUF, 13,68 GB |
| Muse-Glimmer-1.5-30B-GGUF (Meta, INT4) | ~27,85B | no disponible | no disponible | Apache 2.0 + politica de uso de Meta | GGUF, 2,01 GB mas grande |
| Muse-Glimmer-1.5-30B (BF16 original) | ~27,85B | no disponible | no disponible | Apache 2.0 + politica de uso de Meta | pesos BF16 |

No se dispone de datos para comparar con modelos de otros autores de tamano similar; no disponible.

## Limitaciones y advertencias

- La cuantizacion Q3_K_M reduce la precision; el autor no ha medido el coste de calidad en un benchmark completo, solo tres pruebas de sanidad.
- El modo de razonamiento consume parte del contexto disponible; con `high` y contextos largos el espacio efectivo para la conversacion se reduce.
- Vision y decodificacion especulativa no estan verificadas con esta cuantizacion: requieren el proyector y el asistente DFlash de Meta como descargas separadas.
- Las pruebas se realizaron sin herramientas; el soporte de tool calling y agentes no esta confirmado en la informacion disponible.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- Licencia Apache 2.0 con una politica de uso adicional de Meta (USAGE_POLICY.md) que debe revisarse antes de uso comercial.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del artefacto.
- El archivo requiere llama.cpp reciente (build b12977 o posterior) con soporte de Muse Glimmer; versiones antiguas no cargaran el modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/kineticforge/Particle-Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Conversion BF16 fijada: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF/tree/4d7120d7c9272fb8b6a99856c30d1a551dcbc2aa
- GGUF INT4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Guia de inicio de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Mediciones Q3_K_M: https://huggingface.co/kineticforge/Particle-Muse-Glimmer-1.5-30B-GGUF/blob/main/Q3_K_M-checks.json
- Hashes: https://huggingface.co/kineticforge/Particle-Muse-Glimmer-1.5-30B-GGUF/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/kineticforge/Particle-Muse-Glimmer-1.5-30B-GGUF/blob/main/LICENSE
- Politica de uso: https://huggingface.co/kineticforge/Particle-Muse-Glimmer-1.5-30B-GGUF/blob/main/USAGE_POLICY.md
