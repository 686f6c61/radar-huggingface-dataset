# aquaduck/Qwen3.8-27B-GGUF

## Resumen

`aquaduck/Qwen3.8-27B-GGUF` es un repositorio de cuantizacion GGUF del modelo Qwen3.8-27B de Qwen Team (Alibaba Cloud), distribuido por Aquaduck AI. No es un modelo nuevo ni un reentrenamiento: contiene el GGUF completo en cuantizacion Q4_K_M (generado por Unsloth) junto con dos shards de capas intermedias (`layers-0-32` y `layers-32-64`) pensados para carga escalonada o en varios nodos mediante el formato propietario `aqd layer-package-v1`.

El modelo base Qwen3.8-27B es un transformer causal de aproximadamente 27.800 millones de parametros, con 64 capas, atencion GQA (24 cabezas Q / 4 cabezas KV) y dimension oculta de 5120, con una ventana de contexto nativa de 262.144 tokens. La cuantizacion Q4_K_M reduce el peso a unos 16,46 GB, lo que hace viable la inferencia local en hardware de consumo de gama alta o en una unica GPU de 24 GB.

Su relevancia practica reside en que ofrece el modelo en un formato listo para `llama.cpp` y compatible con el ecosistema GGUF, ademas de una via de particionado por capas para entornos con memoria limitada o despliegues distribuidos. La licencia Apache 2.0 del modelo base se mantiene en esta redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3.8-27B), 64 capas, GQA (24 cabezas Q / 4 cabezas KV), hidden dim 5120 |
| Parametros totales | 27,8B (13.447.996.672 parametros reportados en metadatos del Hub para los pesos completos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantizacion | Q4_K_M (unica en este repo) |
| Idiomas soportados | Multilingue (mismo conjunto que el modelo base; no detallado) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico y shards por capas) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen3.8-27B: un transformer causal con 64 capas, atencion con query grouping (GQA) de 24 cabezas de consulta y 4 de clave/valor, y dimension oculta de 5120. El contexto nativo es de 262.144 tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron fases de RLHF, DPO u otras tecnicas de alineamiento, ya que la model card de este repositorio delega esos detalles en la del modelo base.

Este repositorio no realiza entrenamiento. Su aportacion es de empaquetado: parte del GGUF Q4_K_M publicado por Unsloth y lo distribuye como archivo completo (`Qwen3.8-27B-UD-Q4_K_M.gguf`, ~16,46 GB) y como dos shards contiguos por capas (`layers-0-32`, ~7,62 GB, y `layers-32-64`, ~9,22 GB) con indices de fin exclusivos. Los shards no son una cuantizacion distinta ni un modelo autonomo: son particiones del mismo GGUF para carga escalonada en el cliente de escritorio de Aquaduck (`aqd layer-package-v1`, `maxStages: 2`).

## Capacidades

- Generacion de texto conversacional en modo instruct y modo thinking, segun la plantilla de chat del modelo base.
- Razonamiento multi-paso y cadenas de pensamiento (etiquetas think documentadas en la model card del modelo base).
- Capacidades multilingues heredadas del modelo base (sin listado explicito de idiomas en este repositorio).
- Compatible con `endpoints_compatible` segun los tags del Hub, lo que facilita su exposicion mediante APIs compatibles.
- No se documentan en este repositorio capacidades de vision, audio, tool calling ni function calling; deben consultarse en la model card de `Qwen/Qwen3.8-27B`.

## Casos de uso

- Inferencia local en estacion de trabajo: cargar `Qwen3.8-27B-UD-Q4_K_M.gguf` en `llama.cpp` con una GPU de 24 GB (RTX 3090/4090) o con reparto CPU+GPU, aprovechando el contexto de 262.144 tokens para tareas de analisis de documentos largos.
- Procesamiento de documentos extensos: resumen, extraccion de entidades y preguntas sobre contratos, informes o bases de codigo que superen ampliamente los 100.000 tokens, gracias a la ventana nativa del modelo base.
- Asistente conversacional autoalojado: servir el GGUF detras de una API compatible con OpenAI para integrarlo en un chat interno sin depender de un proveedor externo.
- Carga escalonada en memoria limitada: usar los shards `layers-0-32` y `layers-32-64` con el cliente de Aquaduck para descargar y cargar el modelo por etapas en equipos con disco o VRAM restringidos.
- Despliegue en varios nodos: repartir las dos mitades del modelo entre dos maquinas conectadas, reduciendo el requisito de memoria por nodo a aproximadamente 7,6 GB y 9,2 GB respectivamente.
- Evaluacion comparativa de cuantizaciones: usar este Q4_K_M como referencia frente a versiones de mayor precision del modelo base para medir la perdida de calidad en tareas concretas antes de decidir el formato de produccion.
- Prototipado de pipelines de generacion de codigo y analisis tecnico: el modelo base Qwen3.8-27B esta orientado a tareas de codigo y razonamiento, y el GGUF permite iterar localmente sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay evaluaciones separadas para el GGUF ni para los shards, y remite a la model card de `Qwen/Qwen3.8-27B`.

## Requisitos de hardware

- VRAM estimada para el archivo completo Q4_K_M: en torno a 16,5 GB de pesos mas overhead de contexto KV; con 24 GB de VRAM se puede cargar completo con margen para contexto moderado.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 5090 (24-32 GB) para carga completa; A100 40/80 GB o H100 para contextos muy largos o mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o superiores; en tarjetas de 12-16 GB sera necesario repartir capas con CPU (offload parcial) o usar los shards.
- Carga por etapas: los shards de ~7,62 GB y ~9,22 GB permiten cargar el modelo en dos fases mediante el cliente de Aquaduck, reduciendo el pico de memoria por etapa.
- Opciones de despliegue: `llama.cpp` (formato nativo GGUF), servidores compatibles con GGUF como Ollama o llama-server; el shard no es cargable directamente en `llama.cpp` estandar y requiere el cliente de Aquaduck.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aquaduck/Qwen3.8-27B-GGUF (este repo) | 27,8B | 262.144 | Q4_K_M + shards por capas | Apache 2.0 | Hugging Face, cliente Aquaduck |
| unsloth/Qwen3.8-27B-GGUF | 27,8B | 262.144 | Q4_K_M (origen de este repo) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (modelo base) | 27,8B | 262.144 | Pesos originales en alta precision | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a modelos de otros fabricantes en la misma categoria.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M puede degradar la calidad respecto a las versiones de mayor precision del modelo base; la model card lo advierte explicitamente.
- Los archivos `*-layers-*.gguf` no son modelos completos y no funcionan como drop-in en `llama.cpp` estandar: solo son validos con el cliente de Aquaduck en modo de carga escalonada.
- Es obligatorio usar la plantilla de chat del modelo base, incluidos los modos thinking e instruct; otras plantillas producen resultados incorrectos.
- Los sesgos y riesgos son los mismos que los del modelo Qwen3.8-27B; no se documentan sesgos especificos en este repositorio.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; debe evaluarse en el caso de uso concreto.
- No se detalla la lista de idiomas soportados ni el rendimiento por idioma.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las indicaciones de la model card del modelo base.
- El repositorio ocupa 95,2 GB en total por incluir el archivo completo y los shards; conviene descargar solo el archivo necesario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aquaduck/Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- GGUF de origen (Unsloth): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Perfil del autor: https://huggingface.co/aquaduck
- llama.cpp: https://github.com/ggml-org/llama.cpp
