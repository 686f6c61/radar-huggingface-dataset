# Helsinki-NLP/opus-mt-af-sv

## Resumen

opus-mt-af-sv es un modelo de traduccion automatica neuronal del proyecto OPUS-MT, desarrollado por el grupo Helsinki-NLP de la Universidad de Helsinki. Su tarea es la traduccion de texto de afrikaans (af) a sueco (sv), un par de idiomas de bajos recursos que no suelen estar cubiertos por los modelos multilingues comerciales.

Se trata de un modelo seq2seq basado en la arquitectura transformer-align de Marian, entrenado sobre datos del corpus OPUS con preprocesamiento de normalizacion y tokenizacion mediante SentencePiece. El modelo se distribuye en formato de libreria transformers (pesos PyTorch y TensorFlow) y el repositorio ocupa aproximadamente 0,9 GB.

Su relevancia radica en que ofrece una solucion de traduccion ligera, con licencia Apache 2.0 y despliegue sencillo, para una direccion de traduccion concreta (af→sv) que cubre las necesidades de organizaciones suecas que publican contenido en afrikaans o de pipelines de localizacion que necesitan traducir documentacion hacia el sueco sin depender de APIs de pago.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq (transformer-align, Marian) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Afrikaans (origen), sueco (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos PyTorch y TensorFlow (libreria transformers); pesos originales en opus-2020-01-08.zip |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura transformer-align de Marian, un encoder-decoder estandar con atencion, optimizado para traduccion automatica. El preprocesamiento combina normalizacion de texto y segmentacion en subpalabras con SentencePiece. El modelo se entreno como traduccion directa en la direccion af→sv sobre datos del corpus OPUS, con version de pesos original de enero de 2020 (opus-2020-01-08).

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del corpus ni el uso de tecnicas de ajuste como RLHF o DPO, algo habitual en modelos de traduccion MT. Tampoco se detallan innovaciones tecnicas especificas mas alla del pipeline estandar de OPUS-MT (normalizacion + SentencePiece + transformer-align).

## Capacidades

- Traduccion de texto de afrikaans a sueco.
- Generacion de texto traducido a nivel de documento o parrafo (seq2seq).
- Procesamiento por lotes de frases o parrafos mediante la libreria transformers.
- Compatible con la pipeline de traduccion de transformers y con endpoints desplegables.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, vision ni audio (es un modelo de traduccion exclusivamente textual).
- No se declara soporte de capacidades multilingues adicionales: el modelo esta especializado en el par af→sv.

## Casos de uso

- Localizacion de documentacion corporativa: traduccion de manuales y documentacion tecnica escrita en afrikaans al sueco para empresas suecas o nórdicas que operan en Sudafrica y necesitan versionar contenido en sueco. El modelo puede procesarse por lotes en un pipeline de localizacion.
- Traduccion de contenido web y editorial: integracion en CMS o generadores de sitios para traducir articulos o paginas en afrikaans al sueco antes de una revision humana posterior.
- Pipelines de investigacion en traduccion automatica: uso como modelo de referencia para comparar rendimiento en pares de idiomas de bajos recursos, dado que es publico, ligero y con pesos reproducibles.
- Traduccion de comunicaciones de clientes: procesamiento de tickets o correos de usuarios de habla afrikaans hacia sueco para su revision por un equipo de soporte sueco. Se recomienda revision humana por las limitaciones del modelo en dominios especializados.
- Generacion de subtitulos y contenido multimedia: traduccion de transcripciones en afrikaans al sueco como paso previo a la localizacion de videos o podcasts.
- Aplicaciones educativas y de traduccion asistida: integracion en herramientas de estudio de idiomas o memoria de traduccion, permitiendo al usuario corregir la salida del modelo.

## Benchmarks y rendimiento

| Testset | BLEU | chr-F |
|---|---|---|
| JW300.af.sv | 40.4 | 0.599 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo de traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Dado el tamano del repositorio (0,9 GB) que incluye pesos en PyTorch y TensorFlow, se espera que los pesos del modelo ocupen una fraccion de ese espacio, pero no se confirma un valor concreto.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; el tamano del repositorio sugiere que podria ejecutarse en GPU de consumo, pero no se dispone de confirmacion.
- Opciones de despliegue: libreria transformers (pipeline translation), endpoints compatibles (tag endpoints_compatible), servidores de inferencia basados en transformers como TGI o vLLM no confirmados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (traduccion af→sv de bajos recursos) para establecer una comparativa con numeros concretos.

| Modelo | Par de idiomas | Parametros | Contexto | BLEU (JW300) | Licencia |
|---|---|---|---|---|---|
| opus-mt-af-sv | af→sv | No disponible | No disponible | 40.4 | Apache 2.0 |
| Otros modelos OPUS-MT para pares de bajos recursos | No disponible | No disponible | No disponible | No disponible | Apache 2.0 en general |

## Limitaciones y advertencias

- Riesgo de alucinacion y errores de traduccion en dominios especializados (tecnico, legal, medico) no cubiertos por el corpus OPUS.
- Sesgos potenciales derivados de la composicion de los datos de entrenamiento (OPUS, mayoritariamente textos paralelos de dominios concretos).
- Ventana de contexto y capacidades de documento no especificadas; probablemente limitada a frases o parrafos cortos.
- Especializacion estricta en af→sv: no traduce otras direcciones ni otros pares de idiomas.
- Licencia Apache 2.0 permitida para uso comercial, con obligacion de incluir aviso de licencia y atribucion.
- Disponibilidad escasa en la comunidad (85 descargas, 0 likes a la fecha de consulta) y actualizacion reciente del repositorio; el modelo procede de 2020.
- No dispone de soporte de tool calling, agentes ni otras capacidades fuera de la traduccion textual.
- Se recomienda revision humana en produccion para garantizar calidad en contenidos sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-af-sv
- OPUS-MT readme del par af-sv: https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/af-sv/README.md
- Pesos originales: https://object.pouta.csc.fi/OPUS-MT-models/af-sv/opus-2020-01-08.zip
- Traducciones del test set: https://object.pouta.csc.fi/OPUS-MT-models/af-sv/opus-2020-01-08.test.txt
- Puntuaciones del test set: https://object.pouta.csc.fi/OPUS-MT-models/af-sv/opus-2020-01-08.eval.txt
- Articulo de referencia (Democratizing neural machine translation with OPUS-MT): https://doi.org/10.1007/s10579-023-09704-w
