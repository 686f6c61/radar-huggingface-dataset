# Aleph-Alpha/Bienenelfe-1.1

## Resumen

Bienenelfe 1.1 es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Aleph Alpha Research GmbH, sucesor de Bienenelfe 1. Esta orientado a razonamiento explicito, generacion de codigo, extraccion estructurada, RAG y uso agentico con tool calling, con un enfoque bilingue aleman-ingles. Su diseno prioriza un coste de servicio bajo manteniendo la capacidad de un modelo mucho mayor: activa solo 3,44B de parametros por token sobre un total de 75B.

La arquitectura combina 2 capas densas con 48 capas MoE (384 expertos enrutados, 6 seleccionados por token, 1 experto compartido) y una proporcion 4:1 de atencion de ventana deslizante frente a atencion dispersa, lo que abarata los contextos largos. El modelo tiene una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.048.576 tokens, aunque el propio autor recomienda no superar los 262.144 en tareas complejas.

Es relevante ahora porque se publica bajo licencia Apache 2.0, con pesos en safetensors y cuantizaciones GGUF disponibles, y porque su model card lo situa en la frontera de Pareto entre rendimiento y coste de servicio (73,2 % de puntuacion agregada a 0,21 GPU-horas por cada 1.000 tareas de evaluacion). Ademas, Aleph Alpha es firmante del Codigo de Practica de GPAI de la UE, lo que resulta relevante para despliegues en el espacio regulatorio europeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 2 capas densas seguidas de 48 capas MoE; atencion 4:1 ventana deslizante / atencion dispersa |
| Parametros totales | 75.112.665.344 (75B) |
| Parametros activos | 3.439.874.304 (3,44B) por token |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.048.576 tokens (recomendado ≤262.144 en tareas complejas) |
| Tipos de cuantizacion | Pesos FP8 en el repo principal; cuantizaciones GGUF en repo aparte |
| Idiomas soportados | Aleman (de) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo de cuantizaciones) |

## Arquitectura y entrenamiento

Bienenelfe 1.1 es un transformer MoE con 2 capas densas iniciales y 48 capas MoE. Cada capa MoE contiene 384 expertos enrutados, de los que se seleccionan 6 por token, mas 1 experto compartido. La atencion sigue una proporcion 4:1 entre ventana deslizante y atencion dispersa, una innovacion orientada a reducir el coste de los contextos largos. El entrenamiento utiliza el optimizador Muon y Exact Quantile Balancing para el enrutamiento de expertos.

El modelo parte de un checkpoint de mid-training de Bienenelfe 1 (que acumulo 20T tokens de preentrenamiento y 3,42T de mid-training) y continua con 805B tokens adicionales de mid-training disperso y 201B tokens de contexto largo, ambos con atencion dispersa. El post-entrenamiento combina SFT con datos bilingues filtrados (open source y sinteticos) y RL sobre un conjunto amplio de entornos que cubren razonamiento, uso agentico y seguimiento de instrucciones. El computo total de las fases propias de la version 1.1 asciende a 5,52×10²² FLOPs, sin contar el entrenamiento heredado de Bienenelfe 1 (5,65×10²³ FLOPs hasta el checkpoint base utilizado).

## Capacidades

- Generacion de texto conversacional en aleman e ingles.
- Modo de razonamiento explicito (reasoning mode) activable.
- Razonamiento multi-paso para tareas complejas.
- Generacion y asistencia de codigo.
- Tool calling / function calling para integracion con herramientas externas.
- Uso agentico con entornos multi-paso.
- Extraccion estructurada de informacion.
- Procesamiento de documentos largos y RAG sobre contextos extensos.
- Seguimiento de instrucciones afinado mediante RL.
- Capacidad de usar informacion posterior al corte de conocimiento (18 de junio de 2026) a traves de herramientas.

## Casos de uso

- Asistente bilingue aleman-ingles en atencion al cliente: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto nativo, suficiente para arrastrar historial extenso e informacion de cuenta sin perder coherencia.
- RAG sobre documentacion corporativa: con contexto nativo de 262.144 tokens y capacidad de procesar hasta 1.048.576, puede ingerir grandes lotes de fragmentos recuperados y razonar sobre ellos en una sola pasada.
- Procesamiento de documentos largos: contratos, expedientes o informes tecnicos en aleman que superan la ventana tipica de otros modelos, con extraccion estructurada de campos.
- Agentes con tool calling: integracion en pipelines donde el modelo decide que herramienta invocar (APIs, bases de datos, calculadoras) y encadena pasos de razonamiento.
- Generacion y revision de codigo en produccion: soporta tool calling y puede integrarse en flujos de CI/CD para revision automatica, generacion de tests o explicacion de errores, con coste por token bajo gracias a sus 3,44B parametros activos.
- Asistencia legal o administrativa en aleman: resumen y comparacion de normativa o expedientes con contexto largo y modo de razonamiento para justificar conclusiones.
- Despliegue con requisitos de soberania y cumplimiento europeo: licencia Apache 2.0 y adhesion al Codigo de Practica GPAI de la UE facilitan su adopcion en entornos regulados.

