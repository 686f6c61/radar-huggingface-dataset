# mradermacher/Dark-Craving-30B-v3.0-GGUF

## Resumen

Dark-Craving-30B-v3.0-GGUF es la version cuantizada en formato GGUF del modelo Dark-Craving-30B-v3.0, un modelo de lenguaje de aproximadamente 27.850 millones de parametros (etiquetado comercialmente como "30B") especializado en roleplay conversacional y contenido para adultos (ERP, NSFW). La cuantizacion la realiza mradermacher, un conocido publicador de versiones GGUF de modelos open source, a partir del modelo base de ReadyArt.

El modelo esta disenado para generacion de texto conversacional en ingles, con enfasis en interacciones de rol sin restricciones de alineamiento ("unaligned"). Su relevancia practica radica en que permite ejecutar localmente un modelo de casi 28.000 millones de parametros en hardware de consumo mediante cuantizaciones que van de 10,8 GB (Q2_K) a 29,7 GB (Q8_0), e incluye ficheros mmproj para un componente multimodal.

La ficha se basa exclusivamente en los metadatos del Hub y la model card del repositorio; no se dispone de informacion sobre arquitectura interna, datos de entrenamiento ni evaluaciones de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de tipo decoder-only segun la libreria `transformers`; detalles no publicados) |
| Parametros totales | 27.854.794.240 (~27,85 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q6_K, Q8_0; ficheros mmproj en Q8_0 y f16 |
| Idiomas soportados | ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas; el modelo base esta en formato Hugging Face/transformers) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base (tipo de atencion, numero de capas, dimensiones, uso de GQA o similar). La libreria declarada es `transformers` y el modelo se distribuye como cuantizaciones GGUF estaticas generadas por mradermacher con `convert_type: hf`, es decir, a partir de los pesos en formato Hugging Face del modelo ReadyArt/Dark-Craving-30B-v3.0.

Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF, DPO o fine-tuning supervisado. La model card se limita a listar etiquetas que describen la especializacion del modelo (roleplay, unaligned, ERP, contenido adulto, conversacional, instruct) y a documentar los ficheros cuantizados disponibles. La presencia de ficheros `mmproj` sugiere que el modelo base podria incluir un componente multimodal (proyeccion de vision), aunque no se detalla su funcionamiento.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a roleplay y personajes.
- Modo instruct: acepta instrucciones y mantiene dialogos multi-turno.
- Contenido para adultos y ERP sin las restricciones tipicas de los modelos alineados ("unaligned").
- Posible soporte multimodal mediante los ficheros mmproj (Q8_0 y f16), aunque la naturaleza exacta de la modalidad no esta documentada.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- Capacidades multilingues limitadas al ingles segun los metadatos.

## Casos de uso

- Roleplay conversacional local: el modelo puede mantener personajes y tramas en sesiones largas ejecutandose en una GPU de consumo con cuantizacion Q4_K_M (17,0 GB), sin depender de APIs externas ni de filtros de contenido.
- Escritura creativa para adultos: generacion de ficcion y narrativa explicita en ingles, aprovechando la especializacion declarada del modelo en contenido maduro.
- Desarrollo de aplicaciones de chat con personajes: integracion en backends compatibles con GGUF (llama.cpp, Ollama, servidores compatibles con la API de OpenAI) para productos de entretenimiento conversacional.
- Evaluacion de modelos "unaligned": investigacion sobre comportamiento de modelos sin alineamiento de seguridad y sus implicaciones para el despliegue responsable.
- Prototipado de asistentes de rol en juegos de texto: el modelo puede generar respuestas de personajes no jugadores (NPC) con personalidad consistente en un motor de juego local.
- Inferencia en entornos sin conexion: al distribuirse en GGUF, puede ejecutarse en estaciones de trabajo aisladas donde no se permite el acceso a servicios en la nube, con cuantizaciones desde 10,8 GB.
- Experimentacion con cuantizacion y calidad: la disponibilidad de nueve niveles de cuantizacion permite medir el compromiso entre tamano, latencia y calidad percibida en una tarea conversacional concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar cache KV ni overhead): Q2_K ~10,8 GB; Q3_K_S ~12,6 GB; Q3_K_M ~13,8 GB; Q3_K_L ~14,8 GB; Q4_K_S ~16,2 GB; Q4_K_M ~17,0 GB; Q5_K_S ~19,4 GB; Q6_K ~23,0 GB; Q8_0 ~29,7 GB. Los ficheros mmproj anaden 2,2 GB (Q8_0) o 3,9 GB (f16) si se usa el componente multimodal.
- GPU recomendadas: para Q4_K_M o superiores, GPU con 24 GB o mas (RTX 3090, RTX 4090, A5000, A6000); para Q8_0, A100 40 GB, H100 o dos GPU de 24 GB. Para cuantizaciones Q2_K-Q3_K, GPU de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) con margen limitado para el contexto.
- Cabe en GPU de consumo en cuantizaciones Q2_K a Q4_K_M; Q5_K_S y superiores requieren 24 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores GGUF compatibles con la API de OpenAI; el modelo base puede servirse con vLLM o TGI en formato Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo comparte categoria (roleplay NSFW sin alineamiento, ~28B parametros, licencia Apache 2.0, distribucion GGUF) con otros modelos de la misma familia de publicaciones de mradermacher y ReadyArt, pero no se han encontrado datos verificables para comparar parametros, contexto o calidad.

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta etiquetado como NSFW, explicito y "not-for-all-audiences"; no es adecuado para usuarios menores ni para productos con requisitos de moderacion de contenido.
- Modelo "unaligned": no incorpora salvaguardas de seguridad tipicas, por lo que puede generar contenido danino, ofensivo o inapropiado sin filtros; requiere moderacion adicional en cualquier despliegue publico.
- Sesgos conocidos: no disponibles en la documentacion, pero al ser un modelo sin alineamiento es esperable que reproduzca sesgos del corpus de entrenamiento.
- Riesgo de alucinacion: no evaluado; no hay benchmarks que permitan estimarlo.
- Idioma: solo ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto: no disponible, lo que impide planificar casos de uso que requieran ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad legal sobre el contenido generado recae en el desplegador.
- Cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad; la propia model card recomienda Q4_K_S/Q4_K_M como equilibrio rapido y Q6_K/Q8_0 para maxima calidad.
- Los ficheros mmproj indican un posible componente multimodal sin documentar; su uso en produccion no esta respaldado por informacion tecnica.
- El repositorio ocupa 197,5 GB en total; la descarga completa no es necesaria, pero conviene seleccionar una unica cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Dark-Craving-30B-v3.0-GGUF
- Modelo base: https://huggingface.co/ReadyArt/Dark-Craving-30B-v3.0
- Lista de descargas y vision general: https://hf.tst.eu/model#Dark-Craving-30B-v3.0-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa patrocinadora: https://www.nethype.de/
