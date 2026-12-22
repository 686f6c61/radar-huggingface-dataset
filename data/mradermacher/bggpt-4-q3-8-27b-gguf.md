# mradermacher/BgGPT-4-Q3.8-27B-GGUF

## Resumen

BgGPT-4-Q3.8-27B-GGUF es la version cuantizada en formato GGUF del modelo BgGPT-4-Q3.8-27B, desarrollado por INSAIT-Institute y cuantizado por mradermacher. Se trata de un modelo de lenguaje de 27.320.697.856 parametros (aproximadamente 27,3 mil millones) orientado a conversacion y razonamiento, con soporte nativo para bulgaro (bg) e ingles (en). La nomenclatura "Q3.8" sugiere una variante de la familia Qwen 3.8, y las etiquetas del repositorio indican capacidades de razonamiento, multi-token prediction y decodificacion especulativa.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en productos propietarios. Al estar en formato GGUF, es compatible con motores de inferencia locales como llama.cpp, Ollama y otros basados en esta libreria, lo que permite desplegarlo en hardware de consumo con cuantizaciones que van desde Q2_K (11,4 GB) hasta Q8_0 (29,2 GB). Su relevancia actual radica en que ofrece un modelo grande con buen soporte para bulgaro, un idioma con menos recursos que el ingles, en un formato optimizado para ejecucion local.

El repositorio incluye tambien ficheros mmproj (multi-modal supplement), lo que apunta a capacidades multimodales en el modelo base, aunque la model card no detalla que modalidades concretas cubre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.8, segun etiquetas del repositorio) |
| Parametros totales | 27.320.697.856 (aprox. 27,3 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | bulgaro (bg), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en transformers/safetensors) |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no proporciona detalles sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base. Las etiquetas indican que pertenece a la familia Qwen 3.8 y que incorpora tecnicas de razonamiento, multi-token prediction y decodificacion especulativa, lo que sugiere un transformer con mecanismos de prediccion de multiples tokens por paso para acelerar la generacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El proceso de cuantizacion lo realizo mradermacher con quantize_version 2 y output_tensor_quantised 1, generando cuantizaciones estaticas (no imatrix) a partir del modelo base INSAIT-Institute/BgGPT-4-Q3.8-27B. Existe ademas una version con cuantizaciones ponderadas/imatrix en el repositorio mradermacher/BgGPT-4-Q3.8-27B-i1-GGUF.

## Capacidades

- Generacion de texto conversacional en bulgaro e ingles.
- Razonamiento (etiqueta "reasoning" en el repositorio).
- Multi-token prediction y decodificacion especulativa (segun etiquetas).
- Capacidades multimodales: el repositorio incluye ficheros mmproj (multi-modal supplement), lo que indica soporte para entrada multimodal en el modelo base, aunque no se detalla que modalidades.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a bulgaro e ingles segun los metadatos.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en bulgaro: el modelo puede gestionar conversaciones multi-turno en bulgaro e ingles, idiomas nativos del modelo, lo que lo hace adecuado para servicios de soporte dirigidos al mercado bulgaro sin necesidad de traduccion intermedia.
- Generacion de contenido localizado: redaccion de textos, articulos y documentacion en bulgaro con calidad superior a la de modelos multilingues genericos, gracias a su entrenamiento especifico en ese idioma.
- Despliegue local en estaciones de trabajo: al estar en GGUF, puede ejecutarse con llama.cpp u Ollama en equipos con GPU de consumo (por ejemplo, RTX 4090 con cuantizacion Q4_K_M de 17,1 GB), lo que permite prototipado y uso offline sin depender de la nube.
- Investigacion en PLN para bulgaro: util como modelo base para fine-tuning o evaluacion en tareas de procesamiento de lenguaje natural en bulgaro.
- Asistentes conversacionales integrados en aplicaciones de escritorio: la cuantizacion Q4_K_S (16,0 GB) o Q4_K_M (17,1 GB) ofrece un equilibrio entre calidad y velocidad para integracion en aplicaciones locales.
- Procesamiento de documentos multimodales: si el modelo base soporta vision (indicado por los ficheros mmproj), podria emplearse para extraccion de informacion de imagenes o documentos escaneados, aunque esta capacidad no esta confirmada en detalle.
- Razonamiento asistido en entornos con requisitos de privacidad: al ejecutarse localmente, permite usar un modelo de 27B para tareas de razonamiento sin enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K: 11,4 GB de pesos; VRAM recomendada ~14-16 GB.
  - Q3_K_M: 13,8 GB; VRAM recomendada ~16-18 GB.
  - Q4_K_S: 16,0 GB; VRAM recomendada ~18-20 GB.
  - Q4_K_M: 17,1 GB; VRAM recomendada ~20-22 GB.
  - Q5_K_M: 19,8 GB; VRAM recomendada ~22-24 GB.
  - Q6_K: 22,6 GB; VRAM recomendada ~26-28 GB.
  - Q8_0: 29,2 GB; VRAM recomendada ~32 GB o mas.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB) para cuantizaciones Q4/Q5, RTX 3090 (24 GB) similar.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q2_K a Q5_K_M; Q6_K y Q8_0 requieren GPUs de 32 GB o mas o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base puede servirse con transformers/vLLM/TGI, pero esta version concreta es GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| BgGPT-4-Q3.8-27B-GGUF | 27,3 B | no disponible | bg, en | Apache 2.0 | GGUF |
| Qwen 3.8 (familia base, si aplica) | no disponible | no disponible | multilingue | no disponible | safetensors |
| Modelos multilingues de ~27B (p. ej. Gemma 2 27B) | 27 B | no disponible en esta ficha | multilingue | no disponible en esta ficha | safetensors/GGUF |

No se dispone de datos suficientes para una comparativa cuantitativa rigurosa con modelos concretos; la informacion proporcionada no incluye benchmarks ni especificaciones de contexto de los modelos alternativos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; como todo modelo de lenguaje, existe riesgo de generar contenido incorrecto, especialmente en dominios especializados.
- Limitaciones de contexto o idioma: el soporte se limita a bulgaro e ingles; el rendimiento en otros idiomas no esta garantizado. La longitud de contexto no esta especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base podria tener condiciones adicionales no reflejadas en esta ficha.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K pueden degradar significativamente la calidad (la propia model card marca Q3_K_M como "lower quality"); se recomienda Q4_K_M o superior para produccion. La cuantizacion estatica (no imatrix) puede ofrecer peor calidad que las versiones i1 disponibles en el repositorio hermano. El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica poca validacion comunitaria.
- Los ficheros mmproj indican capacidades multimodales, pero no se detalla su funcionamiento ni requisitos; verificar antes de asumir soporte de vision en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/BgGPT-4-Q3.8-27B-GGUF
- Modelo base: https://huggingface.co/INSAIT-Institute/BgGPT-4-Q3.8-27B
- Version con cuantizaciones imatrix: https://huggingface.co/mradermacher/BgGPT-4-Q3.8-27B-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#BgGPT-4-Q3.8-27B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa del cuantizador: https://www.nethype.de/
