# mradermacher/The-Omega-Directive-Gemma3-12B-v1.0-GGUF

## Resumen

The-Omega-Directive-Gemma3-12B-v1.0-GGUF es la version cuantizada en formato GGUF del modelo The-Omega-Directive-Gemma3-12B-v1.0, publicado por el usuario ReadyArt y convertido a GGUF por mradermacher. Se trata de un ajuste fino (fine-tune) de la familia Gemma 3 de Google con 11.766.034.176 parametros, orientado explicitamente a roleplay conversacional para adultos, contenido NSFW y escenarios de "roleplay sin alinear" (unaligned). El modelo esta etiquetado por su autor con avisos de contenido explicito y "peligroso".

La relevancia de esta publicacion es practica: mradermacher proporciona un conjunto completo de cuantizaciones estaticas GGUF (desde Q2_K de 4,9 GB hasta Q8_0 de 12,6 GB) que permiten ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados, sin necesidad de GPU de datacenter. El repositorio incluye tambien suplementos multimodales mmproj (Q8_0 y f16), lo que indica que el modelo base conserva la torre de vision de Gemma 3.

El modelo solo declara soporte para ingles, se distribuye bajo licencia Gemma y cuenta con 4966 descargas en el momento de la consulta. Su uso esta claramente restringido a entornos y audiencias adultas, y no es apto para aplicaciones comerciales generales sin evaluar primero los riesgos de contenido y las obligaciones de la licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 3; detalles de capas y atencion no disponibles) |
| Parametros totales | 11.766.034.176 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; suplementos mmproj Q8_0 y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors esta en el repo de ReadyArt |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Gemma 3 de 12B parametros, una arquitectura transformer de la familia Gemma 3 de Google. El repositorio cuantizado no documenta detalles sobre el proceso de ajuste fino, la composicion del dataset de roleplay utilizado, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifica el numero de tokens de entrenamiento ni la longitud de contexto nativa, aunque la arquitectura Gemma 3 subyacente suele soportar ventanas amplias; en esta ficha se deja como no disponible al no estar confirmado por el autor.

La innovacion principal de esta publicacion es la cuantizacion: mradermacher aplica cuantizaciones GGUF estaticas (convert_type hf, quantize_version 2) sobre el modelo base. Ademas, ofrece una variante con cuantizaciones ponderadas/imatrix en un repositorio separado (The-Omega-Directive-Gemma3-12B-v1.0-i1-GGUF), que suele ofrecer mejor relacion calidad/tamano que las cuantizaciones estaticas equivalentes. La presencia de ficheros mmproj confirma que el modelo conserva capacidad multimodal de vision heredada de Gemma 3.

## Capacidades

- Generacion de texto conversacional y roleplay multi-turno en ingles.
- Contenido explicito y NSFW, segun la etiqueta nsfw/explicit del autor.
- Modo "unaligned": el ajuste busca reducir los rechazos y filtros de seguridad del modelo base, orientado a roleplay para adultos (ERP).
- Capacidad multimodal de vision probable, dada la existencia de suplementos mmproj en el repo (no confirmada explicitamente en la model card).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Modo de razonamiento (etiquetas think): no disponible.

## Casos de uso

