# mradermacher/Experiment28M7_ShadowMeliodas-GGUF

## Resumen

Experiment28M7_ShadowMeliodas-GGUF es la version cuantizada en formato GGUF del modelo de lenguaje Experiment28M7_ShadowMeliodas, un merge de modelos de aproximadamente 7.241 millones de parametros (7,24 B) publicado originalmente por MaziyarPanahi y cuantizado por mradermacher. El modelo base esta orientado a generacion de texto en ingles y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales significativas.

La relevancia de esta publicacion radica en que ofrece hasta doce variantes de cuantizacion GGUF (desde Q2_K de 2,8 GB hasta f16 de 14,6 GB), lo que permite ejecutar un modelo de 7 B en hardware de consumo como GPUs con 6-8 GB de VRAM o incluso en CPU mediante llama.cpp y Ollama. Al tratarse de un merge de modelos, su comportamiento depende enteramente de los modelos originales combinados, y la model card no documenta detalles de entrenamiento, datos ni evaluaciones.

La informacion disponible es limitada: no se especifican la arquitectura exacta, la longitud de contexto, los datos de entrenamiento ni resultados de benchmarks, por lo que esta ficha refleja unicamente los datos verificables de los metadatos del Hub y de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tipo transformer, detalles no documentados) |
| Parametros totales | 7.241.732.096 (aproximadamente 7,24 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en Safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo. Los metadatos indican que se trata de un merge (tag `merge`) del modelo MaziyarPanahi/Experiment28M7_ShadowMeliodas, con 7.241.732.096 parametros en los pesos completos. El pipeline no esta especificado en el Hub, aunque la libreria declarada es `transformers` y el modelo base emplea Safetensors.

No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card de la version GGUF es exclusivamente una ficha de cuantizacion generada por mradermacher, que remite al modelo base para cualquier detalle adicional.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado en los metadatos).
- Razonamiento y conversacion general: capacidades inferidas por el tipo de modelo, no documentadas explicitamente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado local de generacion de texto: gracias a las cuantizaciones Q4_K_M (4,5 GB) y Q4_K_S (4,2 GB), el modelo puede ejecutarse en una GPU de consumo de 8 GB con llama.cpp u Ollama para experimentar con generacion de texto en ingles sin depender de la nube.
- Evaluacion de merges de modelos: al ser un merge, resulta util para investigadores que quieran comparar el comportamiento de la combinacion frente a los modelos originales en tareas de generacion abierta.
- Generacion de texto en entornos con recursos limitados: la variante Q2_K (2,8 GB) permite desplegar el modelo en portatiles o servidores sin GPU, sacrificando calidad por huella de memoria.
- Integracion en pipelines de texto mediante TGI: los tags `text-generation-inference` y `endpoints_compatible` indican compatibilidad con Text Generation Inference, adecuado para servir el modelo en un endpoint HTTP interno.
- Filtrado y clasificacion de texto en ingles: uso como modelo generativo auxiliar para tareas de resumen o reescritura en aplicaciones donde la licencia Apache 2.0 evita restricciones comerciales.
- Base para ajuste fino posterior: el modelo base en Safetensors puede servir de punto de partida para fine-tuning en ingles, aunque no se documentan recetas de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): aproximadamente 3 GB para Q2_K, 4-5 GB para Q4_K_S/Q4_K_M, 5-6 GB para Q5_K_M/Q6_K y 8 GB o mas para Q8_0; f16 requiere unos 15 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para las variantes de mayor precision; las cuantizaciones Q4 caben en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores con cuantizaciones Q4 o inferiores; las variantes Q2_K y Q3 pueden ejecutarse en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, Text Generation Inference (TGI), y cualquier runtime compatible con GGUF; el modelo base en Safetensors es compatible con transformers.
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Experiment28M7_ShadowMeliodas-GGUF | 7,24 B | no disponible | Apache 2.0 | GGUF | Merge cuantizado, solo ingles |
| Mistral-7B-Instruct (referencia) | 7,24 B | 32 K (tipico) | Apache 2.0 | Safetensors/GGUF | Modelo ampliamente documentado y evaluado |
| Llama 3.1 8B (referencia) | 8 B | 128 K (tipico) | Llama 3.1 Community | Safetensors/GGUF | Mayor contexto y benchmarks publicados |

La comparativa se ofrece solo como referencia de categoria; no se dispone de datos de rendimiento del modelo evaluado para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un merge sin model card detallada, no hay analisis de sesgos disponible.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni evaluaciones publicadas no puede estimarse su fiabilidad.
- Limitaciones de contexto o idioma: el unico idioma declarado es el ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: la ausencia de documentacion sobre entrenamiento, contexto y evaluaciones hace desaconsejable su uso en produccion sin una validacion propia previa; el modelo base es un merge de origen poco transparente y con muy pocas descargas (190) y cero likes, lo que sugiere escasa validacion por la comunidad.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; la propia model card recomienda Q4_K_S y Q4_K_M como opciones rapidas y Q8_0 como mejor calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Experiment28M7_ShadowMeliodas-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/Experiment28M7_ShadowMeliodas
- Listado de cuantizaciones: https://hf.tst.eu/model#Experiment28M7_ShadowMeliodas-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
