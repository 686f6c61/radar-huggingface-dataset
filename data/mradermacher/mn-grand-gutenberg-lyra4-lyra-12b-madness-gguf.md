# mradermacher/MN-GRAND-Gutenberg-Lyra4-Lyra-12B-MADNESS-GGUF

## Resumen

MN-GRAND-Gutenberg-Lyra4-Lyra-12B-MADNESS-GGUF es la version cuantizada en formato GGUF del modelo de fusion DavidAU/MN-GRAND-Gutenberg-Lyra4-Lyra-12B-MADNESS, publicada por mradermacher. Se trata de un merge de modelos de 12.247.782.400 parametros (aproximadamente 12,2 mil millones) orientado a generacion conversacional en ingles, construido mediante mergekit a partir de otros modelos de la familia Lyra y Gutenberg. El autor original del merge es DavidAU, mientras que mradermacher se encarga unicamente de producir las cuantizaciones estaticas listas para usar con llama.cpp y herramientas compatibles.

El modelo resuelve el problema de ejecutar un modelo de fusion de 12B en hardware de consumo: al ofrecer cuantizaciones desde Q2_K (4,9 GB) hasta Q8_0 (13,1 GB), permite desplegarlo en GPU de gama media e incluso en CPU con RAM suficiente. Es relevante para desarrolladores que quieren experimentar con merges comunitarios de la escena open source sin necesidad de infraestructura de datacenter.

La informacion disponible es limitada: la model card del repositorio GGUF es una plantilla estandar de mradermacher que no detalla arquitectura interna, datos de entrenamiento, contexto ni benchmarks. Los datos tecnicos que se pueden afirmar con certeza se limitan al numero de parametros, el formato, los tamanos de las cuantizaciones y el idioma declarado (ingles).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (merge de modelos; detalles internos no disponibles) |
| Parametros totales | 12.247.782.400 (~12,2 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (el modelo base original esta en safetensors/transformers) |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusion (merge) realizada con mergekit, segun las etiquetas del repositorio. La model card no especifica la receta de fusion, los modelos padres exactos, la estrategia de merge (SLERP, TIES, DARE, etc.) ni los hiperparametros empleados. Tampoco se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El nombre sugiere la combinacion de linajes "Gutenberg" y "Lyra4", pero no se aporta informacion tecnica sobre ellos en la documentacion disponible.

Al tratarse de una cuantizacion estatica (no imatrix) generada por mradermacher, el proceso aplicado es el habitual de llama.cpp: conversion del modelo original en transformers a GGUF y posterior cuantizacion a los distintos niveles K-quant. La model card indica que existen cuantizaciones ponderadas/imatrix en un repositorio hermano (MN-GRAND-Gutenberg-Lyra4-Lyra-12B-MADNESS-i1-GGUF), que suelen ofrecer mejor calidad por tamano que las estaticas equivalentes. No se documenta ninguna innovacion arquitectonica (atencion lineal, decodificacion especulativa, SSM, etc.).

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio.
- Razonamiento y respuesta multi-turno: el pipeline no esta declarado, pero la orientacion conversacional del merge lo hace apto para dialogos.
- Capacidades de codigo y matematicas: no documentadas en la informacion disponible.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (vision, audio, modo thinking): no documentadas.

## Casos de uso

- Prototipado de chatbots en ingles sobre hardware de consumo: con la cuantizacion Q4_K_M (7,6 GB) el modelo cabe en una GPU de 12 GB y permite iterar rapidamente en el diseno de prompts y flujos conversacionales sin coste de API.
- Experimentacion con merges comunitarios: util para investigadores que quieren evaluar cualitativamente el comportamiento de un merge de 12B frente a sus modelos base, comparando estilo, coherencia y creatividad en tareas de escritura.
- Generacion creativa y narrativa en ingles: el linaje "Gutenberg" sugiere orientacion a texto literario o de dominio amplio; adecuado para generar borradores, variaciones de estilo o continuaciones narrativas.
- Despliegue local con Ollama o llama.cpp: al estar en GGUF, se integra directamente en flujos de trabajo de escritorio o en servidores sin GPU dedicada (Q4_K_S en CPU con 8-16 GB de RAM).
- Fine-tuning ligero o evaluacion comparativa interna: sirve como punto de partida para estudiar el efecto de merges sobre tareas concretas antes de invertir en modelos mayores.
- Educacion y demos tecnicas: para mostrar el funcionamiento de cuantizaciones K-quant e imatrix en charlas o talleres, dado el rango de tamanos disponible (4,9 a 13,1 GB).
- Evaluacion de calidad de cuantizaciones: comparar Q4_K_M frente a Q8_0 o frente a las versiones imatrix del repositorio hermano permite medir la degradacion por cuantizacion en un modelo concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto): Q2_K ~5-6 GB; Q4_K_M ~8-9 GB; Q5_K_M ~9-10 GB; Q8_0 ~13-14 GB.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4_K_M y Q5_K_M; RTX 4090 24 GB o A100 40 GB para Q8_0 con contexto amplio; GPUs de 8 GB solo admiten Q2_K o Q3_K_S con contexto reducido.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas de 12 GB o mas con cuantizaciones Q4 o Q5; en 8 GB con Q2_K/Q3_K_S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui (oobabooga), koboldcpp y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requeririan el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles; dependen fuertemente del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MN-GRAND-Gutenberg-Lyra4-Lyra-12B-MADNESS-GGUF (este) | ~12,2 B | no disponible | no disponible | GGUF | Merge comunitario, solo ingles |
| DavidAU/MN-GRAND-Gutenberg-Lyra4-Lyra-12B-MADNESS | ~12,2 B | no disponible | no disponible | safetensors | Modelo base del que deriva esta cuantizacion |
| Mistral-Nemo-Base-2407 (referencia de tamano similar) | 12 B | 128k | Apache 2.0 | safetensors, GGUF | Modelo oficial con contexto largo y licencia clara |
| Gemma 2 9B (referencia de tamano similar) | 9 B | 8k | Gemma license | safetensors, GGUF | Modelo oficial de Google con licencia restrictiva |

