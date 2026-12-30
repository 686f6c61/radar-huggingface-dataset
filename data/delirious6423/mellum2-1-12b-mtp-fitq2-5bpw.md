# delirious6423/Mellum2.1-12B-MTP-FITQ2-5bpw

## Resumen

Mellum2.1-12B-MTP-FITQ2-5bpw es un checkpoint cuantizado del modelo JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP, publicado por el usuario delirious6423 con el formato propietario FITQ 2.0 (variante v2) a una tasa efectiva de 4,88 bits por peso (bpw). El objetivo de esta publicacion es reducir los pesos del modelo base a 7,364 GiB (7,907 GB en disco), de modo que pueda ejecutarse integramente en GPU dentro de presupuestos de memoria de 9,5 a 10 GB, manteniendo una divergencia muy baja respecto al modelo de referencia sin cuantizar.

El modelo base pertenece a la familia Mellum 2.1 de JetBrains, con 12B parametros totales y 2,5B activos (arquitectura MoE, segun la nomenclatura del identificador), e incorpora un modo de razonamiento ("Thinking") y un drafter MTP (Multi-Token Prediction) integrado para decodificacion especulativa. Esta cuantizacion conserva el drafter en formato fq6, lo que permite mantener el mecanismo de prediccion especulativa dentro del mismo paquete de pesos.

La relevancia practica de esta ficha reside en que demuestra una cuantizacion mixta por capas (desde fq3 hasta plain8) verificada criptograficamente, con informes de KLD por dominio (agentico, codigo, STEM, contexto largo, multilingue) que permiten evaluar el impacto real de la compresion antes de desplegar el modelo. El repositorio tiene, en el momento de la consulta, 0 descargas y 0 likes, y se publico el 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con drafter MTP integrado (heredada del modelo base; detalles de capas no disponibles) |
| Parametros totales | 2.325.145.568 segun los metadatos del Hub (nota: el identificador del modelo base indica 12B totales y 2,5B activos; discrepancia no resuelta en la informacion disponible) |
| Parametros activos | 2,5B (segun el identificador del modelo base) |
| Longitud de contexto | Hasta 128K tokens (maximo nativo); 91K con KV cache Q8 en un bucket de 9,5 GB |
| Tipos de cuantizacion | FITQ 2.0 (v2), tasa efectiva 4,88 bpw; codigos fq3, fq3p5, fq4, fq4p5, fq5, fq5p5, fq6 y plain8; activaciones A8 dinamicas por bloque de 128; drafter en fq6 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1 shard, FITQ 2.0; rot_in_max = 128) |

Datos adicionales de la ficha de cuantizacion: pesos en GPU de 7,364 GiB (7,907 GB), tamano total en disco de 7,911 GB, compatibilidad nativa TP=1, 5.924 tensores verificados sobre 7 ficheros fuente, commit FITQ 96a9c26270c7af8ac18615ee94e4cc1f45f9fd1f, manifiesto SHA-256 dab9d740245fac5bc0f590f74c8abc7c70ec343953a4f93776f9c7803a7e7661 y pesos SHA-256 7eded0f47f65ce5b551c74f9813c5a8c61511e1105ad5c2369d7d8ce7f9408ba.

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en los datos proporcionados. Por el identificador JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP se infiere un transformer de mezcla de expertos (MoE) con 12.000 millones de parametros totales y 2.500 millones activos, equipado con un modo de razonamiento explicito y un modulo MTP (Multi-Token Prediction) que actua como drafter para decodificacion especulativa. La model card de esta cuantizacion menciona 7 capas de atencion global completa y 21 capas de atencion con ventana deslizante, lo que confirma una atencion hibrida global/sliding-window, aunque no se detalla el numero total de capas ni la configuracion de expertos.

Sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no hay informacion disponible en los materiales consultados. La cuantizacion FITQ 2.0 aplica una asignacion heterogenea de bits por tensor (de 3,00 a 8,00 bpw) segun su sensibilidad: el 36,6% del peso se queda en fq4p5 y el 30,3% en fq5, mientras que un 12,4% recibe fq6 y un 1,8% permanece en 8 bits. El proceso incluye una fase de "healing" (ajuste posterior a la cuantizacion) que, segun la model card, conservo la variante B0 con un 0,00% de regresion (metrica 0,01507). La verificacion se realizo con las herramientas fitq verify y reader2, ambas con resultado PASS.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation con etiqueta conversational).
- Modo de razonamiento ("Thinking"), segun el nombre del modelo base; la model card de esta cuantizacion no describe el formato de las etiquetas think.
- Codigo y razonamiento tecnico: la evaluacion incluye dominios especificos de codigo y STEM con KLD de 0,00510 y 0,00410 respectivamente, los mas bajos de la tabla, lo que indica que la cuantizacion apenas degrada estas areas.
- Razonamiento agentico: dominio agentic evaluado con KLD de 0,00862 y 97,07% de coincidencia top-1, lo que sugiere soporte para flujos de multiples pasos, aunque no se documenta explicitamente tool calling ni function calling.
- Contexto largo: evaluado hasta 128K tokens, con politicas de KV cache Q8, asimetrica (K=q8_0, V=q4_0) y Q4 global.
- Decodificacion especulativa mediante el drafter MTP integrado, cuantizado en fq6 dentro del mismo checkpoint.
- Multilingue: hay un dominio de evaluacion multilingue, pero no se enumeran los idiomas soportados.
- Cuantizacion de activaciones A8 dinamica por bloque de 128, lo que reduce el ancho de banda de memoria en inferencia.

