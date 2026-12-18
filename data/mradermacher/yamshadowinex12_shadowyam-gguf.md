# mradermacher/YamshadowInex12_ShadowYam-GGUF

## Resumen

YamshadowInex12_ShadowYam-GGUF es la version cuantizada en formato GGUF del modelo YamshadowInex12_ShadowYam, un modelo de lenguaje de aproximadamente 7.241 millones de parametros creado por MaziyarPanahi mediante la fusion (merge) de otros modelos. La cuantizacion la realiza mradermacher, un autor especializado en generar versiones GGUF ligeras y compatibles con llama.cpp de modelos publicados en Hugging Face.

El modelo base es un merge orientado a generacion de texto en ingles, con licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas. La relevancia de esta ficha radica en que los archivos GGUF permiten ejecutar el modelo en hardware de consumo (desde 2,8 GB en Q2_K hasta 14,6 GB en f16), facilitando el despliegue local en GPUs de gama media y en CPU.

Al tratarse de una cuantizacion de un merge sin model card tecnica detallada, no hay informacion publicada sobre arquitectura interna, datos de entrenamiento, ventana de contexto ni benchmarks. Esta ficha documenta la informacion disponible y marca explicitamente los datos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se especifica variante; modelo base: MaziyarPanahi/YamshadowInex12_ShadowYam) |
| Parametros totales | 7.241.732.096 (~7,24 B) |
| Parametros activos | No disponible (no es MoE segun los metadatos disponibles) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado) y Safetensors (modelo base en el Hub) |

## Arquitectura y entrenamiento

El modelo original es un merge (fusion de pesos) creado por MaziyarPanahi, etiquetado en el Hub como `merge`. No se dispone de informacion sobre la arquitectura concreta (tipo de atencion, normalizacion, activaciones) ni sobre los modelos fusionados, el metodo de merge empleado (por ejemplo, SLERP, TIES, DARE) o los datos de entrenamiento.

Tampoco hay informacion publicada sobre el numero de tokens de entrenamiento, composicion del dataset, procesos de RLHF/DPO o innovaciones tecnicas como decodificacion especulativa o atencion lineal. La cuantizacion GGUF la realiza mradermacher mediante conversion estatica (`convert_type: hf`, `quantize_version: 2`), y la model card indica que no se han generado cuantizaciones con imatrix o ponderadas en el momento de la publicacion.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado en los metadatos).
- Modelo de tipo causal para generacion autoregresiva, compatible con `transformers` y `text-generation-inference` segun los tags del Hub.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documentan capacidades matematicas o de generacion de codigo especificas; al ser un merge de 7B sin model card tecnica, estas capacidades no estan verificadas.

## Casos de uso

- Generacion de texto local en ingles: ejecutar el modelo con llama.cpp u Ollama en un portatil o estacion de trabajo con GPU de 8-12 GB VRAM usando Q4_K_M (4,5 GB), aprovechando que el modelo cabe en hardware de consumo.
- Prototipado rapido de aplicaciones de chat: integrar el GGUF en un servidor local (por ejemplo, llama-server) para probar prompts y flujos conversacionales en ingles antes de pasar a un modelo mayor.
- Experimentacion con merges de modelos: investigadores que quieran evaluar el comportamiento de un merge de 7B frente a sus modelos de origen, usando las distintas cuantizaciones para medir degradacion de calidad.
- Despliegue en entornos con recursos limitados: usar Q2_K (2,8 GB) o Q3_K_S (3,3 GB) en CPU o GPUs integradas para tareas de generacion de texto de baja latencia en ingles.
- Base para fine-tuning posterior: partir del modelo base en Safetensors (MaziyarPanahi/YamshadowInex12_ShadowYam) para ajuste fino en tareas especificas en ingles, dado que la licencia Apache 2.0 lo permite.
- Evaluacion comparativa de cuantizaciones: usar la tabla de cuantizaciones del repo (de Q2_K a f16) para medir el impacto de la cuantizacion en perplejidad y calidad de generacion en un caso de uso concreto.
- Generacion de texto por lotes en servidor: con Q8_0 (7,8 GB) o f16 (14,6 GB) en una GPU de 16-24 GB, procesar lotes de prompts en ingles con la maxima fidelidad respecto al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repo GGUF no incluye tablas de MMLU, HumanEval, GSM8K ni similares, y el modelo base tampoco aporta datos de evaluacion en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano del archivo GGUF y overhead de contexto):
  - Q2_K (2,8 GB): ~3-4 GB VRAM.
  - Q3_K_S (3,3 GB): ~4 GB VRAM.
  - Q4_K_S / Q4_K_M (4,2-4,5 GB): ~5-6 GB VRAM, recomendado para GPUs de 8 GB.
  - Q5_K_M (5,2 GB): ~6-7 GB VRAM.
  - Q6_K (6,0 GB): ~7-8 GB VRAM.
  - Q8_0 (7,8 GB): ~9-10 GB VRAM.
  - f16 (14,6 GB): ~16 GB VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100. Cabe en GPUs de consumo desde 8 GB con cuantizaciones Q4.
- Cabe en consumer GPU: si, en RTX 3060/4060/4070 con Q4_K_M o inferiores; en GPUs de 16 GB o mas con Q8_0 o f16.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (para el modelo base en Safetensors), vLLM (para el modelo base, no para GGUF).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| YamshadowInex12_ShadowYam-GGUF | ~7,24 B | No disponible | Apache 2.0 | GGUF en HF (73 descargas) | Merge cuantizado por mradermacher |
| Modelo base MaziyarPanahi/YamshadowInex12_ShadowYam | ~7,24 B | No disponible | Apache 2.0 | Safetensors en HF | Origen del GGUF |
| Mistral-7B-v0.1 (referencia de categoria 7B) | ~7,24 B | 8K (segun su model card) | Apache 2.0 | HF, GGUF, multiples runtimes | Modelo ampliamente adoptado; datos de benchmarks publicos |
| Llama-3.1-8B (referencia de categoria 8B) | ~8 B | 128K (segun su model card) | Llama 3.1 Community License | HF, GGUF, multiples runtimes | Requiere cumplir la licencia comunitaria |

La comparativa se limita a modelos de la misma categoria (7-8 B) porque no hay datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa. El modelo destaca por su licencia Apache 2.0 permisiva y por disponer de cuantizaciones GGUF listas para usar, pero carece de benchmarks publicados y de documentacion tecnica del merge.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un merge sin model card tecnica no se documentan sesgos.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks ni evaluaciones publicadas no se puede estimar su tasa de alucinacion.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto no esta documentada, por lo que no se debe asumir una ventana larga.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base es un merge cuyos componentes originales no se detallan, por lo que conviene verificar las licencias de los modelos fusionados antes de un uso comercial critico.
- Caveats para produccion: no hay cuantizaciones imatrix/ponderadas generadas por el autor; las cuantizaciones Q2_K y Q3_K_M pueden degradar notablemente la calidad (la propia model card marca Q3_K_M como "lower quality"). El repo ocupa 63,9 GB en total, por lo que conviene descargar solo el archivo GGUF necesario. El numero de descargas (73) y likes (0) es bajo, lo que indica poca validacion comunitaria.
- No se dispone de informacion sobre tool calling, agentes ni capacidades multilingues, por lo que no se recomienda asumirlas en produccion sin evaluacion previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/YamshadowInex12_ShadowYam-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/YamshadowInex12_ShadowYam
- Pagina de descargas del autor para este modelo: https://hf.tst.eu/model#YamshadowInex12_ShadowYam-GGUF
- FAQ y peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke citado en la model card): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor de la cuantizacion: https://www.nethype.de/
