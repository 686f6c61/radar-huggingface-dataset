# ArchiveStudio/Bienenelfe-1.1

## Resumen

Bienenelfe 1.1 es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Aleph Alpha Research GmbH, centrado en razonamiento multi-paso y uso como asistente en aleman e ingles. Es el sucesor de Bienenelfe 1 y anade atencion dispersa (sparse attention) para abaratar el coste de contextos largos, manteniendo el modo de razonamiento explicito y el soporte de tool calling de la version anterior.

El modelo cuenta con 75.112.665.344 parametros totales, de los cuales solo 3.439.874.304 estan activos por token, lo que reduce el coste computacional por token manteniendo la capacidad de un modelo mucho mayor. Su contexto nativo es de 262.144 tokens, extensible hasta 1.048.576 tokens, aunque el autor recomienda no superar los 262.144 tokens en tareas complejas.

Es relevante ahora porque combina un rendimiento agregado del 73,2% en el conjunto de benchmarks del autor con un coste de 0,21 GPU-horas por cada 1.000 tareas de evaluacion, situandose en la frontera de Pareto frente a modelos como Qwen3.8 Flash Next, y muy por delante de la version 1.0 en eficiencia (66,6% a 0,72 GPU-horas). Se distribuye bajo licencia Apache 2.0 con pesos en safetensors y cuantizaciones GGUF disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (Transformer con 2 capas densas seguidas de 48 capas MoE) |
| Parametros totales | 75.112.665.344 (75B) |
| Parametros activos | 3.439.874.304 (3,44B) por token |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.048.576 tokens (recomendado <=262.144) |
| Tipos de cuantizacion | GGUF (cuantizaciones publicadas en Aleph-Alpha/Bienenelfe-1.1-GGUF); pesos en fp8 segun tags |
| Idiomas soportados | Aleman (de) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 77,5 GB); GGUF en repo separado |

## Arquitectura y entrenamiento

Bienenelfe 1.1 es un transformer con 2 capas densas iniciales seguidas de 48 capas MoE. Cada capa MoE dispone de 384 expertos enrutados, de los que se seleccionan 6 por token, mas 1 experto compartido. La atencion combina una proporcion 4:1 de ventana deslizante (sliding-window) frente a atencion dispersa, lo que permite abaratar el procesamiento de contextos largos concentrando la mayoria de capas en texto cercano. El entrenamiento emplea Muon como optimizador y Exact Quantile Balancing para el enrutamiento de expertos.

El modelo parte de un checkpoint de mid-training de Bienenelfe 1 (entrenado con 20T tokens de pre-entrenamiento y 3,42T de mid-training) y continua con 805B tokens adicionales de mid-training disperso y 201B tokens de contexto largo. El post-entrenamiento combina una mezcla SFT de datos bilingues filtrados (open source y sinteticos) y una fase de RL con entornos que cubren razonamiento, uso agentico y seguimiento de instrucciones. El computo total de las fases propias de la version 1.1 asciende a 5,52x10^22 FLOPs, excluyendo los 5,65x10^23 FLOPs heredados del entrenamiento base. El corte de conocimiento es el 18 de junio de 2026 para ambos idiomas.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de razonamiento explicito (etiquetas think).
- Programacion y generacion de codigo.
- Tool calling y function calling para integracion en sistemas con herramientas externas.
- Razonamiento agentico multi-paso y seguimiento de instrucciones en entornos con RL.
- Extraccion estructurada de informacion y procesamiento de documentos largos.
- Recuperacion aumentada (RAG) sobre contextos de hasta 262.144 tokens (1.048.576 en modo extendido).
- Capacidades multilingues limitadas a aleman e ingles.
- Uso de informacion posterior al corte de conocimiento mediante herramientas externas.

## Casos de uso

- Asistente en aleman e ingles: el modelo esta disenado especificamente para ambos idiomas, con corte de conocimiento comun, lo que lo hace adecuado para atencion al cliente y asistentes corporativos bilingues en la region DACH.
- RAG sobre documentacion extensa: con 262.144 tokens de contexto nativo puede ingerir manuales, contratos o bases de conocimiento completas en una sola llamada, reduciendo la necesidad de fragmentacion.
- Procesamiento de documentos largos: informes financieros, expedientes legales o transcripciones de reuniones de cientos de miles de tokens, con la advertencia de mantener el contexto dentro del rango nativo para tareas complejas.
- Agentes con tool calling: integracion en pipelines donde el modelo decide que herramienta invocar (APIs, busquedas, calculadoras) y encadena varios pasos, gracias a su entrenamiento con RL en entornos agenticos.
- Generacion de codigo en produccion: soporta function calling y puede integrarse en flujos de CI/CD o asistentes de IDE, con un coste por token bajo derivado de sus 3,44B parametros activos.
- Extraccion estructurada de datos: conversion de texto no estructurado en JSON u otros formatos mediante instrucciones, aprovechando el modo de razonamiento para tareas de validacion.
- Despliegue con coste controlado: su perfil de 73,2% de rendimiento agregado a 0,21 GPU-horas por 1.000 tareas lo hace apto para servicios de alto volumen donde el coste de inferencia es critico.

