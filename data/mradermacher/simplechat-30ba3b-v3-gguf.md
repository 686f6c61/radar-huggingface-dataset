# mradermacher/SimpleChat-30BA3B-V3-GGUF

## Resumen

SimpleChat-30BA3B-V3-GGUF es la version cuantizada en formato GGUF del modelo OpenBuddy/SimpleChat-30BA3B-V3, publicada por mradermacher. Se trata de un modelo conversacional de arquitectura Mixture-of-Experts (MoE) con 30.532.122.624 parametros totales, segun los metadatos del Hub, orientado a generacion de texto y dialogos en ingles. El sufijo "A3B" del nombre indica, por convencion de nomenclatura de modelos MoE, un numero reducido de parametros activos por token, aunque el dato exacto de parametros activos no esta disponible en la informacion proporcionada.

La relevancia de esta publicacion radica en que ofrece el modelo en multiples niveles de cuantizacion GGUF (desde Q2_K de 11,4 GB hasta Q8_0 de 32,6 GB), lo que permite desplegarlo en hardware consumer y en entornos con VRAM limitada mediante llama.cpp y derivados, algo inviable con los pesos completos en precision alta. El modelo esta bajo licencia Apache 2.0 y el repositorio incluye tanto cuantizaciones estaticas como, en un repositorio hermano, cuantizaciones ponderadas con imatrix.

La ficha se basa exclusivamente en la informacion disponible en el Hub y la model card del cuantizador; los datos de arquitectura interna, entrenamiento y benchmarks del modelo base no estan documentados en las fuentes consultadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts), segun la nomenclatura del modelo; detalles internos no disponibles |
| Parametros totales | 30.532.122.624 |
| Parametros activos | no disponible (el sufijo "A3B" sugiere aproximadamente 3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes imatrix en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es OpenBuddy/SimpleChat-30BA3B-V3, un modelo conversacional de tipo Mixture-of-Experts con 30.532.122.624 parametros totales. La nomenclatura "30BA3B" sigue el patron habitual de modelos MoE que indica el total de parametros y los activos por token, pero la informacion proporcionada no detalla el numero exacto de expertos, la dimension de las capas ni el mecanismo de enrutamiento. Tampoco se documentan la longitud de contexto nativa, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La contribucion de esta publicacion concreta es la cuantizacion a GGUF realizada por mradermacher, con cuantizaciones estaticas generadas mediante el flujo de conversion de Hugging Face a GGUF. El autor indica que las cuantizaciones ponderadas o con imatrix estan disponibles en un repositorio separado (mradermacher/SimpleChat-30BA3B-V3-i1-GGUF), lo que suele ofrecer mejor calidad por bit en niveles bajos de cuantizacion. No se dispone de informacion sobre innovaciones tecnicas adicionales del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, segun los tags del modelo ("conversational").
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el tag de idioma.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Chat conversacional en ingles con despliegue local: el modelo puede ejecutarse con llama.cpp u Ollama en equipos con 12-24 GB de VRAM usando cuantizaciones Q2_K a Q4_K_M, lo que permite mantener un asistente conversacional privado sin dependencia de la nube.
- Prototipado de aplicaciones de dialogo en estaciones de trabajo: con Q4_K_S (17,6 GB) o Q4_K_M (18,7 GB), recomendadas por el cuantizador por su velocidad, se puede iterar sobre prompts y flujos conversacionales en una GPU consumer de gama alta.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece once niveles de cuantizacion, lo que permite medir el impacto de la precision en la calidad de las respuestas para un mismo modelo base.
- Despliegue en servidores con VRAM moderada: la variante Q2_K (11,4 GB) o Q3_K_S (13,4 GB) permite servir el modelo en GPUs de 16 GB, sacrificando calidad a cambio de menor huella de memoria.
- Integracion en pipelines de transformers: los tags indican compatibilidad con la libreria transformers y endpoints_compatible, lo que facilita su uso en infraestructuras existentes de inferencia.
- Experimentacion academica con modelos MoE cuantizados: el modelo sirve como caso de estudio para analizar el comportamiento de arquitecturas MoE bajo cuantizacion agresiva (Q2_K, Q3_K).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 11,4 GB (Q2_K) y 32,6 GB (Q8_0) solo para los pesos; hay que anadir memoria para el contexto KV, cuyo tamano depende de la longitud de contexto no documentada.
- GPU recomendadas: para Q4_K_M (18,7 GB) se necesita una GPU de 24 GB como la RTX 4090 o una A10G; para Q8_0 (32,6 GB) se requiere una A100 40 GB o H100.
- Cabe en GPU consumer: si, en GPUs de 16 GB con cuantizaciones Q2_K o Q3_K_S, y en GPUs de 24 GB con Q4_K_S, Q4_K_M o IQ4_XS.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia tipo TGI o similares. vLLM no esta confirmado para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a los datos objetivos disponibles:

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SimpleChat-30BA3B-V3-GGUF (esta ficha) | 30.532.122.624 | no disponible | apache-2.0 | GGUF | 11 cuantizaciones, solo ingles |
| OpenBuddy/SimpleChat-30BA3B-V3 (base) | 30.532.122.624 | no disponible | apache-2.0 | safetensors (presumible) | pesos completos, sin cuantizar |
| Alternativas MoE de ~30B | no disponible | no disponible | no disponible | no disponible | sin datos en las fuentes consultadas |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no evaluado; al no haber benchmarks publicados, no hay evidencia sobre su fiabilidad factual.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles; no se conoce la longitud de contexto maxima.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft, pero conviene verificar la licencia del modelo base OpenBuddy/SimpleChat-30BA3B-V3, que segun los metadatos tambien es apache-2.0.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad; el propio cuantizador marca Q3_K_M como "lower quality". Para produccion se recomienda Q4_K_M o superior. El modelo tiene solo 267 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria extensa. El repositorio ocupa 208,1 GB por incluir todas las cuantizaciones, lo que exige descargar archivos individuales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SimpleChat-30BA3B-V3-GGUF
- Modelo base: https://huggingface.co/OpenBuddy/SimpleChat-30BA3B-V3
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/SimpleChat-30BA3B-V3-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#SimpleChat-30BA3B-V3-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
