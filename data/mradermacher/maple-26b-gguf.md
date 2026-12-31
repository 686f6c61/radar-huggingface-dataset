# mradermacher/maple-26b-GGUF

## Resumen

maple-26b-GGUF es la version cuantizada en formato GGUF del modelo maple-26b, desarrollado por standardgaussian y distribuida por el usuario mradermacher. Se trata de un modelo de arquitectura Mixture of Experts (MoE) basada en la familia Gemma 4, con capacidades de vision y entrenamiento mediante RLVR (Reinforcement Learning with Verifiable Rewards). Con aproximadamente 25.230 millones de parametros totales, esta pensada para ejecucion local en hardware de consumo mediante llama.cpp y herramientas compatibles con GGUF.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo MoE multimodal de ~25B en equipos locales, con cuantizaciones que van desde Q2_K (10,7 GB) hasta Q8_0 (27,0 GB), lo que permite ajustar el equilibrio entre calidad y requisitos de memoria. El modelo esta orientado a un publico de IA local ("local-ai") y conversacional, con licencia Apache 2.0.

No obstante, la informacion disponible es limitada: la model card del cuantizador no incluye detalles sobre arquitectura interna, datos de entrenamiento, benchmarks ni longitud de contexto, por lo que varios campos de esta ficha quedan marcados como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Gemma 4 |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts (MoE) derivada de Gemma 4, segun las etiquetas de la model card ("gemma4", "moe"). Incluye un componente multimodal de vision, evidenciado por la presencia de ficheros mmproj (multi-modal projector) en el repositorio y la etiqueta "vision". El entrenamiento incluye RLVR (Reinforcement Learning with Verifiable Rewards), una tecnica de aprendizaje por refuerzo que utiliza recompensas verificables, habitualmente aplicada a tareas de razonamiento y matematicas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el numero de expertos, los parametros activos por token ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Todos estos datos deben consultarse en el repositorio del modelo base (standardgaussian/maple-26b), no incluido en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational".
- Capacidades multimodales de vision: el repositorio incluye ficheros mmproj (proyector multimodal) en cuantizaciones Q8_0 y f16, lo que habilita el procesamiento de imagenes junto con texto.
- Razonamiento reforzado mediante RLVR, orientado a tareas con recompensas verificables (tipicamente matematicas y logica).
- Arquitectura MoE, que permite activar solo una fraccion de los parametros por token, reduciendo el coste computacional respecto a un modelo denso equivalente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles ("en").
- Modo "thinking": no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede desplegarse con llama.cpp u Ollama en un equipo con GPU de consumo usando cuantizaciones Q4_K_S (15,6 GB) o Q4_K_M (16,9 GB), ofreciendo respuestas conversacionales sin depender de la nube.
- Analisis de imagenes con descripcion textual: gracias al proyector multimodal (mmproj), puede procesar imagenes junto con instrucciones de texto para tareas como descripcion de contenido, extraccion de informacion de capturas o asistencia visual basica.
- Razonamiento matematico asistido: el entrenamiento con RLVR sugiere capacidad para resolver problemas con verificacion objetiva; puede integrarse en pipelines de resolucion de ejercicios o comprobacion de calculos.
- Prototipado de aplicaciones de IA local: investigadores que necesitan un modelo MoE de ~25B para experimentar con tecnicas de cuantizacion, comparativas de calidad entre quants o integracion con frameworks locales.
- Evaluacion de cuantizaciones GGUF: el repositorio ofrece 10 niveles de cuantizacion, lo que permite estudiar el impacto de la compresion en la calidad (por ejemplo, comparando Q4_K_M frente a Q8_0 en tareas de razonamiento).
- Despliegue en entornos con restricciones de memoria: la cuantizacion Q2_K (10,7 GB) o Q3_K_S (12,3 GB) permite ejecutar el modelo en GPUs con 12-16 GB de VRAM, a costa de una perdida de calidad.
- Base para fine-tuning o adaptacion: al estar bajo licencia Apache 2.0 y disponible en GGUF, puede servir como punto de partida para ajustes especificos en dominios concretos en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, solo pesos): Q2_K ~10,7 GB; Q3_K_S ~12,3 GB; Q3_K_M ~13,4 GB; Q3_K_L ~13,9 GB; Q4_K_S ~15,6 GB; Q4_K_M ~16,9 GB; Q5_K_S ~18,1 GB; Q5_K_M ~19,2 GB; Q6_K ~22,7 GB; Q8_0 ~27,0 GB. A estos valores hay que sumar overhead de contexto KV cache y, si se usa vision, el proyector mmproj (0,9-1,3 GB).
- GPU recomendadas: para Q8_0, GPU de 32 GB o superior (A100 40GB, H100, RTX 5090); para Q4_K_M, GPU de 24 GB (RTX 4090, RTX 3090, A5000); para Q3_K_S o Q2_K, GPU de 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 3060 12GB).
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M o Q5_K_S; en RTX 3060 12GB con Q2_K o Q3_K_S (calidad reducida).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el modelo base puede servirse con vLLM o TGI en formato safetensors.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas (contexto, parametros activos) que permitan una comparativa rigurosa con modelos de la misma categoria. La informacion disponible solo permite senalar que se trata de un MoE multimodal de ~25B basado en Gemma 4, con licencia Apache 2.0 y cuantizaciones GGUF publicadas. Cualquier comparacion con alternativas como Mixtral, Qwen MoE o Gemma densa requeriria datos que no estan en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad GGUF |
|---|---|---|---|---|
| maple-26b-GGUF | ~25,2B (MoE) | no disponible | Apache 2.0 | Si (10 quants + mmproj) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al estar entrenado principalmente en ingles, es previsible un sesgo linguistico y cultural hacia ese idioma.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; como todo modelo generativo, puede producir contenido incorrecto, especialmente en cuantizaciones agresivas (Q2_K, Q3_K).
- Limitaciones de contexto o idioma: solo se declara soporte de ingles ("en"); la longitud de contexto no esta documentada, lo que impide planificar aplicaciones de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base (standardgaussian/maple-26b) y de los componentes de Gemma 4, ya que la model card del cuantizador no detalla posibles restricciones heredadas.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K_M estan marcadas por el autor como de calidad reducida; para produccion se recomienda Q4_K_M o superior. El autor indica que no hay cuantizaciones ponderadas/imatrix disponibles en el momento de publicar. El repositorio ocupa 184,9 GB en total, por lo que la descarga selectiva del quant deseado es imprescindible. La fecha de creacion indicada (2026) y la ausencia de descargas o likes sugieren un modelo muy reciente o poco validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/maple-26b-GGUF
- Modelo base: https://huggingface.co/standardgaussian/maple-26b
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#maple-26b-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
