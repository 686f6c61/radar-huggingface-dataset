# mradermacher/Nabu-2B-GGUF

## Resumen

Nabu-2B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Nabu-2B, un modelo de lenguaje de 2.390.384.448 parametros (unos 2,4 mil millones) desarrollado por uncharted-intelligence y especializado en demostracion de teoremas en Lean 4 y matematicas formales. Esta publicacion corre a cargo de mradermacher, que genera versiones cuantizadas estaticas del modelo original para facilitar su ejecucion en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo esta etiquetado con las capacidades lean4, theorem-proving y formal-mathematics, y esta orientado a un unico idioma, el ingles. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y la arquitectura subyacente corresponde a la familia transformers.

Su relevancia practica radica en que ofrece una via de despliegue local muy ligera: las cuantizaciones van desde 1,3 GB (Q2_K) hasta 4,9 GB (f16), lo que permite ejecutar el modelo en GPU de consumo e incluso en CPU. No obstante, la ficha del modelo original no aporta datos sobre arquitectura interna, contexto, datos de entrenamiento ni resultados de benchmarks, por lo que muchos apartados tecnicos quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia transformers; el repositorio solo indica library_name: transformers) |
| Parametros totales | 2.390.384.448 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF estaticos: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones del modelo original en transformers) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base: se desconoce si emplea MHA/MQA/GQA, si usa RoPE o atencion lineal, y no se especifica el numero de capas, dimensiones ocultas ni tamanos de cabecera. El unico dato estructural verificable es el recuento de parametros (2.390.384.448) y que el modelo original se publica con la libreria transformers.

Tampoco se dispone de informacion sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, fases de pretraining, fine-tuning supervisado o tecnicas de alineacion como RLHF o DPO. La unica senal sobre la especializacion es el etiquetado del repositorio (lean4, theorem-proving, formal-mathematics), que indica que el modelo ha sido adaptado o entrenado para generar y verificar formalizaciones en Lean 4.

Por lo que respecta a la cuantizacion, este repositorio contiene exclusivamente cuantizaciones estaticas; el autor indica que las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de publicar la model card. Los archivos GGUF se generan a partir del checkpoint original en transformers y cubren un rango desde 2 bits efectivos hasta 16 bits.

## Capacidades