## Casos de uso

- Asistencia a la programacion en produccion: el modelo base esta orientado a codigo y la cuantizacion mantiene un KLD de 0,00510 en el dominio code con 98,73% de coincidencia top-1, por lo que es adecuado para autocompletado, revision de codigo y generacion de tests sin perdida apreciable respecto al modelo sin cuantizar.
- Agentes de multiples pasos en entornos controlados: el dominio agentic presenta 97,07% de coincidencia top-1 y 0,000% de flips de alta confianza; el paquete de 7,36 GiB cabe en una GPU de 10 GB, lo que permite desplegar agentes locales con presupuesto de memoria acotado.
- Analisis de documentos largos de hasta 91K-128K tokens: con la politica por defecto (KV Q8 en bucket de 9,5 GB) se cubren 91K tokens; con KV asimetrica K=q8_0/V=q4_0 se llega a 120K y con KV Q4 global a 128K, util para resumen de contratos, informes o repositorios completos.
- Inferencia local en estaciones de trabajo con una sola GPU de 10-12 GB: al ser TP=1 nativo y caber en 8,85-9,12 GiB incluyendo runtime, drafter y KV cache, se puede servir sin paralelismo tensorial en una RTX 3080/4070 Ti/4080 o similar.
- Despliegue con decodificacion especulativa acelerada: el drafter MTP integrado en fq6 permite generar varios tokens por paso de verificacion sin cargar un modelo auxiliar adicional, lo que reduce la latencia en cargas interactivas de chat.
- Procesamiento de datos estructurados (JSON, tablas, formularios): el dominio structured obtiene el segundo mejor KLD (0,00457) con 98,62% de coincidencia top-1, adecuado para extraccion de campos y generacion de salidas con esquema.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye eval_report.json con 84 documentos y 101.863 tokens puntuados en 8 dominios, util como referencia reproducible para investigadores que comparen FITQ 2.0 frente a otros formatos (GGUF, AWQ, etc.).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si incluye una evaluacion de fidelidad de la cuantizacion frente al modelo sin cuantizar, con 84 documentos, 101.863 tokens puntuados y la advertencia in_sample_warning: false:

| Metrica | Valor |
|---|---:|
| KLD directa (media agrupada) | 0,01096 |
| KLD directa (media macro) | 0,01178 |
| KLD media geometrica por dominio | 0,00897 |
| KLD en razonamiento (agentic/code/stem) | 0,00560 |
| KLD directa (p95 / p99) | 0,0498 / 0,1300 |
| KLD inversa (media agrupada) | 0,01111 |
| Coincidencia top-1 / top-5 | 96,63% / 99,99% |
| Flips de alta confianza (p >= 0,90) | 0,0096% (6 de 62.606) |
| Perplejidad (original -> cuantizado) | 3,481 -> 3,480 (-0,013%) |

| Dominio | Documentos | Tokens | KLD directa (media) | KLD directa (p95) | Coincidencia top-1 | Flips alta confianza |
|---|---:|---:|---:|---:|---:|---:|
| agentic | 11 | 10.791 | 0,00862 | 0,0394 | 97,07% | 0,000% |
| chat | 11 | 8.145 | 0,01435 | 0,0544 | 94,38% | 0,000% |
| code | 10 | 8.428 | 0,00510 | 0,0275 | 98,73% | 0,000% |
| long_context | 12 | 12.093 | 0,01498 | 0,0611 | 95,93% | 0,044% |
| multilingual | 10 | 19.456 | 0,01529 | 0,0724 | 95,88% | 0,000% |
| raw_anchor | 10 | 18.133 | 0,01544 | 0,0613 | 95,24% | 0,036% |
| stem | 10 | 19.029 | 0,00410 | 0,0207 | 98,33% | 0,000% |
| structured | 10 | 5.788 | 0,00457 | 0,0231 | 98,62% | 0,000% |

No se incluyen comparaciones con modelos cuantizados alternativos ni con el modelo base en tareas downstream estandarizadas.

