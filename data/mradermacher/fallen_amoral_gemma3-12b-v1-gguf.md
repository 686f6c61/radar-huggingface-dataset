# mradermacher/Fallen_Amoral_Gemma3-12B-v1-GGUF

## Resumen

Fallen_Amoral_Gemma3-12B-v1-GGUF es una cuantizacion en formato GGUF del modelo WaveCut/Fallen_Amoral_Gemma3-12B-v1, un merge de modelos construido sobre la arquitectura Gemma 3 de Google. El trabajo de cuantizacion lo firma mradermacher, un autor conocido en Hugging Face por publicar versiones GGUF de modelos comunitarios para su uso con llama.cpp y herramientas compatibles. El modelo base es un merge realizado con mergekit, lo que implica que combina pesos de varios modelos derivados de Gemma 3 para obtener un comportamiento conversacional especifico.

El interes de esta ficha reside en que ofrece un modelo de aproximadamente 11.770 millones de parametros en un rango de tamanos que va desde los 4,9 GB de la cuantizacion Q2_K hasta los 12,6 GB de Q8_0, lo que permite desplegarlo en GPUs de consumo con suficiente VRAM. Al derivar de Gemma 3, hereda la ventana de contexto larga y las capacidades multimodales del modelo original, si bien el autor no documenta explicitamente las caracteristicas del merge ni los datos de entrenamiento.

La relevancia actual es limitada pero practica: se trata de una variante de nicho, con solo 38 descargas y sin likes en el momento de la consulta, pensada para usuarios que quieran experimentar con merges de Gemma 3 en entornos locales sin necesidad de infraestructura de servidor. No es un modelo recomendado para produccion sin una evaluacion previa, dado que la model card no aporta informacion sobre licencia, benchmarks ni composicion del merge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Gemma 3) |
| Parametros totales | 11.766.034.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (Gemma 3 soporta contexto largo, pero el merge no lo documenta) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (con ficheros mmproj para el proyector multimodal) |

## Arquitectura y entrenamiento

El modelo base es un merge de modelos construido con mergekit sobre la familia Gemma 3, lo que significa que sus pesos resultan de combinar los tensores de varios modelos derivados de Gemma 3-12B. La model card no especifica la receta de merge (por ejemplo, si se uso SLERP, TIES, DARE o linear), ni los modelos fuente concretos, ni los hiperparametros empleados. Tampoco se documenta un proceso de entrenamiento adicional, RLHF o DPO posterior al merge; el autor se limita a indicar que se trata de un merge estatico.

