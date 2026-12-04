# Aleph-Alpha/Kolibri-1.1

## Resumen

Bienenelfe 1.1 es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Aleph Alpha Research GmbH, centrado en razonamiento multi-paso y uso como asistente en aleman e ingles. Es el sucesor de Bienenelfe 1 y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones de atribucion mas alla de las habituales. Con 75.112 millones de parametros totales y solo 3.44 mil millones activos por token, el modelo busca un equilibrio entre capacidad y coste de servicio: la fraccion activa mantiene el coste computacional por token bajo, mientras que la memoria necesaria para alojar todos los expertos es el principal requisito de hardware.

La arquitectura combina dos capas densas iniciales con 48 capas MoE que contienen 384 expertos enrutados, de los cuales se seleccionan 6 por token, mas un experto compartido. Incorpora atencion dispersa (sparse attention) con una proporcion 4:1 entre ventana deslizante y atencion dispersa, lo que abarata el procesamiento de contextos largos. La longitud de contexto nativa es de 262.144 tokens, ampliable hasta 1.048.576, aunque el propio autor recomienda no superar los 262.144 en tareas complejas.

El modelo anade respecto a su predecesor un modo de razonamiento explicito y soporte de tool calling, y se posiciona en la frontera de Pareto entre rendimiento y coste de servicio segun las mediciones del autor. Es relevante ahora porque ofrece una alternativa europea, con licencia permisiva y enfocada en aleman, a los modelos MoE de gran escala de otros proveedores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE: 2 capas densas + 48 capas MoE (384 expertos enrutados, 6 seleccionados por token, 1 experto compartido); atencion 4:1 ventana deslizante / atencion dispersa |
| Parametros totales | 75.112.665.344 (75B) |
| Parametros activos | 3.439.874.304 (3.44B) por token |
| Longitud de contexto | 262.144 tokens nativo; hasta 1.048.576 tokens (recomendado <=262.144) |
| Tipos de cuantizacion | FP8 en el repo principal; cuantizaciones GGUF en repo separado |
| Idiomas soportados | Aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo de cuantizaciones) |

## Arquitectura y entrenamiento

El modelo es un transformer con 2 capas densas seguidas de 48 capas MoE. Cada capa MoE dispone de 384 expertos enrutados, de los que se activan 6 por token, mas un experto compartido siempre activo; esto da lugar a 3.44B parametros activos sobre un total de 75B. La atencion combina ventana deslizante y atencion dispersa en proporcion 4:1, disenada para reducir el coste de los contextos largos manteniendo la calidad en el texto cercano. El entrenamiento emplea el optimizador Muon y la tecnica Exact Quantile Balancing para el enrutamiento de expertos.

El entrenamiento parte de un checkpoint de Bienenelfe 1 tras 20T tokens de preentrenamiento y 3.42T de mid-training. Sobre esa base se anaden 805B tokens de mid-training con atencion dispersa y 201B tokens de contexto largo. El post-entrenamiento incluye una fase de SFT con datos bilingues filtrados (mezcla de datasets abiertos y datos sinteticos) y una fase de RL sobre un conjunto amplio de entornos que cubren razonamiento, uso agentico y seguimiento de instrucciones. El coste computacional declarado para las fases propias de la version 1.1 es de 5.52x10^22 FLOPs, sin contar el entrenamiento heredado de Bienenelfe 1 (5.65x10^23 FLOPs hasta el checkpoint base). El corte de conocimiento es el 18 de junio de 2026 en ambos idiomas.

## Capacidades

- Generacion de texto conversacional en aleman e ingles.
- Razonamiento multi-paso con modo de razonamiento explicito (etiquetas think).
- Generacion y comprension de codigo.
- Tool calling / function calling para integracion con APIs y entornos externos.
- Comportamiento agentico: planificacion y ejecucion de tareas en varios pasos con entornos de RL especificos.
- Extraccion estructurada de informacion a partir de texto.
- Procesamiento de documentos largos y RAG gracias a su contexto nativo de 262.144 tokens.
- Capacidad multilingue limitada a aleman e ingles.

## Casos de uso

- Asistencia en atencion al cliente en aleman e ingles: el modelo puede mantener conversaciones multi-turno con contexto largo (hasta 262.144 tokens) e integrarse mediante tool calling con sistemas de tickets o CRM para consultar pedidos y estado de cuentas.
- Generacion de codigo en produccion: soporta tool calling y puede conectarse a pipelines de CI/CD para generar parches, revisar diffs o ejecutar pruebas a traves de herramientas externas, con el modo de razonamiento activado en tareas complejas.
- RAG sobre documentacion corporativa extensa: su ventana nativa permite incluir manuales, contratos o normativas completas en el contexto sin fragmentacion agresiva, reduciendo perdida de informacion entre trozos.
- Agentes autonomos de investigacion: combinando razonamiento multi-paso y tool calling, el modelo puede planificar busquedas, consultar fuentes externas y sintetizar resultados en un unico flujo.
- Extraccion estructurada de datos: conversion de facturas, informes o correos en JSON u otros formatos definidos, aprovechando el seguimiento de instrucciones reforzado con RL.
- Asistente interno bilingue para empresas alemanas: al estar entrenado especificamente en aleman e ingles y bajo Apache 2.0, encaja en despliegues on-premise con requisitos de soberania de datos.
- Procesamiento de expedientes legales o administrativos largos: la extension a 1.048.576 tokens permite analizar conjuntos documentales muy grandes, aunque con posible perdida de calidad mas alla de 262.144 tokens.