## Benchmarks y rendimiento

La model card publica una comparacion de puntuacion agregada frente a coste de servicio, medida con vLLM 0.33 sobre un nodo de 8×B200 y pesos de 8 bits:

| Modelo | Puntuacion agregada | GPU-horas por 1.000 tareas |
|---|---|---|
| Bienenelfe 1.1 | 73,2 % | 0,21 |
| Bienenelfe 1.0 | 66,6 % | 0,72 |
| Qwen3.8 Flash Next | en la frontera de Pareto junto a Bienenelfe 1.1 | no disponible en el texto |
| GLM-5.3 Flash | no disponible | 2,49 |
| Qwen3.8 27B | no disponible | 1,97 |

No se han publicado en la informacion disponible resultados desglosados por benchmark (MMLU, HumanEval, GSM8K u otros) ni la puntuacion individual de los modelos comparados.

## Requisitos de hardware

- Huella de memoria del modelo: aproximadamente 77,6 GB.
- Minimo indicado por el autor: 2× H100 SXM5, 2× H200, 1× B200 o 1× B300.
- Configuracion recomendada: 4× H100 SXM5, 2× H200, 2× B200 o 1× B300.
- No cabe en GPU de consumo: el peso completo debe residir en memoria aunque solo se active una fraccion por token.
- Despliegue: la libreria indicada es vLLM; existen cuantizaciones GGUF para llama.cpp u Ollama, aunque el autor no detalla requisitos para esas variantes.
- Rendimiento medido por el autor con vLLM 0.33 en un nodo 8×B200, con layouts TP1, TP2, TP4, TP8, DP4+EP4, DP8+EP8, DP4×TP2+EP8, DP2×TP4+EP8 y TP8+EP8, seleccionando el mas rapido por modelo. No se publican cifras absolutas de throughput ni latencia en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Bienenelfe 1.1 | 75B totales / 3,44B activos | 262.144 nativo, hasta 1.048.576 | Apache 2.0 | 73,2 % agregado a 0,21 GPU-h/1.000 tareas |
| Bienenelfe 1.0 | no disponible | no disponible | Apache 2.0 (segun sucesor) | 66,6 % agregado a 0,72 GPU-h/1.000 tareas |
| Qwen3.8 Flash Next | no disponible | no disponible | no disponible | En la frontera de Pareto junto a Bienenelfe 1.1 |
| GLM-5.3 Flash | no disponible | no disponible | no disponible | 2,49 GPU-h/1.000 tareas |
| Qwen3.8 27B | 27B (por el nombre) | no disponible | no disponible | 1,97 GPU-h/1.000 tareas |

Los datos de los modelos comparados provienen unicamente del grafico de coste de la model card; no se dispone de sus especificaciones completas ni de sus puntuaciones individuales.

## Limitaciones y advertencias

- Solo soporta aleman e ingles de forma declarada; el rendimiento en otros idiomas no esta documentado.
- El corte de conocimiento es el 18 de junio de 2026 para ambos idiomas; la informacion posterior solo puede incorporarse mediante herramientas.
- Aunque acepta hasta 1.048.576 tokens, el autor advierte que la calidad en tareas complejas puede degradarse por encima de los 262.144 tokens nativos.
- El modelo debe mantenerse completo en memoria (unos 77,6 GB), lo que encarece el despliegue frente a modelos densos de menor tamano.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan tasas especificas.
- No se detallan sesgos conocidos en la informacion disponible; el autor remite a un documento aparte de uso responsable.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el documento RESPONSIBLE_USE.md y las obligaciones derivadas del Codigo de Practica GPAI de la UE.
- No se publican resultados desglosados por benchmark, lo que limita la comparacion fina con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Cuantizaciones GGUF: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1-GGUF
- Blog post de Bienenelfe 1.1: https://aleph-alpha.com/en/blog/bienenelfe-1-1/
- Tech report de Bienenelfe 1: https://arxiv.org/pdf/2610.31945
- Documento de uso responsable: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1/blob/main/RESPONSIBLE_USE.md
- Codigo de Practica GPAI de la UE: https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai
- Referencias arXiv citadas en los tags: arxiv:2610.31945, arxiv:2512.11614, arxiv:2601.17858