La comparacion con modelos oficiales es orientativa: no hay benchmarks publicados de este merge que permitan una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Idiomas: el modelo esta etiquetado solo para ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base (DavidAU/MN-GRAND-Gutenberg-Lyra4-Lyra-12B-MADNESS) y de los modelos padres del merge antes de cualquier despliegue en produccion.
- Riesgo de alucinacion: al ser un merge comunitario sin evaluacion publicada, no hay datos sobre tasas de alucinacion ni sobre robustez en dominios factuales.
- Ausencia de benchmarks: no se puede afirmar su calidad relativa frente a modelos oficiales de tamano similar.
- Contexto desconocido: la longitud de contexto no esta documentada, lo que impide planificar casos de uso con ventanas largas.
- Cuantizaciones estaticas: las versiones de este repositorio no son imatrix; para mayor calidad por tamano conviene usar el repositorio i1-GGUF del mismo autor.
- Model card generica: la documentacion no describe el proceso de merge ni los datos de entrenamiento, lo que dificulta evaluar sesgos conocidos.
- Repositorio de 84,7 GB: descargar el repositorio completo requiere espacio considerable; conviene descargar solo el archivo de cuantizacion deseado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MN-GRAND-Gutenberg-Lyra4-Lyra-12B-MADNESS-GGUF
- Modelo base: https://huggingface.co/DavidAU/MN-GRAND-Gutenberg-Lyra4-Lyra-12B-MADNESS
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/MN-GRAND-Gutenberg-Lyra4-Lyra-12B-MADNESS-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#MN-GRAND-Gutenberg-Lyra4-Lyra-12B-MADNESS-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
