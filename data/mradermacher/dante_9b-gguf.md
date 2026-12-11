# mradermacher/Dante_9B-GGUF

## Resumen

Dante_9B-GGUF es la coleccion de cuantizaciones GGUF del modelo Dante_9B, publicada por el usuario mradermacher. El modelo original, desarrollado por FourOhFour, es un ajuste fino (fine-tune) de la familia Gemma de Google, con 9.241.705.984 parametros totales (aproximadamente 9,2 mil millones). Esta publicacion no entrena un modelo nuevo, sino que convierte los pesos originales a formato GGUF para permitir su ejecucion eficiente en CPU y GPU de consumo mediante llama.cpp y herramientas compatibles.

La relevancia de esta ficha radica en que facilita el despliegue local del modelo base sin necesidad de infraestructura de datacenter. El repositorio ofrece una escalera completa de cuantizaciones, desde Q2_K (3,9 GB) hasta f16 (18,6 GB), lo que permite ajustar el equilibrio entre calidad y requisitos de memoria. El modelo esta etiquetado como conversacional y entrenado con la libreria transformers (generated_from_trainer), y hereda la licencia Gemma del modelo base.

La informacion disponible sobre el modelo original es escasa: la model card de esta publicacion se limita a describir el proceso de cuantizacion y los ficheros generados, sin detallar el dataset de entrenamiento, el contexto nativo ni los resultados de benchmarks. Por tanto, varios apartados de esta ficha indican explicitamente "no disponible" cuando el dato no consta en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de la familia Gemma; detalle arquitectonico del fine-tune no disponible) |
| Parametros totales | 9.241.705.984 (aprox. 9,2 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | gemma |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Dante_9B es un fine-tune de la familia Gemma, segun se deduce de la licencia y del tamano de parametros (9,2 mil millones, coherente con Gemma 2 9B). La model card de esta publicacion no aporta detalles sobre la arquitectura interna del fine-tune ni sobre si se modifico la configuracion original. La etiqueta generated_from_trainer indica que el modelo se entreno con el Trainer de Hugging Face, pero no se especifica el dataset, el numero de tokens ni la composicion de los datos.

No consta informacion sobre tecnicas de alineacion (RLHF, DPO), decodificacion especulativa, atencion lineal ni otras innovaciones. El proceso documentado en esta publicacion es exclusivamente la cuantizacion estatica de los pesos originales a formato GGUF, con la opcion adicional de cuantizaciones ponderadas/imatrix publicadas en un repositorio separado (Dante_9B-i1-GGUF). Las notas del autor indican que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamano similar.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta conversational del repositorio.
- Ejecucion local en CPU y GPU de consumo gracias al formato GGUF y a la integracion con llama.cpp.
- Despliegue mediante endpoints compatibles (etiqueta endpoints_compatible).
- No consta soporte documentado de tool calling ni function calling.
- No consta soporte documentado de agentes ni de razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma.
- No consta modo thinking, vision ni audio en la informacion disponible.

## Casos de uso

- Prototipado conversacional local: usar la cuantizacion Q4_K_M (5,9 GB) en un portatil con GPU de 8 GB para probar un asistente de chat en ingles sin depender de la nube.
- Experimentacion academica con fine-tunes de Gemma: comparar el comportamiento de Dante_9B frente al Gemma base en tareas de generacion abierta, aprovechando que los pesos GGUF se cargan en llama.cpp.
- Despliegue en entornos sin GPU dedicada: la cuantizacion Q2_K (3,9 GB) permite ejecutar el modelo en CPU con RAM modesta, util para demos y entornos de desarrollo.
- Evaluacion de calidad de cuantizaciones: el repositorio ofrece 15 variantes, lo que permite medir la degradacion de perplejidad entre Q2_K y Q8_0 en un corpus propio.
- Integracion en pipelines de generacion de texto por lotes: con Q8_0 (9,9 GB) en una GPU de 16 GB se obtiene la maxima calidad de la escalera GGUF para tareas de resumen o redaccion en ingles.
- Base para fine-tuning adicional: partir de los safetensors del modelo original FourOhFour/Dante_9B para adaptarlo a un dominio concreto, usando esta publicacion solo como referencia de cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion): Q2_K ~3,9 GB; IQ4_XS ~5,3 GB; Q4_K_M ~5,9 GB; Q5_K_M ~6,7 GB; Q6_K ~7,7 GB; Q8_0 ~9,9 GB; f16 ~18,6 GB.
- GPU recomendadas: RTX 3060 12 GB o RTX 4070 para Q4_K_M y Q5_K_M; RTX 4080/4090 (16-24 GB) para Q8_0; A100 o H100 para f16 si se busca maxima fidelidad.
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB con cuantizaciones Q2_K a Q4_K_S, y hasta 12-16 GB para Q5_K_M y Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base puede servirse con vLLM o TGI usando safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Dante_9B-GGUF (este) | 9,2 B | no disponible | gemma | GGUF | Fine-tune de Gemma con cuantizaciones de mradermacher |
| Gemma 2 9B (base) | 9,2 B | no disponible en esta ficha | gemma | safetensors, GGUF | Modelo original de Google del que deriva |
| Llama 3.1 8B | 8 B | 128k (segun documentacion publica de Meta) | Llama 3.1 Community | safetensors, GGUF | Alternativa de tamano similar con amplio ecosistema |

La comparacion cuantitativa de rendimiento no esta disponible porque no se han publicado benchmarks de Dante_9B en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Gemma, puede heredar sesgos del corpus de entrenamiento original.
- Riesgo de alucinacion: no evaluado; al ser un fine-tune sin benchmarks publicados, no hay evidencia de su fiabilidad factua.
- Limitaciones de idioma: el modelo esta etiquetado solo para ingles, por lo que su rendimiento en castellano no esta garantizado.
- Limitaciones de contexto: la longitud de contexto no consta en la informacion disponible.
- Restricciones de licencia: la licencia Gemma impone condiciones de uso comercial y de redistribucion que deben revisarse antes de desplegar en produccion.
- Caveat de produccion: las cuantizaciones de baja calidad (Q2_K, Q3_K_M) degradan la calidad; para produccion se recomienda Q5_K_M o superior.
- El repositorio ocupa 96,5 GB, por lo que la descarga completa no es practica; conviene bajar solo la cuantizacion necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Dante_9B-GGUF
- Modelo base: https://huggingface.co/FourOhFour/Dante_9B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Dante_9B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Dante_9B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Web del autor: https://www.nethype.de/
