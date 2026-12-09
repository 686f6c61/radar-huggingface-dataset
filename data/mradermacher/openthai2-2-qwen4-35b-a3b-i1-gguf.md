# mradermacher/OpenThai2.2-Qwen4-35b-a3b-i1-GGUF

## Resumen

OpenThai2.2-Qwen4-35b-a3b-i1-GGUF es una distribucion de cuantizaciones GGUF generada por mradermacher a partir del modelo base iapp/OpenThai2.2-Qwen4-35b-a3b. No se trata de un modelo entrenado desde cero, sino de una conversion a formatos cuantizados optimizados para inferencia local con llama.cpp y ecosistemas compatibles, empleando tecnicas de imatrix (importance matrix) para preservar la calidad en cuantizaciones agresivas.

El modelo base combina la nomenclatura de Qwen (familia de referencia) con el sufijo a3b, que sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 3 mil millones de parametros activos por token, sobre un total declarado de 56.376.690.560 parametros en safetensors (unos 56,4 mil millones). El nombre OpenThai2.2 indica un ajuste orientado al idioma tailandes, probablemente construido sobre una base Qwen.

La relevancia de esta publicacion radica en que ofrece el modelo en multiples niveles de cuantizacion (desde IQ1_S hasta Q6_K), lo que permite desplegarlo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta servidores con aceleradores de datacenter. El repositorio ocupa 89,3 GB y no registra descargas ni likes en el momento de la consulta, lo que indica una publicacion reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (inferida del sufijo a3b); detalles no disponibles |
| Parametros totales | 56.376.690.560 (56,4 mil millones) |
| Parametros activos | aproximadamente 3 mil millones (inferido del sufijo a3b) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible (nombre sugiere tailandes e ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix); el base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en la documentacion proporcionada. El sufijo a3b y el recuento de parametros (56,4 mil millones totales) apuntan a una arquitectura de mezcla de expertos con activacion dispersa de aproximadamente 3 mil millones de parametros por token, patron habitual en modelos como Qwen MoE. No obstante, este dato es una inferencia a partir de la nomenclatura y no una confirmacion tecnica.

En cuanto al entrenamiento, la model card no aporta informacion sobre volumen de tokens, composicion del dataset ni procesos de alineacion (RLHF, DPO). El repositorio describe unicamente el proceso de cuantizacion: conversion a formato GGUF (convert_type: hf, quantize_version: 2) y generacion de cuantizaciones ponderadas con imatrix, una tecnica que calcula una matriz de importancia a partir de datos de calibracion para reducir la perdida de calidad en niveles de compresion altos.

## Capacidades

- Generacion de texto conversacional: la etiqueta conversational sugiere ajuste para dialogos multi-turno.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen, si bien no se documentan explicitamente.
- Soporte multilingue: el nombre OpenThai2.2 indica enfasis en tailandes; el resto de idiomas no esta confirmado.
- Inferencia local: al estar en formato GGUF, es compatible con llama.cpp, Ollama y otros motores que consumen este formato.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Despliegue en hardware de consumo: las cuantizaciones IQ2 e IQ3 permiten ejecutar un modelo de 56,4 mil millones de parametros en GPUs con 16-24 GB de VRAM, algo inviable con los pesos completos en FP16.
- Asistente conversacional en tailandes: el ajuste OpenThai2.2 lo hace adecuado para atencion al cliente o chatbots orientados al mercado tailandes, aunque la calidad debe validarse empiricamente.
- Prototipado rapido con Ollama: al publicarse en GGUF, puede cargarse directamente en Ollama para pruebas de concepto sin infraestructura dedicada.
- Servicio de inferencia con llama.cpp server: permite exponer una API compatible con OpenAI para integrar el modelo en aplicaciones existentes.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye mas de 20 variantes, lo que facilita estudios de degradacion de calidad frente a tamano en un mismo modelo.
- Procesamiento por lotes en CPU o GPU mixta: las cuantizaciones Q4_0 y Q4_1 son adecuadas para entornos sin aceleracion dedicada completa.
- Investigacion sobre modelos MoE con activacion dispersa: el modelo permite experimentar con tecnicas de inferencia eficiente en arquitecturas de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (aproximada, para 56,4 mil millones de parametros):
  - IQ1_S / IQ2_XXS: en torno a 16-20 GB.
  - Q3_K_M / IQ3_M: en torno a 24-28 GB.
  - Q4_K_M: en torno a 32-36 GB.
  - Q6_K: en torno a 46-50 GB.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q3 o inferiores; A100 40 GB o H100 80 GB para Q4_K_M y Q6_K con contexto amplio.
- GPU de consumo: si, las variantes IQ1 a Q3 caben en RTX 4090, RTX 3090 o incluso GPUs de 16 GB con cuantizaciones muy agresivas.
- Opciones de despliegue: llama.cpp, Ollama, llama-cpp-python y servidores compatibles con GGUF; vLLM y TGI no consumen GGUF de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenThai2.2-Qwen4-35b-a3b (este) | 56,4 mil millones (aprox. 3 mil millones activos) | no disponible | no disponible | GGUF | Enfocado a tailandes, cuantizaciones imatrix |
| iapp/OpenThai2.2-Qwen4-35b-a3b | 56,4 mil millones | no disponible | no disponible | safetensors | Modelo base sin cuantizar |
| Qwen MoE de referencia | variable | variable | variable | safetensors, GGUF | Base arquitectonica probable; datos no confirmados |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial sin consultar el repositorio del modelo base.
- Sin datos de benchmarks: no hay evidencia publicada sobre la calidad del ajuste OpenThai2.2 ni sobre la degradacion introducida por cada cuantizacion.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Sesgos: no documentados; el enfasis en tailandes puede reducir el rendimiento en otros idiomas.
- Idiomas: la cobertura multilingue no esta confirmada; el uso fuera de tailandes e ingles es incierto.
- Cuantizaciones agresivas (IQ1, IQ2): pueden degradar notablemente la coherencia y el razonamiento; se recomienda validar con tareas reales antes de produccion.
- Repositorio sin descargas ni validacion comunitaria: no hay evidencia de uso en produccion ni informes de terceros.
- Fecha de creacion futura en los metadatos (2026): conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/OpenThai2.2-Qwen4-35b-a3b-i1-GGUF
- Modelo base: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b
