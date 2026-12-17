# HuggingFaceSwarms/SmolSwarm-9B-GGUF

## Resumen

SmolSwarm-9B-GGUF es la distribucion en formato GGUF de SmolSwarm-9B, un modelo de lenguaje de 8.953.803.264 parametros (~9B) desarrollado por HuggingFaceSwarms. Se trata de un fine-tuning de Qwen3.5-9B disenado especificamente para que varias copias del modelo colaboren entre si resolviendo problemas matematicos en paralelo y coordinando su trabajo mediante un tablero de mensajes compartido. El modelo base fue entrenado sobre el dataset HuggingFaceSwarms/FineSwarms-Math y esta orientado a razonamiento matematico multi-agente.

Este repositorio no contiene pesos nuevos, sino las mismas ponderaciones del modelo original convertidas a GGUF para inferencia local con llama.cpp. Incluye una conversion de referencia en BF16, ocho cuantizaciones (desde Q4_K_M hasta Q8_0, mas variantes "Mixed" inspiradas en los layouts de Unsloth), el proyector de vision y la matriz de importancia usada para calibrar las cuantizaciones. La ventana de contexto soportada alcanza los 262.144 tokens, lo que permite mantener transcripciones largas de enjambres de agentes.

Su relevancia actual radica en que permite ejecutar un sistema multi-agente real en hardware de consumo, con licencia Apache 2.0 y compatibilidad con servidores OpenAI-compatible de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-9B), tag `qwen3_5` |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16, Q4_K_M, Mixed-Q4_K_XL, Q5_K_M, Mixed-Q5_K_XL, Q6_K, Mixed-Q6_K_XL, Q8_0, Mixed-Q8_K_XL |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (32 bloques y 427 tensores por fichero de lenguaje) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-9B, un transformer denso de ~9B parametros, sobre el que se aplico un fine-tuning especifico para colaboracion multi-agente. El entrenamiento se realizo sobre el dataset HuggingFaceSwarms/FineSwarms-Math, orientado a problemas matematicos. El modelo fue entrenado y evaluado con el modo de razonamiento (thinking) desactivado, por lo que la model card recomienda usar `--reasoning off` en llama.cpp para reproducir el comportamiento esperado.

El elemento distintivo es el diseno "swarm": varias instancias del modelo trabajan simultaneamente sobre el mismo problema y se coordinan a traves de un tablero de mensajes compartido. Para explotar esta capacidad se proporciona pi-swarm, una extension open source de Pi que orquesta un equipo local de agentes. Las cuantizaciones "Mixed-*" son builds propios modelados sobre los layouts de tensor de las cuantizaciones UD de Unsloth (no son releases oficiales de Unsloth), calibradas con la matriz de importancia `smolswarm-imatrix.gguf`.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento matematico, con entrenamiento especifico en el dataset FineSwarms-Math.
- Colaboracion multi-agente: varias copias del modelo resuelven un problema en paralelo coordinandose mediante un tablero de mensajes.
- Capacidad de vision mediante el proyector `mmproj-BF16.gguf` (el modelo de texto funciona sin el).
- Contexto extenso de hasta 262.144 tokens, adecuado para transcripciones largas de enjambres.
- Modo de razonamiento (thinking) disponible en la plantilla de chat, aunque el modelo fue entrenado y evaluado con thinking desactivado.
- Compatible con endpoints OpenAI mediante `llama-server`.

## Casos de uso

