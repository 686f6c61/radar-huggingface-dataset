# Helsinki-NLP/opus-mt-bcl-en

## Resumen

opus-mt-bcl-en es un modelo de traduccion automatica neuronal desarrollado por el grupo Helsinki-NLP (Universidad de Helsinki) dentro del proyecto OPUS-MT. Traduce del bcl (bicolano, una lengua filipina hablada principalmente en la region de Bicol, en Filipinas) al ingles. El modelo forma parte de la familia OPUS-MT, un conjunto de modelos de traduccion entrenados sobre el corpus OPUS y publicados de forma abierta con licencia Apache 2.0.

Se trata de un modelo texto a texto basado en la arquitectura transformer-align de MarianNMT, con preprocesado de normalizacion y segmentacion mediante SentencePiece. El repositorio ocupa 0,9 GB e incluye pesos en formatos compatibles con las librerias transformers (PyTorch y TensorFlow). Es relevante para tareas de traduccion de bajo recurso, donde el bicolano cuenta con pocos recursos linguisticos digitales y la disponibilidad de un modelo abierto y desplegable localmente facilita la integracion en pipelines de traduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (transformer-align de MarianNMT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bcl (bicolano) como origen; en (ingles) como destino |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch y TensorFlow (repositorio transformers); existe descarga de pesos originales en ZIP |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer-align implementada en MarianNMT, un encoder-decoder de traduccion neuronal. El preprocesado combina normalizacion de texto y tokenizacion mediante SentencePiece. El entrenamiento se realizo sobre el corpus OPUS, un agregado de corpus paralelos multilingues, en el par de idiomas bcl-en.

El modelo fue publicado en febrero de 2020 (pesos originales opus-2020-02-11) y subido al hub de Hugging Face en marzo de 2022. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO, que en modelos de traduccion de esta familia normalmente no se emplean.

## Capacidades

- Traduccion automatica de texto del bicolano al ingles.
- Generacion de texto secuencia a secuencia monotarea (traduccion).
- Procesamiento de texto a nivel de oraciones o fragmentos cortos, con normalizacion y SentencePiece.
- No dispone de capacidades de razonamiento generico, generacion de codigo, matematicas ni vision.
- No soporta tool calling, function calling ni comportamiento de agente.
- Capacidad multilingue limitada al par bcl-en.
- Compatible con la API de transformers (pipeline de traduccion) y con endpoints compatibles.

## Casos de uso

- Traduccion de contenido digital en bicolano a ingles para publicacion en plataformas internacionales: el modelo permite convertir articulos, blogs y noticias escritas en bicolano a ingles de forma automatica y desplegable localmente.
- Localizacion de interfaces y documentacion: traduccion de cadenas de texto de aplicaciones y manuales de usuario del bicolano al ingles para equipos de desarrollo que operan en Filipinas.
- Procesamiento de corpus para investigacion linguistica: traduccion masiva de textos en bicolano a ingles para su analisis en estudios de linguistica computacional o sociolinguistica.
- Atencion al ciudadano y servicios publicos: traduccion de formularios, avisos y comunicaciones administrativas en bicolano al ingles para integrarlas en sistemas de gestion publica.
- Moderacion y analisis de contenido: preprocesado de comentarios y publicaciones en bicolano traduciendolos a ingles para aplicar modelos de analisis de sentimiento o clasificacion entrenados en ingles.
- Construccion de datasets paralelos: generacion de traducciones automaticas bcl-en como paso preliminar para la creacion de corpus etiquetados de bajo recurso.
- Integracion en pipelines de traduccion multilingue: uso como componente especializado del par bcl-en dentro de sistemas de traduccion que cubran varias lenguas de Filipinas.

## Benchmarks y rendimiento

Resultados publicados en la model card del autor:

| Testset | BLEU | chr-F |
|---|---|---|
| JW300.bcl.en | 56.1 | 0.697 |

No se han publicado resultados de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,9 GB, lo que sugiere que la inferencia en precision completa cabe en GPUs con pocos gigabytes de memoria.
- GPU recomendadas: no disponibles datos especificos. Por el tamano del repositorio, el modelo es ejecutable en GPU consumer (por ejemplo, RTX 3060, RTX 4090) y tambien en CPU para cargas moderadas.
- Cabe en GPU consumer: si, segun el tamano del repositorio (0,9 GB), aunque no se proporciona el desglose exacto de pesos.
- Opciones de despliegue: libreria transformers (PyTorch o TensorFlow) mediante el pipeline de traduccion; el tag endpoints_compatible indica compatibilidad con endpoints de inferencia. No se mencionan opciones como vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma familia o del mismo par de idiomas. Como referencia general, el proyecto OPUS-MT publica modelos equivalentes para otros pares de lenguas de bajo recurso, pero no se incluyen aqui metricas ni especificaciones de esos modelos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opus-mt-bcl-en | no disponible | no disponible | BLEU 56.1 en JW300.bcl.en | apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse sobre corpus OPUS, puede heredar los sesgos de las fuentes.
- Riesgo de alucinacion: como todo modelo de traduccion neuronal, puede producir traducciones inexactas, omisiones o invenciones en textos largos o con vocabulario fuera del dominio.
- Limitaciones de contexto o idioma: no se especifica la longitud maxima de contexto; el modelo esta disenado para oraciones o fragmentos, no para documentos largos sin segmentacion previa. El par bcl-en es de bajo recurso, por lo que la calidad puede degradarse fuera de dominios similares a los del corpus de entrenamiento.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial con las condiciones de atribucion y aviso propias de la licencia.
- Caveats para produccion: el rendimiento se ha evaluado en un unico testset (JW300.bcl.en); conviene validar la calidad en datos propios antes de desplegar. No se proporcionan datos de latencia, throughput ni requisitos exactos de memoria, por lo que el dimensionamiento debe medirse en el entorno de destino.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-bcl-en
- README del modelo en el repositorio OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/bcl-en/README.md
- Pesos originales: https://object.pouta.csc.fi/OPUS-MT-models/bcl-en/opus-2020-02-11.zip
- Traducciones del test set: https://object.pouta.csc.fi/OPUS-MT-models/bcl-en/opus-2020-02-11.test.txt
- Puntuaciones del test set: https://object.pouta.csc.fi/OPUS-MT-models/bcl-en/opus-2020-02-11.eval.txt
- Articulo de citacion: https://doi.org/10.1007/s10579-023-09704-w
