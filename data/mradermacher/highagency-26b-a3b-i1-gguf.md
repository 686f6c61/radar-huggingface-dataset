# mradermacher/HighAgency-26B-A3B-i1-GGUF

## Resumen

HighAgency-26B-A3B-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base HighAgency-26B-A3B, publicado por OpenAsym. El modelo base emplea una arquitectura de mezcla de expertos (MoE) con 26.070.385.152 parametros totales y, segun la nomenclatura "A3B", aproximadamente 3.000 millones de parametros activos por token, lo que lo situa en la categoria de modelos eficientes en inferencia pese a su tamano total. El repositorio contiene unicamente los pesos cuantizados en formato GGUF, no el modelo original en safetensors.

Este repositorio es relevante para desarrolladores que necesitan ejecutar un modelo MoE de 26B parametros en hardware de consumo o en servidores con VRAM limitada, ya que las cuantizaciones i1 (imatrix) permiten reducir el peso en disco y memoria a costa de cierta perdida de calidad. El repo ocupa 23,8 GB e incluye un amplio espectro de cuantizaciones, desde IQ1_S hasta Q6_K, lo que cubre desde entornos muy restringidos hasta despliegues de mayor fidelidad.

La model card del repositorio no proporciona informacion sobre licencia, idiomas, pipeline ni datos de entrenamiento del modelo base; la informacion disponible se limita a los metadatos del repositorio, el tamano de parametros y la lista de cuantizaciones generadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, segun nomenclatura del modelo base; detalles no disponibles |
| Parametros totales | 26.070.385.152 |
| Parametros activos | Aproximadamente 3.000 millones (inferido de "A3B"); no confirmado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base esta en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base HighAgency-26B-A3B. Por la nomenclatura "26B-A3B" y el recuento de parametros totales (26.070.385.152), se trata de un modelo de mezcla de expertos con aproximadamente 26.000 millones de parametros totales y alrededor de 3.000 millones activos por token, un patron habitual en modelos MoE disenados para reducir el coste computacional por token manteniendo una capacidad total elevada.

El repositorio de mradermacher no contiene informacion sobre el dataset de entrenamiento, el numero de tokens procesados, la composicion de datos ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Las cuantizaciones se generaron con el metodo i1 (imatrix), que utiliza una matriz de importancia calculada sobre datos de calibracion para minimizar la perdida de calidad en cuantizaciones de baja precision; la model card indica que se trata de cuantizaciones ponderadas por imatrix del modelo OpenAsym/HighAgency-26B-A3B.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" del repositorio indica que el modelo esta orientado a dialogos multi-turno.
- Razonamiento y generacion de texto general: capacidades esperables de un modelo MoE de 26B parametros, si bien no se documentan en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se declaran idiomas en el repositorio.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar un MoE de 26B parametros en GPUs con 12-16 GB de VRAM, lo que facilita pruebas locales de un modelo de gran capacidad total sin infraestructura dedicada.
- Servicios conversacionales autoalojados: el tag "conversational" y el formato GGUF lo hacen adecuado para integrarse en servidores de inferencia como llama.cpp u Ollama para atencion al cliente o asistentes internos, siempre que se valide la calidad de la cuantizacion elegida.
- Prototipado rapido en CPU: las cuantizaciones IQ2 e IQ1 reducen el peso del modelo lo suficiente para ejecutarlo en CPU con RAM moderada, util para experimentacion y evaluacion inicial antes de invertir en GPU.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 variantes de cuantizacion, lo que permite medir el impacto de la precision en tareas concretas y elegir el equilibrio adecuado entre calidad y recursos.
- Investigacion sobre modelos MoE eficientes: con aproximadamente 3.000 millones de parametros activos, el modelo permite estudiar el comportamiento de arquitecturas MoE en entornos con presupuesto computacional limitado.
- Integracion en pipelines de generacion de texto por lotes: el formato GGUF es compatible con herramientas de inferencia ampliamente adoptadas, lo que facilita su incorporacion en flujos de procesamiento de documentos o resumenes, previa validacion de la calidad del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Las variantes IQ1_S e IQ2_XXS pueden ocupar del orden de 7-9 GB, mientras que Q6_K se aproxima a los 22-24 GB; Q4_K_M se situa en torno a 15-17 GB (estimaciones basadas en el tamano del repo de 23,8 GB y el recuento de parametros, no confirmadas por el autor).
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q5/Q6; RTX 4080, 4070 Ti o 3090 (16-24 GB) para Q4; GPUs de 8-12 GB para cuantizaciones IQ2/IQ3; A100 o H100 para despliegues de mayor fidelidad y concurrencia.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones Q4 e inferiores; las variantes Q5 y Q6 requieren 24 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia, aunque no se detalla cuales.
- Latencia y throughput estimados: no disponibles; dependeran de la cuantizacion, el hardware y el backend.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa rigurosa. Como referencia estructural, un MoE de 26B totales y aproximadamente 3B activos se situa en la misma categoria que otros MoE eficientes de tamano medio, pero no se dispone de datos verificados para comparar parametros, contexto, rendimiento ni licencia.

## Limitaciones y advertencias

- La model card no declara licencia, lo que impide confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base OpenAsym/HighAgency-26B-A3B antes de cualquier despliegue en produccion.
- No se documentan los idiomas soportados; el rendimiento en castellano es incierto y debe evaluarse empiricamente.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni datos de entrenamiento, por lo que no pueden evaluarse estos riesgos a priori.
- Las cuantizaciones de baja precision (IQ1, IQ2) degradan la calidad de forma notable; para produccion se recomienda Q4_K_M o superior y validar con tareas representativas.
- El repositorio contiene unicamente pesos GGUF; no incluye el modelo original ni herramientas de evaluacion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- La fecha de creacion del repositorio (2026-12-09) y la ausencia de documentacion adicional limitan la confianza en los metadatos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/HighAgency-26B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/OpenAsym/HighAgency-26B-A3B
