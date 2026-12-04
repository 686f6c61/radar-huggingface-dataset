# mradermacher/jasmine-yomi-4b-GGUF

## Resumen

jasmine-yomi-4b-GGUF es la distribucion en formato GGUF del modelo pakutoma/jasmine-yomi-4b, un modelo especializado en la conversion grafema-fonema (G2P) del japones, es decir, la asignacion de lecturas (yomi) y furigana a texto japones. Lo desarrolla el autor pakutoma y lo cuantiza mradermacher, conocido por publicar versiones GGUF de modelos abiertos para su uso con llama.cpp y herramientas compatibles. El modelo resuelve un problema muy concreto del procesado de lengua japonesa: la ambiguedad de lectura de los kanji segun el contexto, algo que afecta a sintesis de voz, indexacion fonetica y sistemas de aprendizaje de idiomas.

Con 4.841.450.496 parametros (aproximadamente 4,8 mil millones), se trata de un modelo denso de tamano medio basado en la familia Qwen (la etiqueta de la model card indica qwen3_5), entrenado exclusivamente para japones y publicado bajo licencia Apache 2.0. Su relevancia actual radica en que ofrece una alternativa neuronal a los diccionarios y reglas G2P clasicos para japones, con la ventaja de que las cuantizaciones GGUF permiten ejecutarlo en hardware de consumo.

Esta ficha describe la version cuantizada de mradermacher, que incluye 12 variantes de cuantizacion estatica desde Q2_K hasta f16, con tamanos de archivo entre 2,2 GB y 9,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen, etiqueta qwen3_5 en la model card) |
| Parametros totales | 4.841.450.496 (aprox. 4,8 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

La model card identifica el modelo como perteneciente a la familia Qwen (etiqueta qwen3_5) y de tipo transformer denso con aproximadamente 4,8 mil millones de parametros. No se detalla en la informacion disponible el numero exacto de capas, dimensiones ocultas ni el mecanismo de atencion concreto. El modelo esta especializado en una tarea de secuencia a secuencia aplicada al japones: dado un texto con kanji, producir su lectura en kana (yomi) y, opcionalmente, furigana.

En cuanto a los datos de entrenamiento, la model card cita dos conjuntos: pakutoma/reazonspeech-v2-reading, derivado de ReazonSpeech v2 y orientado a lecturas, y statmt/cc100, el corpus multilingue CC-100 (en este caso la porcion japonesa). No se especifica el volumen total de tokens, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La informacion disponible sobre el proceso de entrenamiento es, por tanto, limitada.

## Capacidades

- Conversion grafema-fonema (G2P) del japones: asignacion de lectura (yomi) a palabras y frases con kanji.
- Generacion de furigana: anotacion de lecturas sobre el texto original para interfaces de lectura.
- Desambiguacion de lecturas de kanji en contexto, incluyendo lecturas on'yomi y kun'yomi segun la palabra.
- Procesamiento de texto japones a nivel de frase, no solo de caracter individual.
- Especializacion monoidioma: no se documenta soporte para otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- No se documenta capacidad de generacion de texto general, codigo o matematicas; el modelo esta orientado a la tarea G2P.

## Casos de uso

- Sintesis de voz (TTS) en japones: el modelo proporciona la lectura fonetica de cada kanji para alimentar un motor TTS, resolviendo la ambiguedad que los sistemas basados en reglas no capturan.
- Anotacion de furigana en textos para aprendices: se procesa un articulo o libro y se genera la lectura sobre cada kanji para su visualizacion en interfaces de lectura o ebooks.
- Indexacion fonetica y busqueda: convertir titulos y cuerpos de texto a su lectura para permitir busquedas por sonido en catalogos, bases de datos o motores de busqueda internos.
- Preprocesado para reconocimiento de voz: normalizar y alinear transcripciones con sus lecturas para mejorar el entrenamiento o la evaluacion de modelos ASR en japones.
- Diccionarios y herramientas de aprendizaje de idiomas: generar automaticamente entradas con lectura y furigana a partir de listas de vocabulario o corpus.
- Procesamiento de subtitulos y doblaje: obtener lecturas correctas de nombres propios y terminos tecnicos para guiones de doblaje o subtitulado en japones.
- Normalizacion de datos para pipelines NLP: convertir corpus japoneses a representaciones foneticas antes de tareas posteriores como analisis morfologico o modelado de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (aproximada, incluye overhead de contexto): Q2_K ~2,2 GB; Q3_K_S ~2,4 GB; Q3_K_M ~2,6 GB; Q3_K_L ~2,8 GB; IQ4_XS ~3,0 GB; Q4_K_S ~3,0 GB; Q4_K_M ~3,2 GB; Q5_K_S ~3,5 GB; Q5_K_M ~3,6 GB; Q6_K ~4,1 GB; Q8_0 ~5,3 GB; f16 ~9,8 GB.
- GPU recomendadas: para las cuantizaciones Q4 y Q5 basta una GPU de consumo con 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 2070). Para Q8_0 se recomienda 8 GB o mas (RTX 3070/4060 Ti, RTX 4070). Para f16 se recomienda una GPU con 12-16 GB (RTX 4080, RTX 4090, A100, H100) o ejecucion en CPU.
- Cabe en GPU de consumo: si, practicamente todas las cuantizaciones hasta Q8_0 caben en GPUs consumer modernas; incluso las variantes Q2-Q5 pueden ejecutarse en iGPU o CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El modelo base puede servirse con transformers; la version GGUF esta pensada para llama.cpp y derivados.
- Latencia y throughput: no disponibles. Al ser un modelo de 4,8 B y tarea corta (G2P), se espera baja latencia en GPU, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jasmine-yomi-4b (este) | ~4,8 B | no disponible | G2P japones / furigana | Apache 2.0 | Hugging Face (GGUF y safetensors) |
| Modelos G2P clasicos basados en reglas/diccionarios (p. ej. MeCab + diccionarios de lectura) | no aplica | no aplica | G2P japones | variable | ampliamente disponibles |
| Modelos LLM multilingues generalistas de ~4-7 B | 4-7 B | variable | generacion general | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo publicados en la informacion proporcionada. La comparacion con sistemas G2P clasicos es cualitativa: el enfoque neuronal puede capturar ambiguedades contextuales que las reglas no resuelven, a costa de mayor requisito de computo.

