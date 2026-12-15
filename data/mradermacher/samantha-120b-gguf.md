# mradermacher/Samantha-120b-GGUF

## Resumen

Samantha-120b-GGUF es la version cuantizada en formato GGUF del modelo Samantha-120b, un modelo de lenguaje de 120.315.912.192 parametros (aproximadamente 120 mil millones) creado mediante tecnicas de fusion de modelos (mergekit) y publicado originalmente por QuixiAI. Esta version ha sido generada por mradermacher, un conocido creador de cuantizaciones GGUF para la comunidad de inferencia local, y esta pensada para su uso con herramientas como llama.cpp, Ollama o similares.

El modelo esta orientado exclusivamente al idioma ingles, se distribuye bajo licencia llama2 y su peso completo ronda los 120B parametros, lo que lo situa en la categoria de modelos de gran escala. Al tratarse de una fusion (merge) de modelos, su proposito habitual es combinar las fortalezas de varios modelos base para obtener un rendimiento mejorado en tareas generales de generacion de texto.

La relevancia actual de esta ficha radica en que ofrece cuantizaciones desde Q2_K (44,6 GB) hasta Q8_0 (128,2 GB), permitiendo desplegar un modelo de 120B en hardware muy diverso, desde configuraciones con varias GPU consumer hasta servidores con GPU de datacenter. No obstante, la informacion disponible sobre el modelo base es muy limitada: no se publican detalles de arquitectura, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de fusion via mergekit; arquitectura base no especificada) |
| Parametros totales | 120.315.912.192 (~120B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | llama2 |
| Formato de pesos | GGUF (algunos archivos divididos en 2 o 3 partes) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna del modelo en la informacion disponible. Los metadatos indican que el modelo base QuixiAI/Samantha-120b fue creado mediante mergekit, una herramienta de fusion de modelos que combina los pesos de varios modelos preentrenados. Esto implica que Samantha-120b no se entreno desde cero, sino que es el resultado de una fusion (posiblemente del tipo SLERP, TIES, DARE u otra tecnica soportada por mergekit) de modelos existentes.

No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La cuantizacion GGUF realizada por mradermacher es de tipo estatico (no imatrix/weighted), y el autor indica que las versiones con imatrix estan disponibles en un repositorio separado (Samantha-120b-i1-GGUF).

## Capacidades

- Generacion de texto en ingles: el modelo esta etiquetado exclusivamente para el idioma ingles.
- Razonamiento y generacion general: al ser una fusion de modelos de gran escala, se espera capacidad de generacion de texto coherente, aunque no hay documentacion especifica.
- Codigo y matematicas: no disponible (no se documentan capacidades especificas).
- Tool calling / function calling: no disponible (no se menciona soporte).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Inferencia local de un modelo de gran escala en ingles: gracias a las cuantizaciones desde Q2_K (44,6 GB) hasta Q8_0 (128,2 GB), el modelo puede desplegarse en estaciones de trabajo con multiples GPU o en servidores, permitiendo generar texto de alta calidad sin depender de APIs externas.
- Experimentacion con modelos fusionados (merges): investigadores interesados en estudiar el efecto de las tecnicas de mergekit sobre el rendimiento pueden evaluar esta cuantizacion frente al modelo base original.
- Generacion de texto en pipelines de investigacion: el formato GGUF permite integrarlo en flujos con llama.cpp para tareas de generacion de texto en ingles en entornos controlados.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 15 variantes de cuantizacion, lo que permite estudiar el compromiso entre tamano, velocidad y calidad (por ejemplo, comparando Q4_K_M con IQ4_XS o Q8_0).
- Despliegue en servidores con GPU de datacenter: con cuantizaciones Q6_K (99,1 GB) o Q8_0 (128,2 GB) puede aprovecharse en hardware con A100/H100 de 80 GB en configuraciones multi-GPU para tareas de generacion de texto en ingles.
- Prototipado de asistentes en ingles: aunque no se documentan capacidades de tool calling ni agentes, el modelo puede usarse como base para experimentos de generacion de texto conversacional en ingles.
- Fine-tuning posterior sobre GGUF: si bien el formato GGUF no es el ideal para entrenamiento, el modelo base original (QuixiAI/Samantha-120b) puede servir como punto de partida para ajustes en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, solo pesos): desde ~44,6 GB (Q2_K) hasta ~128,2 GB (Q8_0). Hay que anadir overhead de contexto KV cache, que para un modelo de 120B puede ser significativo.
- GPU recomendadas: para cuantizaciones bajas (Q2_K, Q3), configuraciones multi-GPU con 2x RTX 4090 (48 GB) o 1x A100 80 GB; para cuantizaciones medias (Q4_K_M, 72,6 GB), 1x A100/H100 80 GB o 2x RTX 4090; para cuantizaciones altas (Q6_K, Q8_0), 2x A100/H100 80 GB.
- Cabe en consumer GPU: no en una sola GPU consumer (la RTX 4090 tiene 24 GB); requiere configuraciones multi-GPU o descarga parcial a RAM/CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. No se menciona vLLM ni TGI para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa fiable con modelos de la misma categoria. El modelo es una fusion de 120B en ingles bajo licencia llama2; no se documentan benchmarks ni caracteristicas que permitan compararlo con alternativas como Llama-2-70B, Mixtral-8x7B u otros modelos de gran escala. Comparativa: no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible (no se documentan analisis de sesgo).
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones publicadas para este modelo.
- Limitaciones de contexto o idioma: el modelo esta etiquetado solo para ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: licencia llama2, que impone condiciones de uso (incluida una politica de uso aceptable y requisitos de atribucion). Es necesario revisar los terminos de la licencia Llama 2 antes de uso comercial.
- Caveats para produccion: la informacion sobre el modelo base es muy escasa; no hay benchmarks, ni documentacion de arquitectura, ni datos de entrenamiento. El repositorio ocupa 1023,5 GB y muchos archivos estan divididos en partes, lo que complica la descarga y el despliegue. Las cuantizaciones Q2_K y Q3 pueden degradar notablemente la calidad. El modelo tiene muy pocas descargas (59) y 0 likes, lo que sugiere poca validacion por parte de la comunidad.
- Al ser una fusion (merge), el comportamiento puede ser impredecible y no esta respaldado por una evaluacion exhaustiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Samantha-120b-GGUF
- Modelo base: https://huggingface.co/QuixiAI/Samantha-120b
- Cuantizaciones imatrix/weighted: https://huggingface.co/mradermacher/Samantha-120b-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Samantha-120b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
