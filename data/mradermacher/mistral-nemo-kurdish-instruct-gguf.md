# mradermacher/Mistral-Nemo-Kurdish-Instruct-GGUF

## Resumen

Mistral-Nemo-Kurdish-Instruct-GGUF es la version cuantizada en formato GGUF del modelo nazimali/Mistral-Nemo-Kurdish-Instruct, un ajuste fino de Mistral NeMo (12.247.782.400 parametros) especializado en kurdo kurmanji y en ingles. Lo publica mradermacher, un conocido cuantizador independiente de la comunidad open source, y esta pensado para inferencia local con llama.cpp y herramientas compatibles con GGUF. El modelo base parte de Mistral NeMo, desarrollado conjuntamente por Mistral AI y NVIDIA, con arquitectura transformer densa y ventana de contexto nativa de 128.000 tokens.

La relevancia de esta ficha radica en que cubre un nicho poco atendido: la generacion de texto conversacional en kurdo kurmanji con un modelo de ~12.000 millones de parametros que cabe en GPU de consumo en cuantizaciones de 4 bits. El ajuste fino se realizo sobre el dataset saillab/alpaca-kurdish_kurmanji-cleaned y el resultado se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Este repositorio concreto no contiene los pesos originales en safetensors, sino una coleccion de cuantizaciones estaticas (Q2_K a Q8_0) generadas con herramientas de la familia llama.cpp/unsloth. Para obtener cuantizaciones ponderadas con imatrix, el autor remite a un repositorio hermano. El modelo esta etiquetado como conversacional y compatible con text-generation-inference y transformers, aunque el formato de pesos principal es GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (basado en Mistral NeMo) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Mistral NeMo soporta 128.000 tokens, pero el ajuste no lo confirma) |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | kurdo (ku, kurmanji) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es Mistral NeMo, un transformer denso de 12.200 millones de parametros desarrollado por Mistral AI y NVIDIA. Sobre esa base, el autor del modelo original (nazimali) realizo un ajuste fino supervisado orientado a instrucciones en kurdo kurmanji, utilizando el dataset saillab/alpaca-kurdish_kurmanji-cleaned, una version limpiada de un corpus tipo Alpaca traducido a kurdo. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO en el ajuste.

