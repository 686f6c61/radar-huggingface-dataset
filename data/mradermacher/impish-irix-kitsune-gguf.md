# mradermacher/Impish-Irix-Kitsune-GGUF

## Resumen

Impish-Irix-Kitsune es un modelo de lenguaje de aproximadamente 12.250 millones de parametros, fruto de un merge de modelos (mergekit) orientado a roleplay y generacion creativa, desarrollado originalmente por el usuario MrRikyz. La version aqui descrita es la cuantizacion GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo esta etiquetado como NSFW y no apto para todas las audiencias, y su idioma declarado es unicamente el ingles.

La relevancia de esta ficha reside en que se trata de un modelo de rol conversacional de tamano medio (12B) con licencia Apache 2.0, lo que facilita su uso comercial y su despliegue local. Al estar disponible en multiples cuantizaciones (desde Q2_K de 4,9 GB hasta Q8_0 de 13,1 GB), cubre un rango amplio de presupuestos de VRAM y RAM. No obstante, la informacion publicada sobre arquitectura interna, datos de entrenamiento y benchmarks es practicamente nula, por lo que muchas especificaciones deben marcarse como no disponibles.

El repositorio tiene 157 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy limitada. El modelo base es MrRikyz/Impish-Irix-Kitsune y esta pensado para conversacion multi-turno con estilo de personaje, no para tareas de razonamiento tecnico o codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de un merge con mergekit; detalles no disponibles) |
| Parametros totales | 12.247.782.400 (12,25 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna mas alla de indicar que el modelo base se genero con mergekit, una herramienta de fusion de pesos que combina varios modelos preentrenados o afinados. El resultado es un transformer de 12,25 mil millones de parametros, pero se desconoce la configuracion exacta de capas, dimensiones ocultas, cabezas de atencion y funcion de activacion. Tampoco se especifica si hubo entrenamiento posterior al merge (fine-tuning, RLHF o DPO) ni el numero de tokens utilizados.

No se dispone de informacion sobre la composicion del dataset de entrenamiento, el proceso de alineacion ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Las etiquetas del repositorio (mergekit, merge, RP, roleplay, NSFW) sugieren que el objetivo del merge era mejorar el comportamiento conversacional y de角色, pero no hay datos verificables sobre como se logro. La cuantizacion GGUF la realizo mradermacher con su pipeline habitual (quantize_version 2, output_tensor_quantised 1, convert_type hf), e incluye variantes estaticas; las versiones ponderadas con imatrix estan en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a roleplay y personajes.
- Conversacion multi-turno con mantenimiento de persona y estilo, segun la orientacion del merge.
- Contenido NSFW y tematicas para adultos (el repositorio esta marcado como not-for-all-audiences).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del ingles.
- No se documenta vision, audio ni modo de razonamiento explicito (thinking mode).
- Ejecutable en llama.cpp y herramientas compatibles con GGUF.

## Casos de uso

- Roleplay conversacional local: el modelo puede mantener una conversacion de personaje en ingles con contexto multi-turno, ejecutandose en un portatil con GPU de consumo gracias a las cuantizaciones Q4_K_S (7,2 GB) o Q4_K_M (7,6 GB).
- Creacion de ficcion interactiva: adecuado para generar dialogos y narrativa ramificada en ingles, con la ventaja de que la licencia Apache 2.0 permite integrarlo en productos comerciales de ficcion interactiva.
- Prototipado de chatbots de personaje: util para validar ideas de producto de rol antes de invertir en modelos mayores, dado su tamano manejable y su despliegue sencillo con Ollama o llama.cpp.
- Experimentacion con merges: sirve como caso de estudio para investigadores que quieran evaluar el efecto de mergekit en el comportamiento conversacional de un modelo de 12B.
- Generacion de contenido creativo para adultos: el modelo esta etiquetado como NSFW y puede usarse en entornos controlados para generar narrativa para adultos, siempre con las advertencias legales correspondientes.
- Despliegue en entornos con recursos limitados: las variantes Q2_K (4,9 GB) y Q3_K_S (5,6 GB) permiten ejecucion en CPU o GPUs con poca VRAM, aunque con perdida de calidad.
- Fine-tuning posterior: al estar disponible en safetensors como modelo base, puede servir de punto de partida para ajustes especificos en ingles, aunque la falta de documentacion sobre su entrenamiento original complica la reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con Q2_K, 7-8 GB con Q4_K_M, 9-10 GB con Q5_K_M, 11-12 GB con Q6_K y 14-15 GB con Q8_0 (incluyendo overhead de contexto).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100 y H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando Q4_K_S/Q4_K_M; en 6 GB solo con Q2_K o Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, transformers con aceleracion CUDA.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Impish-Irix-Kitsune (este) | 12,25 B | no disponible | Apache 2.0 | GGUF, safetensors | Merge para roleplay/NSFW, solo ingles |
| Modelos de rol de 12-13B de la comunidad (p. ej. variantes de Mistral/Mixtral fine-tuned) | 12-13 B | variable (4K-32K) | variable (a menudo Apache 2.0) | GGUF, safetensors | Ecosistema amplio, benchmarks escasos |
| Modelos de rol de 7-8B (p. ej. Llama 3 8B fine-tuned) | 7-8 B | 8K-128K | Llama license o Apache 2.0 | GGUF, safetensors | Menor huella de VRAM, menor capacidad |
| Modelos de rol de 20-30B | 20-30 B | variable | variable | GGUF, safetensors | Mayor calidad potencial, requiere mas VRAM |

No se dispone de datos de rendimiento comparativo verificables para este modelo concreto; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Contenido NSFW: el modelo esta etiquetado como not-for-all-audiences y puede generar material para adultos; requiere filtrado y politicas de uso en produccion.
- Solo ingles: no se documenta soporte de castellano ni de otros idiomas, por lo que su uso en espanol producira resultados de baja calidad.
- Riesgo de alucinacion: al ser un merge sin documentacion de alineacion, la fiabilidad factual no esta garantizada.
- Sesgos conocidos: no documentados, pero heredados de los modelos fusionados; se recomienda evaluacion propia.
- Contexto desconocido: la longitud de contexto no esta publicada, lo que dificulta planificar conversaciones largas.
- Adopcion muy baja (157 descargas, 1 like): escasa validacion por parte de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero el contenido NSFW puede incumplir las politicas de plataformas de despliegue y de proveedores cloud.
- Sin benchmarks: no hay evidencia publica de calidad frente a alternativas.
- Repositorio grande (84,7 GB) por incluir todas las cuantizaciones; conviene descargar solo la variante necesaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Impish-Irix-Kitsune-GGUF
- Modelo base: https://huggingface.co/MrRikyz/Impish-Irix-Kitsune
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Impish-Irix-Kitsune-i1-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Impish-Irix-Kitsune-GGUF
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
