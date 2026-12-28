# Helsinki-NLP/opus-mt-bg-eo

## Resumen

Helsinki-NLP/opus-mt-bg-eo es un modelo de traduccion automatica neuronal (NMT) especializado en el par bulgaro-esperanto, desarrollado por el grupo de investigacion Helsinki-NLP (Language Technology Research Group) de la Universidad de Helsinki dentro del proyecto OPUS-MT. El modelo resuelve una tarea concreta: traducir texto de bulgaro (codigo ISO `bg`, `bul`) a esperanto (`eo`, `epo`) mediante una arquitectura transformer-align de tipo sequence-to-sequence, con preprocesado de normalizacion y tokenizacion SentencePiece con vocabulario de 4k.

El modelo forma parte de la familia Tatoeba-Challenge, una coleccion masiva de modelos bilingues entrenados sobre corpus paralelos de OPUS y evaluados sobre el test set de Tatoeba. Es relevante en escenarios de investigacion linguistica, traduccion asistida y proyectos multilingues de bajo o medio recurso, donde interesa un modelo ligero, de descarga reducida y con licencia Apache 2.0 permisiva. Se publico en el hub de Hugging Face en marzo de 2022 (aunque los pesos originales datan de junio de 2020) y cuenta con un numero muy bajo de descargas (82) y cero likes, lo que refleja su caracter de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-align (seq2seq, encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos originales en precision completa; no se documentan variantes GGUF, 4-bit, 8-bit, etc.) |
| Idiomas soportados | bulgaro (`bg`) como origen y esperanto (`eo`) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch y TensorFlow (`tf`) via `transformers`; el paquete original se distribuye como `opus-2020-06-16.zip` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `transformer-align`, una variante de transformer encoder-decoder con alineamiento de atencion supervisado, es decir, con una senal adicional que guia la atencion cruzada hacia alineamientos de palabras obtenidos de herramientas estadisticas (tipo fast_align). El preprocesado combina normalizacion de texto y tokenizacion SentencePiece con vocabulario de 4k unidades tanto en origen como en destino (`spm4k, spm4k`). La model card no detalla el numero de capas, cabezas de atencion ni la dimension oculta, pero estos modelos Tatoeba suelen rondar los 6 capas en encoder y decoder y dimensiones ocultas de 512, con un rendimiento computacional bajo.

El entrenamiento se realizo sobre corpus paralelos del proyecto OPUS validos para el par bulgaro-esperanto, con fecha de entrenamiento 2020-06-16. No se documenta el numero exacto de tokens de entrenamiento ni si hubo etapas de RLHF o DPO, que en esta familia no se aplican. Tampoco se especifica ninguna innovacion tecnica mas alla del propio alineamiento de atencion y el uso de SentencePiece; no hay decodificacion especulativa ni atencion lineal. El modelo fue portado desde el formato original del repositorio Tatoeba-Challenge al formato Hugging Face de transformers en agosto de 2020.

## Capacidades

- Traduccion de texto de bulgaro a esperanto, con fidelidad razonable en frases cortas y medias.
- Generacion de texto traducido a nivel de oracion, sin soporte de documento largo ni traduccion a nivel de parrafo multi-turno documentada.
- Funcionamiento como pipeline `translation` de Hugging Face `transformers` (compatible con `endpoints_compatible`).
- Soporte en librerias PyTorch y TensorFlow.
- Capacidad multilingue limitada a los dos idiomas del par (bulgaro y esperanto); no es un modelo multilingue generalista.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion de contenido historico o de nicho entre bulgaro y esperanto: el modelo permite traducir articulos, entradas de Wikipedia o documentacion de proyectos esperantistas que solo existen en bulgaro, con un coste computacional minimo por su tamano reducido.
- Investigacion en linguistica comparada: util para estudios sobre el esperanto como lengua puente, analizando pares traducidos de forma automatica entre una lengua eslava y una lengua artificial planificada.
- Generacion de datos paralelos sinteticos: se puede usar para aumentar corpus bulgaro-esperanto en proyectos de NMT de bajo recurso, ejecutando el modelo sobre grandes colecciones de texto bulgaro.
- Integracion en pipelines de traduccion asistida por ordenador (CAT): modelos ligeros de esta familia son habituales como motor de sugerencias en editores y herramientas de traduccion, dado su bajo requisito de hardware y su formato compatible con `transformers`.
- Prototipos y demos de traduccion: su descarga reducida (0.8 GB de repositorio) permite desplegarlo en entornos de desarrollo y maquinas con CPU para demostraciones educativas.
- Traduccion de contenido en comunidades esperantistas: foros, documentacion o noticias en bulgaro destinadas a la comunidad esperantohablante, donde se valora la disponibilidad gratuita y la licencia Apache 2.0 para uso comercial.

