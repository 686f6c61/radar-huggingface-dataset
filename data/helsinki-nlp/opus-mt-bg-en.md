# Helsinki-NLP/opus-mt-bg-en

## Resumen

opus-mt-bg-en es un modelo de traduccion automatica neuronal del búlgaro al inglés desarrollado por el grupo Helsinki-NLP (Language Technology Research Group) de la Universidad de Helsinki, dentro del proyecto OPUS-MT. Es un modelo de tipo seq2seq basado en arquitectura transformer-align, especializado en una unica direccion de traduccion (bg → en) y entrenado sobre corpus paralelos del proyecto OPUS.

La relevancia del modelo radica en su caracter open source con licencia Apache 2.0 y su ligero tamano (el repositorio ocupa aproximadamente 0.9 GB, lo que sugiere un modelo de tipo base/small de MarianMT), lo que permite desplegarlo en entornos con recursos limitados sin la dependencia de APIs comerciales de traduccion. Es una opcion contrastada y reproducible para pipelines de traduccion de texto búlgaro a inglés, con preprocesamiento propio (normalizacion y SentencePiece) y resultados publicados en el conjunto de evaluacion Tatoeba.

El proyecto OPUS-MT agrupa cientos de modelos de traduccion entrenados con herramientas de la libreria MarianNMT, pensados para democratizar la traduccion automatica neuronal en pares de idiomas con menos recursos. La ficha se basa exclusivamente en la informacion disponible en el repositorio y la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-align (seq2seq, MarianNMT) |
| Parametros totales | No disponible (repo de 0.9 GB; no se indica el recuento exacto de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en precision completa/estandar; cuantizaciones adicionales no documentadas) |
| Idiomas soportados | Búlgaro (origen) → inglés (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors/PyTorch (libreria transformers); disponible tambien conversion TensorFlow (tag `tf`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer-align de tipo encoder-decoder, la variante de MarianNMT para traduccion con alineamiento de atencion. El preprocesamiento consistye en normalizacion del texto de entrada seguida de tokenizacion con SentencePiece. El entrenamiento se realizo sobre datos del proyecto OPUS, el conjunto de corpus paralelos multilingues de la Universidad de Helsinki.

No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion pormenorizada del dataset ni si se aplico tecnicas de RLHF o fine-tuning con preferencias. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Los pesos originales estan publicados como archivo `opus-2019-12-18.zip` en el repositorio del proyecto, junto con las salidas de traduccion y las puntuaciones del conjunto de test.

## Capacidades

- Traduccion de texto unidireccional de búlgaro a inglés.
- Traduccion a nivel de oracion y de documento (seq2seq, entrada texto plano).
- Preprocesamiento integrado: normalizacion y SentencePiece.
- Compatible con el pipeline `translation` de la libreria transformers.
- Disponible en formato PyTorch y TensorFlow (tags `pytorch` y `tf`).
- Uso mediante inference endpoints compatible (tag `endpoints_compatible`).
- No soporta tool calling, function calling ni comportamiento de agente.
- No soporta vision, audio ni modalidades multimodales.
- No dispone de modo de razonamiento (thinking mode) ni de capacidades multilingues fuera del par búlgaro-inglés.

## Casos de uso

- Traduccion de документаcion tecnica: el modelo puede traducir articulos, manuales y guias escritas en búlgaro al inglés para incorporarlas a bases de conocimiento internas, al ser un modelo ligero desplegable en servidores modestos.
- Localizacion de contenido web: integrado como paso en pipelines de generacion de sitios multilingues para traducir paginas de producto, descripciones y textos de interfaz del búlgaro al inglés.
- Procesamiento de correo y atencion al cliente: traduccion automatica de mensajes de usuarios búlgaros a inglés antes de pasarlos a un sistema de tickets o a un clasificador de intenciones.
- Enriquecimiento de datasets de investigacion: generacion de versiones en inglés de textos búlgaros de corpus academicos o periodisticos para analisis comparativos.
- Traduccion de noticias y boletines: procesamiento por lotes de articulos de medios búlgaros para su distribucion en ingles en boletines o agregadores.
- Subtitulado y transcripcion traducida: combinado con un sistema ASR que transcriba búlgaro, el modelo traduce las lineas al ingles para generar subtitulos.
- Traduccion en aplicaciones de mensajeria: integrado en un servicio de chat para ofrecer traduccion bajo demanda de mensajes de un interlocutor búlgaro.

## Benchmarks y rendimiento

| Conjunto de test | BLEU | chr-F |
|---|---|---|
| Tatoeba.bg.en | 59.4 | 0.727 |

No se han publicado en la informacion disponible resultados adicionales de benchmarks como MMLU, HumanEval o GSM8K (no son aplicables a un modelo de traduccion). La unica metrica documentada es la de traduccion sobre el conjunto Tatoeba.

## Requisitos de hardware

- VRAM estimada para inferencia: dado el tamano del repositorio (0.9 GB), el modelo cabe en GPUs consumer de gama media con 4-8 GB de VRAM; la inferencia en CPU tambien es viable para cargas moderadas.
- GPU recomendadas: cualquier GPU con al menos 8 GB (RTX 2070, RTX 3060, RTX 4090) para lotes pequenos; A100 o H100 para despliegues de alto throughput.
- Cabe en GPU consumer: si, incluidas GPUs de gama media con 4-8 GB (con posible cuantizacion adicional, aunque no documentada).
- Opciones de despliegue: transformers (pipeline `translation`), inference endpoints compatibles, servidores basados en PyTorch o TensorFlow; no se documentan integraciones especificas con vLLM, llama.cpp u Ollama (el modelo es encoder-decoder, no decoder-only, por lo que llama.cpp no es la opcion habitual).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Helsinki-NLP/opus-mt-bg-en | Transformer-align (seq2seq) | bg → en | Apache 2.0 | Hugging Face, 5483 descargas |
| Helsinki-NLP/opus-mt-en-bg | Transformer-align (seq2seq) | en → bg | Apache 2.0 (proyecto OPUS-MT) | Hugging Face (direccion inversa) |
| Otros modelos del proyecto OPUS-MT (pares relacionados) | Transformer-align | Diversos pares | Apache 2.0 | Hugging Face |
| MarianMT multilingue (Helsinki-NLP) | Transformer | Multiples idiomas | Licencias variables segun modelo | Hugging Face |

No se dispone en la informacion proporcionada de comparativas cuantitativas con modelos alternativos especificos (por ejemplo, sistemas comerciales o modelos de mayor tamano). Los modelos del proyecto OPUS-MT comparten arquitectura y enfoque; la eleccion entre ellos depende del par de idiomas y de los recursos de despliegue.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena sobre corpus OPUS, que pueden reflejar sesgos de genero, ideologicos o de dominio presentes en las fuentes; no se documenta una evaluacion especifica de sesgos.
- Riesgo de alucinacion: como cualquier modelo seq2seq, puede generar traducciones fluidas pero incorrectas, especialmente con frases ambiguas, jerga o nombres propios.
- Limitacion de idioma: soporta unicamente el par búlgaro-inglés; no debe usarse con otros pares sin validacion previa.
- Longitud de contexto: no documentada en la informacion disponible; las arquitecturas MarianNMT suelen estar limitadas a secuencias de longitud moderada, por lo que textos muy largos deben segmentarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los corpus OPUS subyacentes y las clausulas de atribucion.
- Caveats de produccion: la calidad puede degradarse en dominios muy especializados (legal, medico, tecnico) no representados en el corpus de entrenamiento; se recomienda evaluacion en datos propios antes de un despliegue critico.
- Disponibilidad: las descargas son moderadas (5483) y los likes muy bajos (2), lo que sugiere menor adopcion que otros pares mas populares del proyecto OPUS-MT.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-bg-en
- README del modelo OPUS-MT bg-en (GitHub): https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/bg-en/README.md
- Pesos originales: https://object.pouta.csc.fi/OPUS-MT-models/bg-en/opus-2019-12-18.zip
- Traducciones del conjunto de test: https://object.pouta.csc.fi/OPUS-MT-models/bg-en/opus-2019-12-18.test.txt
- Puntuaciones del conjunto de test: https://object.pouta.csc.fi/OPUS-MT-models/bg-en/opus-2019-12-18.eval.txt
- Articulo de referencia (Democratizing neural machine translation with OPUS-MT): https://doi.org/10.1007/s10579-023-09704-w
