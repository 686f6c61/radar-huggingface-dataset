# Helsinki-NLP/opus-mt-am-sv

## Resumen

opus-mt-am-sv es un modelo de traduccion automatica neuronal desarrollado por el grupo de investigacion Language Technology de la Universidad de Helsinki (Helsinki-NLP), dentro del proyecto OPUS-MT. Traduce de amharico (am) a sueco (sv) mediante una arquitectura transformer-align entrenada sobre corpus paralelos del repositorio OPUS.

El modelo se publica como un checkpoint listo para usar con la libreria transformers (tambien con conversores para TensorFlow y para pesos originales de Marian), con preprocesado de normalizacion y tokenizacion SentencePiece. Pertenece a la familia masiva de modelos OPUS-MT, que cubre cientos de pares de idiomas con licencia permisiva Apache 2.0 y un enfoque de "democratizacion" de la traduccion neuronal publicado en Language Resources and Evaluation (2024).

Es especialmente relevante para traducciones de bajo recurso entre el amharico, una lengua semitica etiopica con menos recursos digitales, y el sueco. Su tamano reducido (repo de 0,9 GB) y su licencia abierta permiten desplegarlo en hardware modesto o dentro de pipelines de traduccion en produccion sin costes de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (variante transformer-align de Marian) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en punto flotante; admite cuantizacion posterior con herramientas estandar como llama.cpp u ONNX) |
| Idiomas soportados | Amharico (am, origen) a sueco (sv, destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos PyTorch (checkpoint transformers), pesos TensorFlow, pesos originales de Marian (opus-2020-01-08.zip) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer-align de Marian, una implementacion de transformer encoder-decoder utilizada por OPUS-MT. El encoder procesa el texto en amharico y el decoder genera la traduccion en sueco. El preprocesado incluye normalizacion de texto y tokenizacion con SentencePiece (subpalabras).

El entrenamiento se realizo sobre datos paralelos del proyecto OPUS. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas como RLHF o DPO (no disponibles). El checkpoint publicado corresponde a la version del 8 de enero de 2020 (opus-2020-01-08), y los pesos originales y ficheros de evaluacion estan disponibles en el servidor de CSC.

## Capacidades

- Traduccion de texto de amharico a sueco.
- Generacion de texto condicionada (pipeline text2text-generation) compatible con la interfaz estandar de transformers.
- Procesamiento a nivel de frase o parrafo corto con tokenizacion SentencePiece.
- Compatible con inferencia en PyTorch y TensorFlow, ademas de pesos originales de Marian.
- No dispone de soporte de tool calling, razonamiento multi-paso, vision, audio ni modos de pensamiento (thinking): es un modelo puramente de traduccion.

## Casos de uso

- Traduccion de documentacion y textos administrativos: el modelo puede traducir contenido institucional de amharico a sueco en lotes mediante el pipeline de translation de transformers, adecuado para corpus de bajo recurso.
- Localizacion de contenidos web: integrado en un pipeline de preprocesado con SentencePiece, permite generar borradores en sueco de paginas o fichas redactadas en amharico.
- Traduccion de noticias y articulos de investigacion: util para instituciones suecas que necesiten comprender publicaciones en amharico, con un BLEU de 21,0 en el conjunto JW300.am.sv.
- Subtitulado o transcripcion traducida: aplicable a la traduccion de lineas de texto cortas en flujos de postproduccion.
- Investigacion en traduccion automatica de bajo recurso: sirve como baseline reproducible con pesos y conjuntos de evaluacion publicados.
- Sistemas de atencion ciudadana multilingue: traduccion en tiempo real de consultas en amharico para servicios publicos en Suecia, con un modelo ligero que puede ejecutarse en CPU o GPU modesta.
- Integracion en pipelines de datos para IA: normalizacion y traduccion de corpus etiopes antes de su uso en el entrenamiento de modelos mayores.

## Benchmarks y rendimiento

| Testset | BLEU | chr-F |
|---|---|---|
| JW300.am.sv | 21,0 | 0,377 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,9 GB; con pesos en float32 la inferencia requiere del orden de 1-2 GB de memoria, y menos con cuantizacion.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; funciona bien en GPU de consumo como RTX 3060 o superiores, y tambien en CPU para cargas moderadas.
- Cabe en consumer GPU: si, en practicamente cualquier GPU actual.
- Opciones de despliegue: transformers (PyTorch y TensorFlow), servidor de inferencia de Marian, exportacion a ONNX y cuantizacion con herramientas estandar; no se indica soporte especifico de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-am-sv | no disponible | no disponible | BLEU 21,0 / chr-F 0,377 (JW300.am.sv) | Apache 2.0 | Hugging Face |
| Otros modelos OPUS-MT (por ejemplo, pares sv-*) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| NLLB-200 (Meta) | no disponible en la informacion disponible | no disponible | no disponible | CC-BY-NC (uso no comercial) | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; se recomienda evaluar el modelo sobre el conjunto de validacion propio.

## Limitaciones y advertencias

- Es un modelo especializado exclusivamente en amharico a sueco; no cubre la direccion inversa ni otros pares.
- La calidad en BLEU 21,0 sobre JW300 indica que es un modelo de bajo recurso: se esperan errores en matices, terminologia especializada y frases largas.
- Riesgo de alucinacion controlado por tratarse de un modelo de traduccion, pero puede generar traducciones plausibles incorrectas en contenido tecnico o poco representado.
- No se han documentado sesgos especificos en la informacion disponible; al entrenarse sobre corpus OPUS, puede heredar sesgos de dominio y de genero del corpus.
- Licencia Apache 2.0: permite uso comercial con atribucion y las condiciones habituales de la licencia.
- La model card no documenta la longitud maxima de secuencia ni el comportamiento fuera de dominio; conviene validar el preprocesado de normalizacion y SentencePiece antes de produccion.
- Las etiquetas think no aplican a este modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-am-sv
- README del modelo OPUS-MT am-sv en GitHub: https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/am-sv/README.md
- Pesos originales: https://object.pouta.csc.fi/OPUS-MT-models/am-sv/opus-2020-01-08.zip
- Traducciones del conjunto de test: https://object.pouta.csc.fi/OPUS-MT-models/am-sv/opus-2020-01-08.test.txt
- Puntuaciones del conjunto de test: https://object.pouta.csc.fi/OPUS-MT-models/am-sv/opus-2020-01-08.eval.txt
- Articulo de referencia (Democratizing neural machine translation with OPUS-MT): https://doi.org/10.1007/s10579-023-09704-w
