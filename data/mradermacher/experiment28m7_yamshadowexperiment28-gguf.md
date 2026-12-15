# mradermacher/Experiment28M7_YamshadowExperiment28-GGUF

## Resumen

Experiment28M7_YamshadowExperiment28-GGUF es la version cuantizada en formato GGUF del modelo MaziyarPanahi/Experiment28M7_YamshadowExperiment28, un modelo de lenguaje de aproximadamente 7.240 millones de parametros (7,24 B) publicado como merge de modelos previos. La cuantizacion la realiza mradermacher, un autor habitual en el ecosistema GGUF, y ofrece una bateria de cuantizaciones estaticas (Q2_K hasta f16) pensadas para ejecucion local con llama.cpp y derivados.

El modelo base esta orientado a generacion de texto en ingles y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. Su relevancia practica radica en que permite desplegar un modelo de 7 B en hardware de consumo mediante cuantizaciones de 4 bits (entre 4,2 y 4,5 GB), sin necesidad de GPU de datacenter.

No obstante, la informacion disponible es muy limitada: no se documentan la arquitectura interna, la longitud de contexto, los datos de entrenamiento ni resultados de benchmarks. Esta ficha refleja fielmente lo que se puede verificar a partir de los metadatos del repositorio y de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, inferido por el pipeline y la libreria transformers) |
| Parametros totales | 7.241.732.096 (7,24 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones) y Safetensors (modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base. Los metadatos indican que es un modelo de tipo transformer de 7,24 B de parametros, etiquetado como "merge", lo que sugiere que se obtuvo fusionando pesos de otros modelos en lugar de entrenarse desde cero. La libreria declarada es transformers y el pipeline asociado es text-generation-inference.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. La model card del repositorio GGUF es exclusivamente una ficha de cuantizacion de mradermacher y no aporta informacion sobre el entrenamiento del modelo original. No hay evidencia de innovaciones tecnicas destacables (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles.
- Razonamiento y respuesta a instrucciones: capacidad esperable en un modelo de 7 B de tipo chat/instruccion, aunque no se documenta explicitamente el formato de prompt.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de texto local en ingles: el modelo puede ejecutarse en un portatil o estacion de trabajo con GPU de consumo usando la cuantizacion Q4_K_M (4,5 GB), lo que permite prototipar aplicaciones de generacion de texto sin depender de la nube.
- Asistentes conversacionales en ingles: al ser un modelo de 7 B con licencia Apache 2.0, es adecuado para integrar en chatbots internos o herramientas de soporte en ingles donde el coste de inferencia en la nube sea un factor limitante.
- Procesamiento por lotes de documentos en ingles: con llama.cpp se pueden generar resumenes o clasificaciones sobre corpus de texto en ingles en hardware modesto, aprovechando las cuantizaciones Q8_0 o f16 si hay VRAM suficiente.
- Investigacion y experimentacion con merges: al tratarse de un modelo fusionado, sirve como caso de estudio para evaluar el comportamiento de merges de 7 B y comparar cuantizaciones (Q4_K_S frente a Q5_K_M, por ejemplo) en tareas de generacion.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse en local via llama.cpp u Ollama, los datos no salen de la infraestructura, lo que encaja en escenarios con requisitos de confidencialidad.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantizacion, lo que permite medir el impacto de la compresion en perplejidad y calidad de generacion sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~2,8 GB; Q4_K_M ~4,5 GB; Q8_0 ~7,8 GB; f16 ~14,6 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: para Q4_K_M basta una GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070); para Q8_0 se recomienda 10-12 GB (RTX 3080, RTX 4080); para f16 se necesita una GPU de 16 GB o superior (RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en cualquiera con al menos 6 GB de VRAM usando cuantizaciones de 4 bits.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base en Safetensors puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Experiment28M7_YamshadowExperiment28-GGUF | 7,24 B | no disponible | Apache 2.0 | GGUF en HF |
| Mistral-7B-Instruct (referencia de la categoria) | 7,24 B | 32 K (segun version) | Apache 2.0 | Safetensors y GGUF |
| Llama 3.1 8B Instruct | 8 B | 128 K | Llama 3.1 Community | Safetensors y GGUF |

La comparativa con Mistral-7B y Llama 3.1 8B se ofrece solo como referencia de categoria; no se dispone de datos de rendimiento del modelo descrito para establecer una comparacion cuantitativa. El modelo destaca por su licencia permisiva (Apache 2.0) y por la disponibilidad de cuantizaciones GGUF listas para usar, pero carece de documentacion sobre contexto y calidad que permita situarlo frente a alternativas consolidadas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al no documentarse el dataset de entrenamiento no se pueden evaluar sesgos.
- Riesgo de alucinacion: presente, como en cualquier modelo de 7 B sin datos de evaluacion publicados; se recomienda validacion humana en produccion.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto no esta documentada, lo que impide planificar tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos originales fusionados en el merge, que no se detallan en la informacion disponible.
- Caveats para produccion: la model card no especifica el formato de prompt ni la plantilla de chat; el modelo tiene muy pocas descargas (54) y cero likes, lo que sugiere escasa validacion por la comunidad. No hay cuantizaciones ponderadas/imatrix publicadas por el autor en el momento de la ficha.
- Al ser un merge sin documentacion de entrenamiento, su comportamiento puede ser menos predecible que el de un modelo entrenado de forma estandar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Experiment28M7_YamshadowExperiment28-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/Experiment28M7_YamshadowExperiment28
- Pagina de overview de cuantizaciones: https://hf.tst.eu/model#Experiment28M7_YamshadowExperiment28-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
