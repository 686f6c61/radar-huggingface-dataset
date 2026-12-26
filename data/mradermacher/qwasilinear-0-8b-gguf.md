# mradermacher/QwasiLinear-0.8B-GGUF

## Resumen

QwasiLinear-0.8B-GGUF es la coleccion de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo base NotHereNorThere/QwasiLinear-0.8B, un modelo conversacional de aproximadamente 765 millones de parametros (segun los metadatos del Hub) con licencia Apache 2.0 y entrenado para ingles. El problema que resuelve es el de la distribucion eficiente del modelo original: permite ejecutarlo en hardware de consumo mediante llama.cpp, Ollama u otros motores compatibles con GGUF, con tamanos de fichero desde 0,5 GB (Q2_K/Q3_K_S) hasta 1,6 GB (f16).

La relevancia de esta publicacion es practica: el modelo base no dispone de versiones cuantizadas oficiales en el momento de la publicacion, y esta repo cubre ese hueco con doce variantes estaticas (Q2_K a Q8_0, IQ4_XS y f16). Al ser un modelo de menos de 1000 millones de parametros, las cuantizaciones de 4 bits caben en 0,6 GB, lo que lo hace apto para inferencia local en CPU, portatiles y GPUs de gama baja.

La informacion disponible sobre el modelo original es limitada: la model card de esta repo no documenta arquitectura interna, longitud de contexto, datos de entrenamiento ni benchmarks, por lo que los apartados tecnicos correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base NotHereNorThere/QwasiLinear-0.8B; la repo es una cuantizacion GGUF) |
| Parametros totales | 765.203.904 (~0,8B) |
| Parametros activos | No aplica (no consta como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion estatica; repo original en transformers/safetensors presumiblemente) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base NotHereNorThere/QwasiLinear-0.8B en los datos proporcionados. Los tags indican `transformers` y `conversational`, lo que sugiere un transformer causal orientado a dialogo, y el nombre "QwasiLinear" podria aludir a una variante de atencion o capas lineales, pero no hay confirmacion documental en la informacion disponible. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o SFT.

Lo unico documentado en esta repo es el proceso de cuantizacion: mradermacher ha generado cuantizaciones estaticas (sin imatrix ni weighted quants por el momento) a partir del checkpoint original en formato HF, con los tipos enumerados en la tabla anterior. No se especifica metodo de calibracion ni dataset de calibracion.

## Capacidades

- Generacion de texto y dialogo conversacional (tag `conversational` en el Hub).
- Modelo base en ingles: el soporte multilingue no esta confirmado y, segun los metadatos, el idioma declarado es unicamente ingles.
- Ejecucion local mediante motores compatibles con GGUF (llama.cpp, Ollama, LM Studio, entre otros), con endpoint compatible segun el tag `endpoints_compatible`.
- No hay documentacion sobre tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modos de pensamiento en la informacion proporcionada.
- Tamano reducido (~0,8B parametros): adecuado para tareas de generacion ligera, clasificacion, reformulacion o prototipado rapido, aunque con capacidad de razonamiento limitada por escala.

## Casos de uso

