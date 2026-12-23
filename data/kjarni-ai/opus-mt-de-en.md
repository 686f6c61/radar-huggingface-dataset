# kjarni-ai/opus-mt-de-en

## Resumen

`kjarni-ai/opus-mt-de-en` es un empaquetado del modelo de traduccion automatica neuronal `Helsinki-NLP/opus-mt-de-en`, desarrollado originalmente por el Grupo de Investigacion en Tecnologia del Lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. Su funcion es traducir texto de aleman a ingles de forma unidireccional, y esta pensado para ejecutarse localmente sin depender de servicios en la nube.

La arquitectura es la de un transformer encoder-decoder de tipo Marian, con 74.468.597 parametros. El empaquetado que publica kjarni-ai no modifica los pesos: solo cambia el formato de almacenamiento y la tokenizacion. Los pesos se guardan como safetensors con el embedding compartido almacenado una sola vez, y los dos tokenizadores SentencePiece originales se convierten en un unico `tokenizer.json`.

La relevancia de esta version radica en la libreria Kjarni: permite invocar la traduccion desde linea de comandos, Python, Rust, C#, C++ y Go mediante una libreria nativa, sin runtime de Python ni servidor. El modelo ocupa aproximadamente 300 MB en disco, se descarga en el primer uso y segun el autor produce en CPU y GPU exactamente la misma salida que `transformers` ejecutando el modelo original sobre un conjunto de 16 frases de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | 74.468.597 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | aleman (de) y ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder con mecanismo de atencion estandar, disenado especificamente para traduccion automatica neuronal. El repositorio es un fine-tune de `Helsinki-NLP/opus-mt-de-en`, que a su vez forma parte de la familia OPUS-MT construida sobre corpus paralelos del proyecto OPUS. Los detalles concretos del entrenamiento (numero de tokens, composicion del dataset, uso de tecnicas de ajuste como RLHF o DPO) no se documentan en la informacion disponible y remiten a la model card del modelo original de Helsinki-NLP.

La unica modificacion tecnica respecto al original es de empaquetado: los pesos se convierten a safetensors eliminando la duplicacion del embedding compartido entre encoder y decoder, y los dos tokenizadores SentencePiece se fusionan en un unico `tokenizer.json`. No hay cambios en los pesos de traduccion. El autor reporta una verificacion de equivalencia sobre 16 frases de prueba en la que la salida de Kjarni en CPU y GPU coincide exactamente con la de `transformers` ejecutando el modelo original.

## Capacidades

- Traduccion de texto de aleman a ingles, unica direccion soportada por este repositorio (para la direccion inversa existe `kjarni-ai/opus-mt-en-de`).
- Traduccion de frases y parrafos en modo offline, sin conexion a servicios externos.
- Ejecucion local mediante libreria nativa en linea de comandos, Python, Rust, C#, C++ (C++23) y Go.
- No dispone de generacion de texto abierta, razonamiento, codigo, matematicas ni vision: es un modelo dedicado exclusivamente a traduccion.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento.
- No se documenta capacidad multilingue mas alla del par aleman-ingles.

## Casos de uso

- Traduccion de documentacion tecnica alemana a ingles en pipelines de localizacion: el modelo procesa textos de forma local y determinista, sin coste por llamada ni dependencia de API externa, lo que facilita integrarlo en scripts de build.
- Traduccion de correos y comunicaciones internas en entornos con requisitos de privacidad: al ejecutarse en la maquina del usuario, el contenido no sale de la infraestructura propia.
- Procesamiento por lotes de catalogos de producto o fichas tecnicas en aleman: el modelo se descarga una vez (unos 300 MB) y puede invocarse repetidamente desde Python o Go para traducir miles de entradas.
- Traduccion en aplicaciones de escritorio o moviles sin conexion: la libreria nativa de Kjarni no requiere runtime de Python ni servidor, lo que simplifica la distribucion en clientes finales.
- Normalizacion de corpus para investigacion en PLN: traduccion de textos alemanes a ingles para unificar el idioma de un dataset antes de aplicar modelos de analisis o clasificacion entrenados en ingles.
- Traduccion de soporte al cliente en herramientas internas: integracion en un panel de agentes que traduzca tickets en aleman a ingles para equipos que trabajan en ingles, con latencia baja al ejecutarse en local.
- Traduccion de subtitulos o transcripciones: procesamiento de segmentos cortos de texto aleman a ingles en herramientas de postproduccion, aprovechando la ejecucion offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio no incluye metricas (BLEU, METEOR, COMET u otras) y remite a la model card original de `Helsinki-NLP/opus-mt-de-en` para datos de evaluacion y entrenamiento. El unico dato de verificacion reportado por el autor es que la salida coincide exactamente con `transformers` sobre 16 frases de prueba.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 74,5 millones de parametros en precision completa (fp32) los pesos ocupan aproximadamente 300 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no se especifican; por tamano del modelo, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es sobrada para inferencia.
- Cabe en GPU consumer: si, con amplio margen; tambien funciona en CPU, segun indica el autor al reportar equivalencia de salida en CPU y GPU.
- Opciones de despliegue: libreria Kjarni (CLI, Python, Rust, C#, C++, Go) con libreria nativa y sin runtime de Python; el modelo original `Helsinki-NLP/opus-mt-de-en` puede ejecutarse con `transformers`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/opus-mt-de-en | 74.468.597 | de -> en | no disponible | Apache 2.0 | Hugging Face, libreria Kjarni |
| Helsinki-NLP/opus-mt-de-en | no disponible en esta ficha | de -> en | no disponible | Apache 2.0 | Hugging Face, transformers |
| kjarni-ai/opus-mt-en-de | no disponible en esta ficha | en -> de | no disponible | no disponible en esta ficha | Hugging Face |

La comparativa se limita a los modelos mencionados en la informacion disponible. No se dispone de datos de benchmarks ni de contexto para establecer comparaciones de rendimiento con otras alternativas.

## Limitaciones y advertencias

- Traduccion unidireccional: solo traduce de aleman a ingles; para la direccion inversa debe usarse otro modelo.
- Sesgos conocidos: no se documentan en la informacion disponible; deben consultarse en la model card del modelo original de Helsinki-NLP.
- Riesgo de alucinacion: no se documenta de forma especifica, pero al ser un modelo de traduccion neuronal puede producir traducciones inexactas o inventadas ante entradas fuera de dominio o mal formadas.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y el modelo solo cubre el par aleman-ingles.
- Restricciones de licencia: Apache 2.0, la misma que el modelo original, por lo que permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Caveats para produccion: el autor indica que la salida se verifico contra `transformers` solo sobre 16 frases; no hay evaluacion publicada de calidad en este repositorio. Kjarni y este empaquetado no estan afiliados ni respaldados por la Universidad de Helsinki.
- El modelo se ha probado con Kjarni 0.9.5; versiones distintas de la libreria pueden requerir verificacion.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/opus-mt-de-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-de-en
- Modelo inverso (en -> de): https://huggingface.co/kjarni-ai/opus-mt-en-de
- Guia de traduccion offline en Python sin PyTorch: https://kjarni.ai/blog/offline-translation-python/
- Documentacion de Kjarni: https://kjarni.ai
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Libreria Go de Kjarni: https://github.com/kjarni-ai/kjarni-go
- Repositorio de transformers: https://github.com/huggingface/transformers
- Articulo OPUS-MT (Tiedemann y Thottingal, EAMT 2020): citado en la model card, sin URL directa en la informacion disponible
