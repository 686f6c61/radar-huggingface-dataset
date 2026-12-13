# mradermacher/Ta7ki-Tounsi-12B-i1-GGUF

## Resumen

Ta7ki-Tounsi-12B-i1-GGUF es la version cuantizada del modelo Ta7ki-Tounsi-12B, desarrollado originalmente por ESPRIT-Group y cuantizado por mradermacher. Se trata de un modelo de lenguaje conversacional de aproximadamente 11.900 millones de parametros (11,907.350.576 en safetensors) especializado en arabe tunecino (derja) y arabizi, con soporte adicional para arabe estandar, frances e ingles. El modelo parte de una base Gemma-4 y ha sido afinado con ORPO (Odds Ratio Preference Optimization) para alineamiento conversacional.

La relevancia de este modelo radica en su especializacion en un dialecto de bajos recursos como el arabe tunecino, un idioma que rara vez recibe atencion en modelos generalistas. Esta version i1-GGUF proporciona cuantizaciones con imatrix (importance matrix), que ofrecen mejor relacion calidad/tamano que las cuantizaciones estaticas tradicionales, facilitando el despliegue en hardware de consumo.

El repositorio incluye un amplio abanico de cuantizaciones que van desde IQ1_S (3,1 GB) hasta Q6_K (9,9 GB), lo que permite adaptar el modelo a distintos presupuestos de VRAM y RAM. La licencia es CC-BY-NC-SA-4.0, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma-4), afinado con ORPO |
| Parametros totales | 11.907.350.576 (~11,9 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (con imatrix) |
| Idiomas soportados | aeb (arabe tunecino), ar (arabe estandar), fr (frances), en (ingles) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base Ta7ki-Tounsi-12B emplea una arquitectura transformer derivada de Gemma-4, con aproximadamente 11,9 mil millones de parametros. El afinamiento se realizo mediante ORPO, una tecnica de alineamiento que combina la optimizacion de preferencias con el ajuste supervisado en una sola etapa, sin necesidad de un modelo de referencia separado. El modelo esta etiquetado como conversacional (chat) y especializado en arabe tunecino (derja) y arabizi (arabe escrito con caracteres latinos).

La model card del repositorio de cuantizacion no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni innovaciones tecnicas adicionales del modelo base. La cuantizacion i1 utiliza una importance matrix (imatrix) generada a partir del modelo original, lo que permite que las cuantizaciones de baja precision preserven mejor la calidad en comparacion con las cuantizaciones estaticas equivalentes. Los archivos mmproj (proyeccion multimodal), si existen, se encuentran en el repositorio de cuantizaciones estaticas, lo que sugiere que el modelo base podria tener capacidades de vision; sin embargo, esta informacion no se confirma en la model card proporcionada.

## Capacidades

- Generacion de texto conversacional en arabe tunecino (derja), arabizi, arabe estandar, frances e ingles.
- Razonamiento y respuesta multi-turno en un contexto de chat.
- Capacidad multilingue limitada a los cuatro idiomas declarados (aeb, ar, fr, en).
- Posible soporte de vision (el repositorio de cuantizaciones estaticas menciona archivos mmproj), aunque no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en arabe tunecino: el modelo puede gestionar conversaciones multi-turno con usuarios que escriben en derja o arabizi, un nicho que los modelos generalistas no cubren bien. Adecuado para empresas tunecinas o servicios dirigidos a la diaspora.
- Traduccion y localizacion: traduccion de contenido entre arabe tunecino, arabe estandar, frances e ingles, util para adaptar material editorial, legal o de marketing al dialecto local.
- Moderacion de contenido en redes sociales: clasificacion y respuesta a comentarios escritos en derja o arabizi, donde los modelos entrenados solo en arabe estandar fallan con frecuencia.
- Asistentes conversacionales para educacion: tutoria en dialecto tunecino para estudiantes que aprenden mejor en su lengua materna, con capacidad de cambiar a frances o ingles segun el contexto.
- Generacion de contenido para medios locales: redaccion de articulos, publicaciones y guiones en arabe tunecino con un tono natural, gracias al afinamiento ORPO orientado a chat.
- Investigacion en PLN de dialectos: uso como modelo de referencia para estudiar el rendimiento de tecnicas de alineamiento (ORPO) en lenguas de bajos recursos, o como base para experimentos de evaluacion en aeb.
- Despliegue en entornos con recursos limitados: las cuantizaciones i1 de 4-8 GB permiten ejecutar el modelo en GPUs de consumo o incluso en CPU con llama.cpp, facilitando prototipos y demos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion):
  - IQ1_S (3,1 GB): ~4 GB de VRAM/RAM.
  - IQ2_M (4,5 GB): ~5,5 GB.
  - IQ3_M (5,8 GB): ~7 GB.
  - Q4_K_M (7,5 GB): ~8,5-9 GB.
  - Q5_K_M (8,6 GB): ~10 GB.
  - Q6_K (9,9 GB): ~11-12 GB.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M; RTX 4070/4080 para Q5/Q6; A100 o H100 para despliegues de alta concurrencia con el modelo sin cuantizar.
