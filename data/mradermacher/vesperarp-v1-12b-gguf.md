# mradermacher/VesperaRP-V1-12B-GGUF

## Resumen

VesperaRP-V1-12B es un modelo de lenguaje de 11.900 millones de parametros orientado a roleplay, narrativa y escritura creativa, desarrollado por Exo AI. Esta ficha cubre concretamente la version cuantizada en formato GGUF publicada por mradermacher, que facilita su ejecucion en hardware de consumo mediante llama.cpp y derivados. El modelo parte de una base Gemma 4 (etiqueta gemma4_unified en la model card) y ha sido sometido a un proceso de abliteration, lo que elimina total o parcialmente los mecanismos de rechazo del modelo original.

La propuesta de valor del modelo es doble: por un lado, un ajuste fino intensivo sobre un conjunto amplio de datasets de roleplay, narrativa y dialogo multijugador (Sonnet3.5-Charcard-Roleplay, LimaRP-augmented, Stheno-Data-Filtered, entre otros); por otro, un modo de pensamiento dual que permite alternar entre respuestas directas y razonamiento explicito. Ademas, incorpora capacidades multilingues con especial atencion al indonesio y al ingles, e incluye un modulo multimodal (mmproj) que anade vision al conjunto.

La relevancia actual del modelo radica en su combinacion de tamano contenido (12B), licencia Apache 2.0 y un ecosistema de cuantizaciones que va desde Q2_K (4,9 GB) hasta Q8_0 (12,8 GB), lo que lo hace desplegable en GPUs de consumo de gama alta. No obstante, conviene senalar que el repositorio no incluye resultados de benchmarks ni una model card detallada del autor original, por lo que muchas especificaciones tecnicas deben tratarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4, segun etiquetas de la model card) |
| Parametros totales | 11.907.350.576 (11,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS (variante i1), mmproj f16 y Q8_0 |
| Idiomas soportados | Ingles, indonesio, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors bf16 en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 11,9B parametros de la familia Gemma 4, segun las etiquetas gemma4 y gemma4_unified presentes en la model card. Sobre esa base, Exo AI aplico un ajuste fino supervisado (SFT) combinando al menos doce datasets orientados a roleplay, narrativa y dialogo: Gryphe/Sonnet3.5-Charcard-Roleplay, anthracite-org/Stheno-Data-Filtered, anthracite-org/kalo-opus-instruct-22k-no-refusal, Dxniz/Novelist-CoT, taozi555/novel-rp, grimulkan/LimaRP-augmented, agentlans/multi-character-dialogue, Disya/R1-RP-filtered-sharegpt, N8Programs/unslop-good, xyraori/indonesia-roleplay-nsfw, CohereLabs/tiny-aya-l2-thinker-multilingual-reasoning y mlabonne/FineTome-100k. La combinacion sugiere un esfuerzo por cubrir tanto estilo narrativo como formato conversacional y razonamiento encadenado (los datasets con sufijo CoT apuntan a cadenas de pensamiento).

La model card etiqueta el modelo como abliterated y uncensored, lo que implica que se han modificado los pesos para reducir la tendencia al rechazo de peticiones. Tambien se declara un modo dual de pensamiento (dual-mode-thinking), aunque no se detalla el mecanismo concreto ni el volumen de tokens de entrenamiento. El repositorio de mradermacher anade un modulo multimodal (mmproj en f16 y Q8_0) que permite procesar imagenes junto al texto, presumiblemente heredado de la base Gemma 4. No se especifica si hubo RLHF, DPO ni datos sobre la composicion exacta del dataset en terminos de tokens.

## Capacidades

- Generacion de texto narrativo y creativo: roleplay multi-turno, ficcion, dialogos de personaje y descripciones de escena.
- Modo de pensamiento dual: alternancia entre respuesta directa y razonamiento explicito (etiquetas think), segun la etiqueta dual-mode-thinking.
- Capacidades multimodales: el modulo mmproj anade entrada de imagenes (vision) al pipeline de texto.
- Multilingue: ingles e indonesio como idiomas principales, con soporte declarado multilingue.
- Conversacion multi-personaje: entrenado con datasets de dialogo multi-character.
- Escritura asistida: continuacion de texto, reescritura y generacion de ficcion larga.
- Sin censura declarada: el proceso de abliteration reduce los rechazos en contenido sensible.
- No se documenta soporte explicito de tool calling ni de function calling.
- No se documenta soporte de agentes multi-paso ni de razonamiento matematico especializado.

## Casos de uso

- Roleplay conversacional de larga duracion: el modelo esta ajustado especificamente sobre datasets de roleplay con charcards, por lo que mantiene personajes coherentes en conversaciones multi-turno. Se usaria con plantillas de chat que incluyan la ficha de personaje en el system prompt.
- Escritura de ficcion asistida: generacion de escenas, dialogos y continuaciones narrativas con estilo consistente, aprovechando el ajuste sobre LimaRP-augmented y novel-rp.
- Creacion de personajes para videojuegos o narrativa interactiva: el entrenamiento con multi-character-dialogue permite generar respuestas distintas para varios personajes en una misma escena.
- Generacion de contenido creativo sin restricciones: el proceso de abliteration lo hace adecuado para proyectos de ficcion adulta o temas sensibles donde otros modelos rechazan la peticion, siempre con las salvaguardas legales y eticas del despliegue.
- Asistente de escritura bilingue ingles-indonesio: util para autores o comunidades que trabajan en ambos idiomas, con capacidad declarada multilingue.
- Analisis de imagenes con contexto narrativo: gracias al modulo mmproj, se puede describir una imagen y pedir al modelo que genere una escena o un dialogo a partir de ella.
- Prototipado local en hardware de consumo: las cuantizaciones Q4_K_M (7,5 GB) permiten ejecutar el modelo en una RTX 4090 o incluso en GPUs de 8-12 GB con cuantizaciones menores, ideal para experimentacion sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~4,9 GB
  - Q3_K_M: ~6,2 GB
  - Q4_K_S: ~7,1 GB
  - Q4_K_M: ~7,5 GB
  - Q5_K_M: ~8,6 GB
  - Q6_K: ~9,9 GB
  - Q8_0: ~12,8 GB
  - Modulo mmproj (vision): +0,2-0,3 GB
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 con contexto amplio; RTX 4080/4070 Ti (16 GB) para Q6_K o Q8_0 con contexto moderado; RTX 4060 Ti 16 GB o RTX 3080 12 GB para Q4_K_M.
- Cabe en GPU de consumo: si, desde Q2_K en GPUs de 6-8 GB (con contexto reducido) hasta Q8_0 en GPUs de 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI (no verificado para esta arquitectura).
- Latencia y throughput: no disponibles. Como referencia orientativa para un 12B en Q4_K_M sobre RTX 4090, se esperan decenas de tokens por segundo, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| VesperaRP-V1-12B | 11,9B | no disponible | Apache 2.0 | Roleplay, narrativa, sin censura, vision | GGUF y safetensors |
| Mistral-Nemo-Instruct-2407 | 12B | 128K | Apache 2.0 | Instrucciones generales | GGUF, safetensors |
| Gemma 2 9B Instruct | 9B | 8K | Gemma Terms | Instrucciones generales | GGUF, safetensors |
| Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community | Instrucciones generales | GGUF, safetensors |

La comparativa es orientativa: VesperaRP se diferencia por su especializacion en roleplay y su condicion de abliterated, mientras que los alternativas son modelos de instrucciones generales con contextos documentados y ecosistemas mas maduros. No hay datos de rendimiento comparativo disponibles para VesperaRP.

## Limitaciones y advertencias

- Ausencia de benchmarks: no hay evaluaciones publicadas de MMLU, HumanEval, GSM8K ni de calidad de roleplay, lo que impide validar objetivamente su rendimiento frente a alternativas.
- Riesgo de alucinacion: como todo modelo generativo de 12B, puede inventar hechos, nombres o detalles narrativos; en roleplay esto es aceptable, pero en usos factuales es un riesgo alto.
- Contenido sin censura: el proceso de abliteration elimina salvaguardas, por lo que el modelo puede generar contenido sensible, ofensivo o inapropiado. Requiere moderacion externa en produccion.
- Sesgos: los datasets de roleplay y ficcion pueden arrastrar sesgos de genero, culturales y de representacion; no se documenta ninguna mitigacion.
- Contexto no documentado: se desconoce la ventana de contexto real, lo que complica el diseno de aplicaciones con conversaciones largas.
- Idiomas: el soporte fuerte es ingles e indonesio; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 puede arrastrar terminos adicionales de Google que conviene revisar antes de desplegar en produccion.
- Madurez: el repositorio tiene 0 descargas y 2 likes en el momento de la consulta, y la model card del autor original no esta incluida; se trata de un modelo muy reciente y poco validado por la comunidad.
- Formato GGUF: las cuantizaciones de baja calidad (Q2_K, Q3_K_M) degradan notablemente la coherencia narrativa; se recomienda Q4_K_M o superior para roleplay.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/VesperaRP-V1-12B-GGUF
- Modelo base: https://huggingface.co/ExoAI0/VesperaRP-V1-12B
- Cuantizaciones i1 (weighted/imatrix): https://huggingface.co/mradermacher/VesperaRP-V1-12B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#VesperaRP-V1-12B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
