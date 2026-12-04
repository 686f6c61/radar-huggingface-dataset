# mradermacher/jasmine-yomi-0.8b-GGUF

## Resumen

jasmine-yomi-0.8b-GGUF es la version cuantizada en formato GGUF del modelo pakutoma/jasmine-yomi-0.8b, un modelo especializado en la conversion de texto japones a lectura (grapheme-to-phoneme o G2P), es decir, la asignacion de lecturas y furigana a los kanji. Lo publica mradermacher, un conocido generador de cuantizaciones GGUF de la comunidad, a partir del modelo base de pakutoma. No es un modelo de proposito general: esta afinado especificamente para resolver la ambiguedad de lectura de los caracteres japoneses, un problema clasico en sintesis de voz, indexacion y procesamiento de lenguaje natural en japones.

El modelo cuenta con 752.393.024 parametros (aproximadamente 0,8 mil millones) y esta construido sobre una arquitectura de la familia Qwen3.5, segun las etiquetas del repositorio. Su unico idioma soportado es el japones y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El repositorio GGUF incluye 12 variantes de cuantizacion, desde Q2_K (0,5 GB) hasta f16 (1,6 GB), lo que lo hace desplegable en hardware muy modesto, incluido CPU.

La relevancia de esta ficha radica en que los modelos G2P especializados son poco frecuentes y suelen quedar fuera de las comparativas generalistas. Esta version GGUF facilita integrar la desambiguacion de lecturas japonesas en pipelines locales sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun etiquetas del repo) |
| Parametros totales | 752.393.024 (dato real de safetensors) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer de aproximadamente 0,8 mil millones de parametros, etiquetado como perteneciente a la familia Qwen3.5. La model card del repositorio cuantizado no detalla la configuracion interna (numero de capas, dimensiones ocultas, atencion) ni la longitud de contexto, por lo que esos datos no estan disponibles. Tampoco se especifica si emplea tecnicas como atencion lineal o decodificacion especulativa.

En cuanto a los datos de entrenamiento, la model card cita dos conjuntos: pakutoma/reazonspeech-v2-reading y statmt/cc100. El primero es un corpus derivado de ReazonSpeech orientado a la lectura (reading), coherente con la tarea G2P; el segundo es el corpus multilingue CC-100, del que se habria extraido la porcion japonesa. No se indica el numero total de tokens ni si hubo fases de RLHF o DPO. La tarea objetivo es la prediccion de lecturas (yomi) y furigana para texto japones, incluyendo la desambiguacion de kanji con multiples lecturas posibles.

## Capacidades

- Conversion de texto japones a lectura (grapheme-to-phoneme): genera la lectura en kana de cadenas de texto con kanji.
- Asignacion de furigana: produce anotaciones de lectura sobre los caracteres, util para edicion y presentacion.
- Desambiguacion de lecturas de kanji segun el contexto de la frase.
- Procesamiento de texto japones exclusivamente; no esta entrenado para otros idiomas.
- No se documentan capacidades de generacion libre, razonamiento general, codigo, matematicas, vision ni audio.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico.
- No se documenta modo de razonamiento (thinking) ni etiquetas think en la model card.

## Casos de uso

- Sintesis de voz en japones (TTS): el modelo proporciona la lectura fonetica correcta de cada kanji antes de la conversion a fonemas, paso imprescindible para una pronunciacion natural en sistemas TTS.
- Anotacion de furigana en textos: se puede usar para generar automaticamente la lectura sobre kanji en articulos, libros o subtitulos, mejorando la accesibilidad para lectores no nativos o infantiles.
- Indexacion y busqueda de texto japones: convertir terminos a su lectura permite busquedas por fonetica y normalizacion de variantes de escritura.
- Preprocesamiento de corpus para NLP: la desambiguacion de lecturas mejora la calidad de embeddings, modelos de lenguaje y sistemas de recuperacion sobre japones.
- Diccionarios y herramientas de aprendizaje de japones: generacion de lecturas y furigana en fichas de vocabulario y materiales didacticos.
- Reconocimiento de voz y postprocesado: alinear transcripciones con lecturas correctas para evaluar o corregir salidas de ASR en japones.
- Despliegue local en CPU o GPU modesta: gracias a las cuantizaciones de 0,5-1,6 GB, se puede ejecutar en un portatil o en un servidor sin GPU dedicada, integrado en herramientas de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (Q2_K) y 1,6 GB (f16) solo para los pesos; anadir margen para el contexto y el runtime (aproximadamente 0,5-1 GB adicionales).
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM es suficiente; una RTX 3060, RTX 4060 o superior sobra para todas las cuantizaciones. En A100 o H100 el modelo ocupa una fraccion minima de memoria.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, e incluso en iGPU con memoria compartida.
- Tambien funciona en CPU: el tamano reducido permite inferencia en CPU con llama.cpp u Ollama con latencias aceptables para textos cortos.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base puede cargarse con transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera baja latencia en GPU y moderada en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| jasmine-yomi-0.8b-GGUF | 752 M | no disponible | Apache 2.0 | GGUF | G2P japones especializado |
| Modelo base pakutoma/jasmine-yomi-0.8b | 752 M | no disponible | Apache 2.0 | safetensors | Mismo modelo sin cuantizar |
| Otros modelos G2P japoneses | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas publicadas en la informacion |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo monoidioma: solo japones; no debe usarse para otras lenguas.
- Tarea restringida: no es un modelo de proposito general; su uso fuera de G2P, furigana o lectura de kanji no esta validado.
- Riesgo de lecturas incorrectas en kanji ambiguos o nombres propios poco frecuentes; conviene validar en dominios especificos.
- Las cuantizaciones agresivas (Q2_K, Q3_K_S) pueden degradar la precision en la desambiguacion; se recomienda Q4_K_M o superior para produccion.
- No hay informacion publicada sobre sesgos, evaluacion de calidad ni tasas de error; la ausencia de benchmarks impide garantizar un rendimiento minimo.
- La licencia Apache 2.0 permite uso comercial, pero el autor del modelo base no ofrece garantias; revisar la model card original antes de desplegar en produccion.
- No se documenta longitud de contexto, por lo que textos muy largos pueden requerir troceado manual.
- El repositorio tiene 0 likes y 1264 descargas en el momento de la consulta; es un modelo de nicho con poca validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/jasmine-yomi-0.8b-GGUF
- Modelo base: https://huggingface.co/pakutoma/jasmine-yomi-0.8b
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#jasmine-yomi-0.8b-GGUF
- Dataset de lectura: https://huggingface.co/datasets/pakutoma/reazonspeech-v2-reading
- Dataset CC-100: https://huggingface.co/datasets/statmt/cc100
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
