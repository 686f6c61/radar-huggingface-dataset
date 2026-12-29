# Eyesix/gemma-4-31B-it-eoc-GGUF

## Resumen

`Eyesix/gemma-4-31B-it-eoc-GGUF` es una cuantización GGUF de precisión mixta del modelo instructivo `google/gemma-4-31B-it` (31B parámetros, 30.697.345.596 pesos completos segun metadatos del Hub). Lo publica el usuario Eyesix dentro de la serie "EoC", cuyo objetivo declarado es reducir de forma sustancial la huella de memoria de modelos abiertos capaces para hacerlos viables en hardware de consumo, citando como caso concreto un sistema con 16 GB de memoria unificada.

El artefacto principal es un único fichero `gemma-4-31B-it-eoc.gguf` de 10,28 GB (10.275,0 MB), lo que implica una compresión aproximada de 4 bits efectivos por parámetro respecto a los pesos BF16 originales. La conversión parte del GGUF BF16 de Unsloth (`unsloth/gemma-4-31B-it-GGUF`) y aplica una asignación personalizada de precisión mixta por capa, calibrada con una matriz de importancia aumentada con pesos de importancia de embeddings propios.

Es relevante para desarrolladores que quieran ejecutar un modelo de 31B en local con llama.cpp u Ollama sin disponer de GPU de datacenter, a costa de aceptar las pérdidas de calidad inherentes a una cuantización agresiva. El repositorio es de publicación muy reciente (28 de diciembre de 2026) y tiene una adopción mínima: 10 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de `google/gemma-4-31B-it`; el repositorio no detalla la arquitectura interna) |
| Parametros totales | 30.697.345.596 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF con precision mixta por capa (asignacion personalizada); fichero unico de 10,28 GB, aproximadamente 4 bits efectivos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 en metadatos; la model card indica redistribucion bajo la Gemma 4 License original |
| Formato de pesos | GGUF (`gemma-4-31B-it-eoc.gguf`) |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura interna del modelo base (tipo de atencion, uso de atencion lineal, decodificacion especulativa, cabezales, etc.). Lo unico documentado es el proceso de derivacion: se parte de `google/gemma-4-31B-it`, se usa la conversion BF16 a GGUF de Unsloth (Apache-2.0) junto con sus datos de calibracion de matriz de importancia —aumentados por el autor con pesos de importancia de embeddings personalizados— y se cuantiza con una asignacion de precision mixta por capa.

Tampoco se documentan datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO o ajuste instructivo) en la informacion disponible. El autor menciona un repositorio companero, `gemma-4-31B-it-eoc-min-GGUF`, orientado a una huella minima aun menor, aunque no se aportan sus cifras.

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, etiqueta `conversational`), heredada del modelo instructivo base.
- Ejecucion local con llama.cpp y Ollama, segun los comandos documentados por el autor (`llama-cli -m gemma-4-31B-it-eoc.gguf -ngl 99 -fa on` y `ollama run hf.co/Eyesix/gemma-4-31B-it-eoc-GGUF`).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No hay informacion disponible sobre razonamiento, generacion de codigo, matematicas, vision, tool calling, uso de agentes, capacidades multilingues ni modos especiales (thinking, audio) en la informacion proporcionada; estas capacidades dependerian de lo que ofrezca el modelo base, que no se detalla aqui.

## Casos de uso

- **Asistente conversacional local en un portatil o mini-PC de 16 GB de memoria unificada**: es exactamente el escenario que declara el autor; el fichero de 10,28 GB deja margen para el contexto y el sistema operativo en ese presupuesto de memoria.
- **Despliegue con Ollama en estaciones de trabajo sin GPU dedicada**: un único comando descarga y sirve el modelo, lo que simplifica prototipos de chat interno y pruebas de concepto.
- **Inferencia en CPU con llama.cpp**: el uso documentado con `-ngl 99 -fa on` permite descargar capas a GPU cuando existe, pero el formato GGUF es el estandar para ejecucion mixta CPU/GPU en equipos modestos.
- **Procesamiento por lotes de texto en local con requisitos de privacidad**: al ejecutarse sin llamadas a API externas, encaja en flujos donde los datos no pueden salir de la maquina (borradores, resumenes, clasificacion interna).
- **Banco de pruebas para evaluar el impacto de cuantizaciones agresivas**: util para investigadores que quieran medir la degradacion de un modelo de 31B a ~4 bits efectivos frente al BF16 original en sus propias tareas.
- **Integracion en herramientas de desarrollo con backend GGUF**: cualquier cliente compatible con llama.cpp u Ollama (interfaces de chat, plugins de editor) puede apuntar al fichero sin cambios de codigo adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad (MMLU, HumanEval, GSM8K ni perplejidad) ni comparaciones frente al modelo base BF16 o frente a otras cuantizaciones.

