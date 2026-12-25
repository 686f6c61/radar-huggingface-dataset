# mradermacher/Experiment28T3q_PasticheInex12-GGUF

## Resumen

Experiment28T3q_PasticheInex12 es un modelo de generacion de texto de aproximadamente 7.240 millones de parametros publicado por MaziyarPanahi como un merge de modelos (tag `merge` en el Hub). Esta ficha corresponde a la version cuantizada a GGUF distribuida por mradermacher, que facilita su ejecucion en CPU y GPU de consumo mediante llama.cpp y herramientas compatibles. El modelo base declara licencia Apache 2.0 y soporte unicamente para ingles.

El modelo resuelve el caso de uso de llevar un transformer de ~7B a entornos con recursos limitados: la cuantizacion permite reducir el peso desde 14,6 GB en f16 hasta 2,8 GB en Q2_K, manteniendo disponibles formatos intermedios como Q4_K_M (4,5 GB) y Q5_K_M (5,2 GB). Su relevancia practica radica en que ofrece una alternativa cuantizada lista para descargar con 1.057 descargas registradas y actualizacion reciente del repositorio.

No se dispone de informacion detallada sobre la arquitectura interna, el proceso de entrenamiento, la longitud de contexto o el rendimiento en benchmarks, ya que la model card del cuantizador no incluye esos datos y la del modelo base no esta disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, segun metadatos `transformers`) |
| Parametros totales | 7.241.732.096 (~7,24B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (tag `en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (modelo base), GGUF (esta version) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Los metadatos del Hub indican `transformers` como libreria y el tag `merge`, lo que apunta a un transformer de ~7,24B de parametros obtenido mediante la combinacion de pesos de otros modelos, sin que se especifique el metodo de merge (SLERP, TIES, DARE, etc.) ni los modelos fusionados.

Tampoco se documenta el corpus de entrenamiento, el numero de tokens, la posible combinacion con datos sinteticos ni si se aplico RLHF o DPO. El cuantizador indica en la model card que la cuantizacion es estatica (`quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`) y que no se han publicado variantes weighted/imatrix en el momento de la ficha. No se describe ninguna innovacion tecnica de inferencia.

## Capacidades

- Generacion de texto de proposito general en ingles.
- Aplicable a tareas de chat, instrucciones y completado, con las reservas propias de un modelo sin documentacion tecnica.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no, el tag de idioma es solo `en`.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Inferencia local en portatiles con GPU de consumo: con Q4_K_M (4,5 GB) o Q4_K_S (4,2 GB) el modelo cabe en tarjetas de 8 GB de VRAM, lo que permite ejecutar generacion de texto sin conexion a la nube.
- Despliegue en centros de datos con TGI o vLLM: la version base en safetensors se integra con `text-generation-inference` y el tag `endpoints_compatible` permite usarlo en plataformas tipo Hugging Face Inference Endpoints.
- Aplicaciones de servidor en CPU: la version Q2_K o Q3_K_S (2,8-3,3 GB) permite servir respuestas en entornos sin GPU, a cambio de una mayor perdida de calidad.
- Prototipado de pipelines de generacion en ingles: util para validar prompts, plantillas y cadenas de razonamiento antes de pasar a modelos mayores.
- Embeddings o resumen de documentos: con un contexto que no esta documentado, el uso deberia limitarse a pasajes cortos hasta verificar la ventana real del modelo.
- Educacion e investigacion sobre tecnicas de merge de modelos: el origen declarado como `merge` lo convierte en un caso de estudio para comparar modelos fusionados frente a los originales.
- Filtrado o generacion de texto en escenarios de bajo presupuesto: al emigrar de cuantizacion f16 a Q4_K_M se reduce a un tercio el peso manteniendo disponibilidad de Q8_0 como referencia de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun formate (pesos y overhead de contexto): Q2_K ~2,8 GB; Q3_K_M ~3,6 GB; Q4_K_M ~4,5 GB; Q5_K_M ~5,2 GB; Q6_K ~6,0 GB; Q8_0 ~7,8 GB; f16 ~14,6 GB.
- GPU recomendadas: para Q4_K_M o menores, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; para Q8_0, tarjetas de 10-12 GB o mas; para f16, A100 40 GB, H100 o dos GPU de 16 GB en paralelo.
- Cabe en GPU de consumo: si, en configuraciones de 8 GB para cuantizaciones Q4 y menores, y en 12-16 GB para Q8_0 con contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (para la version safetensors), vLLM (version safetensors), y servidores compatibles con el formato GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de modelos comparables verificados en la informacion proporcionada. Se puede ofrecer comparativa meramente estructural con las referencias conocidas de la familia llama-2/3 de 7B, pero sin datos de benchmarks disponibles:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Experiment28T3q_PasticheInex12 (GGUF) | 7,24B | no disponible | Apache 2.0 | HF (mradermacher) |
| Referencia generica transformer 7B | ~7B | no disponible | segun modelo | HF |
| Modelos comparables del mismo autor | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: no documentados; al ser un merge sin model card detallada del base, los sesgos heredados de los modelos fusionados no estan caracterizados.
- Riesgo de alucinacion: sin evaluacion publicada, debe tratarse como un modelo generalista sin garantias de factualidad.
- Limitaciones de idioma: solo se declara ingles; el rendimiento en castellano no esta documentado.
- Longitud de contexto desconocida: no se recomienda su uso en documentos largos sin verificar la ventana real del modelo base.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero conviene revisar las condiciones de los modelos que dieron origen al merge, no detallados en la informacion disponible.
- Advertencia de calidad en cuantizaciones bajas: Q2_K y Q3_K_M tienen perdida de calidad apreciable segun la propia tabla del cuantizador ("lower quality"); no existen variantes imatrix/weighted segun la model card, y la recomendacion del autor es Q4_K_S o Q4_K_M.
- Repositorio de 63,9 GB: descargar la totalidad conlleva consumo elevado de almacenamiento; conviene descargar solo el fichero GGUF de la cuantizacion deseada.
- Modelo de terceros: el cuantizador no es el autor original; para problemas de calidad conviene consultar al autor del modelo base.

## Enlaces

- Hugging Face (version GGUF): https://huggingface.co/mradermacher/Experiment28T3q_PasticheInex12-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/Experiment28T3q_PasticheInex12
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Experiment28T3q_PasticheInex12-GGUF
- FAQ de solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF multi-parte (README de referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
