# mradermacher/umutima-20b-GGUF

## Resumen

umutima-20b-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo umutima-20b, desarrollado por halo-maxime-saad y cuantizado por mradermacher. El modelo base cuenta con 20.914.757.184 parametros (aproximadamente 20,9 mil millones) y esta orientado a tareas conversacionales y de razonamiento, con un pipeline declarado de reinforcement-learning y entrenamiento mediante GRPO (Group Relative Policy Optimization). La model card menciona tambien el uso de kernels GPU en Triton y la etiqueta "white-circle-halo".

El modelo resuelve el problema de despliegue de un modelo de ~21B parametros en entornos con recursos limitados: al ofrecer cuantizaciones GGUF desde Q2_K hasta Q8_0, permite ejecutar inferencia en GPU de consumo y en CPU mediante llama.cpp u Ollama, con tamanos que van de 12,2 GB a 22,4 GB. Es relevante ahora porque permite evaluar y desplegar un modelo de 21B en hardware modesto sin depender de infraestructura de datacenter.

La informacion disponible es limitada: no se publican detalles de arquitectura interna, longitud de contexto, datos de entrenamiento ni benchmarks en la documentacion proporcionada. El modelo esta declarado unicamente en ingles y bajo licencia Apache 2.0, con un enlace adicional a una licencia propia denominada KERNELBOOK-LICENSE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer segun libreria transformers; detalles internos no disponibles) |
| Parametros totales | 20.914.757.184 (~20,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (con enlace adicional a KERNELBOOK-LICENSE) |
| Formato de pesos | GGUF (repo de cuantizaciones); modelo base en formato transformers |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base umutima-20b. Los metadatos indican que se usa con la libreria transformers y que el pipeline declarado es reinforcement-learning, con etiquetas que mencionan GRPO (Group Relative Policy Optimization), kernels GPU en Triton y "white-circle-halo". Esto sugiere un proceso de ajuste mediante aprendizaje por refuerzo, pero no se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases previas de preentrenamiento o SFT.

El dataset asociado es halo-maxime-saad/umutima-20b-data. La cuantizacion la realiza mradermacher mediante su flujo habitual de conversion a GGUF, con cuantizaciones estaticas (no se ofrecen cuantizaciones ponderadas/imatrix en el momento de la publicacion). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline declarado: conversational).
- Razonamiento y respuesta a instrucciones, segun el pipeline de reinforcement-learning y GRPO.
- Capacidades de codigo y matematicas: no disponible (no se documentan explicitamente).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Despliegue local en GPU de consumo: con cuantizaciones Q4_K_M (15,9 GB) o Q5_K_M (17,0 GB) el modelo puede ejecutarse en tarjetas con 24 GB de VRAM (RTX 3090, RTX 4090) mediante llama.cpp u Ollama, permitiendo prototipado y evaluacion sin infraestructura de datacenter.
- Inferencia en CPU: las cuantizaciones Q2_K y Q3_K_S (12,2 GB) permiten ejecutar el modelo en equipos con RAM abundante y sin GPU dedicada, util para pruebas offline y entornos de desarrollo.
- Chat conversacional en ingles: el pipeline conversacional y el ajuste por RL lo hacen adecuado para asistentes de conversacion multi-turno, siempre que se valide su calidad empiricamente al no haber benchmarks publicados.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 variantes GGUF, lo que permite medir el trade-off calidad/tamano (por ejemplo, Q4_K_S frente a Q8_0) en tareas de generacion concretas antes de fijar una version en produccion.
- Integracion en pipelines de transformers: al estar el modelo base en formato transformers, puede cargarse con la libreria estandar para experimentos de investigacion y fine-tuning adicional.
- Servicio de inferencia compatible con endpoints: la etiqueta endpoints_compatible sugiere despliegue mediante servidores compatibles con la API de Hugging Face, util para entornos de pruebas internas.
- Generacion de texto en lote para analisis de documentos en ingles: con 21B parametros y cuantizacion Q8_0 (22,4 GB) se puede procesar texto en lotes en una unica GPU de 24 GB o en varias GPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 12,2 GB (Q2_K / Q3_K_S) y 22,4 GB (Q8_0), segun la cuantizacion elegida; a estos valores hay que sumar el overhead de contexto y el runtime de llama.cpp.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para cuantizaciones Q4_K_M a Q8_0; A100 40/80 GB o H100 para el modelo base sin cuantizar o para mayor contexto.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB con cuantizaciones Q3_K_M (13,0 GB) o Q4_K_S (14,8 GB) con contexto moderado; en tarjetas de 24 GB caben Q5_K_M y Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base puede servirse con transformers y, en su caso, vLLM o TGI (no confirmado en la documentacion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| umutima-20b-GGUF | ~20,9B | no disponible | Apache 2.0 | GGUF (11 cuantizaciones) | Cuantizado por mradermacher; solo ingles |
| Modelos de ~20B comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos alternativos en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan analisis de sesgo.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks publicados, debe validarse empiricamente antes de usar en produccion.
- Limitaciones de contexto o idioma: el modelo esta declarado unicamente en ingles; la longitud de contexto no se especifica, lo que impide planificar tareas de contexto largo.
- Restricciones de licencia: la licencia es Apache 2.0, pero la model card enlaza una licencia adicional (KERNELBOOK-LICENSE) cuyo contenido no se detalla; conviene revisarla antes de uso comercial.
- Caveats para produccion: no hay benchmarks, no hay documentacion de arquitectura ni de datos de entrenamiento, y el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- Las cuantizaciones Q2_K y Q3_K_S tienen calidad reducida (12,2 GB); para produccion se recomienda Q4_K_M o superior.
- No se ofrecen cuantizaciones ponderadas/imatrix en el momento de la publicacion, lo que puede afectar la calidad de las cuantizaciones de baja precision.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/umutima-20b-GGUF
- Modelo base: https://huggingface.co/halo-maxime-saad/umutima-20b
- Dataset: https://huggingface.co/datasets/halo-maxime-saad/umutima-20b-data
- Licencia KERNELBOOK: https://huggingface.co/halo-maxime-saad/umutima-20b/blob/main/KERNELBOOK-LICENSE
- Pagina de descargas de cuantizaciones: https://hf.tst.eu/model#umutima-20b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
