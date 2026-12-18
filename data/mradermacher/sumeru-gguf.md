# mradermacher/Sumeru-GGUF

## Resumen

Sumeru-GGUF es la version cuantizada en formato GGUF del modelo Sumeru (AI4SGI/Sumeru), un modelo orientado a razonamiento cientifico, razonamiento matematico y programacion cientifica. La cuantizacion la mantiene mradermacher, un autor conocido por publicar conversiones GGUF de modelos open source para su uso en llama.cpp y entornos de inferencia local. El modelo base tiene 4.326.350.848 parametros (aproximadamente 4,3 mil millones) y esta etiquetado con la arquitectura qwen3_5, lo que sugiere que deriva de la familia Qwen 3.5.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas, y esta entrenado exclusivamente en ingles segun los metadatos. Incluye archivos mmproj, lo que indica soporte multimodal (probablemente vision), aunque la model card no detalla las capacidades exactas. El repositorio ocupa 41,3 GB e incluye cuantizaciones desde Q2_K hasta f16, ademas de los suplementos multimodales.

La relevancia de esta ficha radica en que Sumeru esta especializado en dominios cientificos y matematicos, un nicho donde los modelos generalistas suelen tener un rendimiento inferior. Al estar disponible en GGUF, puede ejecutarse en hardware de consumo, lo que lo hace accesible para investigadores y desarrolladores que necesitan razonamiento cientifico local sin depender de APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiquetado como qwen3_5) |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer de la familia qwen3_5, segun las etiquetas de los metadatos. Con 4.326.350.848 parametros, se trata de un modelo de aproximadamente 4,3B, un tamano que permite inferencia en GPU de consumo con cuantizaciones agresivas. La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Las etiquetas indican que el modelo esta especializado en razonamiento cientifico, razonamiento matematico y programacion cientifica, lo que sugiere un entrenamiento orientado a dominios STEM. La presencia de archivos mmproj (multi-modal projection) indica que el modelo base soporta entrada multimodal, probablemente imagenes, aunque no se especifica el tipo exacto de modalidad. El modelo referencia el paper arXiv:2612.22238, que presumiblemente describe su metodologia de entrenamiento, pero no se dispone del contenido de dicho paper en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles con enfasis en dominios cientificos y matematicos.
- Razonamiento matematico y resolucion de problemas cuantitativos.
- Programacion cientifica: generacion y analisis de codigo orientado a computacion cientifica.
- Soporte multimodal (archivos mmproj incluidos), probablemente vision, aunque no se detalla en la model card.
- Capacidad conversacional (etiqueta "conversational" en los metadatos).
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- No se menciona soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- No se menciona modo de razonamiento extendido ni etiquetas think en la model card.

## Casos de uso

- Resolucion de problemas matematicos en entornos educativos: el modelo puede utilizarse para generar explicaciones paso a paso de problemas de calculo, algebra o estadistica, aprovechando su especializacion en razonamiento matematico.
- Asistencia en programacion cientifica: desarrolladores que trabajan con librerias como NumPy, SciPy o PyTorch pueden usar el modelo para generar fragmentos de codigo, depurar scripts de analisis de datos o explicar algoritmos numericos.
- Analisis de datos cientificos en local: al ejecutarse en GGUF con llama.cpp, el modelo permite procesar datos sensibles de investigacion sin enviarlos a APIs externas, lo que es relevante para laboratorios con requisitos de confidencialidad.
- Prototipado de pipelines de razonamiento cientifico: investigadores pueden integrar el modelo en cuadernos Jupyter o scripts de Python para generar hipotesis, resumir articulos cientificos o proponer experimentos.
- Educacion y tutoria automatizada: el modelo puede actuar como tutor de materias STEM en ingles, respondiendo preguntas de fisica, quimica o matematicas con explicaciones detalladas.
- Generacion de documentacion tecnica: el modelo puede redactar documentacion de proyectos cientificos, describir metodologias o resumir resultados experimentales, aprovechando su capacidad conversacional y su enfasis en dominios tecnicos.
- Inferencia en hardware de consumo: con cuantizaciones Q4_K_M (2,9 GB) o Q5_K_M (3,3 GB), el modelo puede ejecutarse en portatiles con GPU integrada o en equipos con RTX 3060/4060, facilitando su uso en entornos sin acceso a GPUs de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,1 GB (Q2_K) y 8,8 GB (f16) solo para los pesos del modelo, mas el overhead de contexto y los archivos mmproj (0,5-0,8 GB adicionales si se usa la modalidad multimodal).
- Cuantizaciones recomendadas: Q4_K_M (2,9 GB) y Q5_K_M (3,3 GB) ofrecen un buen equilibrio entre calidad y tamano; Q8_0 (4,7 GB) para maxima calidad en GPU con suficiente VRAM.
- GPU recomendadas: RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4090 (24 GB) para cuantizaciones altas; A100 o H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM usando cuantizaciones Q4 o inferiores; incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. El modelo base (safetensors) puede desplegarse con vLLM o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sumeru-GGUF | ~4,3B | no disponible | Apache 2.0 | GGUF | Especializado en razonamiento cientifico y matematico |
| Qwen2.5-7B-Instruct | 7,6B | 128K | Apache 2.0 | safetensors, GGUF | Modelo generalista de la misma familia, mas grande |
| Qwen2.5-Math-7B | 7,6B | 4K | Apache 2.0 | safetensors, GGUF | Especializado en matematicas, sin capacidades cientificas amplias |
| Llama-3.2-3B-Instruct | 3,2B | 128K | Llama 3.2 Community | safetensors, GGUF | Modelo generalista mas pequeno, sin especializacion cientifica |

La comparativa se basa en caracteristicas publicas de modelos de la misma categoria (modelos pequenos de 3-8B con enfasis en razonamiento). Sumeru se distingue por su especializacion en razonamiento cientifico y matematico, aunque su contexto no esta documentado y su comunidad es incipiente (0 descargas, 0 likes en el momento de la ficha).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado solo en ingles, puede tener un rendimiento inferior en otros idiomas.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar contenido plausible pero incorrecto, especialmente en dominios cientificos donde la verificacion es critica.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles segun los metadatos; la longitud de contexto no esta documentada, lo que dificulta planificar su uso en tareas que requieran ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones significativas, pero se recomienda revisar la licencia del modelo base (AI4SGI/Sumeru) por si hubiera terminos adicionales.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes, lo que indica que es muy reciente y no ha sido validado por la comunidad; no hay benchmarks publicados que permitan evaluar su calidad real frente a alternativas. La ausencia de documentacion sobre contexto, datos de entrenamiento y metodologia de RLHF limita la confianza para uso en produccion. Los archivos mmproj indican multimodalidad, pero no se especifica que modalidades soporta ni como usarlas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Sumeru-GGUF
- Modelo base: https://huggingface.co/AI4SGI/Sumeru
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Sumeru-GGUF
- Paper referenciado: https://arxiv.org/abs/2612.22238
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
