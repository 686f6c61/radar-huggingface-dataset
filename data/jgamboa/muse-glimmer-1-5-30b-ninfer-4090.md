# jgamboa/Muse-Glimmer-1.5-30B-NInfer-4090

## Resumen

Muse-Glimmer-1.5-30B-NInfer-4090 es un empaquetado listo para ejecutar del modelo Muse Glimmer 1.5 30B de Meta en cuantizacion INT4 con conciencia de cuantizacion (quantization-aware), acompanado de un drafter DFlash-2 para decodificacion especulativa. Lo publica el usuario jgamboa en Hugging Face y esta empaquetado especificamente para el motor NInfer-4090, una implementacion orientada a GPU consumer de 24 GB (RTX 4090). El modelo es solo de texto: el codificador de vision del modelo original no esta incluido.

La relevancia practica reside en que permite servir un modelo de 30B de parametros en una unica RTX 4090 con ventanas de contexto que llegan a 262.144 tokens, usando KV cache cuantizada a INT4 y decodificacion especulativa con un drafter incluido en el mismo fichero de pesos. El repositorio ocupa 16,1 GB y contiene un unico artefacto con extension propia del motor (.ninfer), por lo que no es portable a otros runners como vLLM, llama.cpp u Ollama.

Es un derivado de meta-models/Muse-Glimmer-1.5-30B-INT4 y su variante assistant, con licencia Apache 2.0 y sujeto a la politica de uso de Meta. No hay datos de descargas ni de likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo con atencion global (modo exacto o disperso opcional) y decodificacion especulativa mediante drafter DFlash-2; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 30B (segun nombre del modelo y modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens configurados por defecto en el comando de ejemplo; medido hasta 262.144 tokens en el modelo guia |
| Tipos de cuantizacion | Pesos INT4 con conciencia de cuantizacion; KV cache en INT4 (flag `--kv-dtype int4`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0, con politica de uso de Meta |
| Formato de pesos | `.ninfer` (formato propietario de NInfer-4090); no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Se sabe que el modelo base es Muse Glimmer 1.5 30B en version INT4 de Meta, y que este empaquetado anade dos elementos tecnicos: pesos cuantizados a INT4 con conciencia de cuantizacion y un drafter DFlash-2 embebido en el mismo fichero para decodificacion especulativa.

La innovacion destacable es la atencion global dispersa opcional (`--global-attention sparse`), que el autor describe como aproximada, con una divergencia de +0,021 nats frente a la atencion exacta a 262.144 tokens. Tambien es relevante el uso de KV cache en INT4, que reduce la huella de memoria del contexto y permite alcanzar ventanas muy largas en una GPU de 24 GB.

## Capacidades

- Generacion de texto en modo solo texto; el codificador de vision no esta incluido.
- Razonamiento y generacion de codigo, con rendimiento de decodificacion medido especificamente para prosa, razonamiento y codigo.
- Decodificacion especulativa con drafter DFlash-2 para acelerar la generacion cuando el texto es predecible.
- Atencion global dispersa opcional para contextos muy largos (hasta 262.144 tokens medidos).
- Edicion de codigo con alta tasa de copia, donde el autor mide hasta unos 650 tok/s con K=15.
- Soporte de tool calling, function calling, agentes o capacidad multilingue: no disponible en la informacion proporcionada.
- Modo de razonamiento: el autor mide velocidades distintas para "reasoning", lo que sugiere que el modelo base tiene un modo de razonamiento, pero no se detalla su funcionamiento.

## Casos de uso

- Asistente de programacion local en estacion de trabajo: con 264 tok/s en codigo sin especulacion y hasta 650 tok/s en ediciones con alta copia, el modelo es adecuado para autocompletado y edicion de codigo en un flujo interactivo sobre una unica RTX 4090.
- Analisis de repositorios y ficheros largos: la ventana de 262.144 tokens medida permite cargar arboles de proyecto o documentacion extensa en una sola pasada, con prefill de 3.365 tok/s en modo exacto o 6.830 tok/s con atencion dispersa.
- Razonamiento multi-paso en local: el rendimiento de 201 tok/s en tareas de razonamiento con DFlash-2 (K=7) hace viable iterar varias veces sobre una misma respuesta sin salir de la GPU consumer.
- Servicio de generacion de texto por lotes en una sola GPU: el motor admite varias "lanes" segun la documentacion, lo que permite atender peticiones concurrentes con KV cache INT4 y contexto de 32.768 tokens por defecto.
- Prototipado de pipelines de agentes con contexto largo: la combinacion de contexto extendido y velocidad de decodificacion permite mantener historiales de conversacion y estado de herramientas sin truncar.
- Evaluacion de cuantizacion INT4 en produccion: el empaquetado permite medir la perdida de calidad y el impacto en latencia de la cuantizacion INT4 con conciencia de cuantizacion frente al modelo original de Meta.
- Generacion de documentacion tecnica y resumenes de ficheros grandes: el throughput de prefill (7.881 tok/s a 3.584 tokens) favorece tareas de lectura y resumen de entradas largas.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento en una RTX 4090 (24 GB) del 22 de diciembre de 2026. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

Prefill, una lane, KV en INT4:

| Tokens de prompt | 3.584 | 15.872 | 65.536 | 262.144 |
|---|---:|---:|---:|---:|
| Atencion global exacta (tok/s) | 7.881 | 7.283 | 5.888 | 3.365 |
| `--global-attention sparse` (tok/s) | - | - | 6.986 | 6.830 |

Decode, una lane:

| Modo | Sin especulacion | DFlash-2, `--draft-tokens 7` (K=15) |
|---|---:|---:|
| Prosa | ~60 tok/s | 101 (100) tok/s |
| Razonamiento | ~60 tok/s | 201 (225) tok/s |
| Codigo | ~60 tok/s | 264 (326) tok/s |
| Ediciones de codigo con alta copia | ~60 tok/s | ~650 tok/s a K=15 |

La velocidad con especulacion depende de la previsibilidad del texto. La atencion global dispersa es aproximada, con +0,021 nats de divergencia frente a la exacta a 262.144 tokens.

## Requisitos de hardware

- VRAM: el artefacto pesa 16,1 GB, por lo que cabe en una GPU de 24 GB como la RTX 4090 junto con KV cache INT4 para contextos de al menos 32.768 tokens; contextos mayores y varias lanes son posibles segun la documentacion del motor.
- GPU recomendada: RTX 4090 (24 GB), unico objetivo declarado del empaquetado.
- GPU consumer: si, en RTX 4090; no hay datos para otras GPU consumer.
- Despliegue: exclusivamente NInfer-4090 (`ninfer-serve`), disponible en el repositorio github.com/JGamboa/ninfer-4090-windows. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 7.881 tok/s a 3.584 tokens y 3.365 tok/s a 262.144 tokens en modo exacto; decode de ~60 tok/s sin especulacion y entre 100 y 650 tok/s con DFlash-2 segun el tipo de texto.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad ni de especificaciones comparables de modelos alternativos en la informacion proporcionada. La comparativa se limita a caracteristicas del empaquetado:

| Modelo | Parametros | Contexto | Formato | Motor | Licencia |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NInfer-4090 | 30B (INT4) | 32.768 por defecto, hasta 262.144 medidos | `.ninfer` | NInfer-4090 | Apache 2.0 |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 30B (INT4) | no disponible | no disponible | no disponible | Apache 2.0 |
| Alternativas de 30B en INT4 para GPU consumer | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo texto: el codificador de vision del modelo original no esta incluido, por lo que no admite imagenes.
- Dependencia total del motor NInfer-4090: el formato `.ninfer` solo funciona con ese engine, lo que limita la portabilidad y el soporte en produccion.
- La atencion global dispersa es aproximada y puede degradar la calidad en tareas que requieren recuperacion exacta de informacion en contextos muy largos.
- La velocidad con decodificacion especulativa depende de la previsibilidad del texto; en texto poco predecible la ganancia puede ser menor o nula.
- No hay datos de benchmarks de calidad, sesgos conocidos, idiomas soportados ni riesgo de alucinacion medido en la informacion disponible.
- Licencia Apache 2.0 con la politica de uso de Meta: es necesario revisar `NOTICE.txt` y `USAGE_POLICY.md` antes de un uso comercial.
- El repositorio no registra descargas ni likes, y el modelo tiene fecha de creacion de diciembre de 2026; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- No se detallan capacidades de tool calling, agentes o multilingue, por lo que no deben asumirse en un despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jgamboa/Muse-Glimmer-1.5-30B-NInfer-4090
- Motor NInfer-4090: https://github.com/JGamboa/ninfer-4090-windows
- Guia del modelo: https://github.com/JGamboa/ninfer-4090-windows/blob/main/docs/maintainer/muse-glimmer-model.md
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Politica de uso de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
