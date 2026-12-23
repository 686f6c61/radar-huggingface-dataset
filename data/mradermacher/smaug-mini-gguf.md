# mradermacher/Smaug-Mini-GGUF

## Resumen

Smaug-Mini-GGUF es la version cuantizada en formato GGUF del modelo abacusai/Smaug-Mini, publicada por mradermacher. Se trata de un modelo de lenguaje conversacional y orientado a agentes, con aproximadamente 27.320 millones de parametros segun los metadatos del Hub, distribuido bajo licencia Apache 2.0 y con soporte exclusivo para ingles. El repositorio incluye tanto cuantizaciones estaticas de distintos niveles de precision (desde Q2_K hasta Q8_0) como ficheros mmproj para uso multimodal.

El modelo resuelve el problema de desplegar un LLM de tamano medio-grande en entornos con recursos limitados, ofreciendo versiones comprimidas que van de 11,4 GB (Q2_K) a 29,2 GB (Q8_0). Es relevante porque permite ejecutar un modelo de 27B en GPU de consumo o en configuraciones multi-GPU modestas mediante llama.cpp u otras herramientas compatibles con GGUF, manteniendo las capacidades agenticas y conversacionales del modelo base.

La informacion disponible sobre el modelo base es escasa: la model card de esta version cuantizada no detalla arquitectura interna, datos de entrenamiento ni benchmarks, por lo que varias especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformers; modelo base abacusai/Smaug-Mini) |
| Parametros totales | 27.320.697.856 (~27,3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base abacusai/Smaug-Mini en la documentacion proporcionada. Los metadatos indican que es compatible con la libreria transformers y que el modelo cuantizado se genera mediante conversion desde formato Hugging Face a GGUF. El numero de parametros (27,3B) sugiere un transformer denso de tamano medio-grande, pero no se confirma si emplea atencion estandar u otras variantes.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card unicamente etiqueta el modelo como "agentic", "conversational" y "smaug", lo que sugiere un enfoque hacia tareas de agentes y conversacion, sin mas detalle tecnico disponible.

## Capacidades

- Generacion de texto conversacional en ingles.
- Capacidades orientadas a agentes (etiqueta "agentic" en los metadatos), aunque no se detallan funciones concretas.
- Soporte multimodal inferido por la presencia de ficheros mmproj (multi-modal supplement) en el repositorio, aunque no se especifica que modalidades cubre.
- Soporte de tool calling / function calling: no disponible.
- Razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo de razonamiento extendido ("thinking mode"): no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_S (16,0 GB) y Q4_K_M (17,1 GB) permiten ejecutar el modelo en GPUs de 24 GB como la RTX 4090, manteniendo calidad razonable.
- Asistentes conversacionales en ingles: el modelo esta etiquetado como conversacional y puede gestionar dialogos multi-turno, aunque la longitud de contexto no esta documentada.
- Pipelines de agentes en entornos con memoria limitada: la etiqueta "agentic" sugiere uso como nucleo de agentes; las cuantizaciones Q5_K_M (19,8 GB) o Q6_K (22,6 GB) ofrecen un equilibrio entre calidad y huella de memoria.
- Servidores de inferencia con llama.cpp u Ollama: el formato GGUF permite integracion directa en herramientas de despliegue local sin necesidad de GPU de datacenter.
- Prototipado e investigacion: la licencia Apache 2.0 facilita uso academico y comercial sin restricciones, util para experimentacion con modelos de ~27B.
- Aplicaciones multimodales: los ficheros mmproj-Q8_0 y mmproj-f16 habilitan el uso de la componente multimodal en clientes compatibles con llama.cpp, aunque la naturaleza exacta de la modalidad no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, solo pesos): Q2_K ~11,4 GB; Q3_K_S ~12,4 GB; Q3_K_M ~13,8 GB; Q3_K_L ~15,1 GB; Q4_K_S ~16,0 GB; Q4_K_M ~17,1 GB; Q5_K_S ~19,1 GB; Q5_K_M ~19,8 GB; Q6_K ~22,6 GB; Q8_0 ~29,2 GB. A estas cifras hay que sumar la memoria del contexto KV cache.
- Ficheros multimodales adicionales: mmproj-Q8_0 (0,7 GB) y mmproj-f16 (1,0 GB).
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o A6000 (48 GB) es suficiente; para Q8_0 se recomienda A100 40 GB o H100. En configuraciones multi-GPU, dos RTX 3090/4090 permiten ejecutar Q5_K_M o Q6_K con contexto amplio.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizaciones hasta Q5_K_M o Q6_K, dependiendo de la longitud de contexto; en GPUs de 16 GB solo con cuantizaciones Q3 o Q2.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; los tags "endpoints_compatible" sugieren compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Smaug-Mini-GGUF (este) | ~27,3B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas, solo ingles, mmproj incluido |
| abacusai/Smaug-Mini | ~27,3B | no disponible | Apache 2.0 | safetensors (presumible) | Modelo base sin cuantizar |
| Alternativas de ~27B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: inherente a los LLM; no se han publicado evaluaciones especificas para este modelo.
- Limitaciones de idioma: el modelo solo declara soporte para ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, deben revisarse las condiciones del modelo base abacusai/Smaug-Mini.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; la propia model card marca Q3_K_M como "lower quality" y recomienda Q4_K_S/Q4_K_M como "fast, recommended".
- No se dispone de cuantizaciones ponderadas/imatrix en el momento de la publicacion; el autor indica que podrian no estar planificadas.
- La ausencia de datos sobre contexto, arquitectura y entrenamiento dificulta la evaluacion rigurosa para produccion.
- El repositorio ocupa 192,6 GB en total por incluir todas las cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Smaug-Mini-GGUF
- Modelo base: https://huggingface.co/abacusai/Smaug-Mini
- Pagina de descargas del autor: https://hf.tst.eu/model#Smaug-Mini-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