- Roleplay conversacional para adultos: el modelo esta ajustado para mantener personajes y conversaciones de roleplay explicito en ingles, con cuantizaciones ligeras (Q4_K_M, 7,4 GB) que permiten ejecutarlo en local de forma privada.
- Generacion de ficcion y narrativa erotica: el ajuste "unaligned" reduce rechazos, lo que resulta util para autores que necesitan generar escenas explicitas sin interrupciones del filtro de seguridad.
- Creacion de personajes interactivos para juegos de texto: el modelo puede encarnar personajes con personalidad definida en conversaciones multi-turno, ejecutandose en consumer GPU con llama.cpp.
- Laboratorios de investigacion sobre alineacion y jailbreaks: al ser un modelo deliberadamente "desalineado", sirve como caso de estudio para medir sesgos, riesgos y comportamiento bajo prompts adversarios.
- Prototipado de chatbots de nicho para comunidades adultas: despliegue local con Ollama o llama.cpp para entornos controlados donde la privacidad es critica.
- Evaluacion de cuantizaciones GGUF: el repositorio ofrece 11 niveles de cuantizacion, lo que permite comparar degradacion de calidad frente a tamano en tareas de generacion creativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin KV cache): Q2_K ~4,9 GB, Q3_K_M ~6,1 GB, IQ4_XS ~6,7 GB, Q4_K_S ~7,0 GB, Q4_K_M ~7,4 GB, Q5_K_M ~8,5 GB, Q6_K ~9,8 GB, Q8_0 ~12,6 GB. A estos valores hay que sumar el KV cache, que crece con la longitud de contexto.
- GPU recomendadas: RTX 3090/4090 (24 GB) pueden ejecutar comodamente Q5_K_M, Q6_K e incluso Q8_0 con contexto moderado; RTX 4070/4080 (12-16 GB) son adecuadas para Q4_K_M y Q5_K_M; A100/H100 no son necesarias para este tamano.
- Cabe en consumer GPU: si, desde GPUs de 8 GB (Q2_K/Q3_K_S) hasta 12-16 GB (Q4_K_M), siempre con contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los mmproj permiten vision con llama.cpp (mtmd). vLLM y TGI no son el objetivo principal de estos ficheros GGUF.
- Latencia y throughput: no disponible (no publicado por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| The-Omega-Directive-Gemma3-12B-v1.0 (GGUF, este) | 11,77B | No disponible | Gemma | GGUF en HF | Roleplay NSFW, solo en |
| The-Omega-Directive-Gemma3-12B-v1.0 (base, ReadyArt) | ~12B | No disponible | Gemma | safetensors en HF | Modelo original sin cuantizar |
| The-Omega-Directive-Gemma3-12B-v1.0-i1-GGUF | ~12B | No disponible | Gemma | GGUF imatrix en HF | Cuantizaciones ponderadas del mismo base |
| Gemma 3 12B (oficial de Google) | ~12B | No disponible | Gemma | safetensors, GGUF | Modelo base alineado y multilingue |

No se dispone de datos de rendimiento comparado para incluir en la tabla; la comparativa se limita a disponibilidad, licencia y tamano.

## Limitaciones y advertencias

- Contenido explicito y NSFW: el modelo esta disenado para generar contenido sexual para adultos; no debe usarse en productos accesibles a menores ni en entornos laborales sin control.
- Etiqueta "dangerous" y modo "unaligned": el ajuste reduce los mecanismos de rechazo, por lo que puede generar contenido danino o inapropiado con mayor facilidad y presenta un riesgo de alucinacion y de adherencia a instrucciones maliciosas superior al del modelo base.
- Solo ingles declarado: el rendimiento en castellano u otros idiomas no esta garantizado y no deberia asumirse.
- Licencia Gemma: existen restricciones y obligaciones de uso (incluida la prohibicion de usos daninos y el cumplimiento de la politica de uso prohibido de Google); es necesario revisar la licencia antes de cualquier uso comercial.
- Sin benchmarks publicados: no hay mediciones objetivas de calidad, ni del impacto de cada cuantizacion en este ajuste concreto.
- Contexto no documentado: no hay confirmacion de la longitud de contexto efectiva del fine-tune, lo que limita su uso en tareas de contexto largo.
- Riesgo de alucinacion: como cualquier modelo de 12B, puede inventar hechos, especialmente en roleplay extenso y sin datos verificables.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/The-Omega-Directive-Gemma3-12B-v1.0-GGUF
- Modelo base (ReadyArt): https://huggingface.co/ReadyArt/The-Omega-Directive-Gemma3-12B-v1.0
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/The-Omega-Directive-Gemma3-12B-v1.0-i1-GGUF
- Pagina de descarga rapida del autor: https://hf.tst.eu/model#The-Omega-Directive-Gemma3-12B-v1.0-GGUF
- Peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
