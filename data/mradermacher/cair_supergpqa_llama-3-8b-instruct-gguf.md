# mradermacher/CaIR_SuperGPQA_Llama-3-8B-Instruct-GGUF

## Resumen

CaIR_SuperGPQA_Llama-3-8B-Instruct es un ajuste fino de Llama-3-8B-Instruct desarrollado por el usuario shi-rq, orientado a tareas de razonamiento cientifico y respuesta a preguntas de nivel experto. El modelo parte de los pesos de Meta Llama 3 8B Instruct y se ha entrenado sobre el dataset SuperGPQA (m-a-p/SuperGPQA), un conjunto de preguntas de posgrado que abarca disciplinas como matematicas, fisica, quimica, biologia, ingenieria y humanidades. La version aqui documentada es una cuantizacion estatica en formato GGUF producida por mradermacher, que permite ejecutar el modelo en hardware de consumo.

El modelo conserva la arquitectura transformer decoder-only de Llama 3, con 8.030.261.248 parametros totales (8B) y una ventana de contexto nativa de 8.192 tokens, ampliable mediante tecnicas de RoPE scaling. Su relevancia actual radica en que ofrece un rendimiento especializado en dominios cientificos sobre una base ampliamente soportada por el ecosistema (llama.cpp, Ollama, vLLM), con cuantizaciones que van desde 3,3 GB hasta 16,2 GB, lo que facilita su despliegue local.

La licencia es Llama 3 Community License, lo que permite uso comercial con ciertas restricciones (por ejemplo, si el modelo supera los 700 millones de usuarios activos mensuales se requiere licencia adicional de Meta). El repositorio acumula 867 descargas y esta etiquetado como compatible con endpoints y conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3) |
| Parametros totales | 8.030.261.248 (8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (nativo; ampliable con RoPE scaling) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Llama 3 Community License (llama3) |
| Formato de pesos | GGUF (cuantizaciones estaticas); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es Llama-3-8B-Instruct, un transformer decoder-only con 32 capas, atencion multi-cabeza con GQA (Grouped Query Attention), 8 cabezas de atencion y 8 cabezas KV, embedding de 4.096 dimensiones y funcion de activacion SwiGLU. La longitud de contexto nativa es de 8.192 tokens. El ajuste fino realizado por shi-rq se llevo a cabo sobre el dataset SuperGPQA, que contiene preguntas de nivel de posgrado en 13 disciplinas principales y 285 subdisciplinas, disenado para evaluar razonamiento cientifico avanzado.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset utilizado en el ajuste ni si se emplearon tecnicas de RLHF o DPO adicionales. La model card del repositorio de cuantizacion no incluye hiperparametros de entrenamiento ni detalles sobre el proceso de fine-tuning. La cuantizacion fue realizada por mradermacher con version de cuantizacion 2 y tensor quantised output, generando exclusivamente cuantizaciones estaticas (sin imatrix/weighted quants disponibles en el momento de la publicacion).

## Capacidades

- Generacion de texto y razonamiento cientifico de nivel experto, especialmente en disciplinas STEM y humanidades cubiertas por SuperGPQA.
- Respuesta a preguntas de opcion multiple y formato abierto en contextos academicos y de investigacion.
- Razonamiento multi-paso para problemas que requieren descomposicion logica.
- Capacidades multilingues limitadas: la model card declara unicamente ingles, aunque el modelo base Llama 3 tiene cierto soporte multilingue no garantizado.
- Soporte de conversacion multi-turno (etiqueta conversational en el repositorio).
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Evaluacion academica automatizada: el modelo puede generar respuestas a preguntas de nivel de posgrado en fisica, quimica o matematicas, util para pre-evaluar exámenes o generar borradores de soluciones que un experto revisa despues.
- Asistente de estudio especializado: integrado en una aplicacion de aprendizaje, puede explicar conceptos cientificos complejos y resolver problemas paso a paso, aprovechando su ajuste sobre SuperGPQA.
- Generacion de preguntas de evaluacion: util para docentes que necesitan crear bancos de preguntas de dificultad elevada en disciplinas cientificas, con la ventaja de que el modelo ha visto el formato del dataset SuperGPQA.
- Investigacion preliminar: como asistente de lluvia de ideas o primer borrador en revision de literatura cientifica, dado su entrenamiento en dominios especializados.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones GGUF (desde 3,3 GB en Q2_K hasta 8,6 GB en Q8_0), puede ejecutarse en portatiles con GPU consumer para tareas de razonamiento cientifico sin conexion.
- Prototipado rapido de pipelines de QA cientifico: al ser compatible con llama.cpp y Ollama, se puede integrar en scripts de evaluacion o demos interactivas con latencia baja en hardware modesto.
- Filtrado y clasificacion de contenido tecnico: el modelo puede clasificar o resumir articulos cientificos en ingles, aunque su ventana de contexto de 8K limita documentos largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~3,3 GB
  - Q3_K_S: ~3,8 GB
  - Q4_K_M: ~5,0 GB
  - Q5_K_M: ~5,8 GB
  - Q6_K: ~6,7 GB
  - Q8_0: ~8,6 GB
  - f16: ~16,2 GB
- GPU recomendadas: RTX 3060 12 GB o superior para cuantizaciones Q4/Q5; RTX 4090 24 GB para Q8_0 o f16 con contexto completo; A100/H100 para despliegues de alta concurrencia con vLLM.
- Cabe en GPU consumer: si, desde GPUs con 6 GB (Q2_K) hasta 12 GB (Q6_K/Q8_0 con contexto moderado). Para f16 se recomienda 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF), TGI (si se convierte a safetensors). El repositorio esta etiquetado como endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. En una RTX 4090 con Q4_K_M se puede esperar un throughput del orden de decenas de tokens por segundo, pero no se confirma con datos del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CaIR_SuperGPQA_Llama-3-8B-Instruct (este) | 8B | 8.192 | Llama 3 | GGUF | Ajuste especializado en SuperGPQA |
| Llama-3-8B-Instruct (base) | 8B | 8.192 | Llama 3 | safetensors, GGUF | Modelo generalista, sin ajuste cientifico |
| Mistral-7B-Instruct | 7B | 32.768 | Apache 2.0 | safetensors, GGUF | Contexto mayor, licencia mas permisiva |
| Qwen2.5-7B-Instruct | 7B | 32.768 | Apache 2.0 | safetensors, GGUF | Buen rendimiento en codigo y matematicas |

