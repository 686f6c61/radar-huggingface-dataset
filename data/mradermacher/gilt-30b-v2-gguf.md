# mradermacher/Gilt-30B-v2-GGUF

## Resumen

Gilt-30B-v2-GGUF es la version cuantizada en formato GGUF del modelo Gilt-30B-v2, desarrollado por el usuario meepen y cuantizado por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 27,85 mil millones de parametros orientado a generacion creativa, roleplay y prosa, afinado mediante DPO (Direct Preference Optimization) y con tecnicas de "abliteration" que eliminan las capas de rechazo del modelo base, dando lugar a una variante sin censura (uncensored/decensored).

El modelo esta disenado para conversacion y escritura creativa en seis idiomas (ingles, frances, italiano, japones, coreano y ruso) y se distribuye bajo licencia Apache 2.0. Su relevancia practica radica en que ofrece una version GGUF lista para ejecucion local con llama.cpp y herramientas compatibles, con un rango amplio de cuantizaciones desde Q2_K (10,8 GB) hasta Q8_0 (29,7 GB), lo que permite desplegarlo en hardware de consumo con las cuantizaciones mas bajas.

La informacion disponible no incluye detalles sobre la arquitectura interna, la longitud de contexto ni los datos de entrenamiento del modelo base, por lo que esos apartados se documentan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, inferido por el formato y la libreria transformers) |
| Parametros totales | 27.854.794.240 (~27,85 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, fr, it, ja, ko, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato Hugging Face (transformers) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base mas alla de que se distribuye en formato transformers y que el modelo cuantizado emplea el formato GGUF. El tamano de pesos completos registrado en los metadatos del Hub es de 27.854.794.240 parametros, lo que corresponde a un modelo denso de aproximadamente 27,85 mil millones de parametros.

Segun las etiquetas de la model card, el modelo ha sido afinado mediante DPO (Direct Preference Optimization) y sometido a "abliteration", una tecnica que modifica los pesos para eliminar el comportamiento de rechazo, resultando en una variante "uncensored" y "decensored". Tambien aparecen las etiquetas "muse-glimmer" y "gleam", que sugieren un linaje o metodologia de entrenamiento especifica, aunque no se proporcionan detalles tecnicos sobre ellas. No se indica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron otras tecnicas como RLHF.

## Capacidades

- Generacion de texto creativo: prosa, narrativa y escritura creativa, segun las etiquetas roleplay, creative-writing y prose.
- Roleplay conversacional: disenado para mantener personajes y conversaciones multi-turno.
- Capacidades multilingues en ingles, frances, italiano, japones, coreano y ruso.
- Modo conversacional (tag conversational) y compatibilidad con endpoints.
- Soporte multimodal aparente: el repositorio incluye ficheros mmproj (multi-modal supplement), lo que sugiere capacidad de procesamiento de imagenes, aunque no se detalla su alcance.
- Compatibilidad con vLLM (etiqueta vllm) y con llama.cpp mediante GGUF.
- Comportamiento sin censura (abliterated/uncensored): el modelo no aplica los filtros de rechazo habituales del modelo base.

## Casos de uso

- Escritura creativa y narrativa: el modelo puede generar relatos, dialogos y prosa extensa gracias a su afinado especifico en creative-writing y prose, siendo adecuado para autores que necesitan borradores o continuaciones de texto.
- Roleplay y simulacion de personajes: su entrenamiento en roleplay y su comportamiento sin censura lo hacen util para chatbots de personajes y experiencias interactivas de ficcion.
- Generacion de contenido multilingue: al soportar seis idiomas, puede emplearse para localizacion de textos creativos o generacion de contenido en frances, italiano, japones, coreano y ruso.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_S (16,2 GB) y Q4_K_M (17,0 GB) permiten ejecutar el modelo en GPU de consumo con 24 GB de VRAM, como una RTX 4090, mediante llama.cpp u Ollama.
- Servicio de inferencia con vLLM: la etiqueta vllm y la compatibilidad con endpoints permiten desplegarlo como API en servidores con GPU de datacenter para aplicaciones conversacionales.
- Experimentacion en investigacion sobre alineacion y censura: al ser una variante abliterated, es util para estudiar el efecto de la eliminacion de capas de rechazo en el comportamiento del modelo.
- Generacion de dialogos para videojuegos y ficcion interactiva: su orientacion a roleplay y conversacion multi-turno encaja en motores de dialogo para NPC o narrativa ramificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (pesos mas overhead de contexto, aproximadamente 1-2 GB adicionales):
  - Q2_K (10,8 GB): ~12-13 GB de VRAM.
  - Q3_K_M (13,8 GB): ~15-16 GB de VRAM.
  - IQ4_XS (15,4 GB): ~17 GB de VRAM.
  - Q4_K_S (16,2 GB) / Q4_K_M (17,0 GB): ~18-19 GB de VRAM.
  - Q5_K_M (19,9 GB): ~21-22 GB de VRAM.
  - Q6_K (23,0 GB): ~24-25 GB de VRAM.
  - Q8_0 (29,7 GB): ~31-32 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para cuantizaciones altas; RTX 4090 (24 GB) para Q4_K_M y Q5_K_M con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizaciones Q4 y Q5; en GPUs de 16 GB solo con Q2_K/Q3_K y contexto reducido; en GPUs de 12 GB no cabe en VRAM completa y requeriria offload a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y vLLM (para el modelo base o conversiones compatibles). Los ficheros mmproj permiten uso multimodal en llama.cpp.
- Latencia y throughput: no disponibles. Se puede esperar un rendimiento tipico de modelos densos de ~28 B en GGUF, pero no hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gilt-30B-v2-GGUF | ~27,85 B | no disponible | Apache 2.0 | GGUF | Orientado a roleplay/prosa, abliterated, 6 idiomas |
| Modelo base Gilt-30B-v2 (meepen) | ~27,85 B | no disponible | Apache 2.0 | transformers | Version sin cuantizar del mismo modelo |
| Alternativas de ~30 B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente en la busqueda para establecer una comparativa cuantitativa con modelos concretos de la misma categoria; los datos de rendimiento y contexto de las alternativas no estan disponibles.

## Limitaciones y advertencias

- Al ser una variante abliterated/uncensored, el modelo puede generar contenido sensible, ofensivo o inapropiado sin aplicar filtros de rechazo; no es adecuado para aplicaciones orientadas al publico sin moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; al estar orientado a ficcion y prosa, la precision factual puede ser limitada.
- Longitud de contexto no disponible: no se puede garantizar el rendimiento en conversaciones o documentos largos.
- Cobertura idiomatica limitada a seis idiomas; el espanol no figura entre los idiomas declarados, por lo que su rendimiento en castellano no esta garantizado.
- Licencia Apache 2.0: permite uso comercial, pero el comportamiento sin censura traslada al usuario la responsabilidad legal y etica del contenido generado.
- El modelo base no incluye documentacion tecnica detallada (arquitectura, datos de entrenamiento, evaluaciones), lo que dificulta auditar su comportamiento en produccion.
- Los ficheros mmproj sugieren capacidades multimodales, pero no hay documentacion sobre su alcance ni calidad; deben validarse antes de usarlos en produccion.
- Las cuantizaciones Q2_K y Q3_K reducen notablemente la calidad; para produccion se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Gilt-30B-v2-GGUF
- Modelo base: https://huggingface.co/meepen/Gilt-30B-v2
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Gilt-30B-v2-i1-GGUF
- Pagina de descripcion del modelo: https://hf.tst.eu/model#Gilt-30B-v2-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
