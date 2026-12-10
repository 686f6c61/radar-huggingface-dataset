# mradermacher/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-i1-GGUF

## Resumen

Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored, publicado por el usuario master-is-six. Se trata, por tanto, de un artefacto de distribucion (quant repos) y no de un modelo entrenado desde cero por el autor del repositorio: el trabajo original de ajuste recae en el autor del modelo base, mientras que mradermacher aplica cuantizacion con imatrix (importancia ponderada) para reducir el peso de los pesos y facilitar su ejecucion en hardware de consumo.

El nombre sugiere un modelo derivado de la familia Gemma, con un tamano nominal de 26B y una configuracion A4B (probablemente arquitectura de mezcla de expertos con aproximadamente 4B parametros activos), orientado a tareas de codigo y de agente, y con un ajuste "uncensored" que relaja los filtros de rechazo del modelo original. El repositorio safetensors asociado declara 25.233.142.046 parametros totales, coherente con la denominacion 26B.

La relevancia de esta ficha es practica: permite desplegar un modelo de codigo y agentes de gran tamano en entornos locales mediante llama.cpp u Ollama, con un abanico amplio de niveles de cuantizacion (desde IQ1_S hasta Q6_K) que cubren desde configuraciones muy ajustadas de VRAM hasta despliegues de mayor fidelidad. No obstante, la informacion publicada es muy escasa: no hay model card sustantiva, ni benchmarks, ni licencia declarada, lo que limita la evaluacion rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere derivado de Gemma con configuracion A4B, no confirmado) |
| Parametros totales | 25.233.142.046 (segun safetensors del modelo base) |
| Parametros activos | no disponible (la denominacion A4B sugiere ~4B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL (small-IQ4_NL), Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en la documentacion proporcionada. El identificador "Gemma-4-26B-A4B" apunta a un transformer derivado de la familia Gemma con un esquema de mezcla de expertos en el que se activarian aproximadamente 4B parametros por token, lo que explicaria la relacion entre el tamano nominal (26B) y el coste de inferencia. Esta interpretacion no esta confirmada por la model card.

Respecto al entrenamiento, el modelo base se presenta como "Uncensored", lo que en la practica indica un ajuste fino orientado a reducir los rechazos y la censura del modelo original, presumiblemente mediante fine-tuning supervisado y, posiblemente, preferencias. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni el uso de RLHF o DPO. La unica innovacion tecnica documentada en este repositorio es el uso de cuantizacion ponderada por imatrix, que calcula una matriz de importancia a partir de datos de calibracion para preservar mejor la calidad en niveles bajos de bits.

## Capacidades

- Generacion de texto conversacional y asistencia general, segun la etiqueta "conversational" del repositorio.
- Generacion y asistencia en codigo, inferida del nombre "Jumping-Coder" y de la orientacion "Agent" del modelo base.
- Soporte de flujos de agente y razonamiento multi-paso, sugerido por la denominacion "Agent" (no verificado con documentacion).
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que facilita su integracion en servicios de inferencia.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Asistente de codigo en local: el modelo puede integrarse en editores o terminales mediante llama.cpp u Ollama para autocompletado y explicacion de codigo, aprovechando las cuantizaciones Q4_K_M o Q5_K_M como equilibrio entre calidad y VRAM.
- Agente de automatizacion de tareas de desarrollo: con la orientacion "Agent" del modelo base, puede encadenar pasos para refactorizar, ejecutar pruebas o generar parches en pipelines controlados.
- Despliegue en estaciones de trabajo sin GPU de datacenter: las cuantizaciones IQ2/IQ3 permiten ejecutar el modelo en GPUs de consumo con 8-12 GB de VRAM, a costa de cierta perdida de fidelidad.
- Servicio conversacional autoalojado: la etiqueta "conversational" y la compatibilidad con endpoints permiten montar un chatbot interno con vLLM o llama.cpp server para equipos que requieran privacidad de datos.
- Experimentacion con modelos sin censura: util para investigadores que estudian el comportamiento de modelos con filtros relajados en tareas de red teaming controlado y evaluacion de sesgos.
- Prototipado rapido de aplicaciones de IA: la variedad de cuantizaciones permite probar el mismo modelo en distintas configuraciones de hardware sin cambiar de artefacto base, facilitando la seleccion del punto de operacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 25,2B parametros totales, las cuantizaciones de 4 bits (Q4_K_M) ocupan aproximadamente 15-16 GB, las de 5-6 bits (Q5_K_M, Q6_K) entre 18 y 21 GB, y las de 2-3 bits (IQ2, Q3) entre 8 y 12 GB. La VRAM necesaria debe sumar el peso de los pesos mas el contexto KV cache.
- GPU recomendadas: A100 40/80 GB o H100 para despliegues de alta fidelidad y concurrencia; RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) en el mismo rango; RTX 4080/4070 Ti (16 GB) para Q4 y cuantizaciones inferiores.
- Cabe en GPU de consumo: si, en configuraciones de 16-24 GB con cuantizaciones Q4/IQ4, y en 8-12 GB con IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; para mayor throughput, llama.cpp con offload parcial a GPU.
- Latencia y throughput: no disponible. Al ser un modelo con posible activacion de ~4B parametros, se espera un throughput superior al de un denso de 25B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored (este) | 25,2B totales (activos no confirmados) | no disponible | no disponible | GGUF | Ajuste sin censura, orientado a codigo y agentes |
| Gemma 2 27B (referencia de familia) | 27B densos | 8K | Gemma license | safetensors, GGUF | Modelo denso de referencia de la familia Gemma |
| Qwen2.5-Coder-32B | 32B densos | 128K | Apache 2.0 | safetensors, GGUF | Referencia en codigo, licencia permisiva |
| Mixtral 8x7B | 46,7B totales / 12,9B activos | 32K | Apache 2.0 | safetensors, GGUF | MoE de referencia, mayor coste de VRAM |

La comparativa es orientativa: al no disponer de benchmarks del modelo evaluado, no es posible establecer una comparacion de rendimiento fiable. La principal ventaja de este repositorio es la disponibilidad de cuantizaciones GGUF con imatrix, que facilitan el despliegue local.

## Limitaciones y advertencias

- Ausencia de model card sustantiva: no hay documentacion sobre arquitectura, datos de entrenamiento, contexto o idiomas, lo que dificulta la evaluacion previa a produccion.
- Licencia no declarada: no se puede confirmar la legalidad del uso comercial; debe verificarse en el repositorio del modelo base antes de cualquier despliegue productivo.
- Riesgo de alucinacion: inherente a los modelos de lenguaje, agravado por la falta de benchmarks que permitan calibrar su fiabilidad.
- Ajuste "uncensored": la reduccion de filtros aumenta el riesgo de generar contenido inapropiado, ofensivo o inseguro; requiere moderacion adicional en aplicaciones expuestas a usuarios.
- Sesgos: no documentados, pero previsibles en funcion del dataset de ajuste del modelo base.
- Cuantizaciones agresivas (IQ1, IQ2): pueden degradar notablemente la calidad y la coherencia, especialmente en tareas de razonamiento y codigo.
- Contexto e idiomas no confirmados: no se puede garantizar un rendimiento adecuado en castellano ni en ventanas de contexto largas.
- Repositorio con cero descargas y cero likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face (cuantizaciones GGUF): https://huggingface.co/mradermacher/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored
