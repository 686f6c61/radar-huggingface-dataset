# mradermacher/odin-sword-GGUF

## Resumen

Odin-sword es un modelo vision-language (VLM) de tipo multimodal desarrollado por Wasserstoff-AI y distribuido en formato GGUF por mradermacher. Con 752.393.024 parámetros totales (aproximadamente 0,75 mil millones), está disenado para tareas de comprensión de escenas, reconocimiento de entorno, indexación universal de ficheros y clasificación de documentos, con un enfoque claro hacia el despliegue en dispositivo (on-device) y en entornos móviles. Su origen en la suite "odin" y la etiqueta "wasserstoff" sugiere una orientación a eficiencia y procesamiento local.

La relevancia de este modelo radica en su tamano reducido: al tratarse de un VLM por debajo de los 1.000 millones de parámetros, puede ejecutarse en hardware de consumo y en dispositivos móviles, lo que lo hace adecuado para aplicaciones de curaduría de fotos, deduplicación de contenido, grounding de objetos y generación de JSON estructurado sin depender de la nube. La licencia Apache 2.0 facilita su adopción comercial.

La presente ficha corresponde a la versión cuantizada en GGUF publicada por mradermacher, que incluye múltiples niveles de cuantización (desde Q2_K hasta f16) y un suplemento multimodal (mmproj) necesario para el procesamiento de imágenes. El modelo base es Wasserstoff-AI/odin-sword.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (transformer multimodal); detalles internos no disponibles |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Wasserstoff-AI/odin-sword mas alla de su naturaleza vision-language y multimodal. Se trata de un modelo transformer con capacidad de procesar imagenes y texto, orientado a tareas de comprension de escenas, reconocimiento de entorno y grounding de objetos. El numero total de parametros (752 millones) lo situa en la categoria de modelos pequenos, lo que es coherente con las etiquetas "on-device" y "mobile-ai".

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La version aqui descrita es una conversion a GGUF realizada por mradermacher, que incluye un fichero mmproj separado para el codificador visual, requisito habitual en los VLM cuantizados para llama.cpp.

## Capacidades

- Comprension de escenas e imagenes (scene-understanding, environment-recognition).
- Reconocimiento de entorno y grounding de objetos (object-grounding).
- Indexacion universal de ficheros y busqueda contextual (universal-file-indexing, contextual-search).
- Clasificacion de documentos (document-classification).
- Curaduria de fotos (photo-curation) y deduplicacion (deduplication).
- Generacion de JSON estructurado (structured-json).
- Procesamiento multimodal imagen + texto.
- Despliegue on-device y en entornos moviles.
- Compatibilidad con Ollama y endpoints compatibles.
- Capacidad conversacional (etiqueta "conversational").

No se documentan capacidades de tool calling, function calling, agentes multi-paso, audio, ni modo de razonamiento extendido (thinking mode) en la informacion disponible.

## Casos de uso

- Curaduria automatica de fotos en dispositivos moviles: el modelo puede analizar imagenes localmente para clasificar, etiquetar y agrupar fotografias por escena o entorno, sin enviar datos a la nube gracias a su tamano reducido y su formato GGUF.
- Deduplicacion de archivos multimedia: mediante la comprension de escenas y el grounding de objetos, puede identificar imagenes o documentos duplicados o muy similares en un repositorio local.
- Indexacion universal de ficheros: el modelo puede generar metadatos estructurados (JSON) sobre el contenido de documentos e imagenes, facilitando la busqueda contextual en sistemas de gestion documental.
- Clasificacion de documentos escaneados: en flujos de digitalizacion, puede clasificar documentos por tipo y extraer informacion estructurada en formato JSON para su integracion en bases de datos.
- Asistencia en accesibilidad: descripcion de escenas y reconocimiento de entorno para aplicaciones que ayudan a personas con discapacidad visual, ejecutandose en el propio dispositivo.
- Procesamiento de imagenes en el borde (edge computing): en entornos con conectividad limitada o requisitos de privacidad, el modelo puede realizar tareas de comprension visual directamente en el dispositivo.
- Busqueda contextual en archivos locales: integrado en un escritorio o movil, puede indexar y permitir busquedas semantica sobre el contenido de ficheros e imagenes del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,9 GB para cuantizaciones Q2_K a Q8_0; 1,6 GB para f16. A esto hay que anadir el suplemento multimodal mmproj (0,2 GB en Q8_0, 0,3 GB en f16).
- GPU recomendadas: cualquier GPU de consumo con al menos 2 GB de VRAM puede ejecutar las cuantizaciones mas bajas; una RTX 3060 o superior permite ejecutar Q8_0 con holgura. Para f16 se recomienda al menos 4 GB de VRAM.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna e incluso en CPU gracias al formato GGUF.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta "ollama"), y cualquier runtime compatible con GGUF y mmproj para modelos multimodales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Se indica "no disponible" para una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| odin-sword (este) | 752 M | no disponible | Apache 2.0 | GGUF, safetensors |
| Alternativas VLM pequenos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo declara soporte para ingles ("en"); el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea limitado.
- No se han publicado benchmarks, por lo que no es posible evaluar su calidad objetiva frente a alternativas.
- Al ser un modelo de 752 millones de parametros, su capacidad de razonamiento complejo y conocimiento factual es inherentemente limitada en comparacion con modelos de mayor tamano.
- Riesgo de alucinacion en tareas de descripcion de imagenes y clasificacion, especialmente con contenido ambiguo o fuera de distribucion.
- La longitud de contexto no esta documentada, lo que dificulta planificar su uso en tareas que requieran ventanas largas.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar los terminos del modelo base Wasserstoff-AI/odin-sword y de los datasets de entrenamiento no documentados.
- Las cuantizaciones mas agresivas (Q2_K, Q3_K) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- El modelo no documenta soporte de tool calling ni de agentes, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/odin-sword-GGUF
- Modelo base: https://huggingface.co/Wasserstoff-AI/odin-sword
- Pagina de descargas del autor: https://hf.tst.eu/model#odin-sword-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
