# Helsinki-NLP/opus-mt-tc-big-itc-eu

## Resumen

`opus-mt-tc-big-itc-eu` es un modelo de traduccion automatica neuronal (NMT) desarrollado por el grupo de investigacion en tecnologia del lenguaje de la Universidad de Helsinki (Helsinki-NLP) dentro del proyecto OPUS-MT y del Tatoeba Translation Challenge. Traduce desde lenguas italicas (frances, italiano y espanol) hacia euskera (eu), con el par espanol-euskera (spa-eus) como par evaluado y documentado en la model card.

El modelo emplea la configuracion `transformer-big` de Marian NMT, con 234.678.851 parametros de pesos completos, tokenizacion SentencePiece con vocabularios de 32.000 simbolos por direccion (spm32k,spm32k) y pesos distribuidos en formato safetensors, PyTorch y TensorFlow. No es un modelo generativo de proposito general: es un traductor dedicado, sin ventana de contexto conversacional, que se aplica a frases o segmentos de texto.

Su relevancia actual reside en dos factores: el euskera es una lengua de bajos recursos computacionales y este modelo proporciona un traductor abierto con licencia dual Apache 2.0 / CC-BY 4.0, y el par espanol-euskera es el de mayor volumen de trabajo institucional en el Pais Vasco, lo que lo convierte en una pieza util de infraestructura para desarrolladores que despliegan capacidades de traduccion en aplicaciones reales sin depender de API propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq (Marian NMT, configuracion transformer-big) |
| Parametros totales | 234.678.851 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (modelo orientado a traduccion por segmento oracional) |
| Tipos de cuantizacion | no disponible (pesos nativos en punto flotante; soporta conversion externa a GGUF/ONNX mediante herramientas de terceros) |
| Idiomas soportados | fuente: fr, it, es; destino: eu; par evaluado: es-eu |
| Licencia | Apache 2.0 o CC-BY 4.0 |
| Formato de pesos | safetensors, PyTorch y TensorFlow (repo de 2,5 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura encoder-decoder de Marian NMT, implementacion en C++ de transformadores seq2seq, con la configuracion `transformer-big`: dimensiones de embedding ampliadas y mayor numero de cabezas de atencion respecto a las variantes base (`transformer-small` y `transformer`). Es un modelo denso, sin capas dispersas ni mecanismos MoE, pensado para decodificacion autoregresiva token a token con beam search.

Los datos de entrenamiento proceden del corpus OPUS en la version `opusTCv20210807`, gestionada mediante los procedimientos de la cadena de entrenamiento OPUS-MT-train. El preprocesamiento utiliza SentencePiece con vocabularios separados de 32.000 tokens para fuente y destino. Los pesos originales se liberaron el 23 de julio de 2022 como `opusTCv20210807_transformer-big_2022-07-23.zip` y se convirtieron a PyTorch y safetensors para su uso con la libreria transformers. La informacion disponible no especifica el numero de tokens de entrenamiento ni si se aplicaron fases de ajuste por RLHF o DPO; estas tecnicas no son habituales en modelos Marian de traduccion supervisada.

## Capacidades

- Traduccion automatica de frances, italiano y espanol hacia euskera, con el par espanol-euskera como principal.
- Generacion de texto condicionada a la tarea de traduccion (pipeline `text2text-generation` de transformers).
- Ejecucion offline en local mediante bibliotecas abiertas, sin llamadas a servicios externos.
- Compatibilidad con el pipeline `translation` de transformers y con `MarianMTModel`.
- Punto de acceso compatible con los endpoints de Hugging Face Inference.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de chat ni un agente.
- No incluye capacidades multimodales (vision, audio) ni modo de pensamiento.

## Casos de uso

- Traduccion de contenido institucional y administrativo: el Gobierno vasco y las administraciones locales publican documentacion en espanol que debe ofrecerse en euskera. El modelo puede integrarse en un flujo de reescritura por segmentos para producir borradores que luego revise un linguista.
- Localizacion de interfaces web y aplicaciones moviles: para cadenas cortas y breves, un modelo Marian dedicado permite generar variantes en euskera de forma rapida y a bajo coste, sin la latencia de un servicio en la nube.
- Traduccion en herramientas de comunicacion interna: clasificacion previa del idioma de origen (fr, it o es), envio al modelo y renderizado del resultado en mensajeria empresarial, permitiendo que equipos con miembros vascoparlantes se comuniquen sin intermediarios.
- Procesamiento de subtitulos y transcripciones para formacion lingüistica: al traducir el espanol al euskera en lotes, se les puede aplicar un post-procesado (glosarios, reglas ortograficas) que enriquece los materiales didacticos.
- Enriquecimiento de corpus paralelos: el modelo se presta a generar traducciones sinteticas que luego se filtran por puntuacion y se usan para entrenar modelos de reconocimiento o de clasificacion de bajo recurso.
- Ejecucion en entornos sin conectividad: su tamano de 2,5 GB y su disponibilidad como safetensors permiten empaquetarlo en imagenes Docker para despliegue en sedes con red restringida, como hospitales o centros educativos.
- Traduccion de catalogos de productos y fichas tecnicas: la traduccion por segmentos de textos repetitivos y terminologicamente acotados produce resultados consistentes y permite aplicar una memoria de traduccion posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Par | Test set | BLEU | chr-F | Oraciones | Palabras |
|---|---|---|---|---|---|
| spa-eus | tatoeba-test-v2021-08-07 | 32.4 | 0.60699 | 1850 | 10945 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en punto flotante de 32 bits: aproximadamente 1,2-1,5 GB para los pesos (234,7 millones de parametros a 4 bytes) mas el estado de decodificacion y los buffers de atencion.
- VRAM estimada en punto flotante de 16 bits: aproximadamente 600-800 MB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM. Las RTX 3060, RTX 4060, RTX 3090, RTX 4090, A100 y H100 cubren de sobra el modelo; el cuello de botella no sera la memoria, sino el rendimiento de decodificacion.
- Cabe en GPU de consumo: si, en cualquier GPU moderna de gama media o superior, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` con `MarianMTModel` o el pipeline `translation`; servidores de inferencia compatibles con transformers (por ejemplo, Text Generation Inference para modelos seq2seq); exportacion a ONNX y a GGUF mediante herramientas externas para ejecucion con llama.cpp u Ollama (la informacion disponible no documenta recetas oficiales para estas rutas).
- Latencia y throughput: no disponibles en la informacion proporcionada. Con lotes pequenos y beam search de 4 haces, el rendimiento tipico de un transformer-big en GPU moderna suele situarse en cientos de oraciones por segundo, pero se trata de una estimacion no verificada, no de un dato publicado.

## Comparativa con modelos similares

La informacion disponible no incluye comparativas con otros modelos. En el propio proyecto OPUS-MT convive la familia `opus-mt-tc-big` (variantes multilingues) con la version especifica `opus-mt-es-eu`, pero la model card no proporciona datos comparativos de rendimiento entre ellas. Se recomienda consultar `benchmark_results.txt` y `benchmark_translations.zip` del repositorio OPUS-MT para comparar variantes del mismo autor.

| Modelo | Parametros | Contexto | BLEU spa-eus | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opus-mt-tc-big-itc-eu | 234,7 M | no disponible | 32.4 (Tatoeba v2021-08-07) | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| Otras variantes OPUS-MT spa-eu | no disponible | no disponible | no disponible | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| Modelos NMT propietarios | no disponible | no disponible | no disponible | Propietaria | API comercial |

## Limitaciones y advertencias

- Sesgos y contenido nocivo: el modelo se entrena con corpus publicos de OPUS que pueden contener contenido ofensivo, estereotipos historicos y sesgos de genero; la model card lo advierte explicitamente.
- Riesgo de alucinacion: al ser un traductor seq2seq con decodificacion autoregresiva, fuera de dominio o con frases muy largas puede producir omisiones, repeticiones o traducciones inventadas, especialmente con terminologia tecnica no vista.
- Limitaciones de contexto: el modelo no gestiona ventanas conversacionales; el rendimiento cae cuando las entradas superan la longitud tipica de frase. Debe segmentarse el texto antes de traducirlo.
- Limitaciones de idioma: solo cubre el par espanol-euskera como par documentado; los pares frances-euskera e italiano-euskera estan listados como fuentes de entrenamiento, pero no se publican metricas para ellos, por lo que su calidad es incierta.
- Restricciones de licencia: la licencia dual Apache 2.0 / CC-BY 4.0 exige mantener el aviso de atribucion a Helsinki-NLP si se emplea el modelo en produccion; revise el texto completo de ambas para el uso comercial concreto.
- Caveat de evaluacion: el BLEU y el chr-F son resultados no verificados por el autor y proceden de un test set de 1.850 oraciones; pueden no representar el rendimiento en dominios especializados (legal, medico, tecnico).
- Calidad lingьistica del euskera: conviene pasar los resultados por correccion ortografica o por una memoria de traduccion, dado que el euskera tiene una morfologia aglutinante compleja y los corpus paralelos disponibles son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-itc-eu
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Repositorio de entrenamiento OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Documentacion de MarianMT en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- README del par itc-eus: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/itc-eus/README.md
- Corpus OPUS: https://opus.nlpl.eu/
- Modelo original (MarianNMT): https://object.pouta.csc.fi/Tatoeba-MT-models/itc-eus/opusTCv20210807_transformer-big_2022-07-23.zip
- Traducciones del test set: https://object.pouta.csc.fi/Tatoeba-MT-models/itc-eus/opusTCv20210807_transformer-big_2022-07-23.test.txt
- Puntuaciones del test set: https://object.pouta.csc.fi/Tatoeba-MT-models/itc-eus/opusTCv20210807_transformer-big_2022-07-23.eval.txt
- Articulo OPUS-MT (EAMT 2020): https://aclanthology.org/2020.eamt-1.61/
- Articulo Tatoeba Translation Challenge (WMT 2020): https://aclanthology.org/2020.wmt-1.139/
