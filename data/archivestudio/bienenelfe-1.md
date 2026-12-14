# ArchiveStudio/Bienenelfe-1

## Resumen

Bienenelfe-1 es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Aleph Alpha Research GmbH, con un enfoque deliberado en aleman e ingles. Se trata de un transformer de 50 capas con 78.103.074.560 parametros totales, de los cuales solo 3.457.573.120 se activan por token, lo que reduce el coste computacional por token manteniendo la capacidad de un modelo mucho mayor. El modelo soporta un modo de razonamiento explicito y tool calling, y esta optimizado para contexto largo y eficiencia de inferencia.

La relevancia de Bienenelfe-1 radica en su propuesta de "soberania" en pesos abiertos para el espacio linguistico germanoparlante, con una licencia Apache 2.0 que permite uso comercial sin restricciones adicionales. Su longitud de contexto nativa es de 262.144 tokens, aunque el autor ha validado calidad y eficiencia de servicio hasta 1.048.576 tokens. Emplea pesos en float8_e4m3fn con cuantizacion por bloques de 128x128 y cache KV en FP8, lo que reduce la huella de memoria a aproximadamente 78 GB.

El modelo fue entrenado sobre 20 billones de tokens de un corpus bilingue filtrado (aproximadamente 62,5% ingles, 23,9% aleman y 13,6% codigo), con fases posteriores de mid-training (3,44 billones de tokens) y extension de contexto largo (201.000 millones de tokens). Su fecha de lanzamiento es el 3 de octubre de 2026 y su corte de conocimiento se situa en junio de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de 50 capas con atencion 4:1 SWA:GQA |
| Parametros totales | 78.103.074.560 (78B) |
| Parametros activos | 3.457.573.120 (3,46B) por token |
| Longitud de contexto | 262.144 tokens nativos; validado hasta 1.048.576 tokens; recomendado <=262.144 |
| Tipos de cuantizacion | FP8 (float8_e4m3fn) con bloques 128x128 y activaciones cuantizadas dinamicamente; embeddings, LM head, norms y router MoE en bfloat16 |
| Idiomas soportados | Aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); repo de 78,9 GB |
| Expertos por capa | 384 (1 compartido + 6 enrutados) |
| Cache KV | FP8 |
| Corte de conocimiento | 18 de junio de 2026 (EN y DE) |
| Fecha de lanzamiento | 3 de octubre de 2026 |

## Arquitectura y entrenamiento

Bienenelfe-1 es un transformer MoE de 50 capas que combina atencion de ventana deslizante (SWA) y atencion con query agrupada (GQA) en una proporcion 4:1. Cada capa contiene 384 expertos, de los cuales 1 es compartido y 6 se enrutan por token. El entrenamiento empleo Muon y Exact Quantile Balancing para estabilizar el enrutamiento y el equilibrio de carga entre expertos. La codificacion posicional se aplica unicamente en las capas de ventana deslizante, lo que permite extender el contexto mas alla de la longitud nativa sin escalado posicional, en principio a longitudes arbitrarias.

El preentrenamiento se realizo sobre 20 billones de tokens de un corpus bilingue filtrado (62,5% ingles, 23,9% aleman, 13,6% codigo), combinando datos web curados, reescrituras y traducciones sinteticas y fuentes de alta calidad. Posteriormente se aplico un mid-training de 3,44 billones de tokens y una fase final de extension de contexto largo de 201.000 millones de tokens, partiendo de secuencias de 16.384 tokens, pasando por 65.536 y alcanzando 262.144 tokens nativos. El post-entrenamiento incluyo SFT con datos bilingues filtrados (open source y sinteticos) y RL sobre un conjunto amplio de entornos que cubren razonamiento, uso agentico y seguimiento de instrucciones. El computo total se estima en 6,4e23 FLOPS, con 768 NVIDIA B200 (96 nodos HGX 8xB200) durante 21 dias en preentrenamiento (392.000 GPU-hora), 5 dias en mid-training (90.000 GPU-hora) y 13 horas en la fase de contexto largo (10.000 GPU-hora).

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de razonamiento explicito (etiquetas think).
- Tool calling y function calling para orquestacion de APIs, ejecucion de codigo y busquedas.
- Razonamiento agentico multi-paso en flujos de trabajo con validacion humana.
- Procesamiento de documentos largos y recuperacion aumentada (RAG) gracias a su contexto nativo de 262.144 tokens.
- Generacion de codigo y extraccion estructurada de datos.
- Capacidades bilingues limitadas a aleman e ingles, con tokenizador adaptado a la estructura morfologica del aleman.
- Salida estructurada para integracion en pipelines.
- Modo conversacional multi-turno.

