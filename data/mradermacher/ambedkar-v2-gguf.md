# mradermacher/Ambedkar-v2-GGUF

## Resumen

Ambedkar-v2-GGUF es la version cuantizada en formato GGUF del modelo Ambedkar-v2, desarrollado por bhimaailabs y convertida por el usuario mradermacher. El modelo base cuenta con aproximadamente 1.881 millones de parametros (cerca de 1,88 B) segun los metadatos del Hub, lo que lo situa en la categoria de modelos pequenos optimizados para inferencia local en hardware de consumo. Esta publicacion ofrece cuantizaciones estaticas en multiples niveles de precision (desde Q2_K hasta f16) junto con ficheros mmproj, lo que indica que el modelo base es multimodal.

El modelo esta etiquetado como compatible con transformers y como base del modelo bhimaailabs/Ambedkar-v2. La model card solo declara el idioma ingles ("en") y no proporciona informacion sobre licencia, contexto, arquitectura concreta ni datos de entrenamiento. La relevancia de esta ficha reside en que permite evaluar rapidamente una opcion de despliegue local de bajo coste computacional, aunque con informacion tecnica limitada por parte del autor.

El repositorio tiene un tamano total de 19,2 GB, pero cada cuantizacion individual es muy compacta (entre 1,1 GB y 3,9 GB), lo que facilita su uso en portatiles y GPUs consumer con pocos recursos de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no disponible el detalle exacto) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | No disponible |
| Formato de pesos | GGUF (safetensors en el modelo base no confirmado en esta ficha) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base Ambedkar-v2: solo se conoce que es un modelo transformers de aproximadamente 1,88 B de parametros y que cuenta con un componente multimodal (por la presencia de ficheros `mmproj`). No se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de alineamiento como RLHF o DPO.

La contribucion de esta ficha es la cuantizacion estatica generada por mradermacher mediante su pipeline de conversion a GGUF. No se han publicado cuantizaciones con imatrix o ponderadas por el autor en el momento de esta publicacion, segun indica la propia model card.

## Capacidades

- Generacion de texto en ingles, segun la etiqueta de idioma declarada.
- Capacidades multimodales: la presencia de ficheros `mmproj` sugiere soporte de entrada de imagenes, aunque la model card no detalla el tipo exacto de modalidad.
- Ejecucion local mediante el formato GGUF y la libreria transformers.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta modo de razonamiento (thinking mode) ni etiquetas think.
- No se documentan capacidades de codigo, matematicas ni audio de forma especifica.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` del Hub).

## Casos de uso

- Prototipado local de modelos multimodales: el modelo puede cargarse en un portatil con 4-8 GB de VRAM usando las cuantizaciones Q4_K_M o Q5_K_M (1,4-1,5 GB) junto con el mmproj, permitiendo pruebas de concepto sin costes de nube.
- Generacion de texto en ingles en entornos con recursos limitados: la cuantizacion Q4_K_S (1,3 GB) es adecuada para integrar un asistente de texto ligero en aplicaciones de escritorio.
- Despliegue en dispositivos edge o Raspberry Pi-class: las cuantizaciones Q2_K y Q3_K_S (1,1 GB) permiten cargar el modelo en plataformas con poca memoria.
- Investigacion sobre cuantizacion y calidad-perdida: el repositorio ofrece un abanico de 12 niveles de cuantizacion, util para comparar fidelidad frente a tamano en un modelo pequeno.
- Integracion en pipelines de transformaciones con la libreria transformers: al mantener la etiqueta `transformers` y ser compatible con endpoints, puede servir como backend ligero en servidores de inferencia.
- Experimentacion educativa sobre modelos multimodales: la disponibilidad de ficheros mmproj permite estudiar el acoplamiento de un adaptador multimodal en un modelo pequeno.
- Evaluacion comparativa de cuantizaciones estaticas frente a imatrix: al no haber cuantizaciones ponderadas disponibles, el repositorio puede usarse como caso de estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~1,5 GB (Q2_K/Q3_K_S) y ~4-5 GB (f16, incluyendo overhead de contexto).
- Cuantizaciones recomendadas para equilibrio calidad/tamano: Q4_K_S o Q4_K_M (~1,3-1,4 GB).
- Compatible con GPU consumer: cabe en cualquier GPU con 4 GB o mas de VRAM (RTX 3050, RTX 4060, GTX 1660, Apple Silicon con memoria unificada).
- GPU de datacenter (A100, H100) no son necesarias; el modelo es demasiado pequeno para aprovecharlas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; tambien la libreria transformers (con el modelo base o convertido).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Los ficheros `mmproj-Q8_0` (~0,5 GB) y `mmproj-f16` (~0,8 GB) deben cargarse adicionalmente para el modo multimodal, lo que incrementa ligeramente los requisitos de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ambedkar-v2-GGUF (este) | ~1,88 B | No disponible | No disponible | No disponible | Hugging Face (GGUF) |
| Qwen2-VL-2B (referencia) | ~2 B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| SmolVLM-2B (referencia) | ~2 B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |

Nota: no se dispone de datos verificados de los modelos comparables en la informacion proporcionada; se citan como categoria de referencia (modelos multimodales pequenos de ~2 B) pero sus cifras no han sido contrastadas en esta ficha.

## Limitaciones y advertencias

- La licencia no esta declarada en la ficha ni en los metadatos; no es recomendable su uso comercial sin consultar al autor del modelo base (bhimaailabs) o la model card original.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- No hay datos publicados de contexto, benchmarks ni evaluaciones de sesgo; el riesgo de alucinacion no puede cuantificarse.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad de forma notable; la propia model card recomienda Q4_K_S/M para un equilibrio razonable.
- No hay cuantizaciones ponderadas/imatrix disponibles de forma oficial para este modelo, lo que limita las opciones de calidad en tamanos intermedios.
- El autor de la cuantizacion solo publica ficheros GGUF; no garantiza parches ni correcciones sobre el modelo base.
- El repositorio tiene 19,2 GB totales; el usuario debe descargar solo las cuantizaciones que necesite para evitar consumir disco innecesariamente.
- La fecha de creacion del repositorio (diciembre de 2026) indica que es una publicacion reciente con pocas descargas (628) y sin likes, lo que limita la validacion comunitaria del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Ambedkar-v2-GGUF
- Modelo base: https://huggingface.co/bhimaailabs/Ambedkar-v2
- Pagina de vision general de cuantizaciones de mradermacher: https://hf.tst.eu/model#Ambedkar-v2-GGUF
- Peticiones y preguntas sobre cuantizaciones: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de comparacion de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre tipos de cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Web del proveedor de infraestructura de mradermacher: https://www.nethype.de/
