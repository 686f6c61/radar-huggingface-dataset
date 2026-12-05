# mradermacher/Mzansi-Qwen3.5-4B-i1-GGUF

## Resumen

Mzansi-Qwen3.5-4B-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base Mzansi-Qwen3.5-4B, publicado por el usuario mrDayz. Se trata, por tanto, de un artefacto de distribucion derivado: el repositorio no contiene pesos originales ni documentacion propia del modelo, sino multiples variantes cuantizadas pensadas para su uso con llama.cpp y herramientas compatibles.

El nombre sugiere un fine-tuning sobre una hipotetica base Qwen3.5 de 4B de parametros, orientado presumiblemente a un caso de uso concreto (el prefijo "Mzansi" remite a Sudafrica). Sin embargo, la model card del repositorio no aporta ninguna descripcion funcional, datos de entrenamiento ni especificaciones tecnicas del modelo subyacente; solo incluye metadatos internos del proceso de cuantizacion.

La relevancia de este repositorio es limitada y practica: ofrece el modelo en formatos ligeros (desde IQ1_S hasta Q6_K) para ejecucion en hardware modesto. No obstante, la ausencia de licencia declarada, de idiomas soportados y de benchmarks hace que cualquier evaluacion seria deba remitirse al modelo original de mrDayz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer, derivada de Qwen3.5) |
| Parametros totales | no disponible (el nombre indica 4B; el campo safetensors del repo registra 1.550.888, dato no coherente con el nombre) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ3_M, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, Q3_K_M, Q3_K_L, small-IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix/weighted) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Mzansi-Qwen3.5-4B. Por el nombre se infiere una base Qwen3.5 de aproximadamente 4.000 millones de parametros, pero el repositorio no confirma ni el tipo de transformer, ni el numero de capas, ni la dimension oculta, ni si emplea atencion con sesgo lineal, decodificacion especulativa u otras innovaciones.

Respecto al entrenamiento, la model card no documenta volumen de tokens, composicion del dataset, ni si hubo fases de RLHF, DPO o instruction tuning. Lo unico verificable es el proceso de cuantizacion: las variantes se han generado con llama.cpp usando cuantizacion ponderada por matriz de importancia (imatrix), segun indican los metadatos `quantize_version: 2` y `output_tensor_quantised: 1`.

## Capacidades

- Generacion de texto: capacidad esperable en cualquier modelo de la familia Qwen, pero no verificada en este repositorio.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Despliegue en hardware de gama baja: las variantes IQ1_S, IQ1_M e IQ2 permiten ejecutar un modelo de ~4B en equipos con menos de 2 GB de RAM libre, util para prototipado en portatiles antiguos o Raspberry Pi.
- Pruebas de concepto offline: al ser GGUF, el modelo puede correr con llama.cpp sin conexion a internet, adecuado para entornos air-gapped.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 variantes del mismo modelo, lo que permite medir la degradacion de calidad entre IQ1 y Q6_K sobre una misma tarea.
- Fine-tuning posterior sobre dominio local: si el modelo base esta adaptado a un contexto sudafricano, podria servir como punto de partida para tareas de generacion de texto en ese dominio (no verificado).
- Integracion en aplicaciones de escritorio: mediante Ollama o llama.cpp, las variantes Q4_K_M y Q5_K_M caben en 4-6 GB de VRAM y permiten asistentes locales.
- Benchmarking de pipelines de cuantizacion: util para validar herramientas como imatrix frente a cuantizacion estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo de ~4B): IQ1_S/IQ1_M en torno a 1-1,5 GB; IQ2 en torno a 1,5-2 GB; Q3 en torno a 2-2,5 GB; Q4 en torno a 2,5-3 GB; Q5 en torno a 3-3,5 GB; Q6_K en torno a 3,5-4 GB. Estimaciones orientativas, no confirmadas por el autor.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 o A100 para las variantes mayores con contexto largo.
- Cabe en GPU de consumo: si, practicamente todas las variantes Q4 y Q5 caben en GPUs con 4-8 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Mzansi-Qwen3.5-4B-i1-GGUF | ~4B (segun nombre) | no disponible | no disponible | GGUF | Hugging Face |
| Qwen2.5-3B-Instruct-GGUF | 3B | 32.768 | Apache 2.0 | GGUF | Hugging Face, Ollama |
| Llama-3.2-3B-Instruct-GGUF | 3B | 128.000 | Llama 3.2 Community | GGUF | Hugging Face, Ollama |
| Phi-3.5-mini-instruct-GGUF | 3,8B | 128.000 | MIT | GGUF | Hugging Face, Ollama |

La comparativa es aproximada: el modelo evaluado no dispone de datos publicos de contexto, licencia ni benchmarks, por lo que la comparacion se limita a tamano y formato.

## Limitaciones y advertencias

- Ausencia total de documentacion: no hay model card descriptiva, ni paper, ni ficha tecnica del modelo base en este repositorio.
- Licencia no declarada: no se puede asumir uso comercial permitido; es imprescindible consultar el repositorio original de mrDayz antes de cualquier despliegue productivo.
- Incoherencia de parametros: el nombre indica 4B pero el campo safetensors registra 1.550.888; conviene verificar el modelo original.
- Riesgo de alucinacion: sin benchmarks ni evaluacion publicada, no se puede caracterizar la fiabilidad del modelo.
- Idiomas no declarados: no hay garantia de calidad en castellano ni en otros idiomas distintos del que se haya usado en el fine-tuning.
- Cuantizaciones muy agresivas (IQ1, IQ2): degradacion notable de calidad esperable; no recomendadas para produccion.
- Repositorio sin descargas ni likes: no hay evidencia de uso comunitario ni de validacion externa.
- Fecha de creacion futura (2026-12-04): dato anomalo que sugiere metadatos inconsistentes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mzansi-Qwen3.5-4B-i1-GGUF
- Modelo base: https://huggingface.co/mrDayz/Mzansi-Qwen3.5-4B
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
