# mradermacher/K2-Horizon-7B-GGUF

## Resumen

K2-Horizon-7B-GGUF es la version cuantizada en formato GGUF del modelo K2-Horizon-7B, desarrollado por IFM y convertido a GGUF por el usuario mradermacher. Se trata de un modelo denso de aproximadamente 9.000 millones de parametros (8.999.178.240 segun los metadatos del Hub) orientado a tareas conversacionales y de razonamiento, con pesos abiertos bajo licencia Apache 2.0 y entrenado exclusivamente en ingles.

La relevancia de esta publicacion radica en que facilita el despliegue local del modelo base en hardware de consumo mediante cuantizaciones que van desde Q2_K (3,9 GB) hasta f16 (18,1 GB), incluyendo las recomendadas Q4_K_M (5,7 GB) y Q8_0 (9,7 GB). El modelo base fue entrenado sobre datasets propietarios de IFM que cubren texto general, razonamiento de codigo, razonamiento matematico y comportamientos de preentrenamiento, lo que sugiere un enfasis en capacidades de razonamiento estructurado.

Al estar publicado bajo Apache 2.0 y con cuantizaciones listas para llama.cpp y motores compatibles con GGUF, el modelo resulta especialmente interesante para desarrolladores que necesitan ejecutar un modelo de ~9B en local sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (inferido de la etiqueta "dense"; detalles de capas y atencion no disponibles) |
| Parametros totales | 8.999.178.240 (~9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (y variantes i1/imatrix en el repo hermano) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones), modelo base en safetensors via transformers |

## Arquitectura y entrenamiento

K2-Horizon-7B es un modelo denso de aproximadamente 9.000 millones de parametros. La model card del repo cuantizado no detalla el numero de capas, dimensiones de atencion, tipo de atencion (MHA/GQA) ni la longitud de contexto nativa, por lo que esos datos deben consultarse en la ficha del modelo base IFM/K2-Horizon-7B.

Los datasets declarados en los metadatos son IFM/TxT360-v2, IFM/Code-Reasoning, IFM/Math-Reasoning y IFM/Pretrain-Behaviors. Esta composicion indica un entrenamiento que combina texto general con datos especificos de razonamiento de codigo y matematicas, mas una fase de comportamientos de preentrenamiento. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta de cada dataset ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento.

La cuantizacion la realiza mradermacher con su pipeline habitual (quantize_version 2, output_tensor_quantised 1, convert_type hf), ofreciendo tanto cuantizaciones "static" en este repo como cuantizaciones ponderadas/imatrix en el repo K2-Horizon-7B-i1-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles, con pipeline declarado como "conversational".
- Razonamiento de codigo y matematicas, segun los datasets de entrenamiento declarados (IFM/Code-Reasoning, IFM/Math-Reasoning).
- Capacidades de razonamiento multi-paso inferidas de los datos de entrenamiento, aunque no se documentan modos explicitos de "thinking".
- Soporte de conversaciones multi-turno (etiqueta conversational y endpoints_compatible).
- Compatibilidad con endpoints de inferencia compatibles con la API de Hugging Face.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Tool calling / function calling: no documentado en la informacion disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede gestionarse mediante llama.cpp u Ollama en una GPU de consumo usando la cuantizacion Q4_K_M (5,7 GB), lo que permite desplegar un chatbot privado sin conexion a servicios externos.
- Generacion y revision de codigo en entornos de desarrollo: los datasets de razonamiento de codigo sugieren buen desempeno en tareas de programacion; puede integrarse en editores o pipelines de CI como asistente de revision con inferencia local.
- Resolucion de problemas matematicos paso a paso: el entrenamiento sobre IFM/Math-Reasoning lo hace adecuado para tutoria o generacion de explicaciones matematicas en aplicaciones educativas en ingles.
- Prototipado rapido de agentes conversacionales: al ser compatible con endpoints y con el formato GGUF, puede conectarse a frameworks de agentes (LangChain, LlamaIndex) para pruebas de concepto sin coste de API.
- Evaluacion comparativa de cuantizaciones: el repo ofrece 12 variantes de cuantizacion, lo que permite medir el impacto de la precision en calidad y velocidad para elegir el punto optimo en produccion.
- Despliegue en entornos con restricciones de privacidad: al ser Apache 2.0 y ejecutable localmente, encaja en escenarios donde los datos no pueden salir de la organizacion (analisis de documentos internos en ingles, resumenes, extraccion de informacion).
- Fine-tuning ligero sobre el modelo base: quienes necesiten adaptar el modelo a un dominio concreto pueden partir de IFM/K2-Horizon-7B en safetensors y luego cuantizar con las recetas de mradermacher.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~3,9 GB; Q4_K_M ~5,7 GB; Q8_0 ~9,7 GB; f16 ~18,1 GB. Anadir aproximadamente 1-2 GB para KV cache y overhead segun longitud de contexto.
- GPU recomendadas: RTX 4090 (24 GB) permite Q8_0 o f16 con contexto moderado; RTX 3090/4080 (16-24 GB) permiten Q6_K o Q8_0; GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070) permiten Q4_K_M o Q5_K_M con comodidad.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores usando Q4_K_S/Q4_K_M; en 6 GB con Q3_K_M o Q2_K (con perdida de calidad).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| K2-Horizon-7B-GGUF | ~9B denso | No disponible | Apache 2.0 | GGUF | Este modelo; solo ingles |
| Mistral-7B-Instruct (referencia) | ~7,2B denso | 32K (v0.3) | Apache 2.0 | safetensors, GGUF | Multilingue, ampliamente adoptado |
| Llama 3.1 8B Instruct (referencia) | ~8B denso | 128K | Llama 3.1 Community | safetensors, GGUF | Multilingue, ecosistema amplio |
| Qwen2.5 7B Instruct (referencia) | ~7,6B denso | 128K | Apache 2.0 | safetensors, GGUF | Multilingue, buen rendimiento en codigo y matematicas |

Nota: los datos de los modelos de referencia corresponden a conocimiento general y no a la informacion proporcionada en esta busqueda; se incluyen solo como orientacion comparativa de categoria. No hay benchmarks publicados de K2-Horizon-7B en la informacion disponible para comparar rendimiento real.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles: el rendimiento en castellano u otros idiomas sera previsiblemente pobre.
- Longitud de contexto no documentada: no se puede asumir soporte de ventanas largas sin verificar en el modelo base.
- Riesgo de alucinacion estandar en modelos de ~9B sin datos publicados de evaluacion de fidelidad.
- Ausencia de benchmarks publicados: dificulta la comparacion objetiva con alternativas y la decision de adopcion en produccion.
- La cuantizacion Q2_K y Q3_K_M pueden degradar notablemente la calidad (la propia model card marca Q3_K_M como "lower quality"); se recomienda Q4_K_M o superior para uso serio.
- La licencia Apache 2.0 permite uso comercial sin restricciones significativas, pero conviene verificar la licencia del modelo base IFM/K2-Horizon-7B por si hubiera terminos adicionales.
- No se documenta soporte de tool calling ni de modos de razonamiento explicitos; no asumir su disponibilidad sin pruebas.
- El repo ocupa 81,5 GB en total por incluir todas las cuantizaciones; descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/K2-Horizon-7B-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/K2-Horizon-7B-i1-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#K2-Horizon-7B-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Web del patrocinador: https://www.nethype.de/
