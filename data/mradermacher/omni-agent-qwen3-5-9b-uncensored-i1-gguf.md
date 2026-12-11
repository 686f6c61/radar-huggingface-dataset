# mradermacher/Omni-Agent-Qwen3.5-9B-Uncensored-i1-GGUF

## Resumen

Omni-Agent-Qwen3.5-9B-Uncensored-i1-GGUF es una cuantizacion GGUF del modelo Omni-Agent-Qwen3.5-9B-Uncensored, publicada por el usuario mradermacher en Hugging Face. Se trata de una conversion a formato GGUF con cuantizacion ponderada mediante matriz de importancia (imatrix), pensada para ejecucion en llama.cpp y entornos compatibles con GGUF. El modelo base es un fine-tune sin censura de la familia Qwen3.5, con 9.197.093.888 parametros totales (aproximadamente 9B), segun los datos de safetensors del repositorio.

La relevancia de esta ficha es limitada pero concreta: ofrece una via practica para desplegar un modelo de ~9B en hardware de consumo mediante cuantizaciones de 1 a 6 bits, incluyendo variantes IQ (importance-aware quantization) que reducen el peso a costa de cierta perdida de calidad. El repositorio ocupa 14,1 GB e incluye un conjunto amplio de cuantizaciones, desde IQ1_S hasta Q6_K.

No obstante, la informacion publica disponible es muy escasa: no se especifican licencia, idiomas, pipeline ni detalles de entrenamiento del modelo base. Esta ficha documenta lo que consta de forma verificable e indica explicitamente "no disponible" en el resto de campos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3.5, presumiblemente transformer; no confirmado) |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL (small-IQ4_NL) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado con imatrix, quantize_version 2, output_tensor_quantised 1) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Omni-Agent-Qwen3.5-9B-Uncensored. El nombre sugiere un fine-tune de un modelo Qwen3.5 de ~9B orientado a uso como agente y sin censura, pero no se confirma ni el tipo de transformer, ni el numero de capas, ni la atencion utilizada. Tampoco constan datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) ni innovaciones tecnicas del modelo original.

Lo unico documentado es el proceso de cuantizacion: la model card indica que se trata de cuantizaciones "weighted/imatrix" del modelo `master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored`, generadas con `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`. Esto implica que se parte de pesos en formato Hugging Face y se convierten a GGUF aplicando una matriz de importancia para preservar los tensores mas sensibles en las cuantizaciones bajas (IQ1, IQ2, IQ3).

## Capacidades

- Generacion de texto conversacional: el tag `conversational` del repositorio indica uso previsto para dialogo multi-turno.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que puede servirse mediante infraestructura de inferencia estandar compatible con GGUF.
- Orientacion a agentes: el nombre "Omni-Agent" apunta a un fine-tune para tareas de agente, aunque no se detallan capacidades concretas (tool calling, multi-step reasoning) en la informacion disponible.
- Modo sin censura: el sufijo "Uncensored" indica que el fine-tune elimina o relaja los filtros de rechazo del modelo base; no se especifica el alcance.
- Capacidades multilingues: no disponible.
- Vision, audio o thinking mode: no disponible.

## Casos de uso

- Despliegue local en hardware de consumo: gracias a las cuantizaciones Q4_K_M e IQ4_XS, el modelo puede ejecutarse en GPUs con 6-8 GB de VRAM mediante llama.cpp u Ollama, lo que permite probar un modelo de ~9B en equipos de gama media.
- Prototipado de agentes conversacionales: el tag `conversational` y el nombre "Agent" lo hacen adecuado para experimentar con flujos de dialogo multi-turno en entornos de desarrollo, sin coste de API.
- Experimentacion con modelos sin censura: util para investigadores que estudian el comportamiento de modelos con filtros relajados, comparando respuestas frente al modelo base original.
- Evaluacion de cuantizaciones IQ frente a K-quants: el repositorio incluye ambas familias, lo que permite medir la perdida de calidad de IQ1/IQ2/IQ3 frente a Q4/Q5/Q6 en tareas concretas.
- Inferencia en CPU: las cuantizaciones Q4_0 y Q4_1, junto con las de 2-3 bits, permiten ejecucion en CPU con RAM moderada, util para entornos sin GPU.
- Base para fine-tuning posterior: al ser un GGUF no es directamente reentrenable, pero sirve como referencia de comportamiento para decidir si merece la pena adaptar el modelo base en formato safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano del modelo y cuantizacion):
  - IQ1_S / IQ1_M: ~2-3 GB.
  - IQ2_XXS / IQ2_XS / IQ2_S / IQ2_M: ~3-4 GB.
  - Q2_K / Q2_K_S: ~3,5-4 GB.
  - IQ3_XXS / IQ3_XS / IQ3_S / IQ3_M / Q3_K_S / Q3_K_M / Q3_K_L: ~4-5 GB.
  - IQ4_XS / IQ4_NL / Q4_0 / Q4_1 / Q4_K_S / Q4_K_M: ~5-6,5 GB.
  - Q5_K_S / Q5_K_M: ~6,5-7,5 GB.
  - Q6_K: ~7,5-8,5 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones altas; A100 o H100 no son necesarias para un modelo de este tamano.
- Cabe en GPU de consumo: si, desde una GTX 1660 6 GB (cuantizaciones IQ2/IQ3) hasta una RTX 4090 (Q6_K con contexto amplio).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere soporte en plataformas de inferencia gestionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Omni-Agent-Qwen3.5-9B-Uncensored-i1-GGUF | ~9,2B | no disponible | no disponible | GGUF | Cuantizaciones imatrix de 1 a 6 bits |
| Qwen2.5-7B-Instruct (GGUF) | ~7,6B | 32K (modelo base) | Apache 2.0 (modelo base) | GGUF | Referencia de la familia Qwen, ampliamente documentada |
| Llama 3.1 8B Instruct (GGUF) | ~8B | 128K (modelo base) | Llama 3.1 Community License | GGUF | Alternativa de tamano similar con licencia conocida |
| Mistral 7B Instruct (GGUF) | ~7,2B | 32K (modelo base) | Apache 2.0 | GGUF | Alternativa ligera y bien soportada |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo Omni-Agent, por lo que no es posible contrastar calidad frente a estas alternativas.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido; es un riesgo relevante para produccion.
- Modelo sin censura: el fine-tune relaja los filtros de rechazo, lo que aumenta el riesgo de generar contenido inapropiado, sesgado o danino; requiere moderacion externa en cualquier despliegue publico.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser un fine-tune sin datos de entrenamiento documentados, el riesgo es desconocido pero no descartable.
- Idiomas no declarados: no consta que el modelo mantenga capacidades multilingues del base; el uso en castellano no esta verificado.
- Contexto no documentado: se desconoce la ventana de contexto real, lo que impide planificar casos de uso con documentos largos.
- Cuantizaciones de 1-2 bits: las variantes IQ1 e IQ2 degradan notablemente la calidad; solo recomendables para pruebas, no para produccion.
- Procedencia del modelo base: el autor del fine-tune (`master-is-six`) y el proceso de entrenamiento no estan documentados; conviene auditar el comportamiento antes de usarlo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Omni-Agent-Qwen3.5-9B-Uncensored-i1-GGUF
- Modelo base (referenciado en la model card): https://huggingface.co/master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored
- Perfil del autor de la cuantizacion: https://huggingface.co/mradermacher