La innovacion tecnica relevante en esta ficha es la cuantizacion: mradermacher genera cuantizaciones estaticas con la herramienta de cuantizacion de llama.cpp, e indica que las variantes IQ suelen superar en calidad a las Q de tamano similar. El repositorio incluye ademas una grafica comparativa de perplejidad entre tipos de cuantizacion y referencias a analisis de la comunidad sobre la relacion calidad/tamano de cada variante. No se documentan innovaciones de decodificacion especulativa ni atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno en kurdo kurmanji e ingles.
- Instrucciones y respuesta a preguntas (formato Alpaca/Instruct) en kurdo.
- Traduccion y generacion bilingue ku-en, gracias al ajuste sobre un corpus paralelo.
- Razonamiento basico y generacion de texto generico heredados del modelo base Mistral NeMo.
- Compatibilidad con text-generation-inference y transformers segun las etiquetas del repositorio.
- Inferencia local via llama.cpp y ecosistema GGUF (Ollama, LM Studio, etc.).
- No se documenta soporte explicito de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente en kurdo kurmanji: el modelo puede gestionar conversaciones multi-turno en kurdo con un tamano de 12.200 millones de parametros, adecuado para despliegues en servidores modestos con cuantizacion Q4_K_M (7,6 GB).
- Traduccion asistida ku-en: util para pre-traducir documentos o mensajes entre kurdo kurmanji e ingles antes de la revision humana, aprovechando el ajuste sobre corpus paralelo.
- Generacion de contenido editorial en kurdo: redaccion de borradores de articulos, resumenes o publicaciones para medios y organizaciones que trabajan en kurmanji.
- Chatbots educativos: asistentes de aprendizaje de kurdo o de ingles para hablantes de kurdo, con contexto conversacional.
- Procesamiento de texto en local sin conexion: al distribuirse en GGUF, puede ejecutarse en portatiles o estaciones de trabajo sin GPU dedicada en cuantizaciones Q4 o Q5.
- Prototipado de aplicaciones NLP para kurdo: base para experimentos de clasificacion, extraccion o generacion en un idioma con pocos recursos, con licencia Apache 2.0 que permite uso comercial.
- Investigacion linguistica: generacion de ejemplos y variaciones en kurmanji para estudios de corpus o evaluacion de modelos multilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~4,9 GB; IQ4_XS ~6,9 GB; Q4_K_M ~7,6 GB; Q5_K_M ~8,8 GB; Q6_K ~10,2 GB; Q8_0 ~13,1 GB. Hay que anadir overhead de contexto y de la propia aplicacion.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M y Q5_K_M; RTX 4090 24 GB para Q6_K y Q8_0 con contexto amplio; A100 o H100 para despliegues con concurrencia alta o contexto largo.
- Cabe en GPU de consumo: si, en cuantizaciones Q2 a Q5 en tarjetas de 8-12 GB; Q6_K y Q8_0 requieren 12-16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (con soporte GGUF), y cualquier runtime compatible con GGUF. El modelo base en safetensors puede servirse con vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Mistral-Nemo-Kurdish-Instruct (este) | 12.200 M | no disponible (base: 128.000) | ku, en | Apache 2.0 | GGUF, safetensors |
| Mistral NeMo base | 12.200 M | 128.000 | multilingue | Apache 2.0 | safetensors |
| Mistral 7B Instruct | 7.300 M | 32.000 | en y otros | Apache 2.0 | safetensors, GGUF |
| Llama 3.1 8B Instruct | 8.000 M | 128.000 | multilingue | Llama 3.1 Community License | safetensors, GGUF |

La comparativa se limita a caracteristicas estructurales; no hay datos de rendimiento publicados para el modelo ajustado en la informacion disponible. Frente a Mistral 7B y Llama 3.1 8B, este modelo ofrece un tamano mayor y un ajuste especifico para kurdo, pero carece de benchmarks publicos que permitan comparar su calidad real en tareas estandar.

## Limitaciones y advertencias

- No se han publicado benchmarks: no hay evidencia cuantitativa de la calidad del ajuste en kurdo ni de la degradacion respecto al modelo base.
- Riesgo de alucinacion: como todo modelo generativo de 12.000 millones de parametros, puede inventar hechos, especialmente en un idioma de bajos recursos como el kurdo kurmanji.
- Sesgos: el dataset de ajuste (Alpaca traducido) puede introducir sesgos de traduccion y de dominio; no se documenta ninguna mitigacion.
- Cobertura limitada de idiomas: solo kurdo kurmanji e ingles; no se garantiza un rendimiento aceptable en sorani, zazaki u otras variedades kurdas.
- Contexto: aunque el modelo base soporta 128.000 tokens, el ajuste no confirma esa ventana; conviene validar el comportamiento con contextos largos antes de produccion.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_M estan marcadas por el autor como de menor calidad; para produccion se recomienda Q4_K_M o superior.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias; el modelo se distribuye "tal cual".
- El repositorio es una cuantizacion de terceros: los pesos originales y la responsabilidad del ajuste recaen en nazimali, no en mradermacher.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mistral-Nemo-Kurdish-Instruct-GGUF
- Modelo base ajustado: https://huggingface.co/nazimali/Mistral-Nemo-Kurdish-Instruct
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Mistral-Nemo-Kurdish-Instruct-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Mistral-Nemo-Kurdish-Instruct-GGUF
- Dataset de ajuste: https://huggingface.co/datasets/saillab/alpaca-kurdish_kurmanji-cleaned
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