## Benchmarks y rendimiento

| Test set | BLEU | chr-F | Brevity penalty | Longitud de referencia |
|---|---|---|---|---|
| Tatoeba-test.bul.epo | 24.5 | 0.438 | 0.967 | 4043 |

El modelo reporta un BLEU de 24.5 y un chr-F de 0.438 sobre el conjunto de prueba Tatoeba. La penalizacion por brevedad es 0.967, ligeramente por debajo de 1, lo que indica que las traducciones generadas son bastante completas respecto a la referencia. No se reportan comparativas con otros sistemas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al no documentarse el numero de parametros, no se puede dar una cifra exacta; el tamano del repositorio es de 0.8 GB, lo que sugiere que la inferencia puede ejecutarse con muy pocos GB de memoria (del orden de 1-2 GB en precision completa y menos si se aplica cuantizacion).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien GPU de datacenter (A100, H100) para procesamiento por lotes masivo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, y tambien en CPU para cargas moderadas.
- Opciones de despliegue: `transformers` (PyTorch y TensorFlow), servidor de inferencia Hugging Face Inference Endpoints (marcado como `endpoints_compatible`), y herramientas basadas en `transformers` como `optimum`; no se documenta soporte oficial para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Par | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|
| Helsinki-NLP/opus-mt-bg-eo | bg -> eo | transformer-align | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-tc-big-bg-eo (si existe en el proyecto) | bg -> eo | transformer multilingue | Apache 2.0 | Hugging Face |
| Google Translate / DeepL | bg -> eo | no disponible | propietaria | API comercial |

No se dispone de datos comparativos de rendimiento (BLEU, chr-F) con modelos alternativos en la informacion proporcionada. La comparativa con sistemas comerciales solo puede hacerse a nivel de disponibilidad y licencia, no de metricas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al entrenarse sobre corpus OPUS y Tatoeba, hereda los sesgos de genero, culturales y tematicos de las fuentes originales.
- Riesgo de alucinacion: si bien es un modelo de traduccion, puede generar traducciones incorrectas, omisiones o inventadas cuando la entrada esta fuera de dominio (texto tecnico, jerga, nombres propios).
- Limitaciones de contexto e idioma: solo traduce bulgaro a esperanto; el modelo no es reversible (no traduce de esperanto a bulgaro). No se documenta longitud maxima de secuencia; los modelos transformer-align suelen limitarse a unas pocas decenas de tokens por segmento.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones con atribucion; no se imponen restricciones adicionales conocidas, pero conviene citar el articulo indicado en la model card.
- Caveats para produccion: el numero de descargas (82) y la ausencia de likes no implican calidad baja, pero indican poca validacion comunitaria; se recomienda validar el modelo sobre el dominio concreto antes de usarlo en productos. No se documentan garantias de robustez ante dominio tecnico o lenguaje informal.
- El modelo no dispone de parametros activos porque no es MoE; cualquier intento de cuantizacion debe hacerse con herramientas genericas de `transformers` u `optimum`.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-bg-eo
- Repositorio Tatoeba-Challenge (README del par bul-epo): https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/bul-epo/README.md
- Pesos originales: https://object.pouta.csc.fi/Tatoeba-MT-models/bul-epo/opus-2020-06-16.zip
- Test set de traducciones: https://object.pouta.csc.fi/Tatoeba-MT-models/bul-epo/opus-2020-06-16.test.txt
- Resultados de evaluacion: https://object.pouta.csc.fi/Tatoeba-MT-models/bul-epo/opus-2020-06-16.eval.txt
- Articulo de citacion (OPUS-MT): https://doi.org/10.1007/s10579-023-09704-w
