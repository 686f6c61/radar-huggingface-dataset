# mradermacher/BeagleCatMunin2-GGUF

## Resumen

BeagleCatMunin2-GGUF es la coleccion de cuantizaciones GGUF, generadas por mradermacher, del modelo timpal0l/BeagleCatMunin2, un modelo de lenguaje de aproximadamente 7.241 millones de parametros obtenido mediante fusion de modelos con mergekit y lazymergekit. La fusion combina los pesos de bineric/NorskGPT-Mistral-7b, timpal0l/BeagleCatMunin y RJuro/munin-neuralbeagle-7b, todos ellos derivados de la arquitectura Mistral de 7B.

El modelo esta pensado para inferencia local en ingles ("en" es el unico idioma declarado en los metadatos) y su relevancia practica reside en que las cuantizaciones GGUF permiten ejecutar un 7B de fusion en GPUs de consumo, CPUs o Apple Silicon mediante llama.cpp y derivados. El repositorio ofrece doce variantes de cuantizacion, desde Q2_K (2,8 GB) hasta f16 (14,6 GB), lo que cubre un rango amplio de presupuestos de memoria.

Se trata de un lanzamiento de bajo perfil: 360 descargas, 0 likes, creado el 31 de octubre de 2024 y con licencia no declarada en el Hub, lo que obliga a verificar los terminos de los modelos de origen antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mistral (derivada por fusion de tres modelos Mistral-7B); detalles internos no disponibles |
| Parametros totales | 7.241.732.096 (segun metadatos del Hub) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y f16; existen versiones ponderadas i-matrix en el repositorio BeagleCatMunin2-i1-GGUF |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base timpal0l/BeagleCatMunin2 esta en formato Transformers |

## Arquitectura y entrenamiento

BeagleCatMunin2 no es un modelo entrenado desde cero, sino una fusion creada con mergekit y la tecnica lazymergekit. Los tres componentes declarados son bineric/NorskGPT-Mistral-7b, timpal0l/BeagleCatMunin y RJuro/munin-neuralbeagle-7b, todos ellos variantes de la familia Mistral-7B. La fusion combina los tensores de esos modelos para producir un unico checkpoint de 7.241.732.096 parametros; no se ha publicado en la informacion disponible el metodo concreto de fusion (por ejemplo, linear, SLERP, TIES o DARE) ni los hiperparametros utilizados.

No hay datos sobre tokens de entrenamiento, composicion del dataset, RLHF, DPO ni ninguna innovacion tecnica adicional. El repositorio BeagleCatMunin2-GGUF no incorpora entrenamiento propio: mradermacher ha convertido el checkpoint base a GGUF y ha generado las cuantizaciones estaticas, con metadatos que indican quantize_version 2 y output_tensor_quantised 1. Para informacion sobre el proceso de fusion habria que consultar la model card de timpal0l/BeagleCatMunin2, que no forma parte de la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada de los modelos Mistral-7B que componen la fusion.
- Razonamiento y conocimiento general de nivel 7B, sin datos de evaluacion publicados que lo cuantifiquen.
- Generacion de codigo y matematicas: capacidad esperable en la familia Mistral, pero no verificada con benchmarks en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos; el componente NorskGPT-Mistral-7b sugiere posible presencia de noruego en el entrenamiento, pero no esta declarado como idioma soportado.
- Tool calling y function calling: no disponibles documentados; el modelo no declara plantilla de chat compatible con herramientas en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible documentado.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Vision y audio: no soportados.

## Casos de uso

