# eaddario/Inkling-2-Mini-JQK

## Resumen

Inkling-2-Mini-JQK es una cuantizacion experimental del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario eaddario en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una version comprimida en formato GGUF generada mediante una tecnica propia denominada "degrade-one Delta-KL", que asigna un presupuesto global de bits por peso (bpw) midiendo la distorsion KL de cada tensor de forma individual. El modelo base es un transformer multimodal de proposito general desarrollado por Thinking Machines Lab, publicado el 20 de noviembre de 2026 bajo licencia Apache 2.0, que acepta entradas de texto e imagen y genera texto.

El modelo original tiene 26.070.385.152 parametros (segun los safetensors reportados) y esta orientado a uso conversacional, instrucciones, codigo, agentes y sistemas de tool-use, con soporte multilingue mas alla del ingles. Esta cuantizacion incorpora dos tipos de cuantizacion propuestos en pull requests aun no fusionados en llama.cpp: IQ_NL (PR #27322) y JQ_K (PR #30715), lo que implica que solo puede generarse y ejecutarse con el fork especifico del autor.

La relevancia de esta ficha radica en que documenta una alternativa de despliegue en hardware de consumo para un modelo de 26B parametros, a costa de depender de un fork no oficial de llama.cpp y de un proceso de validacion todavia experimental. El repositorio ocupa 250,6 GB y acumula 4049 descargas en pocos dias, lo que sugiere interes en la comunidad de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagen); detalles internos no disponibles |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con tipos IQ_NL y JQ_K (propuestos), mas q2_K y q4_0 como sondas de medicion; presupuesto configurable via --target-bpw / --target-size |
| Idiomas soportados | Ingles y soporte multilingue general (la model card del quant solo declara en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado a partir de safetensors F16) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer multimodal de proposito general que procesa texto e imagenes como entrada y produce texto. La informacion disponible no detalla el numero de capas, dimensiones ocultas, mecanismo de atencion ni composicion exacta del dataset de entrenamiento, ni si se aplicaron fases de RLHF o DPO. Tampoco se especifica la longitud de contexto nativa.

La innovacion tecnica de esta publicacion no esta en el entrenamiento sino en el proceso de cuantizacion. El autor convierte los safetensors del modelo base a GGUF F16 (con validacion previa de desbordamiento en la conversion BF16 a F16), estima la perplejidad de referencia sobre wikitext-2-raw-v1 y guarda los logits. A continuacion, con `llama-imatrix --dkl-probe`, recoge una imatrix y mide cada tensor cuantizable de forma aislada: lo cuantiza, lo devuelve a precision original y compara la distribucion de probabilidad del siguiente token con la del modelo sin modificar. La sonda usada es q2_K (o q4_0 si la longitud de fila no es multiplo de 256); los tensores sin sonda adecuada se omiten. Con esas medidas se asigna un presupuesto global de bpw o de tamano de fichero. Los tipos IQ_NL y JQ_K solo estan disponibles en el fork del autor mientras los PR no se fusionen en llama.cpp.

## Capacidades

- Generacion de texto conversacional e instrucciones de proposito general.
- Entrada de imagenes y generacion de texto (multimodal), heredada del modelo base.
- Soporte de codigo en multiples lenguajes de programacion.
- Tool calling y function calling para sistemas de agentes.
- Razonamiento multi-paso orientado a flujos agenticos.
- Soporte multilingue general, aunque la cuantizacion declara solo ingles en sus metadatos.
- Uso en RAG y asistentes de codigo, segun la model card del modelo original.
- No se documentan modos especiales como thinking mode, audio o vision avanzada mas alla de la entrada de imagen.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de consumo: al estar cuantizado a un bpw objetivo, permite ejecutar un modelo de 26B parametros en equipos con VRAM limitada usando el fork de llama.cpp, algo inviable con los pesos F16 originales.
- Asistentes de codigo en local: el modelo base soporta multiples lenguajes de programacion y tool calling, por lo que puede integrarse en editores o pipelines de CI/CD que requieran inferencia sin conexion.
- Sistemas agenticos con function calling: la capacidad de tool-use del modelo base permite construir agentes que invoquen APIs externas, con la ventaja de que la cuantizacion reduce el coste de servir varias instancias.
- RAG sobre documentacion tecnica: la ventana de contexto no esta documentada, pero el modelo esta disenado para sistemas de recuperacion aumentada; conviene validar la longitud efectiva antes de production.
- Procesamiento de documentos con imagenes: la entrada multimodal permite extraer y resumir informacion de capturas, diagramas o formularios en flujos de back office.
- Experimentacion en investigacion de cuantizacion: el repositorio sirve como referencia para reproducir el metodo degrade-one Delta-KL y comparar IQ_NL/JQ_K frente a cuantizaciones estandar.
- Evaluacion comparativa de tecnicas de compresion: los scripts y resultados de PPL, KL, ARC, GPQA-Diamond, HellaSwag, MMLU-Redux, TruthfulQA y WinoGrande permiten contrastar la calidad de la cuantizacion frente a Bartowski, Unsloth o ISTA DAS Lab.