- Resolucion colaborativa de problemas matematicos: varias instancias de SmolSwarm-9B atacan el mismo problema en paralelo y contrastan resultados en un tablero compartido, aprovechando el fine-tuning especifico sobre FineSwarms-Math.
- Orquestacion local de agentes con pi-swarm: ejecutar un equipo de agentes en una maquina propia usando el servidor OpenAI-compatible de llama.cpp y el contexto de 262.144 tokens para mantener el historial completo del enjambre.
- Inferencia local en hardware de consumo: la cuantizacion Q4_K_M (5,68 GB) permite desplegar el modelo en GPUs consumer con llama.cpp u Ollama.
- Analisis de imagenes con el proyector de vision: cargando `mmproj-BF16.gguf` con `--mmproj`, el modelo puede procesar entradas visuales junto con texto.
- Prototipado de pipelines multi-agente en investigacion: usar el modelo como banco de pruebas controlado (licencia Apache 2.0) para estudiar coordinacion entre agentes en tareas de razonamiento.
- Servidor de generacion de texto compatible con OpenAI: `llama-server` expone una API OpenAI-compatible para integrar el modelo en aplicaciones existentes sin cambiar el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del modelo base (HuggingFaceSwarms/SmolSwarm-9B) para los datos de evaluacion, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de fichero GGUF):
  - Q4_K_M: 5,68 GB de pesos; ~6-7 GB de VRAM con overhead de contexto.
  - Q5_K_M: 6,58 GB de pesos; ~7-8 GB de VRAM.
  - Q6_K: 7,46 GB de pesos; ~8-9 GB de VRAM.
  - Q8_0: 9,53 GB de pesos; ~10-11 GB de VRAM.
  - BF16: 17,92 GB de pesos; ~19-20 GB de VRAM.
  - Proyector de vision `mmproj-BF16.gguf`: 0,92 GB adicionales.
- GPU recomendadas: no disponible de forma explicita en la informacion; por tamano, las cuantizaciones Q4_K_M y Q5_K_M caben en GPUs consumer de 8-12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090); las variantes Q8_0 y BF16 requieren GPUs de 16-24 GB (RTX 4090, A100, H100).
- Cabe en GPU consumer: si, al menos las cuantizaciones Q4_K_M, Q5_K_M y Q6_K.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), probado con llama.cpp b9354; compatible con Ollama por formato GGUF; endpoints OpenAI-compatible.
- Latencia y throughput estimados: no disponible.
- Nota: `-c 8192` mantiene bajo el uso de memoria; para uso multi-agente hay que aumentar el contexto (hasta 262.144 tokens), lo que incrementa la VRAM necesaria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SmolSwarm-9B-GGUF | ~9B | 262.144 tokens | Apache 2.0 | GGUF | Fine-tuning de Qwen3.5-9B para colaboracion multi-agente en matematicas |
| SmolSwarm-9B (original) | ~9B | 262.144 tokens | Apache 2.0 | safetensors (no confirmado en la info) | Modelo base del que derivan estas cuantizaciones |
| Qwen3.5-9B | ~9B | no disponible | no disponible | no disponible | Modelo base sobre el que se hizo el fine-tuning |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones detalladas de los modelos comparables para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Idioma: solo ingles (`en`); no se garantiza rendimiento en castellano ni otros idiomas.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo de ~9B orientado a matematicas, conviene validar sus salidas en tareas criticas.
- Modo de razonamiento: el modelo fue entrenado y evaluado con thinking desactivado; usar `--reasoning off` para reproducir el comportamiento esperado.
- Muestreo: los resultados de la model card se obtuvieron con temperature 1.0, top-p 1.0, top-k 40, min-p 0.0; otros ajustes pueden degradar el rendimiento.
- Contexto: el valor por defecto recomendado (`-c 8192`) es insuficiente para transcripciones de enjambre; hay que ampliarlo, con el coste de memoria asociado.
- Las cuantizaciones "Mixed-*" son builds propios inspirados en Unsloth UD y no son releases oficiales de Unsloth.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribucion.
- Repositorio con muy poca adopcion (4 descargas, 0 likes en el momento de la consulta), lo que implica poca validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B-GGUF
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Dataset: https://huggingface.co/datasets/HuggingFaceSwarms/FineSwarms-Math
- Blog / demo: https://huggingface.co/spaces/HuggingFaceSwarms/smol-swarm-blog-preview
- Codigo: https://github.com/huggingface/smol-swarm
- pi-swarm: https://github.com/huggingface/pi-swarm
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Pi: https://github.com/earendil-works/pi
