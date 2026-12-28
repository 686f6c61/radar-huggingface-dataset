# Helsinki-NLP/opus-mt-bg-it

## Resumen
`Helsinki-NLP/opus-mt-bg-it` es un modelo de traduccion automatica neuronal de origen a destino, búlgaro a italiano, desarrollado por el grupo de investigacion Helsinki-NLP (Universidad de Helsinki) dentro del proyecto OPUS-MT. Forma parte de la familia de modelos OPUS-MT entrenados sobre datos paralelos multilingues de OPUS y evaluados en el reto Tatoeba, y resuelve una tarea concreta y acotada: traducir texto de búlgaro a italiano.

El modelo emplea una arquitectura transformer completa de tipo encoder-decoder con preprocesamiento de normalizacion y tokenizacion SentencePiece (spm32k, con vocabularios independientes de 32 000 unidades para origen y destino). El repositorio ocupa aproximadamente 0,9 GB y se distribuye en formato compatible con la libreria `transformers` (pesos PyTorch y TensorFlow), lo que permite cargarlo con pipelines estándar de traduccion.

Su relevancia actual es la de una pieza ligera y de licencia permisiva (Apache 2.0) para traduccion especializada entre dos idiomas europeos con menor representacion en los modelos de traduccion comerciales. No es un modelo generativo general: es un traductor dedicado, con un contexto limitado a nivel de frase y sin capacidades de razonamiento ni de llamada a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (encoder-decoder, tipo Marian) |
| Parametros totales | no disponible (el repositorio pesa 0,9 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (traduccion a nivel de frase) |
| Tipos de cuantizacion | no disponible (pesos en precision completa; no se publican versiones cuantizadas) |
| Idiomas soportados | búlgaro (bg) como origen, italiano (it) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors / PyTorch y TensorFlow, segun la libreria `transformers` |

## Arquitectura y entrenamiento
El modelo es un transformer de tipo Marian, el framework de traduccion neuronal de Helsinki-NLP, configurado como encoder-decoder unidireccional (solo búlgaro a italiano). El preprocesamiento aplica normalizacion de texto seguida de tokenizacion SentencePiece con vocabularios de 32 000 piezas (`spm32k`) para origen y destino. Segun la model card, el modelo se porto a `transformers` en agosto de 2020 a partir de los pesos originales de OPUS, entrenados con fecha de julio de 2020.

El entrenamiento se llevo a cabo sobre datos paralelos del corpus OPUS, con la variante `bul_Latn` incluida en el conjunto de idiomas de origen. La model card no proporciona el numero de tokens de entrenamiento, la composicion exacta del dataset ni detalles sobre etapas de ajuste como RLHF o DPO (no es habitual en un modelo de traduccion de este tipo). La innovacion tecnica relevante es la propia sistematica de OPUS-MT: modelos de traduccion compactos, entrenados mayoritariamente sobre datos abiertos y liberados con licencia permisiva para democratizar la traduccion automatica.

## Capacidades
- Traduccion automatica de texto de búlgaro a italiano.
- Generacion de texto secuencia a secuencia (*text2text-generation*).
- Compatible con el pipeline `translation` de `transformers` y con frameworks de inferencia tipo Marian.
- No soporta tool calling, function calling ni agentes.
- No dispone de modo de razonamiento (*thinking*) ni de capacidades de vision o audio.
- No es un modelo multilingue general: solo cubre el par búlgaro-italiano.

## Casos de uso
- Traduccion de documentacion técnica interna: el modelo puede procesar frases o parrafos cortos de documentacion búlgara a italiano, integrándose en un script de preprocesamiento por lotes con el pipeline `translation` de `transformers`.
- Localizacion de contenido web: para sitios búlgaros que quieren ofrecer una version italiana, se puede encadenar el modelo con un pipeline de extraccion de frases y reensamblado, aprovechando el bajo coste de inferencia.
- Atencion al cliente en forma de correo electrónico: traduccion de mensajes recibidos en búlgaro a italiano para que un agente pueda revisarlos, siempre con supervision humana dado el riesgo de errores en frases largas.
- Subtitulado ligero: traduccion de dialogos cortos de búlgaro a italiano en herramientas de subtitulado; la longitud de frase encaja con el dise&#241;o del modelo.
- Investigacion en traduccion automatica: dataset y modelo de referencia para comparar sistemas NMT en el par bg-it, con BLEU y chrF publicados para reproducibilidad.
- Pipelines de analisis multilingue: traduccion previa al italiano de reseñas o comentarios en búlgaro para alimentar modelos de analisis de sentimiento entrenados en italiano.
- Prototipos de servidores de traduccion con Marian o PyTorch: el tamaño reducido del modelo y su licencia Apache 2.0 permiten desplegarlo en entornos con recursos limitados.

## Benchmarks y rendimiento

Segun la informacion proporcionada en la model card:

| Testset | BLEU | chr-F |
|---|---|---|
| Tatoeba-test.bul.ita | 43.1 | 0.653 |

No se han publicado mas resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 0,9 GB, por lo que la inferencia cabe en GPUs basicas; no se publican cifras exactas de VRAM.
- GPU recomendadas: cualquier GPU consumer reciente (por ejemplo GTX 1060 6 GB o superior, RTX 2060, RTX 3090/4090) puede ejecutar el modelo con holgura; tambien es posible ejecutarlo en CPU para volumenes modestos.
- Opciones de despliegue: `transformers` con el pipeline `translation`, servidores Marian, vLLM (no verificada la compatibilidad especifica), TorchServe o scripts de inferencia en PyTorch/TensorFlow.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Idiomas | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-bg-it | bg a it | no disponible | no disponible | Apache 2.0 | Hugging Face y OPUS |
| Helsinki-NLP/opus-mt-it-bg | it a bg | no disponible | no disponible | Apache 2.0 | no proporcionado en esta busqueda |
| Otros sistemas NMT multilingues (p. ej. modelos Marian o de produccion) | multiples | no disponible | no disponible | variable | no disponible |

No se dispone de datos comparativos detallados en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos de datos: al entrenarse con corpus OPUS, el modelo puede reflejar sesgos de genero, culturales o de dominio presentes en las fuentes.
- Riesgo de alucinacion: como todo sistema NMT, puede inventar terminos o mantener estructuras incorrectas en frases con terminologia tecnica o ambigua.
- Contexto limitado: dise&#241;ado para frases, no para documentos largos; las traducciones largas deben dividirse y reensamblarse con cuidado.
- Solo cubre búlgaro a italiano: no traduce al reves ni otros pares, y no es un modelo multilingue.
- Licencia Apache 2.0: permite uso comercial con atribucion; conviene revisar las condiciones de los datos OPUS de origen.
- Advertencia de produccion: para aplicaciones criticas se recomienda revisar la salida o combinar con un sistema de mayor calidad; el modelo no tiene version cuantizada publicada ni garantias de latencia.

## Enlaces
- [Modelo en Hugging Face](https://huggingface.co/Helsinki-NLP/opus-mt-bg-it)
- [OPUS readme (Tatoeba-Challenge)](https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/bul-ita/README.md)
- [Pesos originales (opus-2020-07-03.zip)](https://object.pouta.csc.fi/Tatoeba-MT-models/bul-ita/opus-2020-07-03.zip)
- [Test set translations](https://object.pouta.csc.fi/Tatoeba-MT-models/bul-ita/opus-2020-07-03.test.txt)
- [Test set scores](https://object.pouta.csc.fi/Tatoeba-MT-models/bul-ita/opus-2020-07-03.eval.txt)
- [Articulo: Democratizing neural machine translation with OPUS-MT](https://doi.org/10.1007/s10579-023-09704-w)