- Prototipado local en portatil: cargar la cuantizacion Q4_K_M (0,6 GB) en llama.cpp u Ollama para probar el modelo sin GPU dedicada, ya que el peso cabe holgadamente en memoria RAM.
- Generacion de texto ligera en CPU: usar Q3_K_M o Q4_K_S para tareas de continuacion de texto o resumenes breves en entornos sin aceleracion por GPU.
- Asistentes conversacionales de bajo coste: desplegar el modelo en un entorno de pruebas para evaluar respuestas dialogicas antes de invertir en un modelo mayor, aprovechando la licencia Apache 2.0.
- Clasificacion y etiquetado de textos cortos en ingles: emplear Q8_0 (0,9 GB) como clasificador de prompts sencillos en pipelines por lotes en CPU.
- Generacion de datos sinteticos o aumentacion de dataset: ejecutar el modelo en modo batch con f16 o Q6_K para producir borradores que luego se revisen manualmente.
- Evaluacion comparativa de cuantizaciones: utilizar las doce variantes publicadas para medir el deterioro de calidad (Q2_K frente a Q8_0) en una misma tarea, con la posibilidad de usar la grafica de perplejidad de ikawrakow enlazada en la model card.
- Despliegue en dispositivos de borde: el tamano de 0,5-0,6 GB permite empaquetar el modelo en imagenes de contenedor pequenas o en aplicaciones locales de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,9 GB de memoria adicional al modelo por la ventana de contexto y el overhead del runtime. Con Q4_K_M (0,6 GB) el total ronda 1-2 GB segun el contexto.
- GPU recomendadas: cualquier GPU con 4 GB de VRAM o mas, incluidas GTX 1050 Ti, RTX 2060, RTX 3050 y superiores. En modelos de menos de 1.000 millones de parametros el cuello de botella suele ser la latencia de memoria, no la potencia de calculo.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer con mas de 2-4 GB, y tambien en CPU con RAM suficiente (2-4 GB libres).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y cualquier motor que consuma GGUF. El repo esta marcado como `endpoints_compatible`. No consta soporte documentado en vLLM ni TGI, que tipicamente requieren safetensors.
- Latencia y throughput: no disponibles; no se han publicado mediciones en la informacion proporcionada.
- Nota sobre f16: el fichero de 1,6 GB esta marcado como "overkill" en la model card; para inferencia real se recomienda Q4_K_M, Q5_K_M o Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| QwasiLinear-0.8B-GGUF (este) | ~0,8B | No disponible | Apache 2.0 | GGUF en Hugging Face |
| Qwen2.5-0.5B-Instruct | ~0,5B | 32K (segun su documentacion publica) | Apache 2.0 | Safetensors y GGUF de terceros |
| Llama 3.2 1B Instruct | ~1,2B | 128K (segun su documentacion publica) | Llama 3.2 Community License | Pesos oficiales y GGUF de terceros |
| Gemma 2 2B | ~2,6B | 8K (segun su documentacion publica) | Gemma Terms | Pesos oficiales y GGUF de terceros |

La comparativa se ofrece como referencia de categoria (modelos conversacionales de menos de 3.000 millones de parametros); los datos de Qwen2.5, Llama y Gemma provienen de sus fichas publicas y no de la informacion proporcionada en esta busqueda. El dato diferencial de QwasiLinear-0.8B es la licencia Apache 2.0 pura y un abanico de cuantizaciones estaticas amplio publicado el mismo dia que la repo.

## Limitaciones y advertencias

- Solo ingles declarado: el uso en castellano u otros idiomas no esta soportado oficialmente y previsiblemente dara resultados pobres.
- No se documentan datos de entrenamiento, alineacion ni evaluaciones; el riesgo de alucinacion, sesgos y comportamiento de rechazo es desconocido.
- Licencia Apache 2.0: permite uso comercial y modificacion sin restricciones adicionales, siempre que se mantenga el aviso de licencia y la atribucion.
- Cuantizaciones estaticas: la model card advierte de que no hay weighted/imatrix quants disponibles por el momento; IQ4_XS se ofrece pero las variantes IQ superiores no. Las cuantizaciones muy bajas (Q2_K, Q3_K_S) tienen perdida de calidad apreciable, como indica la propia nota de la repo.
- La repo tiene 0 descargas y 0 likes en el momento del registro: es una publicacion reciente (creada el 25 de diciembre de 2026) sin validacion de la comunidad.
- Los parametros totales provienen de los metadatos del Hub (765.203.904); no hay confirmacion independiente sobre la arquitectura ni el contexto real del modelo.
- No hay garantia de soporte en vLLM o TGI; para produccion con safetensors seria necesario usar el modelo base NotHereNorThere/QwasiLinear-0.8B.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/QwasiLinear-0.8B-GGUF
- Modelo base: https://huggingface.co/NotHereNorThere/QwasiLinear-0.8B
- Listado de cuantizaciones y descargas: https://hf.tst.eu/model#QwasiLinear-0.8B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