## Casos de uso

- Asistentes conversacionales en aleman e ingles: el modelo mantiene conversaciones multi-turno con contexto de hasta 262.144 tokens, adecuado para atencion al cliente o asistencia interna donde el historial es extenso.
- Procesamiento de documentos largos: contratos, informes o expedientes de cientos de miles de tokens pueden ingerirse en una sola pasada gracias a la ventana nativa y a la extension validada hasta 1.048.576 tokens.
- RAG sobre material propio de una organizacion: el modelo responde preguntas sobre corpus internos, combinando recuperacion con razonamiento multi-paso y citando evidencia.
- Orquestacion agentica con tool calling: integrado en capas de orquestacion que invocan APIs, ejecutan codigo o lanzan busquedas, con validacion de resultados por el sistema llamante.
- Generacion y revision de codigo: el 13,6% del corpus de entrenamiento es codigo y el modelo soporta tool calling, lo que permite integrarlo en pipelines de CI/CD para revisiones automatizadas con supervision humana.
- Extraccion estructurada de informacion: conversion de texto no estructurado en JSON u otros formatos para ingestion en bases de datos, con salida validada por el sistema receptor.
- Apoyo a la decision (decision-support): el modelo surface evidencia y redacta opciones para que un humano decida, sin actuar como componente decisor autonomo.
- Herramientas internas de conocimiento e investigacion en entornos germanoparlantes, donde el tokenizador especifico mejora la eficiencia en aleman.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Huella de memoria del modelo: aproximadamente 78 GB con pesos FP8.
- Minimo: 2x A100 80 GB, 2x H100 SXM5, 1x H200, 1x B200 o 1x B300.
- Recomendado: 2x H100 SXM5, 2x H200, 1x B200 o 1x B300.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU consumer; requiere hardware de centro de datos.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles segun tag `endpoints_compatible`. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor recomienda contextos <=262.144 tokens para eficiencia de servicio y tareas complejas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa fiable. Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; el corpus bilingue (62,5% EN, 23,9% DE) puede introducir sesgos de dominio y culturales no cuantificados.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion; el modelo esta pensado para revision humana antes de actuar sobre sus salidas.
- Limitaciones de idioma: solo soporta aleman e ingles; no se garantiza calidad en otras lenguas.
- Limitaciones de contexto: aunque se valida hasta 1.048.576 tokens, el autor recomienda <=262.144 para eficiencia y tareas complejas; el rendimiento mas alla de esa longitud no esta cuantificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales; no se declara Acceptable Use Policy (n/a, cf. Responsible Use). Aleph Alpha es firmante del Codigo de Practica GPAI de la UE.
- Caveat de produccion: el modelo no esta disenado para operacion autonoma sin supervision; en sistemas de decision debe situarse en el lado advisory.
- Memoria: aunque solo se activan 3,46B parametros por token, el modelo completo (78 GB) debe residir en memoria, lo que limita el despliegue a hardware de centro de datos.
- Existe una version posterior (Aleph-Alpha/Bienenelfe-1.1) indicada en la model card; esta ficha corresponde a Bienenelfe-1.

## Enlaces

- Hugging Face: https://huggingface.co/ArchiveStudio/Bienenelfe-1
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-1-BF16
- Version posterior: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Tech report: https://arxiv.org/pdf/2610.31945
- Tech blog: https://aleph-alpha.com/en/blog/bienenelfe-has-landed-a-sovereign-open-weight-model/
- Codigo de Practica GPAI (UE): https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai
- Referencias arXiv adicionales citadas en tags: arxiv:2512.11614, arxiv:2601.17858
