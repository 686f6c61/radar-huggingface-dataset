# mradermacher/Gemma-4-Dark-Gemistry-31B-heretic-bf16-GGUF

## Resumen
Gemma-4-Dark-Gemistry-31B-heretic-bf16-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF publicada por mradermacher a partir del modelo base petra312/Gemma-4-Dark-Gemistry-31B-heretic-bf16, un merge en bf16 derivado de la familia Gemma-4. El modelo esta orientado a escritura creativa, roleplay y conversacion, e incluye las modificaciones "heretic", "decensored" y "abliterated", que eliminan o reducen las restricciones de contenido del modelo original. Su licencia declarada es Apache 2.0, el unico idioma documentado es ingles y el repositorio acumula 4448 descargas.

El modelo cuenta con 32.106.631.740 parametros en los metadatos del Hub (aproximadamente 32,1 B con pesos en bf16), lo que lo situa en la gama de modelos indivisibles de 31-32 B ejecutables en una sola GPU de 80 GB o en GPUs de consumo con cuantizacion Q4/Q5. La publicacion de cuantizaciones estaticas (Q2_K hasta Q8_0, mas IQ4_XS) y otra familia de cuantizaciones ponderadas/imatrix en un repositorio separado facilita su despliegue con llama.cpp y formatos compatibles.

Su relevancia ahora reside en que permite ejecutar un modelo de 31 B ajustado para escritura y conversacion sin filtros en hardware asequible, con 12,5 GB para la variante Q2_K y 19,6 GB para Q4_K_M, y con una licencia permisiva (Apache 2.0). Todo ello con las salvedades propias de un modelo fusionado con mergekit y desbloqueado mediante tecnicas de abliteracion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma-4), modelo fusionado con mergekit; no se detalla la configuracion interna |
| Parametros totales | 32.106.631.740 (32,1 B en bf16) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS (estaticas); variantes ponderadas/imatrix en repositorio aparte |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); modelo base en bf16 |
| Repositorio base | petra312/Gemma-4-Dark-Gemistry-31B-heretic-bf16 |
| Tamano del repositorio | 221,1 GB |
| Libreria declarada | transformers |
| Pipeline | no disponible |
| Descargas / likes | 4448 / 0 |
| Fecha de creacion / actualizacion | 2026-12-25 / 2026-12-25 |

## Arquitectura y entrenamiento
El modelo es un merge elaborado con mergekit a partir de modelos de la familia Gemma-4 (etiqueta gemma-4), con etiqueta reproducible que sugiere configuracion reproducible. El modelo subyacente tiene aproximadamente 32,1 B de parametros y se hereda en precision bf16 en el repositorio base, del que mradermacher genera cuantizaciones GGUF estaticas (quantize_version 2, output_tensor_quantised 1) sin archivo mmproj, es decir, sin componentes multimodales en el paquete.

La model card no proporciona informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). Tampoco se detalla la receta de fusion ni el metodo exacto de "abliteration" o "heretic" aplicado para eliminar el rechazo de contenido. La ausencia de estos datos debe tratarse como una limitacion de trazabilidad importante a la hora de evaluar el modelo.

