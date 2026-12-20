# mradermacher/Neural-4-QA-7b-GGUF

## Resumen

Neural-4-QA-7b-GGUF es la version cuantizada en formato GGUF del modelo Kukedlc/Neural-4-QA-7b, un modelo de lenguaje de 7.241.732.096 parametros (aproximadamente 7,24 B) obtenido mediante tecnicas de fusion de modelos (mergekit y lazymergekit). La cuantizacion la realiza mradermacher, un autor conocido por publicar versiones GGUF de modelos open source para su uso con llama.cpp y herramientas compatibles.

El modelo fusiona cinco modelos base de la familia de 7 B: yam-peleg/Experiment21-7B, CultriX/NeuralTrix-bf16, louisgrc/Montebello_7B_SLERP, CorticalStack/pastiche-crown-clown-7b-dare-dpo y chihoonlee10/T3Q-Mistral-Orca-Math-DPO. Esta combinacion busca aunar capacidades de razonamiento, matematicas y dialogo, con enfasis en tareas de pregunta-respuesta (QA), como sugiere el nombre.

Es relevante para desarrolladores que necesitan desplegar un modelo de 7 B en hardware de consumo o servidores modestos con cuantizaciones que van de 2,8 GB (Q2_K) a 14,6 GB (f16), bajo licencia Apache 2.0 y con soporte para endpoints compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de fusion de modelos de 7 B; arquitectura especifica no disponible) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusion (merge) de cinco modelos de 7 B mediante mergekit y lazymergekit. Los modelos fuente identificados son yam-peleg/Experiment21-7B, CultriX/NeuralTrix-bf16, louisgrc/Montebello_7B_SLERP, CorticalStack/pastiche-crown-clown-7b-dare-dpo y chihoonlee10/T3Q-Mistral-Orca-Math-DPO. La tecnica concreta de fusion (SLERP, DARE, TIES u otra) no esta detallada en la informacion disponible, aunque la presencia de Montebello_7B_SLERP y pastiche-crown-clown-7b-dare-dpo sugiere el uso de metodos SLERP y DARE en la composicion.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo fusionado. La cuantizacion GGUF la realiza mradermacher con cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1, tipo de conversion hf). Se ofrecen tambien cuantizaciones ponderadas/imatrix en el repositorio mradermacher/Neural-4-QA-7b-i1-GGUF.

## Capacidades

- Generacion de texto en ingles, orientada a tareas de pregunta-respuesta (QA) segun el nombre del modelo.
- Razonamiento y matematicas: uno de los modelos fuente (chihoonlee10/T3Q-Mistral-Orca-Math-DPO) esta especializado en matematicas, lo que sugiere cierta capacidad en este dominio.
- Dialogo conversacional: la fusion incluye modelos con entrenamiento DPO que favorecen respuestas alineadas.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del modelo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Sistemas de pregunta-respuesta sobre documentacion tecnica: el modelo, orientado a QA por su denominacion, puede responder preguntas concretas sobre manuales o bases de conocimiento en ingles, ejecutandose en local con cuantizaciones Q4_K_M de 4,5 GB.
- Asistente conversacional en ingles para atencion al cliente: la fusion incluye modelos entrenados con DPO, lo que puede ofrecer respuestas mas alineadas en conversaciones multi-turno, aunque la longitud de contexto no esta confirmada.
- Apoyo en tareas matematicas basicas: la presencia de T3Q-Mistral-Orca-Math-DPO en la fusion permite usar el modelo para resolver problemas aritmeticos y explicar pasos intermedios en entornos educativos.
- Despliegue en hardware de consumo: las cuantizaciones Q3_K_S (3,3 GB) y Q4_K_S (4,2 GB) permiten ejecutar el modelo en GPUs consumer como RTX 3060 de 12 GB o incluso en CPU con llama.cpp.
- Prototipado rapido de aplicaciones LLM: al estar en formato GGUF y ser compatible con endpoints, puede integrarse en Ollama o llama.cpp para pruebas de concepto sin necesidad de infraestructura GPU dedicada.
- Generacion de texto en pipelines de procesamiento por lotes: con cuantizacion Q8_0 (7,8 GB) se obtiene buena calidad para tareas de resumen o clasificacion de texto en ingles ejecutadas en servidores con una sola GPU.
- Evaluacion comparativa de modelos fusionados: sirve como referencia para investigadores que estudian el efecto de las tecnicas de merge en modelos de 7 B, dado que se conocen los cinco modelos fuente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~2,8 GB; Q3_K_S ~3,3 GB; Q4_K_S ~4,2 GB; Q4_K_M ~4,5 GB; Q5_K_M ~5,2 GB; Q6_K ~6,0 GB; Q8_0 ~7,8 GB; f16 ~14,6 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: para f16 o Q8_0, una RTX 4090 (24 GB) o A100/H100; para Q4_K_M, una RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB es suficiente.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas de VRAM usando cuantizaciones Q3_K_S a Q5_K_M; las cuantizaciones Q2_K y Q3_K_S pueden caber en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo tambien es compatible con endpoints (tag endpoints_compatible).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Neural-4-QA-7b-GGUF | 7,24 B | no disponible | Apache 2.0 | GGUF | Fusion de 5 modelos de 7 B, solo ingles |
| Kukedlc/Neural-4-QA-7b | 7,24 B | no disponible | Apache 2.0 | safetensors (presumible) | Modelo base sin cuantizar del que deriva esta version |
| mradermacher/Neural-4-QA-7b-i1-GGUF | 7,24 B | no disponible | Apache 2.0 | GGUF (imatrix) | Version con cuantizaciones ponderadas/imatrix del mismo modelo |
| Modelos Mistral-7B base | ~7,2 B | 32 K (tipico) | Apache 2.0 | safetensors/GGUF | Alternativa popular de 7 B; contexto y rendimiento no comparados aqui por falta de datos |

La comparativa se limita a variantes del mismo modelo y a la familia Mistral-7B por afinidad de tamano; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser una fusion de modelos entrenados principalmente en ingles, es probable que herede sesgos de sus modelos fuente.
- Riesgo de alucinacion: presente como en cualquier LLM de 7 B; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: el modelo solo declara soporte para ingles; la longitud de contexto no esta documentada, por lo que no se debe asumir una ventana larga sin verificacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los cinco modelos fuente por si imponen condiciones adicionales.
- Caveats para produccion: al ser un modelo fusionado sin benchmarks publicados, su calidad en tareas concretas es incierta; se recomienda evaluar con datos propios antes de desplegarlo. Las cuantizaciones de baja precision (Q2_K, Q3_K_M) degradan la calidad segun las notas del autor. El tamano del repositorio (63,9 GB) refleja la suma de todas las cuantizaciones, no un unico archivo.

## Enlaces

- Hugging Face (modelo GGUF): https://huggingface.co/mradermacher/Neural-4-QA-7b-GGUF
- Modelo base: https://huggingface.co/Kukedlc/Neural-4-QA-7b
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Neural-4-QA-7b-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Neural-4-QA-7b-GGUF
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Modelos fuente de la fusion:
  - https://huggingface.co/yam-peleg/Experiment21-7B
  - https://huggingface.co/CultriX/NeuralTrix-bf16
  - https://huggingface.co/louisgrc/Montebello_7B_SLERP
  - https://huggingface.co/CorticalStack/pastiche-crown-clown-7b-dare-dpo
  - https://huggingface.co/chihoonlee10/T3Q-Mistral-Orca-Math-DPO