## Benchmarks y rendimiento

| Metrica | Bienenelfe 1.1 | Bienenelfe 1.0 | Qwen3.8 Flash Next | GLM-5.3 Flash | Qwen3.8 27B |
|---|---|---|---|---|---|
| Puntuacion agregada | 73,2% | 66,6% | en frontera de Pareto con 1.1 | no disponible (coste 2,49 GPU-h) | no disponible (coste 1,97 GPU-h) |
| GPU-horas por 1.000 tareas | 0,21 | 0,72 | no disponible | 2,49 | 1,97 |

Los benchmarks se ponderan con ingles y aleman al 50% cada uno. El coste se modelo con vLLM 0.33 sobre un nodo de 8xB200 con pesos de 8 bits (GPT-OSS 120B con sus propios pesos MXFP4), midiendo throughput en ocho longitudes de contexto (1k, 2k, 4k, 16k, 32k, 64k, 128k y 256k tokens) e interpolando entre ellas. No se han publicado en la informacion disponible resultados desagregados por benchmark individual (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- Huella de memoria del modelo: aproximadamente 77,6 GB.
- Minimo: 2x H100 SXM5, 2x H200, 1x B200 o 1x B300.
- Recomendado: 4x H100 SXM5, 2x H200, 2x B200 o 1x B300.
- No cabe en GPUs de consumo convencionales (RTX 4090, 24 GB) sin cuantizacion agresiva; las cuantizaciones GGUF publicadas permiten reducir la huella, pero el modelo completo en precision alta requiere hardware de centro de datos.
- Despliegue: libreria vLLM (etiqueta oficial del repo); tambien disponible via llama.cpp/Ollama usando los GGUF de Aleph-Alpha/Bienenelfe-1.1-GGUF.
- Throughput medido con vLLM 0.33 en un nodo 8xB200; se probaron layouts TP1, TP2, TP4, TP8, DP4+EP4, DP8+EP8, DP4xTP2+EP8, DP2xTP4+EP8 y TP8+EP8, conservando el mas rapido por modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento agregado | Coste (GPU-h/1.000 tareas) | Licencia |
|---|---|---|---|---|---|
| Bienenelfe 1.1 | 75B totales / 3,44B activos | 262.144 (hasta 1.048.576) | 73,2% | 0,21 | Apache 2.0 |
| Bienenelfe 1.0 | no disponible en la informacion | no disponible | 66,6% | 0,72 | Apache 2.0 |
| Qwen3.8 Flash Next | no disponible | no disponible | en frontera de Pareto con 1.1 | no disponible | no disponible |
| GLM-5.3 Flash | no disponible | no disponible | no disponible | 2,49 | no disponible |
| Qwen3.8 27B | 27B (por nombre) | no disponible | no disponible | 1,97 | no disponible |

Los datos de comparacion proceden exclusivamente del grafico de coste publicado en la model card; no se dispone de especificaciones detalladas de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta aleman e ingles; no se garantiza calidad en otros idiomas.
- El contexto maximo de 1.048.576 tokens puede degradar la calidad en tareas complejas; el autor recomienda no superar los 262.144 tokens nativos.
- El corte de conocimiento es el 18 de junio de 2026; la informacion posterior solo es accesible mediante herramientas externas.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en modo de razonamiento sin verificacion externa.
- El modelo completo debe residir en memoria aunque solo active 3,44B parametros por token, lo que encarece el despliegue frente a modelos densos de tamano similar.
- Aleph Alpha es firmante del Codigo de Practica de GPAI de la UE, con directrices de uso responsable publicadas en un documento separado.
- Aunque la licencia es Apache 2.0, se recomienda revisar el documento de uso responsable antes de integrar el modelo en sistemas de produccion.
- No se han publicado en la informacion disponible datos desagregados de sesgos ni evaluaciones por subgrupo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArchiveStudio/Bienenelfe-1.1
- Cuantizaciones GGUF: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1-GGUF
- Blog post de Bienenelfe 1.1: https://aleph-alpha.com/en/blog/bienenelfe-1-1/
- Tech report de Bienenelfe 1: https://arxiv.org/pdf/2610.31945
- Documento de uso responsable: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1/blob/main/RESPONSIBLE_USE.md
- Codigo de Practica GPAI de la UE: https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai
- Referencias arXiv adicionales: arxiv:2512.11614, arxiv:2601.17858