## Capacidades
- Generacion de texto orientada a escritura creativa, roleplay y conversacion multi-turno (etiquetas creative writing, roleplay, conversational).
- Contenido sin filtros de rechazo ("uncensored", "nsfw", "decensored", "abliterated"), con especial utilidad en ficcion, guiones y narrativa adulta.
- Capacidad de instrucciones conversacionales: no se documenta una plantilla de chat especifica, pero las etiquetas sugieren formato conversacional.
- Funcionamiento multilingue: no disponible; solo se declara ingles.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el cuantizador indica explícitamente skip_mmproj, por lo que los GGUF no incluyen el proyector multimodal.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso
- Escritura creativa y ficcion: el modelo esta etiquetado especificamente para creative writing; con 32 B de parametros puede generar narrativa larga y coherente al margen de negativas por contenido sensible, util en talleres literarios y prototipos editoriales.
- Roleplay y personajes conversacionales: las etiquetas roleplay y conversational y la ausencia de filtros permiten construir chatbots de personaje con apertura tematica, ejecutables en local con las variantes Q4_K_M.
- Generacion de guiones y dialogos para juegos o visual novelas: el perfil NSFW/uncensored lo hace apto para contenido de entretenimiento para adultos, con cuantizacion Q5_K_M o Q6_K para mayor fidelidad estilistica.
- Investigacion sobre desbloqueo de modelos (abliteration): como artefacto reproducible con mergekit, sirve para estudiar el efecto de heretic/decensored sobre la calidad y el rechazo, comparando frente al modelo base.
- Prototipado offline en estacion de trabajo: las cuantizaciones Q4_K_S y Q4_K_M (18,7-19,6 GB) caben en GPUs de consumo de 24 GB con llama.cpp, permitiendo entornos sin conexion y sin dependencia de APIs.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 variantes de un mismo modelo, ideal para medir curvas calidad-memoria en pipelines de investigacion (Q2_K frente a Q8_0).
- Experimentacion conversacional de bajo coste: la variante Q3_K_M o IQ4_XS permite desplegar el modelo en equipos de 16 GB de VRAM para demos internas de chat sin filtros.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia segun cuantizacion GGUF: Q2_K 12,5 GB, Q3_K_S 14,5 GB, Q3_K_M 16,0 GB, Q3_K_L 17,3 GB, IQ4_XS 17,7 GB, Q4_K_S 18,7 GB, Q4_K_M 19,6 GB, Q5_K_S 22,4 GB, Q5_K_M 22,9 GB, Q6_K 26,5 GB, Q8_0 34,2 GB. A estas cifras hay que sumar la memoria del contexto KV, no cuantificada en la ficha.
- GPU de datacenter: A100 80 GB y H100 80 GB soportan sin problema Q8_0 (34,2 GB) y bf16 (aprox. 64 GB de pesos) con contextos largos.
- GPU de consumo: Q4_K_M (19,6 GB) y Q5_K_M (22,9 GB) caben en GPUs de 24 GB como RTX 4090 o RTX 3090; Q3_K_M (16,0 GB) cabe en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) con contexto corto.
- Opcion con descarga en CPU: las variantes Q3/K o Q4 pueden ejecutarse parcialmente en RAM con llama.cpp y offload selectivo, a costa de latencia.
- Despliegue: llama.cpp (formato nativo GGUF), y otros runners o servidores compatibles con GGUF; el repositorio base bf16 se publica para transformers.
- Advertencia de almacenamiento: el repositorio completo ocupa 221,1 GB, por lo que conviene descargar solo el archivo GGUF necesario.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|---|
| mradermacher/Gemma-4-Dark-Gemistry-31B-heretic-bf16-GGUF | 32,1 B | no disponible | Escritura creativa, roleplay, sin filtros | Apache 2.0 | GGUF (11 cuantizaciones) | Quantizacion estatica del modelo base; sin mmproj |
| petra312/Gemma-4-Dark-Gemistry-31B-heretic-bf16 | 32,1 B (heredado del GGUF) | no disponible | Base del GGUF | Apache 2.0 | safetensors/bf16 | Repositorio de origen; no disponible el detalle de la fusion |
| mradermacher/Gemma-4-Dark-Gemistry-31B-heretic-bf16-i1-GGUF | 32,1 B | no disponible | Variante con cuantizacion ponderada/imatrix | Apache 2.0 | GGUF | Mencionado en la model card; suele ofrecer mejor calidad a igual tamano que la cuantizacion estatica |

No se dispone de datos sobre otros modelos comparables (por ejemplo, versiones no desbloqueadas u otros merges de 31 B) en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo "abliterated"/"decensored"/"uncensored": los filtros de rechazo se han eliminado o reducido, por lo que puede generar contenido sensible, ofensivo o ilegal; no es apto para entornos donde se requieran salvaguardas. Lleva la marca not-for-all-audiences.
- Sesgos conocidos: no disponibles; por la ausencia de filtros, es previsible que reproduzca sesgos y estereotipos de sus datos de entrenamiento.
- Riesgo de alucinacion: alto y no documentado; al ser un merge sin benchmarks publicados, la fidelidad factual no esta validada.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado.
- Contexto: la longitud de contexto no se publica; conviene asumir el valor del modelo Gemma-4 de referencia al desplegarlo, sin datos verificables aqui.
- Trazabilidad: no se documentan datos de entrenamiento, mezcla de fusion ni procedimiento de abliteracion; el papel "reproducible" no se acompana de configuracion visible.
- Licencia Apache 2.0 declarada en el repositorio del cuantizador y en el base, pero el origen del modelo Gemma de partida debe comprobarse antes de uso comercial, ya que la etiqueta del Hub es la unica fuente.
- Calidad de las cuantizaciones: Q3_K_M figura como "lower quality" en la propia tabla del autor; Q2_K y Q3_K_S pueden degradar notablemente la coherencia. El propio autor recomienda Q4_K_S/Q4_K_M ("fast, recommended") o Q8_0 ("best quality").
- Sin proyector multimodal en los GGUF: no se incluye mmproj, por lo que no se deben esperar capacidades multimodales.
- Tamano del repositorio: 221,1 GB totales; descargar todos los archivos saturaria equipos modestos.
- No se dispone de resultados de benchmarks para avalar afirmaciones de calidad.

## Enlaces
- Repositorio GGUF en Hugging Face: https://huggingface.co/mradermacher/Gemma-4-Dark-Gemistry-31B-heretic-bf16-GGUF
- Modelo base en Hugging Face: https://huggingface.co/petra312/Gemma-4-Dark-Gemistry-31B-heretic-bf16
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Gemma-4-Dark-Gemistry-31B-heretic-bf16-i1-GGUF
- Pagina de resumen y descarga del cuantizador: https://hf.tst.eu/model#Gemma-4-Dark-Gemistry-31B-heretic-bf16-GGUF
- Guia de uso de GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Patrocinador: https://www.nethype.de/