- Generacion de texto en ingles con proposito general, segun el tag conversational que indica el repositorio.
- Demostracion de teoremas y formalizacion matematica en Lean 4, segun las etiquetas lean4, theorem-proving y formal-mathematics.
- Aplicaciones de matematicas formales: generacion de terminos de prueba, enunciados de lemas y desarrollo paso a paso de demostraciones.
- Conversacion multi-turno, aunque no se documenta la gestion de herramientas ni el soporte de plantillas de chat especificas.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Multiidioma: no, el unico idioma declarado es ingles.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponible. No se documenta ningun modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Generacion asistida de pruebas en Lean 4: el modelo puede proponer terminos de prueba o esqueletos de demostracion para teoremas dados, y el usuario los valida en el compilador de Lean. Su tamano (2,4B) permite iterar rapidamente sobre muchas candidatas en local sin coste de API.
- Brainstorming de formalizaciones: dado un enunciado matematico informal en ingles, el modelo propone su traduccion a enunciado Lean 4, que despues se ajusta manualmente. Es especialmente util por su ligereza para generar y descartar variantes.
- Prototipado de autocompletado en editores de Lean: integrado via llama.cpp o Ollama, puede servir de backend de bajo consumo para sugerir pasos intermedios mientras el usuario escribe una prueba, con latencias muy bajas gracias a las cuantizaciones Q4_K_M (1,7 GB).
- Laboratorio de investigacion en herramientas de theorem proving: util como modelo base sobre el que evaluar tecnicas de busqueda guiada (best-first search, tree search) o reescritura de pruebas, al ser pequeno y barato de ejecutar en GPU de consumo.
- Educacion en matematicas formales: despliegue en portatiles o entornos docentes para que los estudiantes experimenten con asistentes de prueba en Lean sin depender de servicios externos.
- Evaluacion comparativa de cuantizaciones: este repositorio es idoneo para medir el impacto de distintos tipos de cuantizacion (Q2_K frente a Q8_0) en una tarea de formalizacion concreta, porque proporciona todos los niveles en un mismo modelo.
- Ejecucion en entornos sin red: por su licencia Apache 2.0 y sus pesos locales de 1,3-2,7 GB, permite desplegar un asistente de demostracion en maquinas aisladas o air-gapped donde no se pueden usar APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo GGUF mas el overhead de la ventana de contexto (cache KV). Orientativamente, Q4_K_M (1,7 GB) requiere alrededor de 2-2,5 GB de VRAM con contextos moderados; Q8_0 (2,7 GB) ronda los 3-3,5 GB; f16 (4,9 GB) necesita entorno a 5,5-6 GB.
- GPU recomendadas: al ser un modelo de 2,4B, funciona sin problemas en GPU de consumo. RTX 3060 (12 GB), RTX 4060 Ti (16 GB) y RTX 4090 (24 GB) lo ejecutan holgadamente; tambien es viable en GPUs con 4-8 GB como RTX 3050 o GTX 1660 usando cuantizaciones bajas. En entornos profesionales, A100, H100 y L40S quedan sobredimensionadas, y tienen sentido solo para servir el modelo a muchos usuarios en paralelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM usando Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, KoboldCpp, text-generation-webui, y servidores compatibles con llama.cpp; tambien puede ejecutarse en CPU con llama.cpp.
- Latencia y throughput estimados: no disponibles. El autor no publica mediciones. Como referencia cualitativa, el autor marca Q4_K_S y Q4_K_M como "fast, recommended" y Q8_0 como "fast, best quality".
- Almacenamiento: el repositorio completo ocupa 22,5 GB, por lo que conviene descargar solo la cuantizacion necesaria en lugar de clonar el repositorio entero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Formato disponible |
|---|---|---|---|---|---|
| Nabu-2B (este repositorio, GGUF) | 2,39B | no disponible | Lean 4 / matematicas formales | Apache 2.0 | GGUF (12 cuantizaciones) |
| uncharted-intelligence/Nabu-2B (base) | 2,39B | no disponible | Lean 4 / matematicas formales | Apache 2.0 | transformers (pesos originales) |
| Alternativas comparables de 2-3B para Lean | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion en la model card sobre modelos comparables de la misma categoria (asistentes de demostracion Lean 4 de ~2-3B), por lo que la comparativa con terceros queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al estar entrenado principalmente para matematicas formales en ingles, es previsible un sesgo hacia el dominio matematico y un rendimiento pobre en tareas generales o en otros idiomas, pero no hay datos publicados que lo cuantifiquen.
- Riesgo de alucinacion: no se han publicado evaluaciones; en tareas de generacion de pruebas, las salidas deben validarse siempre con el compilador de Lean 4. Un termino sintacticamente plausible puede no ser una prueba valida.
- Limitaciones de idioma: solo se declara ingles; no hay soporte documentado de castellano ni de otros idiomas.
- Limitaciones de contexto: la longitud de contexto no esta publicada, lo que impide garantizar el manejo de pruebas o archivos Lean extensos.
- Licencia: Apache 2.0, permite uso comercial y modificacion con atribucion y conservacion del aviso de licencia. Aun asi, conviene revisar la licencia del modelo base (uncharted-intelligence/Nabu-2B), que es la misma segun los metadatos.
- Calidad de las cuantizaciones: las cuantizaciones de 2 y 3 bits (Q2_K, Q3_K_S, Q3_K_M, Q3_K_L) degradan la calidad; el propio autor advierte "lower quality" en Q3_K_M. Para tareas de formalizacion, donde un unico token erroneo invalida la prueba, se recomienda Q5_K_M, Q6_K o Q8_0.
- Cuantizaciones ponderadas no disponibles: no habia cuantizaciones con imatrix ni ponderadas en el momento de publicar la model card.
- Ausencia de datos de benchmarking: no hay cifras de MMLU ni de evaluaciones especificas de provedores Lean, por lo que no se puede verificar su competitividad frente a alternativas.
- Metadatos incompletos: el pipeline aparece como no disponible y la ficha del modelo base no acompana a este repositorio; hay que consultar el repositorio original para el tokenizer y la plantilla de chat.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, es decir, carece de validacion comunitaria observable.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nabu-2B-GGUF
- Modelo base: https://huggingface.co/uncharted-intelligence/Nabu-2B
- Listado de cuantizaciones y descargas del autor: https://hf.tst.eu/model#Nabu-2B-GGUF
- Preguntas frecuentes y solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Guia sobre archivos GGUF y concatenacion de archivos multiparte (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de calidad de cuantizaciones (grafica de ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre tipos de cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa patrocinadora del autor: https://www.nethype.de/
