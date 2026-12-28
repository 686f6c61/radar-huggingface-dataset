# Helsinki-NLP/opus-mt-be-es

## Resumen

`Helsinki-NLP/opus-mt-be-es` es un modelo de traduccion automatica neuronal del proyecto OPUS-MT, desarrollado por el grupo de investigacion de lenguaje natural de la Universidad de Helsinki. Su funcion es traducir texto de bielorruso (codigos `be` y `be_Latn`) a espanol (`es`), en un unico sentido. Resuelve el problema de la traduccion entre un par de idiomas de bajos recursos, un escenario donde los grandes modelos generalistas suelen fallar o alucinar por falta de datos.

El modelo pertenece a la familia de modelos del reto Tatoeba, publicados originalmente en junio de 2020 y portados a la libreria `transformers` en agosto de 2020. Sigue la arquitectura transformer-align, con preprocesado basado en normalizacion y SentencePiece con vocabularios de 4k tokens para origen y destino. Es un modelo pequeno (el repositorio ocupa 0,6 GB, lo que corresponde a unos 40-50 millones de parametros aproximadamente) y esta publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones relevantes.

Su relevancia actual radica en que sigue siendo una opcion ligera y desplegable en CPU para traduccion bielorruso-espanol, con calidad moderada segun sus propios benchmarks (BLEU 11,8 en Tatoeba). Es util como componente de pipelines multilingues donde no se dispone de GPU ni de un modelo de traduccion generativo de gran tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq (transformer-align, Marian) |
| Parametros totales | No disponible en la informacion proporcionada (repositorio de 0,6 GB) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos originales PyTorch) |
| Idiomas soportados | Bielorruso (`be`, `be_Latn`) como origen; espanol (`es`) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos PyTorch usuarios de `transformers` (no se menciona GGUF ni safetensors en la informacion disponible) |

## Arquitectura y entrenamiento

El modelo es un transformer seq2seq de traduccion unidireccional, identificado en la model card como `transformer-align`. Corresponde a la implementacion Marian usada en OPUS-MT, con normalizacion de texto y tokenizacion SentencePiece con vocabularios de 4k tokens (`spm4k,spm4k`) para origen y destino. El par de lenguas es unico y no multilingue: `src_multilingual: False` y `tgt_multilingual: False`, es decir, el modelo no maneja otros idiomas que no sean bielorruso y espanol.

Los datos de entrenamiento provienen del ecosistema OPUS y del reto Tatoeba, con fecha de entrenamiento de 2020-06-16. No se detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; en modelos de este tipo y tamano lo habitual es un entrenamiento supervisado estandar, pero no consta en los datos disponibles. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Traduccion de texto de bielorruso a espanol, en un unico sentido.
- Soporte de texto en alfabeto cirilico y de la variante latinizada `be_Latn` como entrada.
- Generacion de texto a nivel de frase o parrafo mediante la tarea `text2text-generation` de `transformers`.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- No tiene capacidades de razonamiento, codigo, matematicas, vision ni audio.
- No se indica soporte de tool calling ni de agentes.
- No se indica modo de pensamiento ni capacidad multilingue mas alla del par be-es.

## Casos de uso

- Traduccion de articulos y noticias bielorrusas a espanol en un blog o medio digital: el modelo traduce parrafo a parrafo y cabe en CPU, por lo que se puede integrar en un pipeline de publicacion automatizada.
- Subtitulado o localizacion de contenido bielorruso a espanol: al ser un modelo pequeno, procesa segmentos cortos (frases de subtitulo) con baja latencia en hardware modesto.
- Normalizacion de corpus para investigacion en linguistica contrastiva be-es: se puede usar para generar traducciones de referencia en un corpus Tatoeba ampliado.
- Traduccion asistida en entornos sin GPU: al caber en memoria de CPU, es adecuado para servidores pequenos o dispositivos edge donde no se puede desplegar un modelo generativo grande.
- Componente intermedio en pipelines multilingues: por ejemplo, traducir bielorruso a espanol antes de pasar el texto a un clasificador o a un sistema de analisis en espanol.
- Evaluacion comparativa de modelos OPUS-MT: sirve como linea base para medir mejoras de modelos mas recientes en el par be-es.

## Benchmarks y rendimiento

| Testset | BLEU | chr-F | Brevity penalty | Longitud de referencia |
|---|---|---|---|---|
| Tatoeba-test.bel.spa | 11,8 | 0,272 | 0,892 | 1412,0 |

No se han publicado mas resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 0,6 GB, por lo que un modelo de este tamano cabe holgadamente en menos de 1 GB de memoria en precision completa.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer es suficiente (RTX 3060, RTX 4090, etc.).
- Cabe en consumer GPU y tambien en CPU: el modelo es pequeno y esta disenado para ser ligero.
- Opciones de despliegue: `transformers` (libreria principal), y por la arquitectura Marian es compatible con `MarianNMT` de Hugging Face; no se mencionan `vLLM`, `llama.cpp`, `Ollama` ni `TGI` en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (BLEU be-es) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-be-es | No disponible (repo 0,6 GB) | No disponible | 11,8 (Tatoeba) | Apache 2.0 | Hugging Face, transformers |
| Helsinki-NLP/opus-mt-be-ru | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-be-en | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables be-es en la informacion proporcionada; la comparativa con alternativas de la misma tarea no esta disponible.

## Limitaciones y advertencias

- La calidad del modelo es moderada: un BLEU de 11,8 y un chr-F de 0,272 en Tatoeba indican que las traducciones son utiles pero no de calidad profesional; conviene revisar el resultado en usos de publicacion.
- Es un modelo unidireccional: solo traduce bielorruso a espanol, no espanol a bielorruso.
- No es multilingue: no admite idiomas distintos de be y es.
- No hay informacion sobre sesgos especificos, pero al entrenarse con datos OPUS y Tatoeba puede heredar sesgos de esos corpus.
- Riesgo de alucinacion: no hay datos explicitos; como todo modelo seq2seq, puede producir traducciones erroneas en frases fuera de dominio.
- La longitud de contexto no esta documentada, lo que dificulta planificar entradas largas.
- La licencia Apache 2.0 permite uso comercial sin restricciones relevantes.
- No se ha documentado soporte para cuantizacion GGUF, lo que limita el despliegue en herramientas como llama.cpp u Ollama sin conversion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-be-es
- README del modelo en el reto Tatoeba: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/bel-spa/README.md
- Pesos originales: https://object.pouta.csc.fi/Tatoeba-MT-models/bel-spa/opus-2020-06-16.zip
- Traducciones del test set: https://object.pouta.csc.fi/Tatoeba-MT-models/bel-spa/opus-2020-06-16.test.txt
- Puntuaciones del test set: https://object.pouta.csc.fi/Tatoeba-MT-models/bel-spa/opus-2020-06-16.eval.txt
- Paper de OPUS-MT (DOI): https://doi.org/10.1007/s10579-023-09704-w