No se dispone de datos de rendimiento comparativo en benchmarks para este ajuste especifico, por lo que la comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de Llama 3, incluyendo sesgos de genero, culturales y geograficos presentes en los datos de preentrenamiento de Meta. El ajuste sobre SuperGPQA puede reforzar sesgos academicos occidentales.
- Riesgo de alucinacion: como todo modelo generativo, puede producir respuestas plausibles pero incorrectas, especialmente en disciplinas cientificas donde la precision es critica. No debe usarse como fuente unica de verdad en contextos medicos, legales o de ingenieria.
- Limitaciones de contexto: 8.192 tokens nativos, insuficiente para documentos cientificos largos o conversaciones muy extensas sin tecnicas de ampliacion.
- Limitaciones de idioma: la model card declara solo ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Restricciones de licencia: Llama 3 Community License permite uso comercial con condiciones, incluyendo la obligacion de incluir el aviso de licencia y la restriccion de superar 700 millones de usuarios activos mensuales sin licencia adicional de Meta.
- Caveat de produccion: las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad; para uso en produccion se recomienda Q4_K_M o superior. No hay cuantizaciones con imatrix disponibles, lo que puede afectar la perplejidad en comparacion con cuantizaciones ponderadas.
- El repositorio tiene 0 likes y 867 descargas, lo que sugiere poca validacion comunitaria; no se han publicado evaluaciones independientes.

## Enlaces

- Repositorio Hugging Face (cuantizacion GGUF): https://huggingface.co/mradermacher/CaIR_SuperGPQA_Llama-3-8B-Instruct-GGUF
- Modelo base (ajuste fino): https://huggingface.co/shi-rq/CaIR_SuperGPQA_Llama-3-8B-Instruct
- Dataset SuperGPQA: https://huggingface.co/datasets/m-a-p/SuperGPQA
- Pagina de descargas de mradermacher para este modelo: https://hf.tst.eu/model#CaIR_SuperGPQA_Llama-3-8B-Instruct-GGUF
- Repositorio de solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- GitHub de mradermacher: https://github.com/mradermacher
