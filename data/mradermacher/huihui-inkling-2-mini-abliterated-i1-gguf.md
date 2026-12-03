# mradermacher/Huihui-Inkling-2-Mini-abliterated-i1-GGUF

## Resumen

Huihui-Inkling-2-Mini-abliterated-i1-GGUF es una cuantizacion GGUF del modelo Huihui-Inkling-2-Mini-abliterated, publicada por el usuario mradermacher. Se trata de una version "abliterated" (es decir, con los mecanismos de rechazo suavizados o eliminados mediante la tecnica de abliteration) del modelo Inkling-2-Mini, un modelo multimodal de tipo image-text-to-text con arquitectura Mixture of Experts (MoE). El modelo original procede del ecosistema huihui-ai, conocido por distribuir variantes sin censura de modelos populares.

El modelo cuenta con aproximadamente 26.070 millones de parametros totales (segun los pesos en safetensors) y esta disenado para tareas conversacionales y de comprension de imagenes y texto. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales significativas. El unico idioma declarado oficialmente es el ingles.

Esta ficha se centra en la version cuantizada i1-GGUF, que incluye cuantizaciones con imatrix (importancia matricial) para preservar la calidad en tamanos reducidos. El repositorio ocupa 311,6 GB e incluye un amplio abanico de cuantizaciones desde IQ1_S (8,7 GB) hasta Q6_K, lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo hasta servidores de alta gama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer multimodal (image-text-to-text) |
| Parametros totales | 26.070.385.152 (~26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M (y superiores hasta Q6_K); incluye fichero imatrix |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal con capas de tipo Mixture of Experts (MoE), segun las etiquetas del repositorio. El modelo procesa entradas de imagen y texto (pipeline image-text-to-text), lo que indica la presencia de un codificador visual y un proyector multimodal integrados en el modelo base. El modelo del que deriva, huihui-ai/Huihui-Inkling-2-Mini-abliterated, es a su vez una variante abliterated del Inkling-2-Mini original: la abliteration es una tecnica que identifica y suprime direcciones en el espacio de activaciones asociadas a comportamientos de rechazo, de modo que el modelo responde a un rango mas amplio de peticiones sin negarse.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo original. La cuantizacion i1 de mradermacher utiliza ficheros imatrix (matrices de importancia) para ponderar la cuantizacion de cada tensor, lo que mejora la calidad respecto a cuantizaciones estaticas del mismo tamano. El repositorio incluye ademas un fichero imatrix independiente (0,2 GB) para que el usuario pueda generar sus propias cuantizaciones. Los ficheros mmproj (proyector multimodal) no estan en este repositorio, sino en el repositorio estatico hermano.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Comprension de imagenes y texto combinados (image-text-to-text): descripcion de imagenes, respuesta a preguntas sobre contenido visual.
- Comportamiento "uncensored" / abliterated: menor probabilidad de rechazo ante peticiones que un modelo alineado rechazaria.
- Razonamiento y generacion de codigo: capacidades esperables de un modelo de ~26B parametros MoE, aunque no verificadas con benchmarks en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Capacidades especiales (modo thinking, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos escaneados con imagenes: el modelo puede recibir una imagen de un formulario o pagina y extraer o resumir su contenido en texto, aprovechando su pipeline image-text-to-text.
- Asistente conversacional sin filtros para investigacion: util para estudiar el comportamiento de modelos abliterated en entornos controlados, comparando respuestas con y sin la supresion de rechazos.
- Analisis de capturas de pantalla en herramientas de soporte: el modelo puede describir el estado de una interfaz a partir de una imagen y generar instrucciones de resolucion en ingles.
- Generacion de descripciones de productos a partir de fotos: en catalogos de comercio electronico, el modelo puede producir textos descriptivos en ingles a partir de imagenes de producto.
- Despliegue local en GPU de consumo: las cuantizaciones i1-Q4_K_S (16,2 GB) o i1-Q4_K_M (17,6 GB) permiten ejecutar el modelo en GPUs con 24 GB de VRAM como la RTX 4090, usando llama.cpp u Ollama.
- Prototipado de pipelines multimodales: gracias a la licencia Apache 2.0 y al formato GGUF, se puede integrar en prototipos de investigacion sin coste de licencia y con herramientas de inferencia ampliamente soportadas.
- Experimentacion con cuantizacion personalizada: el fichero imatrix incluido permite generar cuantizaciones propias adaptadas a un dominio concreto, util para equipos que necesitan optimizar el equilibrio tamano/calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): desde ~9 GB (i1-IQ1_S, 8,7 GB) hasta ~20 GB (i1-Q5_K_M, 20,0 GB); las cuantizaciones Q6_K y superiores requeririan mas, aunque su tamano exacto no figura en la informacion disponible.
- GPU recomendadas: RTX 3090/4090 (24 GB) para cuantizaciones Q4_K_M y Q5_K_M; A100/H100 para cuantizaciones altas o para mayor throughput.
- Cabe en GPU de consumo: si, con cuantizaciones de hasta ~20 GB en GPUs de 24 GB; las cuantizaciones IQ1/IQ2 caben en GPUs de 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el repositorio esta etiquetado como endpoints_compatible. Para el modelo base en safetensors, transformers.
- Nota sobre vision: los ficheros mmproj necesarios para el procesamiento de imagenes estan en el repositorio estatico hermano (mradermacher/Huihui-Inkling-2-Mini-abliterated-GGUF), no en este.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas (parametros activos, contexto) de los modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo orientativo de categoria:

| Modelo | Parametros totales | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Huihui-Inkling-2-Mini-abliterated (i1-GGUF) | ~26,07 B (MoE) | no disponible | Apache 2.0 | GGUF |
| Modelos MoE multimodales de ~25-30 B de la misma generacion | no disponible | no disponible | variable | safetensors/GGUF |
| Alternativas abliterated de la familia huihui-ai | no disponible | no disponible | variable | safetensors/GGUF |

## Limitaciones y advertencias

- La abliteration elimina o suaviza los mecanismos de rechazo: el modelo puede generar contenido que un modelo alineado rechazaria. No es apto para produccion orientada al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion: como todo modelo generativo, puede producir informacion falsa, especialmente en tareas de comprension visual detallada.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no documentada: no se puede planificar el uso en tareas de contexto largo sin verificacion previa.
- Parametros activos del MoE no disponibles: el coste real de inferencia puede diferir del que sugiere el tamano total de 26 B.
- Las cuantizaciones muy bajas (IQ1, IQ2, Q2_K_S) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- La licencia Apache 2.0 del repositorio de cuantizacion se hereda del modelo base; conviene verificar que el modelo original de Inkling-2-Mini mantiene esa licencia antes de un uso comercial.
- El repositorio tiene muy pocos likes (1) y fue creado recientemente; no hay validacion comunitaria extensa del comportamiento de estas cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Huihui-Inkling-2-Mini-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Inkling-2-Mini-abliterated
- Cuantizaciones estaticas (incluye ficheros mmproj): https://huggingface.co/mradermacher/Huihui-Inkling-2-Mini-abliterated-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Huihui-Inkling-2-Mini-abliterated-i1-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