## Limitaciones y advertencias

- Modelo monoidioma: solo soporta japones; no debe esperarse calidad en otros idiomas.
- Especializado en G2P: no es un modelo de proposito general; usarlo para generacion de texto, codigo o conversacion dara resultados pobres.
- Riesgo de alucinacion: al ser un modelo generativo, puede producir lecturas incorrectas o inventadas en palabras raras, nombres propios o terminos extranjeros; conviene validar en dominios especializados.
- Sesgos: no se documentan sesgos especificos, pero al entrenarse con corpus web (CC-100) y de habla (ReazonSpeech) puede heredar sesgos de esas fuentes.
- Limitaciones de contexto: no se especifica la longitud maxima de contexto; textos muy largos pueden requerir troceado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento citados por el autor original.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar la precision en una tarea sensible a detalles como la lectura de kanji; se recomienda Q4_K_M o superior para produccion.
- No se documentan garantias de exactitud ni evaluaciones formales; para uso en produccion se recomienda construir un conjunto de validacion propio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/jasmine-yomi-4b-GGUF
- Modelo base: https://huggingface.co/pakutoma/jasmine-yomi-4b
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#jasmine-yomi-4b-GGUF
- Dataset de lecturas: https://huggingface.co/datasets/pakutoma/reazonspeech-v2-reading
- Dataset CC-100: https://huggingface.co/datasets/statmt/cc100
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
