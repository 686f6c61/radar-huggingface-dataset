# ggufvault/code-any-shape-4b-GGUF

## Resumen

code-any-shape-4b es un modelo multimodal de 4,54B parámetros (4.205.751.296 pesos segun los metadatos del Hub) desarrollado por Dyfcalid, cuyo linaje se remonta a Qwen/Qwen3.5-4B. Está orientado a la generacion de codigo y de representaciones de formas: procesa imagenes junto con texto y produce codigo de programas, incluyendo ambitos como CAD y reconstruccion image-to-3D, segun las etiquetas del repositorio. El repositorio analizado es la version cuantizada en GGUF preparada por ggufvault, lista para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La relevancia de esta publicacion esta en la combinacion de tres factores: un modelo base multimodal de tamano contenido (4,5B), un formato GGUF con cuantizaciones K-quant estaticas y una licencia Apache 2.0 que permite uso comercial sin restricciones adicionales. El entrenamiento declarado se asocia al dataset Dyfcalid/CAS-600K, aunque no se detalla su composicion. La longitud de contexto no figura en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, con modulo de vision mmproj) |
| Parametros totales | 4,54B (4.205.751.296 pesos segun metadatos del Hub) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (edicion estatica); variantes iMatrix iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | Ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (transformers/llama.cpp) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal con torre de vision y proyeccion hacia el espacio de embeddings de texto. El pipeline declarado es image-text-to-text, y el repositorio GGUF incluye fichero mmproj para el procesamiento de imagenes en llama.cpp. El modelo base es Dyfcalid/code-any-shape-4b, a su vez derivado de Qwen/Qwen3.5-4B.

El dataset de entrenamiento declarado es Dyfcalid/CAS-600K, del que no se han publicado detalles sobre numero de tokens, composicion ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Las cuantizaciones se generaron con llama.cpp mediante conversion K-quant estatica (Q8_0, Q6_K, Q5_K_M, Q4_K_M), usando como corpus de calibracion una mezcla estratificada multi-dominio ("bartowski_v6") que combina chat multi-turno, function/tool calling, cadenas de razonamiento matematico (gsm8k) y codigo de Python (python_code_instructions_18k_alpaca).

## Capacidades

- Generacion de codigo orientada a sintesis de programas y codigo CAD.
- Comprension de imagenes (image-text-to-text) y generacion condicionada por imagenes.
- Reconstruccion image-to-3D / generacion de representaciones 3D segun las etiquetas del repositorio.
- Soporte de tool calling / function calling con formato <tool_call> en plantilla ChatML.
- Conversacion multi-turno con plantilla ChatML compatible con modo "thinking-ready".
- Capacidades multilingues limitadas al ingles.
- Compatibilidad con flujos de agentes en la medida en que la plantilla soporta herramientas y que el modelo base Qwen3.5 incorpora razonamiento.

## Casos de uso

- Generacion de codigo CAD a partir de imagenes o bocetos: el modelo recibe una imagen y texto y produce codigo parametrizable; es adecuado por su naturaleza multimodal y su especializacion en formas.
- Automatizacion de pipelines de diseno: conversion de croquis en parametros y scripts para CAD, integrándolo como paso previo a herramientas de modelado.
- Asistentes de programacion en IDE local: cuantizaciones Q4_K_M/Q5_K_M permiten desplegarlo en equipos con GPU de consumo mediante Ollama o LM Studio.
- Prototipado de herramientas de reconstruccion 3D: integracion en flujos de investigacion donde se parte de imagenes para generar geometria o codigo generativo.
- Agentes con function calling en entornos de oficina tecnica: la plantilla ChatML incluye <tools> y <tool_call>, permitiendo orquestar llamadas a funciones.
- Analisis de documentacion tecnica ilustrada: interpretacion de capturas, diagramas y esquemas con salida en codigo o explicacion estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios del modelo cuantizado. La model card incluye una grafica de referencia copiada de Qwen/Qwen3.5-4B sin valores numericos explícitos en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: alrededor de 4-5 GB para Q4_K_M, 5-6 GB para Q5_K_M y 6-7 GB para Q6_K (estimacion aproximada segun 4,5B parametros; el repo suma 10,1 GB entre todas las variantes).
- GPU recomendadas: GPU de consumo con 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) suficiente para Q4_K_M/Q5_K_M; A100/H100 no necesarias salvo para lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas con >=8 GB para Q4_K_M.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el modulo de vision (mmproj) debe cargarse aparte.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especialidad |
|---|---|---|---|---|
| ggufvault/code-any-shape-4b-GGUF | 4,54B | No disponible | apache-2.0 | multimodal imagen->codigo/3D |
| Qwen/Qwen3.5-4B | ~4B | No disponible | Ver licencia Qwen | multimodal generalista |
| Dyfcalid/code-any-shape-4b | 4,54B | No disponible | apache-2.0 | modelo base sin cuantizar |
| Alternativas codigo 4B (p. ej. Qwen2.5-Coder) | ~3-7B | 32K+ en algunas versiones | Apache 2.0 / Qwen | solo texto/codigo |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles, lo que limita su uso en castellano u otros idiomas.
- No se han publicado benchmarks del modelo ajustado; las cifras de referencia pertenecen al modelo base Qwen3.5-4B y no garantizan el rendimiento tras el ajuste con CAS-600K.
- Riesgo de alucinacion en generacion de codigo CAD/3D: sin validacion simbolica, la salida debe verificarse antes de usar en produccion.
- La documentacion del dataset CAS-600K no esta disponible en el repositorio consultado, lo que dificulta evaluar sesgos de dominio.
- El modulo de vision requiere cargar el fichero mmproj en llama.cpp; un uso incorrecto degrada la precision multimodal.
- Las cuantizaciones Q4_K_M y menores pueden degradar la generacion de codigo sensible (sintaxis, APIs); usar Q5/Q6 para produccion critica.
- La licencia Apache 2.0 permite uso comercial sin restricciones, pero conviene comprobar la licencia del modelo base Qwen subyacente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/code-any-shape-4b-GGUF
- Modelo base: https://huggingface.co/Dyfcalid/code-any-shape-4b
- Lineage: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante iMatrix iQuant: https://huggingface.co/ggufvault/code-any-shape-4b-i1-GGUF
- Organizacion ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
