# mradermacher/BgGPT-4-Q3.8-27B-i1-GGUF

## Resumen

BgGPT-4-Q3.8-27B-i1-GGUF es la cuantizacion en formato GGUF, generada con matrices de importancia (imatrix) por el usuario mradermacher, del modelo base INSAIT-Institute/BgGPT-4-Q3.8-27B. Se trata de un modelo de lenguaje de 27.320.697.856 parametros (aproximadamente 27,3 mil millones) orientado al búlgaro y al inglés, con capacidades declaradas de razonamiento, prediccion multi-token y decodificacion especulativa. La nomenclatura "Q3.8" sugiere una generacion basada en la familia Qwen, aunque la model card no lo confirma de forma explicita.

El modelo resuelve el problema de disponer de un LLM de gran tamano especializado en búlgaro que pueda ejecutarse en hardware de consumo o en servidores modestos mediante cuantizacion agresiva. Al ofrecerse en un rango amplio de cuantizaciones (desde IQ1_S de 7,9 GB hasta Q6_K de 22,6 GB), permite desplegar el mismo modelo en desde una GPU de gama media hasta estaciones de trabajo con 24 GB de VRAM.

Su relevancia actual radica en que el ecosistema de modelos abiertos para lenguas menos representadas como el búlgaro es limitado, y esta cuantizacion facilita su adopcion practica sin necesidad de infraestructura de gran escala. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles; la nomenclatura sugiere base Qwen) |
| Parametros totales | 27.320.697.856 (aproximadamente 27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas en variante i1 con imatrix) |
| Idiomas soportados | búlgaro (bg), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero imatrix adicional para generar cuantizaciones propias) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base INSAIT-Institute/BgGPT-4-Q3.8-27B mas alla de que es un transformer de aproximadamente 27,3 mil millones de parametros. Los tags de la model card mencionan "qwen3.8", "multi-token-prediction" y "speculative-decoding", lo que indica que el modelo incorpora o esta disenado para aprovechar prediccion multi-token y decodificacion especulativa, tecnicas que aceleran la generacion al predecir varios tokens por paso y verificarlos en paralelo. Tambien aparece el tag "reasoning", lo que sugiere un modo de razonamiento extendido, aunque no se especifica si emplea etiquetas think.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. La cuantizacion i1 de mradermacher utiliza matrices de importancia (imatrix) calculadas sobre un corpus de calibracion, lo que mejora la calidad respecto a cuantizaciones estaticas del mismo tamano, especialmente en rangos bajos (IQ1 a IQ3). La model card indica que el modelo base es de vision, y que los ficheros mmproj (proyector multimodal) estarian en el repositorio estatico hermano, no en este.

## Capacidades

- Generacion de texto conversacional en búlgaro e inglés, con soporte de formato de chat (tag "conversational").
- Razonamiento: el tag "reasoning" indica capacidad de razonamiento extendido; no se especifica el mecanismo exacto.
- Prediccion multi-token y compatibilidad con decodificacion especulativa, segun los tags del modelo.
- Capacidad multimodal potencial: la model card menciona que el modelo base es de vision y que los ficheros mmproj residen en el repositorio estatico, aunque no se detalla que tareas visuales soporta.
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que facilita su despliegue en infraestructuras tipo Hugging Face Inference Endpoints.
- No se menciona explicitamente soporte de tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- Atencion al cliente en búlgaro: el modelo puede gestionar conversaciones multi-turno en búlgaro nativo, un idioma con pocos LLM abiertos de calidad, desplegandose en una GPU de 24 GB con cuantizacion Q4_K_M (17,1 GB).
- Generacion de contenido editorial en búlgaro: redaccion, resumen y reescritura de textos en búlgaro con un modelo afinado para ese idioma, evitando la degradacion tipica de modelos multilingues genericos en lenguas eslavas.
- Traduccion búlgaro-inglés y viceversa: al soportar ambos idiomas de forma nativa, puede emplearse en pipelines de traduccion asistida o localizacion.
- Razonamiento asistido en entornos con recursos limitados: con cuantizaciones IQ3 (12-13 GB) puede ejecutarse en GPUs de consumo como la RTX 4090 (24 GB) o incluso en configuraciones con 16 GB usando Q3_K_S (12,4 GB).
- Prototipado rapido en local: mediante llama.cpp u Ollama, un desarrollador puede probar el modelo en su estacion de trabajo sin depender de APIs externas, usando Q4_K_S (16 GB) o IQ4_XS (15,7 GB).
- Investigacion sobre decodificacion especulativa: los tags indican soporte para esta tecnica, por lo que es un candidato para experimentos de aceleracion de inferencia en entornos academicos.
- Procesamiento de documentos con vision (potencial): si se combina con los ficheros mmproj del repositorio estatico, podria emplearse en tareas de comprension de imagenes, aunque la informacion disponible no detalla el alcance.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8 GB (IQ1_M, 8,4 GB) y 23 GB (Q6_K, 22,6 GB), segun la cuantizacion elegida. La cuantizacion recomendada Q4_K_M ocupa 17,1 GB.
- GPU recomendadas: A100 40/80 GB o H100 para cuantizaciones altas y mayor contexto; RTX 4090 (24 GB) para Q5_K_M o Q6_K; RTX 3090 (24 GB) equivalente; GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) para IQ4_XS o Q4_K_S; GPUs de 12 GB para IQ3_S o Q3_K_M con margen ajustado.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y GPUs de 16 GB con cuantizaciones medias; en GPUs de 8-12 GB solo con cuantizaciones IQ1-IQ3, con perdida de calidad notable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. La model card tambien menciona compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a los datos estructurales disponibles:

| Modelo | Parametros | Idiomas | Licencia | Formato |
|---|---|---|---|---|
| BgGPT-4-Q3.8-27B-i1-GGUF (esta ficha) | 27,3B | bg, en | Apache 2.0 | GGUF (i1 imatrix) |
| BgGPT-4-Q3.8-27B (base) | 27,3B | bg, en | Apache 2.0 | safetensors (formato inferido del base) |
| BgGPT-4-Q3.8-27B-GGUF (cuantizaciones estaticas) | 27,3B | bg, en | Apache 2.0 | GGUF (estaticas) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria (LLM de ~27B especializados en búlgaro) en los datos proporcionados.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: inherente a los LLM; no se han publicado evaluaciones de fidelidad para este modelo.
- Limitaciones de contexto o idioma: solo se declaran búlgaro e inglés; el rendimiento en otros idiomas no esta garantizado. La longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; sin restricciones adicionales conocidas.
- Caveats para produccion: las cuantizaciones IQ1 e IQ2 (7,9-10,7 GB) tienen calidad degradada segun la propia model card ("for the desperate", "mostly desperate"); para produccion se recomienda Q4_K_M o superior. Las cuantizaciones i1 requieren versiones recientes de llama.cpp compatibles con imatrix. El modelo base es de vision, pero los ficheros mmproj no estan en este repositorio, por lo que las capacidades multimodales no estan disponibles directamente desde esta cuantizacion.
- El repositorio ocupa 311,1 GB en total por incluir todas las variantes; descargar solo el fichero deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/BgGPT-4-Q3.8-27B-i1-GGUF
- Modelo base: https://huggingface.co/INSAIT-Institute/BgGPT-4-Q3.8-27B
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/BgGPT-4-Q3.8-27B-GGUF
- Pagina de descarga del modelo: https://hf.tst.eu/model#BgGPT-4-Q3.8-27B-i1-GGUF
- FAQ de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia de TheBloke sobre GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
