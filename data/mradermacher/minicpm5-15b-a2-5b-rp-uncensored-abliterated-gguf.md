# mradermacher/MiniCPM5-15B-A2.5B-RP-Uncensored-Abliterated-GGUF

## Resumen

MiniCPM5-15B-A2.5B-RP-Uncensored-Abliterated-GGUF es la version cuantizada en formato GGUF de un modelo derivado de la familia MiniCPM5, publicado por primera vez por el usuario master-is-six y convertido a GGUF por mradermacher. El modelo base tiene 15.002.556.640 parametros totales (unos 15.000 millones), arquitectura Mixture of Experts (MoE) con aproximadamente 2.500 millones de parametros activos segun indica su nombre, y esta especializado en roleplay, escritura creativa y conversacion bilingue en ingles y chino. Su particularidad es haber sido sometido a tecnicas de abliteration, es decir, a la eliminacion de la direccion de rechazo en el espacio de activaciones para anular la censura del modelo original.

La relevancia de esta publicacion reside en el formato de distribucion: mradermacher ofrece cuantizaciones estaticas en GGUF con rangos desde Q2_K (5,7 GB) hasta Q8_0 (16,1 GB), lo que permite ejecutar un modelo MoE de 15.000 millones de parametros en hardware de consumo, desde tarjetas con 8 GB de VRAM hasta workstations con 16-24 GB. Esto reduce drasticamente la barrera de entrada para desplegar modelos de conversacion con un numero reducido de parametros activos y buena velocidad de generacion.

