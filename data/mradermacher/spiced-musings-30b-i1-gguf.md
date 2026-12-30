# mradermacher/Spiced-Musings-30B-i1-GGUF

## Resumen

Spiced-Musings-30B-i1-GGUF es una coleccion de cuantizaciones GGUF de tipo imatrix (i1) del modelo Cyclone-Labs/Spiced-Musings-30B, publicada por el usuario mradermacher. El modelo base es un modelo de lenguaje de aproximadamente 27,85 mil millones de parametros (etiquetado comercialmente como 30B) orientado a generacion de texto conversacional, roleplay y narrativa, con un ajuste explicitamente sin censura y con contenido para adultos (etiquetas nsfw, uncensored, not-for-all-audiences). El autor de las cuantizaciones no es el desarrollador original del modelo: su aportacion es el proceso de cuantizacion con matrices de importancia (imatrix), que reduce el peso de los pesos a formatos ejecutables en CPU y GPU de consumo.

La relevancia de esta publicacion reside en la disponibilidad de 26 variantes de cuantizacion que abarcan desde 6,6 GB (IQ1_S) hasta 23,0 GB (Q6_K), lo que permite ejecutar un modelo de casi 28B parametros en hardware muy diverso, desde equipos con 8 GB de VRAM hasta estaciones de trabajo con 24 GB o mas. El repositorio ocupa 303,4 GB y acumula 7327 descargas desde su creacion el 27 de diciembre de 2026. La model card indica que se trata de un modelo con capacidad de vision, ya que menciona que los ficheros mmproj, si existen, residen en el repositorio de cuantizaciones estaticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de tipo transformer, inferido por el uso de transformers y GGUF; no se detalla en la informacion) |
| Parametros totales | 27.854.794.240 (aproximadamente 27,85B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, ademas del fichero imatrix |
| Idiomas soportados | Ingles (segun el campo language de la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base se distribuye en formato transformers/safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que se carga mediante la libreria transformers y esta etiquetado con el tag muse_glimmer y unsloth, lo que sugiere que el ajuste se realizo con herramientas de Unsloth sobre una arquitectura de tipo muse_glimmer. No se especifican el numero de capas, la dimension del modelo, el mecanismo de atencion ni si emplea tecnicas como atencion lineal o decodificacion especulativa. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias.

El aporte tecnico concreto de esta publicacion es la cuantizacion con matrices de importancia (imatrix) generada sobre el modelo Cyclone-Labs/Spiced-Musings-30B, con cuantizacion de tensores de salida activada (output_tensor_quantised: 1) y version de cuantizacion 2. El fichero imatrix.gguf (0,1 GB) permite al usuario generar sus propias cuantizaciones personalizadas. La model card remite a graficos comparativos de perplejidad de ikawrakow y a las notas de Artefact2 sobre tipos de cuantizacion de baja calidad, sin aportar metricas propias del modelo.

## Capacidades

- Generacion de texto en ingles, orientada a conversacion, roleplay y narrativa.
- Ajuste sin censura (uncensored) que reduce los rechazos en tematicas sensibles, incluido contenido para adultos (nsfw, not-for-all-adversaries).
- Capacidad de vision segun la model card, que indica que los ficheros mmproj, si existen, estan en el repositorio de cuantizaciones estaticas; no se detalla el codificador visual.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: solo ingles documentado; el resto de idiomas no disponible.
- Modos especiales (thinking mode, audio, etc.): no disponible.

## Casos de uso

- Roleplay conversacional en local: el modelo esta etiquetado especificamente para roleplay y storytelling, por lo que puede usarse en frontends de chat local (por ejemplo, con llama.cpp u Ollama) para mantener personajes consistentes en conversaciones multi-turno; las cuantizaciones Q4_K_M (17,0 GB) o IQ4_XS (15,3 GB) ofrecen el mejor equilibrio tamano/calidad para este fin.
- Generacion de narrativa y ficcion: con etiquetas de storytelling y uncensored, es adecuado para escritura creativa sin filtros editoriales, usando la variante Q5_K_M (19,9 GB) si se dispone de 24 GB de VRAM y se prioriza la calidad del texto.
- Prototipado de asistentes conversacionales sin restricciones: para equipos que necesitan evaluar el comportamiento de un modelo sin rechazos en dominios sensibles (seguridad, salud, ficcion adulta), la variante IQ3_M (12,9 GB) permite pruebas rapidas en GPU de consumo.
- Investigacion sobre cuantizacion y perplejidad: el fichero imatrix.gguf y las 26 variantes permiten comparar el impacto de distintos tipos de cuantizacion (IQ frente a Q_K) sobre un mismo modelo de 27,85B parametros, util para estudios de degradacion por cuantizacion.
- Despliegue en servidores con poca memoria: las variantes IQ2_S (9,2 GB) e IQ1_M (7,2 GB) permiten ejecutar el modelo en equipos con 8-12 GB de VRAM o RAM, aunque la model card advierte de calidad baja ("for the desperate", "mostly desperate").
- Generacion de texto por lotes en CPU: al estar en formato GGUF, puede ejecutarse con llama.cpp en servidores sin GPU usando cuantizaciones Q4_0 o Q4_K_S (16,2 GB), adecuado para tareas de generacion masiva de texto en ingles donde la latencia no es critica.
- Evaluacion de modelos con vision: si el repositorio estatico contiene ficheros mmproj, podria emplearse para tareas de descripcion de imagenes, aunque no se documentan detalles ni calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 7,2 GB (i1-IQ1_M) y 23,0 GB (i1-Q6_K) solo para los pesos; hay que sumar el contexto KV cache, que no se puede calcular porque la longitud de contexto no esta documentada.
- GPU recomendadas: para las cuantizaciones Q4_K_M (17,0 GB) y Q5_K_M (19,9 GB) se recomienda una RTX 4090 (24 GB) o una A6000; para Q6_K (23,0 GB) se necesita una GPU de 24 GB o superior (RTX 4090, A6000, A100, H100).
- Cabe en GPU de consumo: si, en tarjetas de 8 GB con IQ1_S/IQ1_M (6,6-7,2 GB), en tarjetas de 12 GB con IQ2_S/IQ2_M/IQ3_XXS (8,1-11,2 GB) y en tarjetas de 16 GB con IQ3_XS/IQ3_S/IQ3_M/IQ4_XS (12,1-15,3 GB), siempre que se reserve margen para el contexto.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, text-generation-inference (etiqueta endpoints_compatible), transformers con soporte GGUF y, para el modelo base, Unsloth/transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spiced-Musings-30B-i1-GGUF | 27,85B | No disponible | Sin benchmarks publicados | apache-2.0 | GGUF en HF (26 cuantizaciones) |
| Cyclone-Labs/Spiced-Musings-30B (base) | 27,85B | No disponible | Sin benchmarks publicados | apache-2.0 | Pesos completos en HF |
| Spiced-Musings-30B-GGUF (estatico, mradermacher) | 27,85B | No disponible | Sin benchmarks publicados | apache-2.0 | GGUF estatico en HF |
| Otros modelos de 30B para roleplay sin censura | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- Contenido para adultos y sin censura: el modelo esta etiquetado como nsfw, uncensored y not-for-all-audiences; no es apto para productos dirigidos a publico general sin filtros adicionales.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad; al ser un modelo orientado a roleplay y narrativa, es probable que priorice la coherencia creativa sobre la exactitud factual.
- Idiomas: solo se documenta ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Contexto: la longitud de contexto no esta disponible, lo que impide planificar despliegues con conversaciones largas o documentos extensos.
- Licencia: apache-2.0 permite uso comercial, pero el modelo base es un ajuste de un modelo previo cuya licencia de origen (muse_glimmer) no se detalla en la informacion; conviene verificar la licencia del modelo base antes de un uso comercial.
- Cuantizaciones extremas: la model card desaconseja explicitamente IQ1_S ("for the desperate"), IQ1_M ("mostly desperate"), Q2_K_S ("very low quality") y IQ3_XXS ("lower quality"); para produccion se recomienda Q4_K_M o superior.
- Vision: la model card menciona que es un modelo de vision, pero no se confirma la existencia de ficheros mmproj ni se documenta su calidad; no asumir capacidad multimodal sin verificar el repositorio estatico.
- Repositorio de 303,4 GB: el conjunto completo de cuantizaciones es muy pesado; descargar solo el fichero GGUF necesario.
- Fecha de publicacion reciente (27 de diciembre de 2026) y 0 likes: no hay validacion comunitaria ni informes de calidad independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Spiced-Musings-30B-i1-GGUF
- Modelo base: https://huggingface.co/Cyclone-Labs/Spiced-Musings-30B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Spiced-Musings-30B-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Spiced-Musings-30B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
