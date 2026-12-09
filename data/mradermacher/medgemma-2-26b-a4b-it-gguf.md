# mradermacher/medgemma-2-26B-A4B-it-GGUF

## Resumen

MedGemma 2 26B A4B IT es un modelo multimodal especializado en el ambito sanitario desarrollado por Google, distribuido originalmente bajo la licencia Health AI Developer Foundations. Esta ficha documenta la version cuantizada en formato GGUF publicada por mradermacher, que permite ejecutar el modelo en entornos con recursos limitados mediante llama.cpp y herramientas compatibles. El modelo base combina una arquitectura de mezcla de expertos (MoE) con aproximadamente 25.230 millones de parametros totales, lo que sugiere una activacion parcial por token caracteristica de este tipo de disenos.

La relevancia de esta publicacion radica en que traslada un modelo medico de gran tamano al ecosistema GGUF, facilitando su despliegue local en estaciones de trabajo con GPU de consumo y su integracion en pipelines de inferencia cuantizada. Al tratarse de una cuantizacion estatica del modelo de Google, hereda sus capacidades conversacionales y multimodales (se incluyen ficheros mmproj para el proyector visual) pero tambien sus restricciones de licencia y sus limitaciones en cuanto a idiomas soportados, limitados al ingles segun la informacion disponible.

Esta ficha se centra en la version GGUF de mradermacher, no en el modelo original de Google, por lo que los datos de arquitectura, entrenamiento y benchmarks del modelo base no se detallan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MoE segun nomenclatura A4B; detalles no confirmados) |
| Parametros totales | 25.233.142.046 (aprox. 25,23 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; proyector multimodal mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | health-ai-developer-foundations (other) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. La nomenclatura "26B-A4B" del identificador sugiere un diseno de mezcla de expertos con aproximadamente 26 mil millones de parametros totales y alrededor de 4 mil millones activos por token, pero este dato no se confirma explicitamente en la model card de la cuantizacion. El modelo es de tipo conversacional (etiqueta conversational) e incluye componentes multimodales, como evidencian los ficheros mmproj incluidos en el repositorio GGUF.

Respecto al entrenamiento, no se han publicado en la informacion disponible detalles sobre el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion de mradermacher es de tipo estatico (quantize_version 2, output_tensor_quantised 1) y se genero a partir del modelo google/medgemma-2-26B-A4B-it en formato Hugging Face. Existe ademas una variante con cuantizacion ponderada/imatrix publicada en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dominios sanitarios segun la denominacion del modelo base.
- Procesamiento multimodal: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que indica soporte de entrada de imagenes junto al texto.
- Razonamiento y respuesta a preguntas en contextos medicos (capacidad inferida del nombre y proposito del modelo base; no verificada con benchmarks en esta ficha).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia clinica documental: el modelo puede resumir y estructurar informes medicos en ingles, aprovechando su especializacion sanitaria y su condicion de modelo conversacional para tareas de sintesis de historiales.
- Analisis de imagenes medicas asistido: gracias a los ficheros mmproj incluidos, es posible alimentar radiografias o imagenes dermatologicas junto a una consulta textual para obtener descripciones preliminares, siempre con supervision profesional.
- Formacion y simulacion clinica: puede emplearse como motor de dialogos de practica para estudiantes de medicina en entornos controlados, generando respuestas a casos clinicos planteados en ingles.
- Triaje conversacional en ingles: integrado en un chatbot de preevaluacion de sintomas, el modelo puede mantener conversaciones multi-turno y derivar al paciente a un profesional, aunque su uso en produccion requiere validacion regulatoria.
- Investigacion en NLP clinico: sirve como base para experimentos de extraccion de entidades o clasificacion de notas clinicas en ingles, ejecutable localmente gracias a las cuantizaciones Q4_K_M y Q5_K_M.
- Despliegue en estaciones de trabajo sin GPU de datacenter: las cuantizaciones Q4_K_S (15,6 GB) y Q4_K_M (16,9 GB) permiten ejecutar el modelo en equipos con 24 GB de VRAM o incluso en CPU con suficiente RAM, facilitando prototipado local.
- Evaluacion comparativa de cuantizaciones: investigadores pueden usar los distintos niveles (Q2_K a Q8_0) para medir el impacto de la cuantizacion en la calidad de respuestas medicas antes de elegir un despliegue definitivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10,7 GB con Q2_K, 13,4 GB con Q3_K_M, 16,9 GB con Q4_K_M, 22,7 GB con Q6_K y 27,0 GB con Q8_0. A estas cifras hay que sumar el proyector multimodal (0,9 GB en Q8_0 o 1,3 GB en f16) y el espacio para el contexto KV cache.
- GPU recomendadas: para Q4_K_M y superiores se recomienda una RTX 4090 (24 GB) o una A100/H100 para mayor contexto y throughput; para Q2_K y Q3_K_S podria bastar una RTX 3090 o 4080 con 16-24 GB.
- Cabe en GPU de consumo: si, en modelos como RTX 4090, RTX 3090, RTX 4080 y, con cuantizaciones bajas, en GPUs de 16 GB. Tambien es viable en CPU con 32-64 GB de RAM usando llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el repositorio esta etiquetado como endpoints_compatible. La libreria declarada es transformers, pero el formato GGUF esta pensado para llama.cpp y derivados.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MedGemma 2 26B A4B IT (GGUF, mradermacher) | 25,23 mil millones | no disponible | health-ai-developer-foundations | GGUF | Cuantizacion estatica de un modelo medico de Google con soporte multimodal |
| Modelo base google/medgemma-2-26B-A4B-it | 25,23 mil millones | no disponible | health-ai-developer-foundations | safetensors | Version original sin cuantizar; pesos completos |
| MedGemma 2 26B A4B IT i1 (mradermacher) | 25,23 mil millones | no disponible | health-ai-developer-foundations | GGUF | Variante con cuantizacion ponderada/imatrix, calidad potencialmente superior |

No se dispone de informacion sobre otros modelos medicos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: la licencia health-ai-developer-foundations (Health AI Developer Foundations de Google) impone condiciones especificas para uso comercial y sanitario; es imprescindible revisar los terminos enlazados antes de cualquier despliegue en produccion.
- Idioma: el modelo solo declara soporte de ingles, por lo que su uso en castellano u otros idiomas no esta garantizado y puede degradar la calidad de forma significativa.
- Riesgo de alucinacion: como todo modelo generativo, puede producir informacion medica incorrecta o inventada; no debe usarse como sustituto del criterio clinico profesional.
- Ausencia de benchmarks: no se han publicado resultados de evaluacion en la informacion disponible, lo que impide cuantificar su fiabilidad frente a alternativas.
- Cuantizacion: las versiones Q2_K y Q3_K reducen la calidad; para uso sanitario se recomienda Q4_K_M o superior, con el consiguiente aumento de requisitos de VRAM.
- Modelo derivado: esta ficha describe una cuantizacion de terceros (mradermacher), no el modelo oficial de Google; los posibles errores de conversion o cuantizacion no estan avalados por el autor original.
- Fecha de publicacion futura: el repositorio figura creado el 2026-12-09, dato que conviene verificar en la pagina de Hugging Face antes de confiar en el.
- Sin datos de sesgos: no se ha publicado informacion sobre sesgos demograficos o clinicos en la documentacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/medgemma-2-26B-A4B-it-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/medgemma-2-26B-A4B-it-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#medgemma-2-26B-A4B-it-GGUF
- Terminos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
