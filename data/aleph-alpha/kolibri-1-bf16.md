# Aleph-Alpha/Kolibri-1-BF16

## Resumen

Bienenelfe 1 es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Aleph Alpha Research GmbH, con un enfoque deliberado en aleman e ingles. Con 78.103.074.560 parametros totales y solo 3.457.573.120 activos por token, el modelo busca ofrecer un rendimiento competitivo en razonamiento multi-paso, generacion de codigo y llamadas a herramientas manteniendo un coste computacional por token bajo. Se distribuye bajo licencia Apache 2.0 con pesos en bfloat16.

La arquitectura combina atencion de ventana deslizante y atencion global en una proporcion 4:1 (SWA:GQA), lo que permite extender el contexto mas alla de su longitud nativa de 262.144 tokens sin escalado posicional, habiendose validado hasta 1.048.576 tokens. El modelo fue entrenado sobre 20 billones de tokens de un corpus bilingue filtrado (aproximadamente 62,5% ingles, 23,9% aleman y 13,6% codigo), con fases adicionales de mid-training y extension de contexto largo.

El modelo es relevante en el ecosistema open weight europeo por su combinacion de tamano efectivo reducido, soporte explicito de modo de razonamiento y tool calling, y un tokenizador disenado especificamente para la estructura morfologica del aleman. Su publicacion se acompana de un informe tecnico en arXiv y de un blog de Aleph Alpha, y el autor es signatario del Codigo de Practicas GPAI de la UE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (50 capas, atencion 4:1 SWA:GQA) |
| Parametros totales | 78.103.074.560 |
| Parametros activos | 3.457.573.120 por token |
| Longitud de contexto | 1.048.576 tokens validados; 262.144 nativos; recomendado <=262.144 |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

Bienenelfe 1 es un transformer MoE de 50 capas con 384 expertos por capa, de los cuales 1 es compartido y 6 enrutados por token. Emplea atencion de ventana deslizante combinada con atencion global en proporcion 4:1, de modo que la mayoria de las capas atienden solo al contexto cercano y una minoria atiende a toda la secuencia. El codificador posicional se aplica unicamente en las capas de ventana deslizante, lo que permite extender el contexto sin escalado posicional. El entrenamiento uso Muon como optimizador y Exact Quantile Balancing para el enrutamiento de expertos.

El preentrenamiento se realizo sobre 20 billones de tokens de un corpus bilingue filtrado (62,5% ingles, 23,9% aleman, 13,6% codigo), combinando datos web curados, reformulaciones y traducciones sinteticas y fuentes de alta calidad. A esto se suman 3,44 billones de tokens en mid-training y 201.000 millones en una fase final de extension de contexto. Las secuencias de entrenamiento fueron de 16.384 tokens en preentrenamiento, 65.536 en mid-training y 262.144 en la fase de contexto largo. El postentrenamiento incluyo SFT con datos bilingues abiertos y sinteticos, y RL con una mezcla amplia de entornos que cubren razonamiento, uso agentico y seguimiento de instrucciones. El computo total fue de 6,4e23 FLOPs, con 768 NVIDIA B200 durante 21 dias en preentrenamiento (392.000 GPU-hora), 90.000 GPU-hora en mid-training y 10.000 GPU-hora en extension de contexto.

## Capacidades

- Generacion de texto y razonamiento multi-paso en aleman e ingles.
- Modo de razonamiento explicito, con etiquetas think, activable por el usuario.
- Llamadas a herramientas y function calling, con soporte para salidas estructuradas.
- Flujos agenticos multi-paso y orquestacion de APIs, ejecucion de codigo y busquedas.
- Generacion y asistencia de codigo (aproximadamente 13,6% del corpus de preentrenamiento es codigo).
- Procesamiento de documentos largos y generacion aumentada por recuperacion (RAG).
- Extraccion estructurada de informacion a partir de texto.
- Tokenizador adaptado a la estructura de palabras del aleman, con soporte de ingles sin degradacion.
- Capacidad de contexto largo validada hasta 1.048.576 tokens.
- No se mencionan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Asistentes conversacionales en aleman e ingles para atencion al cliente: el modelo mantiene conversaciones multi-turno con contexto de hasta 262.144 tokens recomendados, lo que permite conservar historiales extensos y documentacion de referencia en la misma ventana.
- Generacion de codigo en produccion: su soporte de tool calling y salidas estructuradas permite integrarlo en pipelines de CI/CD para revision de cambios, generacion de tests y ejecucion controlada de comandos.
- RAG sobre documentacion corporativa: el contexto largo validado hasta 1.048.576 tokens permite ingerir grandes volumenes de documentos internos y responder preguntas con evidencia citada.
- Procesamiento de documentos largos: contratos, informes tecnicos o expedientes administrativos en aleman, donde el tokenizador especializado reduce el coste por pagina frente a tokenizadores genericos.
- Orquestacion agentica de APIs: el modelo puede actuar como capa de orquestacion que decide que herramienta invocar, con validacion externa de resultados por parte del sistema llamante.
- Soporte a la decision en entornos regulados: generacion de borradores, resumenes de evidencia y opciones para revision humana, sin actuar como componente decisor autonomo.
- Herramientas internas de conocimiento e investigacion: busqueda semantica y sintesis sobre material propio de la organizacion en aleman e ingles.
- Extraccion estructurada de datos: conversion de texto no estructurado en JSON u otros formatos validables, aprovechando el modo de razonamiento para tareas de extraccion compleja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Huella de memoria del modelo: aproximadamente 156 GB en BF16 (tamano del repo: 156,2 GB).
- Minimo indicado por el autor: 4x A100 80 GB, 4x H100 SXM5, 2x H200, 1x B200 o 1x B300.
- Configuracion recomendada: 4x H100 SXM5, 2x H200, 2x B200 o 1x B300.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) en BF16; se requeriria cuantizacion agresiva no documentada por el autor.
- Opciones de despliegue: transformers (libreria indicada); no se confirman en la informacion disponible soportes especificos de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El autor recomienda contextos de hasta 262.144 tokens para despliegues sensibles a latencia o throughput y para tareas complejas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni especificaciones de modelos comparables que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Solo soporta aleman e ingles; no se declaran capacidades multilingues adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el autor recomienda revision humana de las salidas antes de actuar sobre ellas.
- El modelo esta disenado para colaboracion humano-IA, no para operacion autonoma sin supervision.
- El conocimiento implicito tiene fecha de corte el 18 de junio de 2026; informacion posterior requiere uso de herramientas.
- Aunque el contexto puede extenderse en teoria de forma arbitraria, la calidad y eficiencia solo se han validado hasta 1.048.576 tokens.
- El coste de memoria es elevado pese al bajo numero de parametros activos: es necesario mantener los 78.000 millones de parametros en memoria.
- No se documentan sesgos especificos en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor es signatario del Codigo de Practicas GPAI de la UE, lo que puede implicar obligaciones adicionales de transparencia en despliegues dentro de la UE.
- No se dispone de informacion sobre cuantizaciones oficiales ni sobre rendimiento medido en benchmarks publicos.

## Enlaces

- Hugging Face: https://huggingface.co/Aleph-Alpha/Kolibri-1-BF16
- Informe tecnico: https://arxiv.org/pdf/2610.31945
- Blog tecnico: https://aleph-alpha.com/en/blog/bienenelfe-has-landed-a-sovereign-open-weight-model/
- Referencia arXiv adicional: arxiv:2512.11614
- Referencia arXiv adicional: arxiv:2601.17858
- Codigo de Practicas GPAI de la UE: https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai
- Nueva version del modelo: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
