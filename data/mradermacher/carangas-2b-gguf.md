# mradermacher/Carangas-2B-GGUF

## Resumen

Carangas-2B-GGUF es la version cuantizada en formato GGUF del modelo Carangas-2B, desarrollado por Carangueijo-Labs y publicada por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 1.880 millones de parametros (1.881.825.088 segun los metadatos del Hub), orientado a generacion de texto conversacional en portugues (con variedad pt-br y enfoque en Brasil) e ingles. La cuantizacion la realiza mradermacher, un publicador habitual de versiones GGUF de modelos open source, y esta pensada para ejecucion local con llama.cpp y derivados.

El modelo base emplea tecnicas de weight-space programming y distillation segun las etiquetas de la model card, y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas. Su tamano compacto (alrededor de 1,1 GB en Q2_K y 1,4 GB en Q4_K_M) lo hace adecuado para GPU de consumo y entornos con recursos limitados.

La relevancia actual de esta ficha radica en que permite desplegar un modelo conversacional en portugues de forma local sin depender de APIs externas. Sin embargo, la informacion publicada es escasa: no hay datos de arquitectura detallada, contexto, benchmarks ni composicion del entrenamiento, por lo que varios apartados de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base no detalla arquitectura en la informacion proporcionada) |
| Parametros totales | 1.881.825.088 (aprox. 1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (16 bpw) |
| Idiomas soportados | portugues (pt, pt-br, Brasil) e ingles (en), segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base Carangueijo-Labs/Carangas-2B en los datos proporcionados. Las etiquetas de la model card mencionan "weight-space-programming" y "distillation", lo que sugiere que el modelo se ha obtenido mediante tecnicas de destilacion y manipulacion en el espacio de pesos, pero no se especifica si la arquitectura subyacente es un transformer denso, MoE o hibrida.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otros metodos de alineacion. El unico dato de entrenamiento implicito es el enfoque en portugues de Brasil y la destilacion mencionada en las etiquetas.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" y el pipeline orientado a chat.
- Capacidades multilingues limitadas a portugues (pt, pt-br) e ingles.
- Ejecucion local mediante llama.cpp y herramientas compatibles con GGUF.
- No se ha documentado soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- No se ha documentado soporte de vision, audio ni modo de razonamiento extendido (thinking) en la informacion disponible.
- Capacidad de razonamiento y matematicas: no disponible (no hay benchmarks ni documentacion).

## Casos de uso

- Asistente conversacional local en portugues de Brasil: el modelo puede integrarse en aplicaciones de chat locales usando llama.cpp u Ollama, con cuantizaciones Q4_K_M (1,4 GB) que caben en GPU de consumo.
- Prototipado de chatbots para mercados lusofonos: al ser un modelo pequeno con licencia Apache 2.0, es adecuado para experimentar con respuestas conversacionales en portugues sin costes de API.
- Generacion de texto en entornos sin conexion: su tamano permitiria ejecutarlo en dispositivos con poca VRAM (a partir de 2-4 GB segun cuantizacion), util para aplicaciones de escritorio.
- Procesamiento de texto en ingles y portugues en pipelines de bajo coste: el modelo puede usarse para tareas simples de generacion o resumen si el contexto lo permite (longitud de contexto no disponible).
- Educacion e investigacion sobre tecnicas de cuantizacion GGUF: el repo ofrece 12 variantes de cuantizacion (desde Q2_K hasta f16) para estudiar el compromiso entre tamano y calidad.
- Fine-tuning ligero o adaptacion con LoRA sobre el modelo base en FP16/BF16: si se necesita mayor calidad, el modelo base Carangueijo-Labs/Carangas-2B (1,88B parametros) es manejable en una GPU de 8 GB o superior, aunque no se ha documentado el recipe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano de archivo como referencia): Q2_K y Q3_K_S aproximadamente 1,1 GB; Q4_K_S y IQ4_XS 1,3 GB; Q4_K_M 1,4 GB; Q5_K_M 1,5 GB; Q6_K 1,7 GB; Q8_0 2,1 GB; f16 3,9 GB. A esto hay que sumar el consumo de la ventana de contexto (no disponible su longitud) y overhead del runtime.
- GPU recomendadas: por su tamano, cabe en GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4060, RTX 4090, A100 y H100. No se dispone de datos de latencia o throughput especificos.
- Si cabe en consumer GPU: si, en practicamente cualquier GPU con 4 GB o mas de VRAM usando cuantizaciones Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), y servidores compatibles con la API de OpenAI mediante llama.cpp-server. vLLM y TGI no soportan GGUF de forma nativa (requeririan el modelo base en safetensors).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Carangas-2B-GGUF | 1,88 B | no disponible | Apache 2.0 | GGUF en HF | Enfoque en portugues, cuantizado por mradermacher |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens | Apache 2.0 | GGUF y safetensors | Multilingue amplio, benchmarks publicados |
| Llama 3.2 1B Instruct | 1,24 B | 131.072 tokens | Llama 3.2 Community License | GGUF y safetensors | Buen rendimiento en ingles, licencia con restricciones |
| Gemma 2 2B | 2,6 B | 8.192 tokens | Gemma Terms of Use | GGUF y safetensors | Licencia con condiciones de uso |

Nota: los datos de Qwen2.5, Llama 3.2 y Gemma 2 se incluyen como referencia general de modelos de tamano similar; no se dispone de comparativas directas con Carangas-2B en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo se enfoca en portugues de Brasil e ingles, por lo que el rendimiento en otros idiomas es desconocido.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de 1,88 B, es esperable una mayor tasa de imprecisiones que modelos mas grandes, aunque no hay datos que lo confirmen.
- Limitaciones de contexto: la longitud de contexto no esta documentada, lo que impide planificar aplicaciones que requieran ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales conocidas.
- Caveat para produccion: al ser una cuantizacion de terceros (mradermacher), la calidad final depende del proceso de cuantizacion; se recomienda validar el comportamiento con la cuantizacion elegida (Q4_K_M o superior) antes de desplegar. Ademas, la ausencia de benchmarks y de documentacion de arquitectura limita la evaluacion objetiva.
- El modelo base y la cuantizacion no incluyen datos sobre tool calling ni agentes, por lo que no deberian asumirse esas capacidades.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Carangas-2B-GGUF
- Modelo base: https://huggingface.co/Carangueijo-Labs/Carangas-2B
- Cuantizaciones imatrix (weighted): https://huggingface.co/mradermacher/Carangas-2B-i1-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Carangas-2B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Referencia sobre uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
