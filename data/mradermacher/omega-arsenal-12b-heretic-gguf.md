# mradermacher/Omega-Arsenal-12B-heretic-GGUF

## Resumen

Omega-Arsenal-12B-heretic-GGUF es la version cuantizada en formato GGUF del modelo sh0ck0r/Omega-Arsenal-12B-heretic, un modelo de lenguaje de aproximadamente 11.900 millones de parametros afinado para roleplay conversacional y narrativa adulta. La cuantizacion la ha realizado mradermacher, un prolifico publicador de versiones GGUF de modelos open source, y esta pensada para su uso con llama.cpp y runtimes compatibles. El modelo base parte de una arquitectura transformer densa (no se especifica la familia exacta) y ha sido sometido a un proceso de "abliteration" o "decensoring" que elimina los rechazos aprendidos durante el alineamiento.

La relevancia de esta ficha es practica: se trata de un modelo "heretic" o "unaligned" que prioriza la libertad creativa sobre los filtros de seguridad, orientado a escritura de ficcion, roleplay erotico y narrativa de terror o violencia. La cuantizacion GGUF permite ejecutarlo en hardware de consumo, algo imposible con los pesos originales en safetensors.

El repositorio incluye 12 cuantizaciones estaticas (de Q2_K a Q8_0) mas dos suplementos multimodales (mmproj), lo que sugiere que el modelo base podria tener capacidad de vision, aunque la model card no lo confirma explicitamente. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia no especificada) |
| Parametros totales | 11.907.350.576 (11,9 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-f16, mmproj-Q8_0 |
| Idiomas soportados | en (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (pesos originales en safetensors) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo transformer de aproximadamente 11,9 mil millones de parametros. El nombre del modelo base (Omega-Arsenal-12B) sugiere una base de 12B, y los tags indican que ha sido sometido a tecnicas de abliteration o decensoring, que consisten en identificar y neutralizar las direcciones de activacion asociadas a comportamientos de rechazo en modelos alineados con RLHF. No se especifica el dataset de entrenamiento, el numero de tokens, ni si hubo fases de SFT, DPO o RLHF adicionales tras el decensoring.

La presencia de ficheros mmproj en la cuantizacion indica que el modelo base probablemente incorpora un proyector multimodal (vision), aunque la model card no lo documenta. No hay informacion sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno orientada a roleplay e instrucciones.
- Escritura de ficcion adulta y erotica (ERP) sin filtros de contenido.
- Narrativa de terror y violencia explicita.
- Modo instruct/conversacional.
- Posible soporte multimodal (vision) por la presencia de ficheros mmproj, aunque no confirmado en la documentacion.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes o razonamiento multi-paso.
- No se documenta modo thinking.

## Casos de uso

- Roleplay conversacional adulto: el modelo esta afinado especificamente para mantener personajes y narrativas eroticas multi-turno, con el decensoring eliminando rechazos que interrumpirian la ficcion.
- Escritura creativa de ficcion explicita: util para autores que necesitan generar borradores de narrativa adulta o de terror sin las interrupciones de seguridad de modelos alineados.
- Generacion de guiones para videojuegos narrativos para adultos: puede producir dialogos ramificados y descripciones de escenas con violencia o contenido sexual segun el guion.
- Prototipado de personajes conversacionales: gracias a las cuantizaciones ligeras (Q4_K_S, 7,1 GB), se puede desplegar en local para iterar rapidamente sobre personalidades y estilos.
- Investigacion sobre alineamiento y abliteration: util como caso de estudio de como el decensoring afecta al comportamiento del modelo en comparacion con la version alineada.
- Generacion de contenido para comunidades de ficcion interactiva: el modelo puede alimentar bots de rol en Discord o foros, ejecutandose en hardware de consumo mediante llama.cpp.
- Experimentacion con narrativa de horror y violencia: para proyectos de ficcion que requieren descripciones crudas sin filtros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~5 GB, Q4_K_M ~7,5 GB, Q6_K ~10 GB, Q8_0 ~13 GB (mas overhead de contexto).
- Cabe en GPU de consumo: RTX 3060 12 GB (Q4_K_M, Q6_K), RTX 4070/4080 (hasta Q8_0), RTX 4090 con margen amplio.
- GPU profesionales recomendadas para mayor contexto o precision: A100, H100, L40S.
- Despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF experimental).
- Los ficheros mmproj permiten carga multimodal en llama.cpp si el modelo base lo soporta.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Omega-Arsenal-12B-heretic-GGUF | 11,9 B | no disponible | apache-2.0 | Roleplay adulto, decensored |
| Modelos "uncensored" de 12-13B (p. ej. variantes de Mistral/Llama abliterated) | ~12-13 B | variable | variable | Roleplay y ficcion sin filtros |
| Modelos alineados de 12B (p. ej. Mistral NeMo 12B) | 12 B | 128K | Apache 2.0 | Uso general con seguridad |

No se dispone de datos de rendimiento comparativo para establecer una comparacion cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Contenido explicito: el modelo genera material NSFW, violento y sexual sin filtros; no es apto para menores ni para entornos profesionales sin control.
- Riesgo de alucinacion: al no estar alineado, puede producir afirmaciones falsas con alta confianza y sin advertencias.
- El decensoring puede degradar capacidades de instruccion general y coherencia en tareas no narrativas.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta verificado.
- Contexto: no se documenta la ventana de contexto, lo que limita la planificacion de despliegues con documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede violar politicas de plataformas o legislacion sobre material explicito.
- La model card no documenta sesgos especificos; por el tipo de entrenamiento, es probable que herede sesgos de su modelo base.
- No hay benchmarks publicados que permitan evaluar su calidad objetiva frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Omega-Arsenal-12B-heretic-GGUF
- Modelo base: https://huggingface.co/sh0ck0r/Omega-Arsenal-12B-heretic
- Cuantizaciones weighted/imatrix: https://huggingface.co/mradermacher/Omega-Arsenal-12B-heretic-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Omega-Arsenal-12B-heretic-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
