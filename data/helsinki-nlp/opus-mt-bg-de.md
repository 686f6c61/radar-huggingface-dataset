# Helsinki-NLP/opus-mt-bg-de

## Resumen

opus-mt-bg-de es un modelo de traduccion automatica neuronal del proyecto OPUS-MT, desarrollado por el grupo de investigacion Helsinki-NLP (Universidad de Helsinki). Traduce de bulgaro (bg) a aleman (de) y forma parte de la familia de modelos Tatoeba-Challenge, publicada en 2020 y portada a la libreria transformers en 2022.

El modelo emplea una arquitectura transformer encoder-decoder de tipo Marian, con preprocesamiento basado en normalizacion de texto y tokenizacion SentencePiece con vocabularios independientes de 32 000 unidades para origen y destino (spm32k, spm32k). Es un modelo bilingue y unidireccional: solo acepta bulgaro como entrada y genera aleman como salida.

Su relevancia radica en que ofrece una solucion ligera y de codigo abierto (licencia Apache 2.0) para un par linguistico de recursos limitados, con un rendimiento publicado de 49,3 BLEU en el conjunto de prueba Tatoeba, y puede desplegarse en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bulgaro (bg) como origen, aleman (de) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0,9 GB; compatible con transformers, PyTorch y TensorFlow) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer encoder-decoder estandar de Marian, el framework de traduccion neuronal de Helsinki-NLP. El preprocesamiento consiste en normalizacion del texto de entrada seguido de tokenizacion SentencePiece con vocabularios de 32 000 tokens tanto para el idioma origen como para el destino. El modelo es bilingue y no multilingue: tanto el codificador como el decodificador estan especializados en un unico par linguistico.

Los datos de entrenamiento proceden del corpus OPUS, aunque la model card no detalla el numero de tokens ni la composicion exacta del dataset. Tampoco se documenta el uso de tecnicas de alineacion como RLHF o DPO, lo cual es habitual en modelos de traduccion supervisada de este tipo. La fecha de entrenamiento registrada es el 3 de julio de 2020 y el port a transformers se realizo el 21 de agosto de 2020.

## Capacidades

- Traduccion de texto de bulgaro a aleman, unidireccional.
- Generacion de texto condicionada a la secuencia fuente (text2text-generation).
- Compatibilidad con la pipeline `translation` de transformers.
- Compatible con los endpoints de Hugging Face (etiqueta endpoints_compatible).
- No dispone de soporte de tool calling, agentes, vision, audio ni modo de razonamiento.
- No es multilingue: no traduce otros pares linguisticos ni direccion inversa (aleman a bulgaro).

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir manuales, guias o articulos escritos en bulgaro al aleman dentro de un pipeline de traduccion automatizada, aprovechando su tokenizador SentencePiece de 32 000 unidades adaptado al par.
- Localizacion de sitios web y contenidos digitales: integrado en un flujo de preprocesamiento que normaliza el texto y segmenta por frases, permite generar versiones en aleman de contenido búlgaro de forma automatica.
- Traduccion de correspondencia o comunicaciones internas: en entornos empresariales donde se reciben correos o documentos en bulgaro y se requieren en aleman, el modelo ofrece una primera traduccion que puede revisarse posteriormente.
- Subtitulado y traduccion de contenido audiovisual: los subtitulos en bulgaro pueden preprocesarse por segmentos y traducirse al aleman como paso previo a la revision humana.
- Investigacion en traduccion automatica de bajos recursos: el modelo sirve como linea base o componente en estudios comparativos sobre pares linguisticos con menos datos, dado que su codigo y pesos son abiertos (Apache 2.0).
- Construccion de corpus paralelos a escala: el modelo puede generar traducciones masivas de texto búlgaro para alimentar sistemas de recuperacion de informacion o entrenamiento de otros modelos, con una calidad de 49,3 BLEU en Tatoeba.

## Benchmarks y rendimiento

| Testset | BLEU | chr-F |
|---|---|---|
| Tatoeba-test.bul.deu | 49,3 | 0,676 |

Los datos publicados corresponden al conjunto de prueba Tatoeba (longitud de referencia: 2218 tokens, penalizacion por brevedad de 1,0). No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K, que no aplican a un modelo de traduccion) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita, pero el tamano del repositorio es de 0,9 GB, lo que sugiere que el modelo puede ejecutarse en GPU consumer con RTX 3060 (12 GB) o superiores, e incluso en CPU con latencia mayor.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en precision FP32; las tarjetas consumer como RTX 3060/4070 o superiores son suficientes.
- Cabe en GPU consumer: si.
- Opciones de despliegue: compatible con la libreria transformers (PyTorch y TensorFlow), lo que permite usar pipelines de traduccion; no se documenta compatibilidad especifica con vLLM, llama.cpp, Ollama o TGI, aunque al ser un modelo Marian pequeno puede servirse con infraestructura propia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Par linguistico | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-bg-de | bg -> de | Transformer Marian | no disponible | Apache 2.0 | Hugging Face transformers |
| Helsinki-NLP/opus-mt-de-bg | de -> bg | Transformer Marian | no disponible | Apache 2.0 | Hugging Face transformers |
| Otros modelos del proyecto OPUS-MT para pares eslavos | segun par | Transformer Marian | no disponible | Apache 2.0 | Hugging Face, GitHub Tatoeba-Challenge |

No se dispone de datos comparativos de rendimiento frente a otros modelos de traduccion publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion y traducciones inexactas en textos largos o con terminologia especializada.
- Es un modelo unidireccional: no traduce de aleman a bulgaro ni soporta otros idiomas.
- No se documenta la longitud de contexto, por lo que no es adecuado para documentos extensos sin fragmentacion previa.
- No se conocen sesgos especificos, pero al entrenarse con corpus OPUS puede heredar sesgos de las fuentes de datos.
- La licencia Apache 2.0 permite uso comercial, aunque se recomienda aplicar tecnicas de human-in-the-loop para aplicaciones criticas.
- No dispone de soporte para tool calling, agentes ni otras capacidades generativas avanzadas, por lo que no debe usarse como modelo generalista.
- No se han publicado datos de cuantizacion ni de eficiencia computacional, lo que limita la planificacion precisa de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-bg-de
- Michoacan OPUS-MT README: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/bul-deu/README.md
- Descarga de pesos originales: https://object.pouta.csc.fi/Tatoeba-MT-models/bul-deu/opus-2020-07-03.zip
- Conjunto de prueba: https://object.pouta.csc.fi/Tatoeba-MT-models/bul-deu/opus-2020-07-03.test.txt
- Puntuaciones evaluacion: https://object.pouta.csc.fi/Tatoeba-MT-models/bul-deu/opus-2020-07-03.eval.txt
- Articulo OPUS-MT: https://doi.org/10.1007/s10579-023-09704-w
