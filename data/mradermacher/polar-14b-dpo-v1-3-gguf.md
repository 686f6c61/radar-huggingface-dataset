# mradermacher/POLAR-14B-DPO-v1.3-GGUF

## Resumen

POLAR-14B-DPO-v1.3-GGUF es la version cuantizada en formato GGUF del modelo xgen-ai/POLAR-14B-DPO-v1.3, publicada por el usuario mradermacher. Se trata de un modelo de lenguaje de 14.221.316.096 parametros (aproximadamente 14,2 mil millones), afinado mediante DPO (Direct Preference Optimization) sobre el dataset We-Want-GPU/Yi-Ko-DPO-Orca-DPO-Pairs. El modelo esta especializado en coreano (idioma declarado: ko) y deriva de la familia POLAR desarrollada por xgen-ai.

Esta publicacion no aporta pesos nuevos ni entrenamiento adicional: su valor reside en ofrecer el modelo base en multiples niveles de cuantizacion GGUF (desde Q2_K de 5,4 GB hasta Q8_0 de 15,2 GB), lo que permite ejecutar un modelo de 14B en hardware de consumo y en entornos con memoria limitada mediante llama.cpp y herramientas compatibles. Es relevante para desarrolladores que necesitan desplegar un modelo afinado para coreano en local o en infraestructura modesta sin renunciar a la licencia permisiva Apache 2.0.

La ficha se centra en lo que la informacion disponible permite afirmar: el proceso de cuantizacion, los formatos ofrecidos y las caracteristicas heredadas del modelo base. Cualquier dato no documentado en la model card se marca explicitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, detalle no documentado en la model card) |
| Parametros totales | 14.221.316.096 (~14,2 B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La model card de esta publicacion no describe la arquitectura interna del modelo base; se limita a indicar que se trata de cuantizaciones estaticas de xgen-ai/POLAR-14B-DPO-v1.3, generadas con quantize_version 2 y output_tensor_quantised 1, con convert_type hf. El recuento de parametros (14.221.316.096) es coherente con un transformer denso de aproximadamente 14B, pero la model card no confirma la familia arquitectonica ni detalles de atencion.

Respecto al entrenamiento, el unico dato disponible es que el modelo base fue afinado con DPO sobre el dataset We-Want-GPU/Yi-Ko-DPO-Orca-DPO-Pairs, un conjunto orientado al idioma coreano. No se documentan en esta publicacion el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases adicionales de RLHF o SFT. Las cuantizaciones son estaticas; el autor indica que las versiones weighted/imatrix no estaban disponibles en el momento de la publicacion y que pueden solicitarse mediante una discusion en la comunidad.

## Capacidades

- Generacion de texto en coreano, idioma principal declarado del modelo.
- Conversacion multi-turno y seguimiento de instrucciones, heredadas del afinado DPO del modelo base.
- Razonamiento y respuesta a preguntas, segun el proposito declarado del dataset de preferencias (Orca/DPO).
- Ejecucion local mediante llama.cpp y ecosistema GGUF (Ollama, LM Studio, koboldcpp, entre otros).
- Compatibilidad con endpoints (tag endpoints_compatible en el repositorio).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Modo thinking explicito: no disponible.

## Casos de uso

- Asistente conversacional en coreano para atencion al cliente: el modelo puede gestionar dialogos multi-turno en coreano con un despliegue local en GGUF, lo que reduce costes de API y permite mantener los datos en la infraestructura propia.
- Prototipado rapido en estaciones de trabajo sin GPU dedicada: con la cuantizacion Q4_K_M (8,7 GB) el modelo cabe en equipos con 12-16 GB de RAM/VRAM y permite iterar sobre prompts y flujos sin depender de servicios en la nube.
- Generacion de contenido en coreano para blogs, documentacion o correos: el afinado DPO sobre pares de preferencias orienta las respuestas hacia formatos mas utiles y naturales en ese idioma.
- Traduccion y adaptacion de textos hacia coreano en pipelines por lotes: al ejecutarse con llama.cpp se puede integrar en scripts de procesamiento masivo sin limites de cuota.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 14 variantes que permiten medir el impacto de la cuantizacion en calidad y velocidad sobre el mismo modelo base, util para decidir el equilibrio adecuado en produccion.
- Entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su incorporacion en productos comerciales, sujeto a las obligaciones de atribucion correspondientes.
- Despliegue en dispositivos de borde o servidores modestos: las variantes Q2_K (5,4 GB) e IQ3_XS (6,0 GB) permiten ejecutar el modelo en hardware con recursos muy limitados, aceptando una perdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una grafica externa comparativa de perplejidad entre tipos de cuantizacion (enlace a nethype.de), sin cifras concretas para este modelo.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion: Q2_K ~5,4 GB; IQ3_XS ~6,0 GB; Q3_K_S/IQ3_S ~6,3 GB; IQ3_M ~6,5 GB; Q3_K_M ~7,0 GB; Q3_K_L ~7,6 GB; IQ4_XS ~7,8 GB; Q4_K_S ~8,2 GB; Q4_K_M ~8,7 GB; Q5_K_S ~9,9 GB; Q5_K_M ~10,2 GB; Q6_K ~11,8 GB; Q8_0 ~15,2 GB. Hay que anadir memoria para el contexto y el runtime.
- GPU recomendadas: no documentadas en la informacion disponible. Por tamano, una RTX 4090 (24 GB) puede alojar comodamente Q8_0 con contexto amplio; una RTX 3060 de 12 GB admite hasta Q4_K_M/Q5_K_S con contexto moderado; GPUs de datacenter como A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas usando cuantizaciones Q4 o inferiores; las variantes Q2/Q3 caben en equipos de 6-8 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF. El tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI en plataformas de inferencia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos, por lo que no es posible establecer una comparativa rigurosa. Como referencia estructural, el modelo base POLAR-14B-DPO-v1.3 comparte categoria (14B, afinado por DPO) con otros modelos de ese tamano, pero sin cifras publicadas no se puede afirmar superioridad o inferioridad.

## Limitaciones y advertencias

- El modelo esta especializado en coreano; su rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera inferior.
- No se documentan sesgos conocidos, pero al ser un modelo afinado sobre un dataset de preferencias concreto puede heredar sesgos de ese corpus.
- Riesgo de alucinacion inherente a los modelos de lenguaje de esta escala; no hay evaluaciones publicadas que lo cuantifiquen.
- Longitud de contexto no documentada: no se debe asumir una ventana amplia sin verificacion empirica.
- Las cuantizaciones de baja calidad (Q2_K, Q3) degradan la perplejidad de forma notable; para produccion se recomienda Q4_K_M o superior.
- La licencia Apache 2.0 es permisiva para uso comercial, pero conviene conservar los avisos de atribucion y verificar las condiciones del modelo base xgen-ai/POLAR-14B-DPO-v1.3.
- El repositorio ocupa 115,3 GB por incluir todas las variantes; la descarga selectiva de un solo archivo GGUF es la practica recomendada.
- Las cuantizaciones weighted/imatrix no estaban disponibles en el momento de la publicacion; si se necesitan, deben solicitarse al autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/POLAR-14B-DPO-v1.3-GGUF
- Modelo base: https://huggingface.co/xgen-ai/POLAR-14B-DPO-v1.3
- Dataset de entrenamiento: https://huggingface.co/datasets/We-Want-GPU/Yi-Ko-DPO-Orca-DPO-Pairs
- Pagina de descargas del autor: https://hf.tst.eu/model#POLAR-14B-DPO-v1.3-GGUF
- Guia de uso de GGUF (README de referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