## Benchmarks y rendimiento

El autor describe la metodologia de evaluacion (perplejidad sobre wikitext-2-raw-v1, divergencia KL, ARC Easy+Challenge, GPQA-Diamond, HellaSwag, MMLU-Redux, TruthfulQA y WinoGrande) pero no se han publicado los valores numericos en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; depende del bpw objetivo elegido. Un modelo de 26B parametros a 4 bpw ronda los 13-14 GB de pesos, mas overhead de contexto y cache KV; a 2 bpw se situa en torno a 7-8 GB. Estas cifras son estimaciones a partir del tamano, no datos publicados.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, una RTX 4090 (24 GB) o superior deberia poder alojar las variantes de bpw bajo; para bpw altos se requeririan A100 o H100.
- Cabe en GPU de consumo: probablemente si en las variantes de bpw reducido, pero el autor no lo confirma.
- Opciones de despliegue: exclusivamente el fork de llama.cpp del autor mientras los PR #27322 y #30715 no se fusionen en el repositorio principal; no es compatible con vLLM, TGI ni Ollama en su estado actual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| eaddario/Inkling-2-Mini-JQK | 26,07B | no disponible | Apache 2.0 | GGUF (IQ_NL, JQ_K) | Fork de llama.cpp |
| thinkingmachines/Inkling-2-Mini | 26,07B | no disponible | Apache 2.0 | safetensors | Oficial, ecosistema estandar |
| Cuantizaciones de Bartowski del mismo base | 26,07B | no disponible | Apache 2.0 | GGUF estandar | llama.cpp mainline |
| Cuantizaciones de Unsloth del mismo base | 26,07B | no disponible | Apache 2.0 | GGUF estandar | llama.cpp mainline |

La comparativa se limita al mismo modelo base porque la informacion disponible no identifica alternativas de otros desarrolladores con arquitectura y tamano equivalentes. La diferencia principal frente a las cuantizaciones estandar es el metodo de asignacion de bpw por tensor y el uso de tipos de cuantizacion aun no fusionados.

## Limitaciones y advertencias

- Cuantizacion experimental: el autor la marca explicitamente como tal y advierte de que debe leerse la documentacion antes de usarla.
- Dependencia de un fork: IQ_NL y JQ_K no estan en llama.cpp mainline; la integracion futura no esta garantizada y el formato podria cambiar.
- Perdida de calidad no cuantificada publicamente: aunque se miden PPL, KL y varios benchmarks, los resultados no se incluyen en la informacion disponible.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- Sesgos del modelo original no documentados en la informacion disponible.
- Idiomas: los metadatos del quant declaran solo ingles, aunque el modelo base afirma soporte multilingue; conviene validar el comportamiento en castellano.
- Longitud de contexto no documentada, lo que dificulta dimensionar cache KV y planificar cargas.
- Conversion BF16 a F16: el autor valida el desbordamiento, pero la perdida por subnormales es dependiente del modelo.
- Uso comercial permitido por Apache 2.0, sujeto ademas a la politica de uso aceptable de Thinking Machines Lab.
- El repositorio ocupa 250,6 GB, lo que exige espacio de almacenamiento considerable para descargar todas las variantes.

## Enlaces

- Repositorio del quant: https://huggingface.co/eaddario/Inkling-2-Mini-JQK
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Playground de Thinking Machines: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Dataset de calibracion imatrix: https://huggingface.co/datasets/eaddario/imatrix-calibration
- Paper de referencia (arxiv:2311.12022): https://arxiv.org/abs/2311.12022
- PR IQ_NL en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/27322
- PR JQ_K en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/30715
- Fork de llama.cpp del autor: enlace no disponible en la informacion proporcionada
- Documentacion del fork (README JQK): enlace no disponible en la informacion proporcionada
