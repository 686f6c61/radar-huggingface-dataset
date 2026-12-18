# kjarni-ai/opus-mt-de-en

## Resumen

`kjarni-ai/opus-mt-de-en` es un paquete de traduccion aleman-ingles derivado de `Helsinki-NLP/opus-mt-de-en`, el modelo neuronal de traduccion automatica desarrollado por el grupo de investigacion de tecnologia del lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. No es un modelo nuevo: los pesos de traduccion son identicos a los del original y solo cambia el empaquetado.

La diferencia principal es que se distribuye preparado para ejecutarse localmente con Kjarni, una biblioteca nativa que no requiere runtime de Python, servidor ni servicio en la nube. El repositorio ocupa aproximadamente 1,0 GB, aunque el modelo en si pesa unos 300 MB y se descarga en el primer uso. Los pesos se almacenan en safetensors con el embedding compartido una sola vez, y los dos tokenizadores SentencePiece originales se convierten en un unico `tokenizer.json`.

Es relevante porque permite integrar traduccion aleman-ingles offline desde Python, Rust, C#, C++23, Go o linea de comandos con una sola dependencia nativa, lo que simplifica despliegues en entornos sin PyTorch y con requisitos de privacidad o conectividad restringida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | 74.468.597 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | aleman (de) y ingles (en), unica direccion de: de a en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | kjarni |
| Modelo base | Helsinki-NLP/opus-mt-de-en |
| Tamano del repo | 1,0 GB |
| Tamano del modelo | aproximadamente 300 MB |
| Pipeline | translation |
| Descargas | 101 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer encoder-decoder de la familia Marian, entrenado originalmente por la Universidad de Helsinki dentro de OPUS-MT para traduccion automatica neuronal. La model card de este repositorio no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; toda esa informacion remite a la model card del modelo original `Helsinki-NLP/opus-mt-de-en`.

El cambio tecnico introducido por kjarni-ai es exclusivamente de empaquetado: los pesos se convierten a safetensors con el embedding compartido almacenado una sola vez en lugar de duplicado, y los dos tokenizadores SentencePiece se fusionan en un unico `tokenizer.json`. Segun el autor, en un conjunto de 16 frases de prueba la salida de Kjarni en CPU y GPU coincide exactamente con la de transformers ejecutando el modelo original.

## Capacidades

- Traduccion de texto de aleman a ingles, en una unica direccion; para ingles a aleman existe el repositorio hermano `opus-mt-en-de`.
- Ejecucion local sin Python runtime, servidor ni servicio en la nube mediante la biblioteca nativa Kjarni.
- API disponible en Python, Rust, C#, C++23, Go y linea de comandos.
- Descarga automatica del modelo en el primer uso.
- No dispone de tool calling, function calling, modo de razonamiento, vision, audio ni capacidades de agente; es un modelo especializado exclusivamente en traduccion.

## Casos de uso

- Traduccion offline en aplicaciones de escritorio: el modelo se integra mediante la biblioteca nativa Kjarni en aplicaciones Python, Rust, C# o C++ sin necesidad de servidor ni conexion a internet, lo que resulta adecuado para entornos con requisitos de privacidad o conectividad restringida.
- Procesamiento por lotes de documentos tecnicos alemanes: traduccion de manuales, fichas de producto o documentacion interna de aleman a ingles desde un script de linea de comandos o desde Go, aprovechando que el modelo pesa unos 300 MB y puede ejecutarse en CPU.
- Traduccion dentro de pipelines de datos en Rust o Go: al ofrecer bindings nativos para ambos lenguajes, el modelo puede incrustarse en servicios de ingestion que normalicen contenido aleman a ingles antes de indexarlo o analizarlo.
- Localizacion de contenido en entornos sin GPU: al ejecutarse en CPU con resultados identicos a transformers, es viable para equipos que traducen volumenes moderados de texto sin infraestructura de aceleracion.
- Traduccion en sistemas embebidos o contenedores minimos: la ausencia de runtime Python y de dependencias de PyTorch reduce el tamano de la imagen y la superficie de ataque en despliegues restringidos.
- Traduccion de consultas de usuario en herramientas internas: integracion en interfaces de linea de comandos o utilidades de desarrollo para traducir mensajes, tickets o registros en aleman a ingles de forma puntual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card del modelo original `Helsinki-NLP/opus-mt-de-en` para datos de evaluacion. El unico dato de rendimiento aportado es la equivalencia exacta de salida con transformers en 16 frases de prueba, en CPU y GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 74,5 millones de parametros en precision completa el modelo ronda los 300 MB de pesos, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no se especifican; al ser un modelo pequeno de traduccion, cualquier GPU consumer es suficiente y el modelo esta pensado para ejecutarse tambien en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer, y en CPU sin aceleracion.
- Opciones de despliegue: biblioteca nativa Kjarni (Python, Rust, C#, C++23, Go y CLI); el modelo original puede desplegarse con transformers, aunque este repositorio esta empaquetado especificamente para Kjarni.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kjarni-ai/opus-mt-de-en | 74,5 M | no disponible | de a en | Apache 2.0 | safetensors (Kjarni) |
| Helsinki-NLP/opus-mt-de-en | 74,5 M (mismos pesos) | no disponible | de a en | Apache 2.0 | safetensors (transformers) |
| kjarni-ai/opus-mt-en-de | no disponible | no disponible | en a de | Apache 2.0 | safetensors (Kjarni) |

La comparativa se limita al modelo original y a la direccion inversa del mismo paquete, ya que la informacion disponible no incluye otros modelos de traduccion aleman-ingles con datos verificables. Frente al original, este repositorio comparte pesos y licencia y solo difiere en el empaquetado y en la biblioteca de ejecucion.

## Limitaciones y advertencias

- Traduce exclusivamente de aleman a ingles; no soporta la direccion inversa ni otros pares de idiomas.
- No es un modelo nuevo: los pesos son los de `Helsinki-NLP/opus-mt-de-en`, por lo que hereda sus sesgos, su riesgo de alucinacion en traduccion y sus limitaciones de dominio.
- La model card no documenta sesgos conocidos, limites de longitud de contexto ni comportamiento en textos largos; esa informacion debe consultarse en la model card del modelo original.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara que Kjarni y este empaquetado no estan afiliados ni respaldados por la Universidad de Helsinki.
- El modelo se ha probado con Kjarni 0.8.9; versiones distintas de la biblioteca no estan verificadas.
- El repositorio tiene un uso muy bajo (101 descargas, 0 likes), por lo que la validacion comunitaria es escasa.
- No dispone de cuantizaciones documentadas ni de datos de latencia o throughput en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kjarni-ai/opus-mt-de-en
- Modelo original: https://huggingface.co/Helsinki-NLP/opus-mt-de-en
- Direccion inversa (en a de): https://huggingface.co/kjarni-ai/opus-mt-en-de
- Sitio de Kjarni: https://kjarni.ai
- Guia de traduccion offline en Python sin PyTorch: https://kjarni.ai/blog/offline-translation-python/
- Repositorio Kjarni en GitHub: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Cliente Go de Kjarni: https://github.com/kjarni-ai/kjarni-go
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Transformers: https://github.com/huggingface/transformers
