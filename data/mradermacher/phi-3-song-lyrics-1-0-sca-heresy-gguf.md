# mradermacher/Phi-3-song-lyrics-1.0-SCA-heresy-GGUF

## Resumen

Phi-3-song-lyrics-1.0-SCA-heresy-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo MuXodious/Phi-3-song-lyrics-1.0-SCA-heresy, un ajuste fino de la familia Phi-3 orientado a la generacion de letras de canciones. El modelo base tiene 3.821.079.552 parametros (aproximadamente 3,8 mil millones), lo que lo situa en la gama pequena de Phi-3 (compatible con Phi-3-mini). El autor de las cuantizaciones es mradermacher, que publica versiones estaticas en distintos niveles de precision (desde Q2_K hasta f16) para facilitar su ejecucion en hardware de consumo.

La caracteristica distintiva del modelo es su naturaleza "abliterated" o "decensored": segun las etiquetas de la model card, se ha aplicado una tecnica de ablacion de direcciones de rechazo para reducir los filtros de contenido del modelo original. Esto lo hace relevante para proyectos que necesitan generar texto creativo sin restricciones excesivas, aunque implica riesgos importantes de seguridad y de calidad que deben evaluarse antes de usarlo en produccion.

El repositorio ocupa 34,3 GB en total (sumando todas las variantes GGUF) y registra 328 descargas. La licencia declarada es MIT. No se dispone de informacion sobre el proceso de entrenamiento, los datos utilizados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Phi-3; detalles concretos no disponibles) |
| Parametros totales | 3.821.079.552 (~3,8 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (segun la model card; no se detallan otros) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones derivadas de pesos Hugging Face) |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de la familia Phi-3 de Microsoft, con aproximadamente 3,8 mil millones de parametros. La model card no documenta la arquitectura exacta (numero de capas, dimensiones, mecanismo de atencion ni tipo de posicional encoding), aunque por el tamano y la nomenclatura corresponde a la variante Phi-3-mini. Tampoco se especifica la longitud de contexto nativa, aunque la familia Phi-3-mini suele soportar 4K o 128K tokens segun la variante; este dato no se confirma en la informacion disponible.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens, el uso de RLHF/DPO ni el proceso de ajuste fino para la tarea de letras de canciones. La etiqueta "abliterated" y "decensored" indica que se aplico una tecnica de ablacion de direcciones en el espacio de activaciones para eliminar la tendencia del modelo a rechazar peticiones, pero no se detalla el metodo ni el impacto en el rendimiento. Las cuantizaciones GGUF las genera mradermacher con su pipeline habitual de conversion desde pesos Hugging Face, con versiones estaticas y una variante adicional con imatrix (i1-GGUF) publicada por separado.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a la creacion de letras de canciones.
- Generacion creativa de contenido textual sin los filtros de rechazo habituales del modelo original (comportamiento "uncensored").
- Conversacion multi-turno (la etiqueta "conversational" aparece en los metadatos del Hub).
- Capacidad de razonamiento y codigo heredada de Phi-3, aunque no hay evaluaciones que confirmen su grado de conservacion tras el ajuste fino y la ablacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles; no hay evidencia de buen rendimiento en otros idiomas.
- Capacidades de vision o audio: no disponibles (el modelo es solo de texto).

## Casos de uso

- Generacion de letras de canciones: el modelo esta ajustado especificamente para producir letras en ingles, por lo que puede usarse en herramientas de composicion asistida o generacion de borradores liricos a partir de tematicas, generos o estructuras de estrofa y estribillo.
- Prototipado creativo sin filtros: para proyectos de investigacion sobre generacion creativa que necesitan explorar contenido que los modelos alineados rechazan, el modelo permite estudiar el comportamiento del lenguaje sin las restricciones de seguridad habituales.
- Experimentacion con tecnicas de abliteration: util como caso de estudio para investigadores que comparan el impacto de la ablacion de direcciones de rechazo en la calidad del texto y en la coherencia del modelo.
- Asistente de escritura de canciones en local: al caber en GPUs de consumo (a partir de ~2 GB en Q4_K_M), puede ejecutarse en un portatil con llama.cpp u Ollama para generar letras sin conexion a la nube.
- Generacion de variaciones estilisticas: el modelo puede producir multiples versiones de una misma letra con distintos tonos o generos, util en flujos de trabajo de composicion iterativa.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 niveles de cuantizacion, lo que permite medir el compromiso entre tamano, velocidad y calidad en tareas de generacion lirica.
- Filtrado y clasificacion de contenido creativo: puede usarse como generador de ejemplos para entrenar o evaluar clasificadores de contenido en dominios musicales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~1,6 GB (Q2_K) y ~7,7 GB (f16), segun la cuantizacion elegida. Las opciones recomendadas (Q4_K_S y Q4_K_M) requieren aproximadamente 2,3-2,5 GB de memoria para los pesos, mas el overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas. El modelo cabe holgadamente en GPUs de consumo.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF experimental) y cualquier runtime compatible con GGUF. La model card remite a las guias de TheBloke para el uso de archivos GGUF.
- Latencia y throughput estimados: no disponibles. Al tratarse de un modelo de ~3,8B en cuantizacion Q4, en una GPU de consumo se espera una generacion fluida (decenas de tokens por segundo), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Phi-3-song-lyrics-1.0-SCA-heresy-GGUF | ~3,8B | No disponible | MIT | GGUF (12 cuantizaciones) | Ajuste fino para letras, abliterated |
| Phi-3-mini-4k-instruct (Microsoft) | ~3,8B | 4K | MIT | HF, GGUF, ONNX | Modelo base alineado, uso general |
| Phi-3-mini-128k-instruct (Microsoft) | ~3,8B | 128K | MIT | HF, GGUF, ONNX | Variante de contexto largo |
| Llama-3.2-3B-Instruct (Meta) | ~3,2B | 128K | Llama 3.2 Community License | HF, GGUF | Alternativa generalista de tamano similar |

La comparativa se basa en caracteristicas publicas de los modelos citados; no hay datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo es una version "abliterated" o "decensored": se ha eliminado o reducido el mecanismo de rechazo, por lo que puede generar contenido ofensivo, ilegal o inapropiado sin aviso. No es adecuado para aplicaciones orientadas al publico general sin filtros adicionales.
- La ablacion de direcciones de rechazo suele degradar la coherencia y la calidad del modelo en tareas generales; no hay evaluaciones que cuantifiquen este impacto.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado y probablemente sea deficiente.
- La longitud de contexto no esta documentada; no se debe asumir la ventana de 128K de algunas variantes de Phi-3 sin verificarlo.
- Riesgo de alucinacion propio de los modelos de ~3,8B, agravado por el ajuste fino especifico y la falta de datos de evaluacion.
- Aunque la licencia es MIT, el modelo deriva de Phi-3 (MIT) y de un ajuste fino cuyos datos de entrenamiento no se detallan; el uso comercial de las letras generadas puede tener implicaciones de derechos de autor que deben evaluarse.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad; en produccion requeriria una capa de moderacion propia.
- El repositorio incluye 12 cuantizaciones; elegir una demasiado agresiva (Q2_K, Q3_K_S) puede degradar notablemente la calidad del texto generado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Phi-3-song-lyrics-1.0-SCA-heresy-GGUF
- Modelo base: https://huggingface.co/MuXodious/Phi-3-song-lyrics-1.0-SCA-heresy
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Phi-3-song-lyrics-1.0-SCA-heresy-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Phi-3-song-lyrics-1.0-SCA-heresy-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
