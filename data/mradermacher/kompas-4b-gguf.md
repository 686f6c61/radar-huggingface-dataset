# mradermacher/Kompas-4B-GGUF

## Resumen

Kompas-4B-GGUF es la version cuantizada en formato GGUF del modelo Kompas-4B, desarrollado originalmente por el usuario SerjTv y convertido a GGUF por mradermacher. Se trata de un modelo de decision (decision-model) afinado mediante QLoRA sobre una base etiquetada como qwen3.5, entrenado con un dataset sintetico y orientado al idioma ruso (ru). Su proposito es servir como componente de toma de decisiones dentro de flujos conversacionales, probablemente en el ambito de procesamiento del lenguaje natural en ruso (la etiqueta "clef" sugiere vinculacion con tareas de evaluacion CLEF).

La relevancia de esta ficha radica en que ofrece una via de despliegue local y ligera: al estar cuantizado en GGUF con tamanos que van desde 2,0 GB (Q2_K) hasta 8,6 GB (f16), puede ejecutarse en hardware de consumo mediante llama.cpp u Ollama. El modelo tiene aproximadamente 4.000 millones de parametros segun su denominacion, aunque el recuento exacto no esta verificado en la informacion disponible. La licencia Apache 2.0 facilita su uso comercial y modificacion.

Al tratarse de una cuantizacion estatica de un modelo base poco documentado, esta ficha debe interpretarse con cautela: gran parte de las especificaciones tecnicas del modelo original no estan publicadas en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base etiquetada como qwen3.5; detalles no disponibles) |
| Parametros totales | ~4B segun denominacion (recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base SerjTv/Kompas-4B) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base SerjTv/Kompas-4B emplea una arquitectura transformer derivada de qwen3.5, aunque no se detallan numero de capas, dimensiones de atencion ni mecanismos especificos. El afinamiento se realizo mediante QLoRA, una tecnica de ajuste eficiente en parametros que congela los pesos base e introduce adaptadores de bajo rango cuantizados, lo que reduce drasticamente los requisitos de memoria durante el entrenamiento. La libreria de entrenamiento citada es Unsloth, conocida por optimizar el fine-tuning de modelos grandes en GPUs de consumo.

El entrenamiento se apoyo en un dataset sintetico, segun las etiquetas del repositorio. No se especifica el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La etiqueta "decision-model" y "clef" sugiere que el ajuste se oriento a tareas de clasificacion o seleccion de opciones en contexto conversacional, posiblemente relacionadas con evaluaciones CLEF. No hay informacion sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ruso (etiqueta "conversational").
- Toma de decisiones o clasificacion dentro de flujos de dialogo (etiqueta "decision-model").
- Procesamiento multimodal: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que indica soporte de entrada multimodal (probablemente vision) en el modelo base, aunque no se detalla el tipo exacto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ruso segun la etiqueta de idioma; no se confirma soporte de otros idiomas.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion y enrutamiento de consultas en ruso: el modelo puede utilizarse como clasificador de intenciones o decisiones dentro de un pipeline conversacional, aprovechando su etiqueta de decision-model para seleccionar entre opciones predefinidas.
- Atencion al cliente automatizada en ruso: al ser un modelo conversacional de ~4B, puede gestionar dialogos multi-turno en entornos con recursos limitados, aunque la longitud de contexto no esta documentada y debe validarse.
- Evaluacion de sistemas de recuperacion (CLEF): la etiqueta "clef" sugiere su uso en tareas de evaluacion de recuperacion de informacion o sistemas de preguntas y respuestas en ruso.
- Despliegue en dispositivos de borde: las cuantizaciones Q2_K (2,0 GB) y Q4_K_M (2,8 GB) permiten ejecutar el modelo en portatiles con GPU integrada o CPU mediante llama.cpp.
- Prototipado rapido de asistentes en ruso: la licencia Apache 2.0 y el formato GGUF facilitan pruebas locales con Ollama sin infraestructura de servidor.
- Filtrado o moderacion de contenido en ruso: un modelo de decision de 4B puede emplearse para etiquetar o clasificar mensajes en aplicaciones de moderacion, siempre que se valide su precision.
- Componente multimodal en pipelines de extraccion: los ficheros mmproj permiten integrar entrada visual en tareas de descripcion o clasificacion de imagenes con texto ruso, aunque el soporte real debe verificarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~2,0 GB; Q4_K_M ~2,8 GB; Q8_0 ~4,6 GB; f16 ~8,6 GB. A estas cifras hay que sumar el overhead de contexto y el fichero mmproj (0,5-0,8 GB) si se usa la parte multimodal.
- GPU recomendadas: el modelo cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4070 (12 GB) o RTX 4090 (24 GB) con cualquier cuantizacion; en GPUs de datacenter como A100 o H100 se ejecuta con holgura y permite mayor contexto.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con 4 GB o mas de VRAM usando Q4_K_M; en CPU mediante llama.cpp con cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kompas-4B-GGUF | ~4B (no verificado) | no disponible | Ruso | Apache 2.0 | GGUF |
| Qwen2.5-3B-Instruct | 3B | 32K (segun documentacion publica de Qwen) | Multilingue | Apache 2.0 | safetensors, GGUF |
| Llama-3.2-3B-Instruct | 3B | 128K (segun documentacion publica de Meta) | Multilingue | Llama 3.2 Community License | safetensors, GGUF |

La comparativa se ofrece como referencia de categoria (modelos de ~3-4B orientados a conversacion); los datos de Qwen y Llama provienen de documentacion publica conocida y no de la informacion proporcionada en esta busqueda. Kompas-4B se diferencia por su especializacion en ruso y su orientacion a tareas de decision, pero carece de benchmarks publicados que permitan comparar rendimiento real.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse con un dataset sintetico en ruso, puede heredar sesgos del modelo base qwen3.5 y del dataset generado.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de 4B afinado con QLoRA, el riesgo de alucinacion en tareas abiertas es relevante y debe mitigarse con validacion.
- Limitaciones de contexto o idioma: el modelo esta etiquetado unicamente para ruso; el rendimiento en otros idiomas no esta garantizado. La longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, deben revisarse las condiciones del modelo base SerjTv/Kompas-4B y de qwen3.5 si se redistribuye.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria. No hay benchmarks, ni documentacion de contexto, ni confirmacion de soporte de tool calling. El recuento de parametros no esta verificado. El repositorio ocupa 40,3 GB por incluir todas las cuantizaciones, pero cada fichero individual es ligero. Se recomienda validar el modelo en el caso de uso concreto antes de desplegarlo.
- La parte multimodal (mmproj) requiere verificacion: no se detalla que tipo de entrada admite ni como se integra con el modelo de texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Kompas-4B-GGUF
- Modelo base: https://huggingface.co/SerjTv/Kompas-4B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Kompas-4B-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
