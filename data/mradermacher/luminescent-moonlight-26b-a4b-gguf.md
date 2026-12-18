# mradermacher/Luminescent-Moonlight-26B-A4B-GGUF

## Resumen

Luminescent-Moonlight-26B-A4B-GGUF es la version cuantizada en formato GGUF del modelo Luminescent-Moonlight-26B-A4B, un merge de modelos publicado por el usuario Sorihon y convertido a GGUF por mradermacher. El nombre indica un modelo de tipo Mixture of Experts (MoE) con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones de parametros activos por token (denotado por "A4B"), lo que lo situa en la categoria de modelos grandes con coste de inferencia reducido.

El modelo original se construyo mediante mergekit, una herramienta de fusion de pesos, por lo que no es un modelo entrenado desde cero sino una combinacion de pesos de otros modelos. Esta orientado al idioma ingles y se distribuye unicamente en formato GGUF con multiples niveles de cuantizacion, desde Q2_K (10,9 GB) hasta Q8_0 (27,7 GB), lo que facilita su despliegue en hardware de consumo mediante llama.cpp y herramientas compatibles.

Su relevancia radica en que permite ejecutar un modelo de ~26B parametros con activacion dispersa (~4B activos) en GPUs de consumo, manteniendo un equilibrio entre capacidad y requisitos de VRAM. Sin embargo, al tratarse de un merge sin model card tecnica detallada, la informacion sobre entrenamiento, contexto y rendimiento es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), inferida del nombre "A4B"; detalles internos no disponibles |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | ~4B (inferido del sufijo "A4B"; no confirmado en documentacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; versiones i1 (weighted/imatrix) en repo separado |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (tambien disponible el modelo base en formato transformers/safetensors) |

## Arquitectura y entrenamiento

La arquitectura es de tipo Mixture of Experts, segun se deduce del sufijo "A4B" del nombre y del tamano de parametros totales (~26B). No obstante, la model card no proporciona detalles sobre el numero de expertos, la dimension de las capas, el mecanismo de enrutamiento ni la longitud de contexto nativa.

El modelo original (Sorihon/Luminescent-Moonlight-26B-A4B) fue creado mediante mergekit, una herramienta de fusion de pesos que combina los pesos de varios modelos base. Esto implica que no hubo un entrenamiento desde cero ni un proceso documentado de RLHF o DPO en esta ficha. La cuantizacion a GGUF la realizo mradermacher usando un proceso de conversion desde el formato Hugging Face (convert_type: hf), con tensor quantization version 2. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni innovaciones tecnicas especificas.

## Capacidades

- Generacion de texto en ingles (idioma declarado en los metadatos).
- Razonamiento y generacion de codigo: capacidades esperables en un modelo de ~26B parametros, aunque no documentadas explicitamente.
- Soporte de tool calling / function calling: no disponible en la documentacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Compatibilidad con endpoints de inferencia: el tag "endpoints_compatible" sugiere compatibilidad con infraestructura de despliegue estandar.

## Casos de uso

- Inferencia local en GPU de consumo: con cuantizaciones Q4_K_M (17,3 GB) o Q4_K_S (16,0 GB) el modelo cabe en GPUs con 24 GB de VRAM como la RTX 4090, permitiendo ejecutar un modelo de ~26B parametros con activacion ~4B en estaciones de trabajo locales.
- Prototipado de aplicaciones en ingles: al ser un modelo de proposito general en ingles, puede usarse para generar texto, resumir o responder preguntas en entornos de desarrollo antes de migrar a modelos mayores.
- Despliegue en servidores con llama.cpp: el formato GGUF y la disponibilidad de cuantizaciones desde Q2_K (10,9 GB) permiten ejecutar el modelo en servidores con VRAM limitada o incluso en CPU con cuantizaciones agresivas.
- Evaluacion de merges comunitarios: investigadores interesados en el efecto de mergekit sobre modelos MoE pueden usar esta version cuantizada para comparar calidad frente al modelo base sin necesidad de descargar los pesos completos en safetensors.
- Integracion en pipelines con endpoints compatibles: el tag "endpoints_compatible" facilita su uso en plataformas de inferencia que aceptan modelos GGUF, como parte de flujos de generacion de texto.
- Experimentacion con cuantizaciones: la disponibilidad de 11 niveles de cuantizacion (desde Q2_K hasta Q8_0) permite estudiar el trade-off entre calidad y tamano en un modelo MoE de ~26B, util para decidir que cuantizacion usar en produccion.
- Generacion de texto offline: para entornos sin conexion o con requisitos de privacidad, el modelo puede ejecutarse localmente con llama.cpp u Ollama una vez convertido al formato adecuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion):
  - Q2_K: ~11 GB
  - Q3_K_S: ~13 GB
  - Q3_K_M: ~14 GB
  - Q3_K_L: ~14,5 GB
  - IQ4_XS: ~15 GB
  - Q4_K_S: ~16 GB
  - Q4_K_M: ~17,5 GB
  - Q5_K_S: ~19 GB
  - Q5_K_M: ~20 GB
  - Q6_K: ~23,5 GB
  - Q8_0: ~28 GB
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M/Q5_K_M; A100 40 GB o H100 para Q6_K/Q8_0; GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16GB) para Q3_K_M o IQ4_XS.
- Cabe en GPU de consumo: si, en RTX 4090 con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB con cuantizaciones Q3 o IQ4_XS.
- Opciones de despliegue: llama.cpp, Ollama (previa conversion o uso de GGUF), y servidores compatibles con GGUF. No se menciona soporte explicito de vLLM o TGI en la documentacion.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con ~4B parametros activos, se espera un throughput superior al de un modelo denso de 26B, pero no hay datos medidos en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales. Alternativas de categoria similar (MoE de ~26B con ~4B activos) incluyen:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Luminescent-Moonlight-26B-A4B-GGUF | ~26B | ~4B (inferido) | no disponible | no disponible | GGUF |
| Alternativas MoE de ~26B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables concretos con datos verificables. Se recomienda consultar el modelo base Sorihon/Luminescent-Moonlight-26B-A4B para obtener mas contexto sobre su origen.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al ser un merge de modelos en ingles, es probable que herede sesgos de los modelos base, pero no hay informacion al respecto.
- Riesgo de alucinacion: no evaluado en la documentacion; como modelo de lenguaje generativo, presenta riesgo inherente de alucinacion.
- Limitaciones de contexto o idioma: el idioma declarado es unicamente ingles; la longitud de contexto no esta documentada, lo que impide planificar aplicaciones que requieran ventanas largas.
- Restricciones de licencia: la licencia no esta disponible en los metadatos, lo que impide confirmar si el uso comercial esta permitido. Es imprescindible verificar la licencia del modelo base antes de usarlo en produccion.
- Caveats para produccion: al tratarse de un merge sin model card tecnica detallada, no hay garantias sobre calidad, estabilidad ni comportamiento en tareas especificas. La ausencia de benchmarks publicados dificulta la seleccion frente a alternativas.
- El modelo es una cuantizacion de un merge comunitario; la calidad final depende tanto del merge original como del proceso de cuantizacion. Las cuantizaciones Q2_K y Q3_K_M estan marcadas como de menor calidad en la propia model card.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Luminescent-Moonlight-26B-A4B-GGUF
- Modelo base: https://huggingface.co/Sorihon/Luminescent-Moonlight-26B-A4B
- Version i1 (weighted/imatrix): https://huggingface.co/mradermacher/Luminescent-Moonlight-26B-A4B-i1-GGUF
- Pagina de overview del modelo: https://hf.tst.eu/model#Luminescent-Moonlight-26B-A4B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
