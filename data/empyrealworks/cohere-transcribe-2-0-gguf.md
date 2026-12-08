# empyrealworks/Cohere-Transcribe-2.0-GGUF

## Resumen

Cohere-Transcribe-2.0-GGUF es la version cuantizada en formato GGUF del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0, publicada por el usuario empyrealworks. El modelo base es un reconocedor de voz de 2.147 millones de parametros (2,15B) con arquitectura FastConformer para el codificador y un transformador con atencion de consultas agrupadas (GQA) para el decodificador, distribuido bajo licencia Apache-2.0. Esta version GGUF esta pensada para su ejecucion en el runtime speech.cpp con la arquitectura `cohere-transcribe`, lo que permite desplegarlo en CPU, CUDA, HIP, Vulkan, OpenCL y Hexagon HTP.

El modelo resuelve transcripcion de voz a texto con marcas de tiempo a nivel de palabra (resolucion de 10 ms) y soporte para 14 idiomas, incluyendo espanol. Incorpora una alineacion CTC condicional de 80 ms mediante Viterbi y una cabeza de deteccion de limites de palabra basada en convolucion dilatada de 6 bloques en la capa 24. La cuantizacion Q4_0 reduce el peso a 1,25 GB, lo que lo hace viable en hardware de consumo.

Su relevancia actual radica en que ofrece un reconocedor multilingue de tamano medio (2,15B) con marcas de tiempo precisas y licencia permisiva, empaquetado en un unico fichero GGUF de 1,2 GB que se puede ejecutar sin GPU dedicada. La publicacion es muy reciente (8 de diciembre de 2026) y no registra descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (codificador, 48 capas) + transformador GQA (decodificador, 8 capas) |
| Parametros totales | 2.147.056.519 (2,15B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (unico fichero publicado); capas concretas en F16 y F32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (runtime speech.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo combina un codificador FastConformer de 48 capas con un decodificador transformador de 8 capas que emplea atencion de consultas agrupadas (GQA). La entrada de audio se procesa mediante un frontend log-mel de 128 bins. El reconocimiento se apoya en una cabeza CTC auxiliar situada en la capa 8 y en una cabeza de limites de palabra de 6 bloques de convolucion dilatada en la capa 24, que produce marcas de tiempo con resolucion de 10 ms. La alineacion CTC condicional de 80 ms se resuelve mediante Viterbi.

La version GGUF se genero en dos pasos: primero una conversion sin perdida del modelo base (commit `48365bd792a8542f8a833ee468c261106a9dc80d`) a F32 en el formato `cohere-transcribe` de speech.cpp, y despues una cuantizacion Q4_0 mediante una busqueda coordinada de 9 pasos por bloque de 32 elementos que minimiza el error cuadratico de reconstruccion. Se mantienen en F16 los embeddings del tokenizador del decodificador (`[1024, 16384]`) y en F32 las convoluciones, normalizaciones y la cabeza de limites de palabra. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Transcripcion de voz a texto (ASR) en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Marcas de tiempo a nivel de palabra con resolucion de 10 ms gracias a la cabeza de convolucion dilatada.
- Alineacion CTC condicional de 80 ms mediante Viterbi, que mejora la precision temporal en audio multiturno y conversacional.
- Procesamiento de audio multihablante y reuniones (evaluado sobre AMI).
- Ejecucion nativa en multiples backends: CUDA, HIP, Vulkan, OpenCL, Hexagon HTP y CPU.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio generativo; es un modelo exclusivamente de reconocimiento del habla.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo maneja audio multihablante con marcas de tiempo de 10 ms (recall del 91,0% y error absoluto medio de 46,7 ms en AMI), lo que permite generar actas con atribucion temporal precisa de cada intervencion.
- Subtitulado automatico: la resolucion temporal de 10 ms y la alineacion CTC permiten generar subtitulos sincronizados en 14 idiomas, adecuados para plataformas de video y accesibilidad.
- Atencion al cliente por voz: transcripcion de llamadas en espanol, ingles, portugues y otros idiomas con WER bajo en FLEURS (2,34% en es_419, 4,32% en en_us), util para analitica de conversaciones y control de calidad.
- Despliegue en dispositivo (edge): el fichero Q4_0 de 1,25 GB y el soporte de Hexagon HTP y CPU permiten ejecutar la transcripcion localmente en moviles, portatiles o sistemas embebidos sin conexion a la nube.
- Indexacion y busqueda de audio: la transcripcion con marcas de tiempo facilita la creacion de indices buscables sobre archivos de audio y video, con recuperacion por fragmento temporal.
- Generacion de documentacion clinica o legal: transcripcion en espanol y otros idiomas europeos con licencia Apache-2.0, apta para entornos con requisitos de privacidad donde el audio no puede salir del dispositivo.
- Analisis de reuniones en ingles tecnico: el rendimiento en SLURP (10,73% WER) y LibriSpeech test-other (3,09% WER) lo hace util para comandos de voz y dominio conversacional controlado.

## Benchmarks y rendimiento

Resultados publicados para la cuantizacion Q4_0 (1.050 clips + alineacion de reuniones AMI):

| Dataset | Metrica | Q4_0 (1,25 GB) |
|---|---|---|
| LibriSpeech test-other | WER | 3,09% |
| FLEURS en_us | WER | 4,32% |
| FLEURS de_de | WER | 5,34% |
| FLEURS pt_br | WER | 4,11% |
| FLEURS it_it | WER | 2,96% |
| FLEURS fr_fr | WER | 3,39% |
| FLEURS es_419 | WER | 2,34% |
| SLURP | WER | 10,73% |
| EdAcc | WER | 22,71% |
| AMI ES2002a (75 s, multihablante, marcas de 10 ms) | Recall / MedAE / MAE | 91,0% / 16,0 ms / 46,7 ms |

No se proporcionan resultados del modelo base sin cuantizar ni comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,25 GB para el fichero Q4_0; el runtime anade overhead adicional segun el backend.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; funcionan tarjetas de consumo como RTX 3060, RTX 4060 o superiores. Para mayor throughput, A100 o H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en CPU.
- Opciones de despliegue: runtime speech.cpp con backends CUDA, HIP, Vulkan, OpenCL, Hexagon HTP y CPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son runtimes orientados a modelos de lenguaje, no a ASR con esta arquitectura).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, el modelo se situa en la categoria de reconocedores ASR multilingues de tamano medio (2,15B) con marcas de tiempo, comparable en planteamiento a otros sistemas ASR basados en Conformer, pero la comparacion de parametros, contexto, rendimiento y licencia con alternativas concretas queda como "no disponible".

## Limitaciones y advertencias

- El WER en EdAcc es elevado (22,71%), lo que sugiere un rendimiento limitado en dominios con acentos o ruido no representados en el entrenamiento.
- El WER en SLURP (10,73%) indica menor precision en comandos de voz y dominio conversacional controlado frente a lectura limpia.
- No se dispone de informacion sobre sesgos demograficos, acentos o variedades dialectales; el rendimiento en es_419 (2,34%) no garantiza un comportamiento equivalente en todas las variantes del espanol.
- Riesgo de alucinacion y errores de sustitucion en audio con ruido, solapamiento de hablantes o vocabulario tecnico.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base; conviene verificar las condiciones del modelo original CohereLabs/cohere-transcribe-2.0.
- La cuantizacion Q4_0 puede degradar ligeramente la precision frente al modelo base en F32; no se publican metricas del base para cuantificar la diferencia.
- El modelo es exclusivamente ASR: no soporta generacion de texto libre, tool calling ni agentes.
- Repositorio con 0 descargas y 0 valoraciones: no hay evidencia de uso en produccion ni validacion comunitaria independiente.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/empyrealworks/Cohere-Transcribe-2.0-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Runtime speech.cpp (arquitectura `cohere-transcribe`): no disponible en la informacion proporcionada
- Paper, blog o demo oficial: no disponible en la informacion proporcionada