## Benchmarks y rendimiento

Segun la informacion del autor, Bienenelfe 1.1 obtiene una puntuacion global ponderada del 73,2 % en su suite de evaluacion, frente al 66,6 % de Bienenelfe 1.0, con un coste de 0,21 horas-GPU por cada 1.000 tareas de evaluacion frente a 0,72 del predecesor (3,4 veces menos). El modelo se situa en la frontera de Pareto junto a Qwen3.8 Flash Next. No se detallan en la informacion disponible los resultados desglosados por benchmark individual (MMLU, HumanEval, GSM8K u otros).

| Metrica | Bienenelfe 1.1 | Bienenelfe 1.0 | Qwen3.8 Flash Next | GLM-5.3 Flash | Qwen3.8 27B |
|---|---|---|---|---|---|
| Puntuacion global ponderada | 73,2 % | 66,6 % | en frontera de Pareto | fuera de eje (>1,3) | fuera de eje (>1,3) |
| Horas-GPU / 1.000 tareas | 0,21 | 0,72 | no disponible | 2,49 | 1,97 |

Las mediciones de coste se realizaron con vLLM 0.33 sobre un nodo de 8xB200 con pesos de 8 bits, midiendo throughput en ocho longitudes de contexto (1k a 256k tokens) y probando varias configuraciones de paralelismo (TP, DP, EP).

## Requisitos de hardware

- Huella de memoria del modelo: aproximadamente 77,6 GB.
- Minimo recomendado por el autor: 2x H100 SXM5, 2x H200, 1x B200 o 1x B300.
- Configuracion recomendada: 4x H100 SXM5, 2x H200, 2x B200 o 1x B300.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) en precision completa; las cuantizaciones GGUF del repo separado podrian permitir despliegues en configuraciones multi-GPU de consumo, aunque no se detallan requisitos especificos.
- Opciones de despliegue: vLLM (libreria oficial del repo), llama.cpp u Ollama mediante los GGUF publicados.
- Throughput y latencia: el autor reporta 0,21 horas-GPU por 1.000 tareas de evaluacion en 8xB200 con pesos de 8 bits; no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Rendimiento (score ponderado) | Coste (h-GPU/1k tareas) |
|---|---|---|---|---|---|
| Bienenelfe 1.1 | 75B / 3.44B | 262.144 (hasta 1.048.576) | Apache 2.0 | 73,2 % | 0,21 |
| Bienenelfe 1.0 | no disponible | no disponible | Apache 2.0 | 66,6 % | 0,72 |
| Qwen3.8 Flash Next | no disponible | no disponible | no disponible | en frontera de Pareto | no disponible |
| GLM-5.3 Flash | no disponible | no disponible | no disponible | no disponible | 2,49 |
| Qwen3.8 27B | 27B (aproximado por nombre) | no disponible | no disponible | no disponible | 1,97 |

Los datos de los modelos comparables provienen unicamente del grafico de coste publicado por el autor; no se dispone de sus especificaciones completas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta aleman e ingles; el rendimiento en otros idiomas no esta garantizado.
- La calidad puede degradarse en contextos superiores a 262.144 tokens; el autor recomienda no superarlos en tareas complejas.
- El corte de conocimiento es el 18 de junio de 2026; la informacion posterior solo puede obtenerse mediante herramientas externas.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en modo de razonamiento sin verificacion externa.
- Aunque la licencia Apache 2.0 permite uso comercial, Aleph Alpha publica una guia de uso responsable (RESPONSIBLE_USE.md) que conviene revisar antes de desplegar en produccion.
- El modelo requiere mantener en memoria los 75B parametros aunque solo active 3.44B por token, lo que encarece el alojamiento frente a modelos densos de tamano similar activo.
- No se han publicado en la informacion disponible datos desglosados de sesgos por categoria; se desconoce el comportamiento diferencial en subgrupos.

## Enlaces

- Hugging Face: https://huggingface.co/Aleph-Alpha/Kolibri-1.1
- Cuantizaciones GGUF: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1-GGUF
- Blog post: https://aleph-alpha.com/en/blog/bienenelfe-1-1/
- Tech report (Bienenelfe 1): https://arxiv.org/pdf/2610.31945
- Guia de uso responsable: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1/blob/main/RESPONSIBLE_USE.md
- Codigo de practicas GPAI de la UE: https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai
- Papers adicionales referenciados en los tags: arxiv:2512.11614, arxiv:2601.17858
