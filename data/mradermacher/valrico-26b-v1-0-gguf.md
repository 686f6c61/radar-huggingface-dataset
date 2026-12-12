# mradermacher/Valrico-26B-v1.0-GGUF

## Resumen

Valrico-26B-v1.0-GGUF es la version cuantizada en formato GGUF del modelo base eppingt/Valrico-26B-v1.0, publicada por el usuario mradermacher. Se trata de una distribucion de pesos optimizada para inferencia local mediante llama.cpp y herramientas compatibles, no de un modelo entrenado desde cero. El modelo base se presenta en su model card como un transformer multimodal con arquitectura MoE (mixture of experts) orientado a la toma de decisiones estructuradas, el uso de herramientas (tool-use) y la calibracion de respuestas, con licencia Apache 2.0.

El dato mas fiable disponible es el recuento de parametros de los pesos en safetensors: 25.233.142.046 parametros totales, lo que justifica la denominacion comercial "26B". El repositorio GGUF ocupa 184,9 GB e incluye tanto los pesos cuantizados del modelo de lenguaje como los suplementos multimodales (mmproj) en Q8_0 y f16, lo que confirma la vocacion multimodal del modelo base. El unico idioma declarado es el ingles.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 25B con capacidades multimodales y de tool-use en hardware de consumo mediante cuantizaciones de 4 bits que ocupan entre 14 y 17 GB. No obstante, la informacion publica sobre el modelo base es muy escasa: no se detallan la longitud de contexto, la composicion del dataset de entrenamiento ni resultados de benchmarks, por lo que muchos campos de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer multimodal con mezcla de expertos (MoE), segun etiquetas de la model card; detalles no disponibles |
| Parametros totales | 25.233.142.046 (pesos safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La model card del repositorio GGUF no aporta informacion sobre la arquitectura interna del modelo base. Las etiquetas indican "moe" y "multimodal", de modo que cabe esperar un transformer con capas de mezcla de expertos y un codificador visual acoplado, pero no se especifican el numero de expertos, los parametros activos por token, la dimension oculta ni el mecanismo de atencion. Tampoco se documenta la longitud de contexto nativa.

Respecto al entrenamiento, no hay datos publicos sobre el volumen de tokens, la composicion del corpus, el uso de RLHF o DPO, ni sobre tecnicas de alineacion. Las etiquetas "calibrated" y "structured-decisions" sugieren un enfasis en la calibracion de probabilidades y en la produccion de salidas estructuradas para toma de decisiones, pero se desconoce como se implemento ese entrenamiento. Esta version GGUF es una cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf) realizada por mradermacher; el autor indica que no ha generado cuantizaciones ponderadas con imatrix para este modelo.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational".
- Procesamiento multimodal: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que habilita entrada de imagenes en herramientas compatibles con llama.cpp.
- Tool calling y function calling, segun la etiqueta "tool-use".
- Toma de decisiones estructuradas y salidas calibradas, segun las etiquetas "structured-decisions", "decision" y "calibrated".
- Razonamiento multi-paso y uso como base para agentes: inferido del soporte de tool-use, aunque no se documenta explicitamente.
- Capacidades multilingues: limitadas al ingles declarado; no se confirma soporte de castellano.
- Modo de razonamiento explicito (thinking): no disponible en la informacion.

## Casos de uso

- Asistentes conversacionales en ingles: el modelo puede mantener dialogos multi-turno y generar respuestas en un unico idioma declarado, adecuado para productos orientados al mercado anglosajon.
- Automatizacion de decisiones estructuradas: gracias a las etiquetas de calibracion y salidas estructuradas, puede emplearse para clasificar casos, priorizar tickets o enrutar solicitudes con puntuaciones de confianza.
- Agentes con tool calling: integrable en pipelines que requieran invocar APIs, consultar bases de datos o ejecutar funciones externas de forma encadenada.
- Procesamiento de documentos con imagenes: el suplemento mmproj permite extraer informacion de capturas, formularios escaneados o diagramas en flujos de digitalizacion.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (16,9 GB) permiten ejecutar el modelo en GPUs de consumo con 24 GB de VRAM, util para prototipado sin coste de API.
- Evaluacion de modelos MoE multimodales: sirve como banco de pruebas para comparar tecnicas de cuantizacion y su impacto en tareas de decision y vision.
- Generacion de codigo y matematicas: no confirmado por la informacion disponible; no se recomienda asumirlo sin evaluacion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF no incluye metricas de MMLU, HumanEval, GSM8K ni de tareas multimodales, y tampoco se aportan comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos mas overhead de contexto y cache KV):
  - Q2_K: aproximadamente 11-13 GB.
  - Q3_K_M: aproximadamente 14-16 GB.
  - IQ4_XS: aproximadamente 15-17 GB.
  - Q4_K_M: aproximadamente 18-20 GB.
  - Q5_K_M: aproximadamente 20-23 GB.
  - Q6_K: aproximadamente 24-27 GB.
  - Q8_0: aproximadamente 28-32 GB.
  - Sumar entre 0,9 y 1,3 GB adicionales si se usa el suplemento multimodal mmproj.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_S; RTX 3090 (24 GB) para Q4_K_M; A100 40 GB o H100 para Q6_K y Q8_0; configuraciones multi-GPU para Q8_0 con contexto largo.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 Super (16 GB, solo Q2_K o Q3_K_S con contexto reducido) y GPUs AMD equivalentes con suficiente VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con la API de endpoints; vLLM y TGI requeririan los pesos originales en safetensors del modelo base, no los GGUF.
- Latencia y throughput: no disponibles; dependen de la GPU, la cuantizacion y la longitud de contexto, y no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Valrico-26B-v1.0-GGUF | 25,2B (MoE, activos no disponibles) | no disponible | Apache 2.0 | GGUF | Multimodal, tool-use, solo ingles |
| Qwen3-30B-A3B (abliterated, GGUF de mradermacher) | 30B totales, 3B activos | no disponible en la informacion | Apache 2.0 | GGUF | MoE, solo texto, amplio ecosistema de cuantizaciones |
| Modelos densos de 24-27B en GGUF | 24-27B | variable | variable | GGUF | Mayor coste de inferencia por token al no ser MoE |

La comparacion con Qwen3-30B-A3B es la mas directa por tratarse de otro MoE cuantizado por el mismo autor, pero no se dispone de datos de rendimiento de Valrico que permitan establecer una jerarquia objetiva. Cualquier eleccion entre ambos deberia basarse en evaluaciones propias.

## Limitaciones y advertencias

- Informacion publica muy limitada: no se documentan contexto, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad antes de desplegarlo.
- Idioma: solo se declara ingles; el rendimiento en castellano es desconocido y probablemente deficiente.
- Riesgo de alucinacion: inherente a los modelos generativos; la etiqueta "calibrated" no garantiza calibracion verificada de forma independiente.
- Sesgos: no se han publicado analisis de sesgos del modelo base.
- Cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; el autor solo proporciona cuantizaciones estaticas, sin variantes imatrix ponderadas.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las condiciones del modelo base y de los componentes multimodales.
- El repositorio ocupa 184,9 GB, por lo que la descarga completa requiere espacio en disco considerable; conviene descargar solo la cuantizacion necesaria.
- No apto para produccion sin una evaluacion previa en las tareas objetivo, dada la ausencia de metricas publicas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Valrico-26B-v1.0-GGUF
- Modelo base: https://huggingface.co/eppingt/Valrico-26B-v1.0
- Pagina de descargas del autor: https://hf.tst.eu/model#Valrico-26B-v1.0-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Perfil GitHub del autor: https://github.com/mradermacher