- Cabe en GPU de consumo: si, desde una RTX 3060 12 GB (Q4_K_M) hasta una RTX 4090 24 GB (Q6_K con margen para contexto).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF (endpoints_compatible segun los tags). vLLM y TGI no soportan GGUF de forma nativa; para esos motores habria que usar el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Ta7ki-Tounsi-12B-i1-GGUF | ~11,9 B | no disponible | aeb, ar, fr, en | CC-BY-NC-SA-4.0 | GGUF |
| Modelos arabes generalistas (p. ej. Jais, AceGPT) | variable (7-13 B) | no disponible | ar, en (principalmente) | variable | safetensors, GGUF |
| Gemma-4 base | ~12 B (aproximado) | no disponible | multilingue | Gemma license | safetensors, GGUF |

La comparativa detallada con alternativas concretas no esta disponible en la informacion proporcionada. La principal diferencia de Ta7ki-Tounsi-12B frente a modelos arabes generalistas es su especializacion en el dialecto tunecino (derja) y arabizi, un nicho que la mayoria de modelos no cubre. Frente al Gemma-4 base, el afinamiento ORPO y la especializacion linguistica deberian mejorar el rendimiento conversacional en aeb, aunque no se han publicado benchmarks que lo confirmen.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial sin autorizacion expresa; cualquier obra derivada debe compartirse bajo la misma licencia.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar informacion falsa o inventada, especialmente en temas especializados o en dialectos con pocos datos de entrenamiento.
- Sesgos conocidos: no documentados en la informacion disponible; es previsible que herede sesgos del corpus de entrenamiento y del modelo base Gemma-4.
- Limitaciones de contexto: la longitud de contexto no se especifica; no se debe asumir una ventana grande sin verificacion.
- Limitaciones de idioma: el soporte se limita a aeb, ar, fr y en; el rendimiento en otros dialectos arabes o en arabizi fuera del tunecino no esta garantizado.
- Cuantizaciones de muy baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- La model card de la cuantizacion no documenta el proceso de entrenamiento, los datos ni los benchmarks; para produccion conviene consultar la model card del modelo base (ESPRIT-Group/Ta7ki-Tounsi-12B).
- Posible capacidad de vision no confirmada: si se requiere vision, verificar los archivos mmproj en el repositorio estatico antes de desplegar.

## Enlaces

- Repositorio Hugging Face (cuantizacion i1-GGUF): https://huggingface.co/mradermacher/Ta7ki-Tounsi-12B-i1-GGUF
- Modelo base: https://huggingface.co/ESPRIT-Group/Ta7ki-Tounsi-12B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Ta7ki-Tounsi-12B-GGUF
- Pagina de descripcion del autor: https://hf.tst.eu/model#Ta7ki-Tounsi-12B-i1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de README de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
