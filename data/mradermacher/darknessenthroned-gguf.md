# mradermacher/DarknessEnthroned-GGUF

## Resumen

DarknessEnthroned-GGUF es la distribucion en formato GGUF del modelo Aleteian/DarknessEnthroned, un modelo de lenguaje de aproximadamente 12.250 millones de parametros (12,25 B) obtenido mediante tecnicas de fusion de modelos (mergekit). Lo publica mradermacher, un conocido cuantizador de la comunidad open source, que ofrece versiones estaticas en distintos niveles de cuantizacion para facilitar su ejecucion en hardware de consumo.

El modelo esta orientado a conversacion en ingles y su relevancia practica radica en que permite ejecutar un modelo de 12 B en GPUs de consumo mediante cuantizaciones de 4 a 8 bits, con tamanos que van desde 4,9 GB (Q2_K) hasta 13,1 GB (Q8_0). Al tratarse de un merge sin model card tecnica detallada, la informacion sobre arquitectura interna, datos de entrenamiento y rendimiento es limitada.

La ficha se centra en lo que si esta documentado: las cuantizaciones disponibles, el modelo base del que deriva y las implicaciones practicas de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de fusion con mergekit; detalles internos no disponibles) |
| Parametros totales | 12.247.782.400 (12,25 B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato transformers |

## Arquitectura y entrenamiento

El modelo base Aleteian/DarknessEnthroned es el resultado de una fusion de modelos (merge) realizada con mergekit, segun las etiquetas de la model card. No se dispone de informacion sobre la arquitectura concreta de los modelos origen, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La version publicada por mradermacher es una cuantizacion estatica (quantize_version 2, output_tensor_quantised 1) del modelo base convertido a formato GGUF. Ademas de estas cuantizaciones estaticas, el autor ofrece cuantizaciones ponderadas con imatrix en un repositorio separado (DarknessEnthroned-i1-GGUF), que suelen ofrecer mejor calidad para un mismo tamano.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta "conversational").
- Inferencia local en formato GGUF compatible con llama.cpp y derivados.
- Compatible con endpoints (etiqueta "endpoints_compatible").
- No hay informacion disponible sobre soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues limitadas al ingles segun los metadatos.

## Casos de uso

- Chat conversacional local en ingles: el modelo puede ejecutarse en un portatil o estacion de trabajo con GPU de consumo usando cuantizaciones Q4_K_M (7,6 GB) o Q5_K_M (8,8 GB), ofreciendo respuestas conversacionales sin depender de la nube.
- Prototipado de asistentes personales sin conexion: con la cuantizacion Q4_K_S (7,2 GB) cabe en GPUs de 8-12 GB de VRAM, lo que permite desplegar un asistente privado en entornos sin acceso a internet.
- Experimentacion con modelos fusionados: investigadores interesados en estudiar el efecto de las fusiones mergekit pueden usar estas cuantizaciones para evaluar el comportamiento del modelo con menor coste de infraestructura.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 niveles de cuantizacion que permiten medir el compromiso calidad/tamano en un modelo de 12 B concreto.
- Integracion en pipelines de inferencia con llama.cpp: el formato GGUF es directamente consumible por llama.cpp, Ollama y otros runners, lo que facilita su incorporacion en aplicaciones de escritorio.
- Generacion de texto en entornos con recursos limitados: la cuantizacion Q2_K (4,9 GB) permite ejecutar el modelo en GPUs de 6-8 GB, aunque con perdida de calidad respecto a cuantizaciones superiores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 5 GB (Q2_K) y 13-14 GB (Q8_0), segun la cuantizacion elegida.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090 para cuantizaciones Q4-Q6; A100 o H100 para Q8_0 o para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: si, desde GPUs de 8 GB con Q4_K_S (7,2 GB) o Q4_K_M (7,6 GB); para Q6_K (10,2 GB) se recomienda al menos 12 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y otros runners compatibles con GGUF. La model card menciona compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a aspectos estructurales con alternativas de tamano similar en formato GGUF.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DarknessEnthroned-GGUF | 12,25 B | No disponible | No disponible | GGUF | Merge via mergekit, solo ingles |
| Mistral-Nemo-Instruct-2407-GGUF | 12,2 B | 128 K | Apache 2.0 | GGUF | Modelo instructivo con contexto largo |
| Gemma-2-9B-GGUF | 9,2 B | 8 K | Gemma Terms | GGUF | Menor tamano, licencia restrictiva |
| Qwen2.5-14B-Instruct-GGUF | 14,7 B | 32 K | Apache 2.0 | GGUF | Mayor tamano, multilingue |

La comparativa con Mistral-Nemo y Qwen2.5 se basa en caracteristicas publicas conocidas de esos modelos; no se han encontrado datos de rendimiento especificos de DarknessEnthroned que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La licencia no esta especificada en la informacion disponible, lo que impide confirmar si se permite uso comercial. Es imprescindible consultar el repositorio del modelo base (Aleteian/DarknessEnthroned) antes de usarlo en produccion.
- Al ser un merge sin model card tecnica detallada, se desconocen los datos de entrenamiento, la longitud de contexto real y las capacidades efectivas del modelo.
- Solo soporta ingles segun los metadatos; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion no evaluado: no hay benchmarks ni evaluaciones publicadas.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) degradan notablemente la calidad; la propia model card recomienda Q4_K_S, Q4_K_M, Q6_K y Q8_0.
- El modelo tiene solo 146 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.
- No hay informacion sobre sesgos conocidos ni sobre comportamiento en tareas de codigo, matematicas o razonamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/DarknessEnthroned-GGUF
- Modelo base: https://huggingface.co/Aleteian/DarknessEnthroned
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/DarknessEnthroned-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#DarknessEnthroned-GGUF
- Guia de uso de GGUF (referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Repositorio de peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