Pertenece a la categoria de modelos abliterados orientados a roleplay, un nicho muy activo en las comunidades de generacion de literatura y simulacion de personajes donde se busca eliminar los rechazos automatizados. Su licencia apache-2.0 resulta permisiva, aunque conviene revisar la licencia del modelo base por si impone condiciones adicionales. El repositorio tiene un tamano de 83,6 GB por contener todas las variantes de cuantizacion y cuenta con 0 descargas y 1 like en el momento de la consulta, lo que es coherente con una publicacion muy reciente (creada y actualizada el mismo dia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun etiquetas del modelo |
| Parametros totales | 15.002.556.640 (aproximadamente 15.000 millones) |
| Parametros activos | Aproximadamente 2.500 millones, segun la denominacion A2.5B |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors disponible en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts, tal y como indican las etiquetas hub y la model card. El nombre sugiere 15.000 millones de parametros totales con aproximadamente 2.500 millones activos por token, lo que reduciria significativamente el coste computacional de la inferencia respecto a un modelo denso del mismo tamano. La model card del repositorio GGUF no aporta detalles sobre el numero de expertos, la dimension del estado oculto, el mecanismo de atencion o la longitud de contexto entrenada.

La informacion sobre el entrenamiento es practicamente inexistente en la model card disponible. Se sabe que el modelo base fue entrenado por master-is-six y que la variante actual incorpora tecnicas de abliteration, un procedimiento que identifica y elimina una direccion en el espacio residual o de atencion asociada a los comportamientos de rechazo. Ademas, se ha etiquetado como uncensored y roleplay, lo que sugiere un ajuste fino adicional orientado a dialogos de personaje. No hay datos publicados sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineamiento, ni sobre el uso de decodificacion especulativa o atencion lineal.

mradermacher solo realiza la cuantizacion estatica del modelo base a GGUF, sin entrenamiento adicional, y aclara que de momento no ofrece cuantizaciones ponderadas (imatrix). Las cuantizaciones GGUF estan disponibles en todos los tamanos tipicos del ecosistema llama.cpp y TheBloke.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a roleplay y desarrollo de personajes.
- Escritura creativa: ficcion, narrativa colaborativa, guiones y dialogos.
- Capacidad multilingue limitada al ingles y al chino.
- Comportamiento sin filtros de rechazo (uncensored y abliterated), lo que permite mantener conversaciones sobre temas que otros modelos rechazan por defecto.
- Adecuado para funcionar como modelo de chat en inferencia local con llama.cpp.
- Capacidades de tool calling, function calling, agentes, vision o audio no disponibles en la informacion proporcionada.
- No hay menciones a un modo de razonamiento explicito ni a etiquetas think en la model card.

## Casos de uso

- Simulacion de personajes en aplicaciones de rol conversacional: el modelo esta afinado para mantener coherencia de personaje y narrativa en conversaciones largas en ingles o chino, con un coste de inferencia reducido gracias a sus aproximadamente 2.500 millones de parametros activos.
- Escritura creativa asistida: escritura de relatos, guiones o dialogos en los que el autor quiere evitar los rechazos y autocensuras que introducen los modelos alineados por defecto.
- Chat local privado en hardware de consumo: las cuantizaciones Q4_K_S y Q4_K_M (8,7-9,2 GB) permiten desplegar el modelo en una GPU de 12 GB o incluso en 16 GB con margen para el contexto.
- Prototipado rapido de chatbots sin filtros: util para equipos que quieren medir el comportamiento del modelo antes de aplicar capas de moderacion propias.
- Investigacion sobre abliteration y seguridad de modelos: el modelo sirve como caso de estudio de como el proceso de abliteration afecta a la utilidad, la coherencia y la tendencia a generar contenido problematico.
- Simulacion de conversaciones de entrenamiento para generacion de datasets sinteticos, aprovechando sus cuantizaciones pequenas para generar miles de turnos en paralelo.
- Generacion de dialogos para videojuegos o narrativa interactiva con personajes que deben hablar sin autocensura impuesta, siempre que se anada moderacion propia a nivel de producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K approximately 5,7 GB; Q3_K_S approximately 6,7 GB; Q3_K_M approximately 7,3 GB; Q3_K_L approximately 7,9 GB; Q4_K_S approximately 8,7 GB; Q4_K_M approximately 9,2 GB; Q6_K approximately 12,4 GB; Q8_0 approximately 16,1 GB. A estos tamanos hay que anadir el espacio para la cache KV segun la longitud de contexto efectiva.
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 o contextos muy largos; RTX 4080 / 4070 Ti (12-16 GB) para Q4_K_M con contexto medio; RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB para Q3_K_M o Q4_K_S con contextos moderados.
- Cabe en GPU de consumo: si, la cuantizacion Q4_K_S (8,7 GB) cabe en tarjetas de 10-12 GB de VRAM, y Q2_K (5,7 GB) incluso en GPUs de 8 GB si se acepta la perdida de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF; tambien vLLM si se dispone de los safetensors del modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un MoE con aproximadamente 2.500 millones de parametros activos se espera un throughput mayor que un denso equivalente de 15B, pero no hay cifras publicadas en la ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-RP-Uncensored-Abliterated-GGUF | 15B | aprox. 2.5B | no disponible | Apache 2.0 | Hugging Face, GGUF |
| Modelo base master-is-six equivalente | 15B | aprox. 2.5B | no disponible | Apache 2.0 | Hugging Face, safetensors |
| Modelos MoE pequenos de la familia MiniCPM | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se ha limitado al modelo base y a su version cuantizada, ya que no se han encontrado en la informacion proporcionada datos verificables de otros modelos abliterados de la misma familia y tamano. Cualquier comparacion numerica adicional deberia basarse en evaluaciones propias, ya que no hay benchmarks publicados.

## Limitaciones y advertencias

- El proceso de abliteration puede degradar la coherencia general, aumentar la repeticion y perjudicar la adherencia a instrucciones en comparacion con el modelo original alineado.
- Riesgo elevado de generar contenido ofensivo, sexual explicito, violento o ilegal por diseno del propio modelo (uncensored y abliterated). Es responsabilidad del usuario aplicar moderacion en productos publicos.
- La alucinacion no esta mitigada por la alineacion por defecto, por lo que el modelo puede inventar hechos con mayor facilidad en dominios factuales.
- Soporte multilingue limitado a ingles y chino segun la model card; el rendimiento en castellano u otros idiomas es desconocido y probablemente pobre.
- La licencia Apache 2.0 es permisiva, pero conviene verificar que el modelo base no anada restricciones adicionales ni condiciones de uso derivadas del data set de entrenamiento.
- No se han publicado cuantizaciones ponderadas o imatrix en el momento de la consulta; las cuantizaciones de baja precision pueden sufrir mayor degradacion de calidad que en modelos densos.
- La model card no documenta el contexto maximo ni la ventana efectiva, lo que dificulta planificar despliegues con secuencias largas.
- No hay benchmarks ni evaluaciones comparativas publicadas, lo que impide afirmar su calidad frente a otros modelos de roleplay.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-RP-Uncensored-Abliterated-GGUF
- Modelo base: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-RP-Uncensored-Abliterated
- Ficha resumen de cuantizaciones: https://hf.tst.eu/model#MiniCPM5-15B-A2.5B-RP-Uncensored-Abliterated-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