## Requisitos de hardware

- **VRAM/memoria estimada**: el fichero pesa 10,28 GB; la ejecucion completa requiere al menos ese espacio mas la cache KV del contexto, por lo que un presupuesto de 16 GB de memoria unificada es el objetivo declarado por el autor.
- **GPU recomendadas**: no disponibles en la informacion proporcionada; el autor no especifica GPU concretas (A100, H100, RTX 4090, etc.).
- **GPU de consumo**: no se indica compatibilidad especifica con GPUs de consumo; el caso de uso declarado es memoria unificada de 16 GB, tipico de Apple Silicon o mini-PC con memoria compartida.
- **Opciones de despliegue**: llama.cpp (`llama-cli -m gemma-4-31B-it-eoc.gguf -ngl 99 -fa on`) y Ollama (`ollama run hf.co/Eyesix/gemma-4-31B-it-eoc-GGUF`). No se mencionan vLLM ni TGI.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `Eyesix/gemma-4-31B-it-eoc-GGUF` | 30,7B | no disponible | GGUF (10,28 GB) | Apache-2.0 en metadatos / Gemma 4 License | Cuantizacion agresiva por capas; 10 descargas |
| `google/gemma-4-31B-it` | 31B | no disponible | no disponible | Gemma 4 License | Modelo base instructivo; mismos pesos sin cuantizar |
| `unsloth/gemma-4-31B-it-GGUF` | 31B | no disponible | GGUF BF16 (origen de esta derivacion) | segun modelo base | Fuente de la conversion y de los datos de calibracion |
| `Eyesix/gemma-4-31B-it-eoc-min-GGUF` | no disponible | no disponible | GGUF (huella menor) | Apache-2.0 en metadatos | Repositorio companero del autor para huella minima |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas entre estas variantes.

## Limitaciones y advertencias

- **Posible conflicto de licencia**: los metadatos del Hub declaran `apache-2.0`, pero la propia model card indica que la redistribucion se rige por la Gemma 4 License original. Conviene verificar los terminos aplicables antes de uso comercial.
- **Cuantizacion agresiva**: un modelo de 30,7B comprimido a 10,28 GB (~4 bits efectivos) sufre degradaciones no cuantificadas por el autor; no hay benchmarks que permitan estimar la perdida de calidad.
- **Sin datos de contexto**: no se documenta la ventana de contexto del modelo base ni de la cuantizacion, lo que impide planificar tareas de contexto largo.
- **Idiomas no documentados**: el Hub marca los idiomas como no disponibles; no se garantiza un rendimiento adecuado en castellano sin evaluacion previa.
- **Adopcion practicamente nula**: 10 descargas y 0 likes en el momento de redactar la ficha; no hay evidencia de pruebas de la comunidad ni de mantenimiento continuado.
- **Riesgo de alucinacion**: no se documenta ningun mecanismo de mitigacion ni evaluacion especifica; aplica el riesgo habitual de los modelos de lenguaje, agravado por la posible perdida de calidad de la cuantizacion.
- **Entrenamiento y sesgos desconocidos**: la model card no describe datos de entrenamiento ni evaluaciones de sesgo del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Eyesix/gemma-4-31B-it-eoc-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- GGUF BF16 de Unsloth (origen de la derivacion): https://huggingface.co/unsloth/gemma-4-31B-it-GGUF
- Repositorio companero de huella minima: https://huggingface.co/Eyesix/gemma-4-31B-it-eoc-min-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
