# Helsinki-NLP/opus-mt-bi-fr

## Resumen
opus-mt-bi-fr es un modelo de traduccion automatica neuronal del proyecto OPUS-MT, desarrollado por el grupo de investigacion Helsinki-NLP (Universidad de Helsinki). Traduce del idioma bi (bisaya o bislama, segun la codificacion ISO 639-1) al frances. Pertenece a la familia de modelos Marian, entrenados con la arquitectura transformer-align sobre datos paralelos del corpus OPUS, con un preprocesamiento basado en normalizacion y segmentacion SentencePiece.

El modelo se enmarca en el esfuerzo de OPUS-MT por ofrecer traduccion neuronal abierta y democratizada para un gran numero de pares de idiomas, incluidos pares de bajos recursos. El repositorio ocupa 1,2 GB y se distribuye bajo licencia Apache 2.0, lo que permite su uso comercial y su integracion en pipelines de traduccion. Se publico en marzo de 2022 y cuenta con pesos compatibles con Transformers (PyTorch y TensorFlow) y con soporte de la libreria Marian.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-seq2seq (Marian, variante transformer-align) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bi (origen), fr (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos Marian originales (zip), PyTorch y TensorFlow via Transformers; safetensors no indicado |

## Arquitectura y entrenamiento
El modelo usa la arquitectura transformer-align de Marian, un encoder-decoder de tipo transformer pensado para traduccion neuronal. El preprocesamiento aplica normalizacion de texto y segmentacion con SentencePiece antes de pasar las frases por el modelo. Se entrena sobre el corpus OPUS, en concreto sobre datos paralelos bi-fr, aunque la model card no detalla el numero exacto de tokens ni la composicion del dataset.

No se menciona el uso de RLHF, DPO ni ajuste por preferencias. El entrenamiento sigue el procedimiento estandar de OPUS-MT para pares de idiomas de bajos recursos, con pesos originales publicados en el paquete opus-2020-01-20.zip del 20 de enero de 2020.

## Capacidades
- Traduccion automatica de texto del idioma bi al frances.
- Generacion de texto condicionada (text2text-generation) mediante pipeline de traduccion.
- Procesamiento a nivel de frase y de parrafo, con normalizacion y SentencePiece.
- Compatible con la libreria Transformers (PyTorch y TensorFlow) y con Marian.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agentes, al ser un modelo especializado de traduccion.
- No dispone de vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Traduccion de documentacion tecnica al frances: util para localizar contenido de baja difusion del bisaya al frances en entornos editoriales, aprovechando el modelo especifico del par.
- Traduccion de contenido web y foros: el modelo puede integrarse en un pipeline de procesamiento por lotes para traducir comentarios, noticias o entradas de blog del bi al frances.
- Localizacion de aplicaciones y software: insercion en un flujo de traduccion automatica con revision humana para cadenas de texto de producto.
- Investigacion en traduccion de bajos recursos: referencia para experimentos de machine translation sobre pares con pocos datos paralelos, comparando con otros modelos OPUS-MT.
- Enriquecimiento de corpus paralelos: uso para generar traducciones preliminares que luego se revisan y corrigen manualmente, ampliando datasets de validacion.
- Prototipado de servicios de traduccion: al ser ligero y con licencia Apache 2.0, sirve para validar flujos de traduccion en entornos de desarrollo antes de pasar a un modelo de mayor calidad.
- Traduccion asistida en entornos educativos: apoyo a estudiantes de bisaya y frances con traducciones de referencia de fragmentos cortos.

## Benchmarks y rendimiento
La model card publica un unico resultado de evaluacion sobre el conjunto JW300.bi.fr:

| Testset | BLEU | chr-F |
|---|---|---|
| JW300.bi.fr | 21.5 | 0.382 |

No se han publicado otros resultados de benchmarks en la informacion disponible. No se proporcionan datos de comparacion con otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 1,2 GB, lo que sugiere un modelo de tamano pequeno a medio, apto para GPU consumer.
- GPU recomendadas: no disponible; por el tamano del repositorio, es adecuado para GPUs consumer como RTX 3060, RTX 4070 o superiores.
- Cabida en GPU consumer: no disponible de forma explicita; el tamano del repo (1,2 GB) indica que deberia caber en GPUs consumer.
- Opciones de despliegue: Transformers (PyTorch/TensorFlow), Marian, y potencialmente vLLM o TGI aunque no se confirma soporte nativo; llama.cpp y Ollama no indicados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | BLEU JW300.bi.fr | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-bi-fr | no disponible | no disponible | 21.5 | Apache 2.0 | Transformers, Marian |
| Helsinki-NLP/opus-mt-bis-fr | no disponible | no disponible | no disponible | Apache 2.0 | Transformers, Marian |
| Helsinki-NLP/opus-mt-bs-fr | no disponible | no disponible | no disponible | Apache 2.0 | Transformers, Marian |

No se han podido obtener datos comparativos completos de modelos alternativos en la informacion disponible; los modelos listados pertenecen a la misma familia OPUS-MT y difieren en el codigo de idioma origen.

## Limitaciones y advertencias
- Sesgos conocidos: no se detallan sesgos especificos en la model card; al entrenarse sobre el corpus OPUS, puede heredar sesgos de los datos paralelos.
- Riesgo de alucinacion: como todo modelo seq2seq, puede producir traducciones instintivas o incorrectas cuando la frase de entrada esta fuera de dominio o el idioma de origen es ambiguo.
- Limitaciones de contexto o idioma: la model card no especifica la longitud maxima de contexto ni la cobertura precisa del idioma bi (bisaya o bislama). La ambiguedad del codigo ISO 639-1 "bi" no se aclara en la documentacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, redistribucion y modificacion con atribucion; no hay restriccion adicional indicada.
- Caveats para produccion: el BLEU de 21.5 sobre JW300 indica calidad moderada; se recomienda revision humana en produccion. No se han publicado datos de latencia, contexto ni parametros exactos que permitan estimar con precision los requisitos de despliegue.

## Enlaces
- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-bi-fr
- OPUS readme bi-fr: https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/bi-fr/README.md
- Pesos originales: https://object.pouta.csc.fi/OPUS-MT-models/bi-fr/opus-2020-01-20.zip
- Traducciones de test: https://object.pouta.csc.fi/OPUS-MT-models/bi-fr/opus-2020-01-20.test.txt
- Evaluacion: https://object.pouta.csc.fi/OPUS-MT-models/bi-fr/opus-2020-01-20.eval.txt
- Paper OPUS-MT: https://doi.org/10.1007/s10579-023-09704-w