## Requisitos de hardware

- VRAM para pesos: 7,364 GiB (7,907 GB) en GPU, independientemente del bucket elegido.
- Presupuesto total recomendado: 8,85 GiB (bucket de 9,5 GB) con 91K de contexto y KV Q8, incluyendo drafter (0,00 GiB adicionales, va integrado), estado recurrente (0,00 GiB) y 0,80 GiB de overhead de runtime.
- Bucket de 10 GiB: permite 128K de contexto con KV Q8 nativo, total 9,12 GiB.
- Politicas de KV alternativas dentro de 9,5 GB: asimetrica K=q8_0/V=q4_0 (hasta 120K, ~0,8125 B/escalar) o Q4 global solo en las 7 capas de atencion completa con Flash Attention (128K, 0,51 GiB de KV, total 8,68 GiB).
- GPU consumer: cabe en tarjetas con 10 GB o mas de VRAM (RTX 3080 10GB, RTX 4070 Ti, RTX 4080, RTX 4090). En tarjetas de 12 GB o 16 GB queda margen para KV mas grande o contexto adicional.
- GPU de datacenter: compatible con A100, H100 y L40S, aunque el modelo esta dimensionado para inferencia en una sola GPU (TP=1 nativo).
- Opciones de despliegue: la model card documenta comandos orientados a llama.cpp (parametros -ctk q8_0 -ctv q4_0 -fa 1 para KV asimetrica y Flash Attention). La compatibilidad con vLLM, TGI u Ollama no esta documentada en la informacion disponible, y el formato FITQ 2.0 no es GGUF, por lo que requiere el runtime FITQ correspondiente.
- Latencia y throughput: no disponibles; la decodificacion especulativa mediante el drafter MTP deberia reducir la latencia por token respecto a un modelo sin drafter, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mellum2.1-12B-MTP-FITQ2-5bpw (esta ficha) | 12B totales / 2,5B activos (segun identificador) | Hasta 128K | Apache 2.0 | FITQ 2.0 (safetensors) | 4,88 bpw, 7,36 GiB en GPU, drafter MTP en fq6 |
| JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP | 12B totales / 2,5B activos | Hasta 128K (nativo) | Apache 2.0 (segun este repo; no verificado) | no disponible | Modelo base sin cuantizar; requiere aproximadamente el triple de memoria que esta version |
| Otros modelos cuantizados a ~5 bpw de la familia Mellum | no disponible | no disponible | no disponible | no disponible | No se dispone de informacion en los datos consultados |
| Alternativas MoE de 12B/2,5B activos de otros fabricantes | no disponible | no disponible | no disponible | no disponible | No se dispone de informacion en los datos consultados |

No se dispone de benchmarks comparativos frente a modelos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Alucinacion: es un riesgo inherente al modelo base y no se documenta ninguna mitigacion especifica. La cuantizacion introduce un 0,0096% de flips de alta confianza (6 de 62.606 tokens), concentrados en los dominios long_context (0,044%) y raw_anchor (0,036%).
- Sesgos conocidos: no disponibles. No se documenta composicion del dataset de entrenamiento ni evaluaciones de sesgo.
- Idioma: no se enumeran los idiomas soportados. El dominio multilingual presenta el KLD mas alto de la evaluacion (0,01529), lo que sugiere mayor degradacion en tareas multilingues.
- Contexto: el maximo nativo es 128K, pero en un bucket de 9,5 GB la configuracion por defecto solo cubre 91K con KV Q8; superar ese valor exige politicas de KV comprimidas que pueden afectar la calidad en contextos largos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia real del modelo base JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP en su propia ficha, ya que esta ficha no la reproduce.
- Formato: FITQ 2.0 no es compatible con los runtimes estandar (llama.cpp en formato GGUF, vLLM, TGI) salvo que estos soporten el formato o se convierta; la model card menciona parametros de llama.cpp, lo que sugiere compatibilidad parcial, pero no se detalla el procedimiento.
- Trazabilidad: el repositorio tiene 0 descargas y 0 likes y fue publicado el mismo dia de la consulta; no existe validacion independiente de la comunidad. La verificacion fitq verify y reader2 son del propio autor.
- Discrepancia de parametros: los metadatos del Hub informan de 2.325.145.568 parametros, frente a los 12B/2,5B que sugiere el identificador del modelo base; conviene confirmar el dato antes de dimensionar infraestructura.
- Tool calling y function calling: no se documenta soporte explicito, aunque el dominio agentic obtiene buenos resultados de fidelidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/delirious6423/Mellum2.1-12B-MTP-FITQ2-5bpw
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP
- Herramienta FITQ: https://github.com/Morrowmake/fitq
- Informe de evaluacion completo: eval_report.json, incluido en el repositorio del modelo