La arquitectura subyacente es la de Gemma 3, un transformer decoder-only con atencion multi-cabeza y las innovaciones propias de la familia Gemma (normalizacion RMSNorm, activaciones GeGLU, atencion con ventana deslizante en algunas capas). El repositorio incluye ficheros mmproj (Q8_0 y f16), lo que sugiere que el merge conserva el proyector multimodal de Gemma 3 y, por tanto, capacidad de procesar imagenes, aunque la model card no lo confirma explicitamente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Razonamiento basico y respuesta a instrucciones, heredado del modelo base Gemma 3.
- Capacidad multimodal probable (procesamiento de imagenes) gracias a los ficheros mmproj incluidos, aunque no confirmada en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking o razonamiento extendido: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado de asistentes conversacionales en local: el modelo puede cargarse en llama.cpp u Ollama con cuantizaciones Q4_K_M (7,4 GB) y gestionar dialogos multi-turno en ingles, adecuado para pruebas de concepto sin coste de API.
- Experimentacion con merges de Gemma 3: investigadores que quieran comparar el comportamiento de este merge frente al Gemma 3 original pueden usar las distintas cuantizaciones para evaluar diferencias de estilo y coherencia.
- Despliegue en estaciones de trabajo con GPU de consumo: con Q5_K_M (8,5 GB) cabe en una RTX 4090 de 24 GB o en una RTX 3090, permitiendo inferencia local sin servidor.
- Generacion de texto creativo y roleplay: el nombre del merge sugiere un ajuste orientado a conversacion libre; util para experimentar con personajes o estilos narrativos en ingles.
- Evaluacion de calidad de cuantizaciones: al ofrecer desde Q2_K hasta Q8_0, sirve para medir la degradacion de perplejidad segun el nivel de cuantizacion en un modelo de ~12B.
- Analisis multimodal exploratorio: si se confirma la capacidad de vision mediante mmproj, podria usarse para describir imagenes o responder preguntas sobre ellas en entornos de prueba con llama.cpp.
- Base para fine-tuning ligero: al estar en formato GGUF no es directamente entrenable, pero el modelo base en safetensors (WaveCut/Fallen_Amoral_Gemma3-12B-v1) podria servir como punto de partida para LoRA, aunque no se documenta soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas el contexto. Q2_K ronda 4,9 GB; Q4_K_M, 7,4 GB; Q5_K_M, 8,5 GB; Q8_0, 12,6 GB. Anadir 1-2 GB para el contexto segun la longitud.
- GPU recomendadas: RTX 3060 12 GB (Q4_K_M), RTX 4070 Ti 16 GB (Q6_K), RTX 4090 24 GB (Q8_0 con contexto amplio), A100 40/80 GB para despliegues concurrentes.
- Cabe en GPU de consumo: si, practicamente todas las cuantizaciones hasta Q8_0 caben en GPUs de 16 GB o mas; Q4_K_M cabe en 8-10 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF. No se recomienda vLLM ni TGI para este repositorio, ya que solo distribuye GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia orientativa para un modelo de ~12B en Q4_K_M sobre RTX 4090, cabria esperar decenas de tokens por segundo, pero no se aporta medicion oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Fallen_Amoral_Gemma3-12B-v1-GGUF | 11,77 B | no disponible | no disponible | GGUF | Hugging Face (38 descargas) |
| Gemma 3 12B (Google) | ~12 B | 128K (segun documentacion de Google) | Gemma Terms of Use | safetensors, GGUF | Hugging Face, Vertex AI |
| Mistral Nemo 12B | 12,2 B | 128K | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Qwen2.5 14B | 14,7 B | 32K (128K en variantes) | Apache 2.0 | safetensors, GGUF | Hugging Face |

La comparativa es aproximada: el modelo aqui descrito es un merge comunitario sin benchmarks publicados, por lo que no es posible comparar rendimiento de forma rigurosa con las alternativas. Gemma 3 12B, Mistral Nemo 12B y Qwen2.5 14B son las referencias naturales por tamano y categoria, pero solo el primero comparte linaje arquitectonico.

## Limitaciones y advertencias

- Licencia no especificada: la model card no indica la licencia del merge, lo que impide confirmar si el uso comercial esta permitido. El modelo base Gemma 3 esta sujeto a los Gemma Terms of Use, pero el merge anade incertidumbre legal.
- Sin benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni ninguna otra evaluacion, por lo que no se puede verificar la calidad del merge frente al Gemma 3 original.
- Riesgo de alucinacion: al ser un merge sin documentacion de entrenamiento, el comportamiento en dominios facticos es impredecible y puede degradarse respecto al modelo base.
- Idioma limitado al ingles: la model card solo declara ingles; el rendimiento en castellano no esta garantizado.
- Contexto no documentado: aunque Gemma 3 soporta contexto largo, el merge no especifica si conserva esa ventana ni si el mergekit la preserva intacta.
- Merge sin receta publicada: se desconoce la composicion exacta (modelos fuente, metodo, pesos), lo que dificulta la reproducibilidad y la depuracion de comportamientos anomalos.
- Baja adopcion: 38 descargas y 0 likes indican poca validacion por parte de la comunidad; no hay issues ni discusiones que documenten problemas.
- Formato GGUF unicamente: no se distribuyen safetensors en este repositorio, por lo que no es directamente compatible con pipelines de entrenamiento o con vLLM/TGI.
- Cuantizaciones muy bajas (Q2_K, Q3_K_S) pueden degradar notablemente la coherencia; para uso serio se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Fallen_Amoral_Gemma3-12B-v1-GGUF
- Modelo base: https://huggingface.co/WaveCut/Fallen_Amoral_Gemma3-12B-v1
- Cuantizaciones imatrix/weighted: https://huggingface.co/mradermacher/Fallen_Amoral_Gemma3-12B-v1-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Fallen_Amoral_Gemma3-12B-v1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
