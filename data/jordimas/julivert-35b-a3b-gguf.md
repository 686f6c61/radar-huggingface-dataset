# jordimas/julivert-35b-a3b-GGUF

## Resumen

julivert-35b-a3b-GGUF es la version cuantizada en formato GGUF del modelo Cyberdinu/julivert-35b-a3b, un ajuste fino especializado en catalan derivado de Qwen4-35B-A3B. La conversion la ha realizado el usuario jordimas de forma no oficial y sin afiliacion con el autor original, con el objetivo de permitir la ejecucion del modelo en llama.cpp y entornos compatibles con GGUF.

El modelo parte de una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros nominales y aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B. El repositorio de pesos completos en el Hub declara 56.376.690.560 parametros, lo que sugiere que el total real de parametros del modelo base es superior a la nomenclatura comercial. La licencia es Apache 2.0 y el unico idioma declarado es el catalan (ca).

Su relevancia radica en que ofrece una via practica de despliegue local de un modelo afinado para catalan en hardware de consumo o servidores modestos, mediante cuantizaciones Q4_K_M (36 GB) y Q8_0 (60 GB), ademas de ser compatible con endpoints conversacionales del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun nomenclatura A3B del modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | Aproximadamente 3.000 millones (inferido de la nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (generadas desde bf16 con llama.cpp, commit 3f4c934) |
| Idiomas soportados | Catalan (ca) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repo | 36,1 GB |
| Modelo base | Cyberdinu/julivert-35b-a3b |
| Ficheros incluidos | julivert-35b-a3b-Q4_K_M.gguf (36 GB), julivert-35b-a3b-Q8_0.gguf (60 GB) |

## Arquitectura y entrenamiento

La informacion disponible indica que julivert-35b-a3b es un ajuste fino de Qwen4-35B-A3B especializado en catalan. La nomenclatura del modelo base (35B-A3B) corresponde a una arquitectura de mezcla de expertos con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, aunque los metadatos del Hub reportan 56.376.690.560 parametros en los pesos completos. No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste fino ni si se aplicaron tecnicas de RLHF o DPO.

La conversion a GGUF se realizo con llama.cpp (commit 3f4c934) en dos pasos: primero `convert_hf_to_gguf.py --outtype bf16` partiendo de los safetensors originales en bf16, tomando el tokenizer del repositorio oficial Qwen/Qwen4-35B-A3B (tokenizer-compat, identico al del repo original), y despues `llama-quantize` desde ese GGUF bf16 hacia Q4_K_M y Q8_0. Ninguna de las dos cuantizaciones se ha recuantizado a partir de la otra. Se requiere una build de llama.cpp con soporte para Qwen4.

## Capacidades

- Generacion de texto conversacional en catalan, segun la etiqueta conversational del repositorio.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades especificas en la informacion disponible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al catalan segun el campo language del repositorio.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Compatibilidad con endpoints del Hub (tag endpoints_compatible) y despliegue via llama-server.

## Casos de uso

- Atencion al cliente en catalan: el modelo puede gestionar conversaciones multi-turno en catalan gracias a su ajuste especifico para este idioma, desplegado con llama-server en un servidor con GPU de 48 GB o superior para la cuantizacion Q4_K_M.
- Generacion de contenido editorial en catalan: redaccion de articulos, resumenes y traducciones internas en entornos donde se requiere procesamiento local sin dependencia de APIs externas.
- Asistentes conversacionales locales para administraciones publicas catalanas: despliegue on-premise con licencia Apache 2.0, sin restricciones de uso comercial, en hardware con 36-60 GB de VRAM o memoria unificada.
- Prototipado de aplicaciones en catalan: uso de la cuantizacion Q8_0 para evaluar calidad cercana a bf16 antes de pasar a produccion, o Q4_K_M para iteracion rapida con menor huella de memoria.
- Educacion e investigacion en PLN catalan: fine-tuning adicional o evaluacion comparativa de modelos especializados en catalan sobre una base MoE de 35B.
- Integracion en pipelines de generacion aumentada (RAG) en catalan: el modelo puede servir como generador final en sistemas de recuperacion documental, siempre que la longitud de contexto del modelo base sea suficiente (dato no disponible en esta ficha).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 36 GB para Q4_K_M y 60 GB para Q8_0, segun el tamano de los ficheros GGUF.
- GPU recomendadas: A100 80 GB, H100 80 GB o GPUs con 48 GB o mas para Q4_K_M; para Q8_0 se requiere una GPU de 80 GB o configuracion multi-GPU.
- Cabe en GPU de consumo: no en GPUs consumer de 24 GB (RTX 4090, RTX 3090) de forma completa; seria necesario offloading parcial a CPU o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp (llama-server), Ollama y cualquier runtime compatible con GGUF y con soporte para Qwen4; requiere build de llama.cpp con soporte Qwen4.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Comando de ejemplo: `llama-server -hf jordimas/julivert-35b-a3b-GGUF:Q4_K_M`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| julivert-35b-a3b-GGUF | 56,4B totales (metadatos), ~3B activos | No disponible | Catalan | Apache 2.0 | GGUF | Conversion no oficial de Cyberdinu/julivert-35b-a3b |
| Cyberdinu/julivert-35b-a3b | No disponible en esta ficha | No disponible | Catalan | Apache 2.0 (heredada) | Safetensors bf16 | Modelo original del que deriva esta conversion |
| Qwen4-35B-A3B | ~35B totales, ~3B activos (nomenclatura) | No disponible | No disponible | No disponible | Safetensors | Modelo base sobre el que se hizo el ajuste fino |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento (benchmarks) con alternativas.

## Limitaciones y advertencias

- Conversion no oficial: el autor de este repositorio no esta afiliado al autor original del modelo; para detalles de entrenamiento, uso previsto y limitaciones debe consultarse la model card original de Cyberdinu/julivert-35b-a3b.
- Idioma: el modelo esta declarado unicamente para catalan; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es inherente a modelos generativos; debe validarse en produccion.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del ajuste fino original.
- Requiere una build de llama.cpp con soporte Qwen4; versiones antiguas no cargaran el modelo.
- La cuantizacion Q4_K_M introduce perdida de precision frente a bf16; para tareas sensibles se recomienda Q8_0 o los safetensors originales.
- Longitud de contexto no documentada en esta ficha; debe consultarse la model card del modelo base antes de disenar aplicaciones con ventanas largas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/jordimas/julivert-35b-a3b-GGUF
- Modelo base (ajuste fino original): https://huggingface.co/Cyberdinu/julivert-35b-a3b
- Tokenizer de referencia Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (runtime requerido, commit 3f4c934 o posterior con soporte Qwen4): https://github.com/ggml-org/llama.cpp