- Inferencia local en portatiles y estaciones de trabajo: la variante Q4_K_M (4,5 GB) permite ejecutar el modelo en CPU con llama.cpp o en CPU+GPU con offload parcial, util para prototipado de aplicaciones en ingles sin coste de API.
- Generacion de texto en ingles en equipos con GPU de consumo: con Q5_K_M (5,2 GB) o Q6_K (6,0 GB) cabe en GPUs de 8 GB de VRAM, permitiendo tareas de redaccion y resumen de documentos en local.
- Servidor domestico de chat: desplegando Q4_K_S (4,2 GB, marcado como "fast, recommended") en un servidor con Ollama o llama.cpp server se obtiene un endpoint compatible con la API de OpenAI para asistentes personales en ingles.
- Experimentacion con tecnicas de fusion de modelos: el repositorio sirve como material de estudio para comparar el efecto de distintas fusiones Mistral-7B frente a sus componentes originales, siempre que se evalue con un conjunto propio.
- Evaluacion comparativa de cuantizaciones: al ofrecer doce variantes desde Q2_K hasta f16, permite medir el impacto en perplejidad y calidad de cada nivel de cuantizacion en un mismo checkpoint.
- Filtrado y clasificacion de texto en ingles por lotes: la variante Q8_0 (7,8 GB, "fast, best quality") es adecuada para tareas de clasificacion offline de moderada complejidad donde la latencia no es critica.
- Base para ajuste fino posterior: el modelo base en Transformers (timpal0l/BeagleCatMunin2) puede servir de punto de partida para LoRA/fine-tuning en dominios concretos en ingles, con la advertencia de la licencia no declarada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,8 GB (Q2_K), 4,2-4,5 GB (Q4_K_S/K_M), 5,1-5,2 GB (Q5_K_S/K_M), 6,0 GB (Q6_K), 7,8 GB (Q8_0) y 14,6 GB (f16), segun los tamanos de fichero publicados; hay que anadir el espacio para la caché KV, cuyo tamano depende de la longitud de contexto, que no esta documentada.
- GPUs recomendadas: cualquier GPU de 8 GB o mas (RTX 3060 Ti, RTX 3070, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) ejecutan con holgura Q4_K_M y Q5_K_M; el f16 requiere 16 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas de 6-8 GB con cuantizaciones Q3/Q4, y en tarjetas de 4 GB solo con cuantizaciones agresivas y contexto corto.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), llama-cpp-python y otros runners compatibles con GGUF; el repositorio se etiqueta como "endpoints_compatible". Para el modelo base en Transformers, vLLM o TGI requeririan el checkpoint original, no las cuantizaciones GGUF.
- Latencia y throughput estimados: no disponibles; el autor marca Q4_K_S, Q4_K_M y Q8_0 como "fast", pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BeagleCatMunin2-GGUF (esta ficha) | 7,24 B | No disponible | Ingles | No disponible | GGUF en Hugging Face; base en timpal0l/BeagleCatMunin2 |
| bineric/NorskGPT-Mistral-7b (componente de la fusion) | ~7 B | No disponible | Noruego/ingles | No disponible | Hugging Face |
| RJuro/munin-neuralbeagle-7b (componente de la fusion) | ~7 B | No disponible | No disponible | No disponible | Hugging Face |
| timpal0l/BeagleCatMunin (componente de la fusion) | ~7 B | No disponible | No disponible | No disponible | Hugging Face |

No hay datos de rendimiento comparado en la informacion proporcionada. Todas las alternativas listadas son los propios progenitores de la fusion; no se dispone de cifras de benchmarks que permitan situar BeagleCatMunin2 frente a Mistral-7B-Instruct o Llama 3.1 8B.

## Limitaciones y advertencias

- Licencia no declarada: ni el repositorio GGUF ni la model card especifican terminos de uso; antes de un uso comercial hay que revisar las licencias de bineric/NorskGPT-Mistral-7b, RJuro/munin-neuralbeagle-7b, timpal0l/BeagleCatMunin y de la familia Mistral original.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta garantizado ni documentado, y la presencia de NorskGPT-Mistral-7b puede introducir mezclas de idiomas.
- Contexto desconocido: la longitud de contexto no aparece en la informacion disponible, lo que impide dimensionar caché KV, costes de memoria y cargas de documentos largos sin consultar la model card del modelo base.
- Riesgo de alucinacion: al ser una fusion de modelos 7B sin evaluacion publicada, no existe evidencia cuantitativa de fidelidad; no debe usarse en tareas sensibles sin verificacion humana.
- Sesgos: no documentados; las fusiones heredan los sesgos de los datasets de sus componentes, desconocidos en esta informacion.
- Sin tool calling ni agentes documentados: no es una eleccion fiable para pipelines que requieran function calling o razonamiento multi-paso estructurado.
- Cuantizaciones de baja precision: Q2_K y Q3_K_S pueden degradar notablemente la calidad; el autor desaconseja implicitamente Q3_K_M ("lower quality") y marca f16 como "overkill".
- Bajo mantenimiento social: 0 likes y 360 descargas indican poca validacion comunitaria; conviene evaluar el modelo con un conjunto propio antes de adoptarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/BeagleCatMunin2-GGUF
- Modelo base: https://huggingface.co/timpal0l/BeagleCatMunin2
- Cuantizaciones i-matrix: https://huggingface.co/mradermacher/BeagleCatMunin2-i1-GGUF
- Listado de ficheros del modelo: https://hf.tst.eu/model#BeagleCatMunin2-GGUF
- Componentes de la fusion: https://huggingface.co/bineric/NorskGPT-Mistral-7b, https://huggingface.co/timpal0l/BeagleCatMunin, https://huggingface.co/RJuro/munin-neuralbeagle-7b
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Web de nethype GmbH: https://www.nethype.de/
- Perfil de nicoboss: https://huggingface.co/nicoboss
