# kjarni-ai/opus-mt-en-zh

## Resumen

`kjarni-ai/opus-mt-en-zh` es un paquete de distribucion del modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-zh`, desarrollado originalmente por el Language Technology Research Group de la Universidad de Helsinki dentro del proyecto OPUS-MT. El modelo traduce de ingles a chino y esta pensado para ejecutarse localmente sin dependencias de Python, servidores ni servicios en la nube, a traves de la libreria nativa Kjarni (disponible para linea de comandos, Python, Rust, C#, C++ y Go).

Los pesos de traduccion son identicos a los del modelo original: se trata de un transformer encoder-decoder de arquitectura Marian con 78.008.297 parametros (aproximadamente 78 millones) y un tamano de repositorio de 0,3 GB. La unica diferencia respecto al original es el empaquetado: los pesos se almacenan en formato safetensors con el embedding compartido sin duplicar, y los dos tokenizadores SentencePiece se han convertido en un unico `tokenizer.json`.

Su relevancia actual reside en la distribucion: permite integrar traduccion EN-ZH de calidad en aplicaciones de escritorio, moviles o sistemas embebidos con un binario nativo y sin runtime de Python. El modelo soporta variantes de chino mandarin y cantonés, en caracteres simplificados y tradicionales, seleccionables mediante un token de idioma al inicio de la entrada. La licencia es Apache 2.0, la misma que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder Marian (OPUS-MT) |
| Parametros totales | 78.008.297 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (con variantes cmn_Hans, cmn_Hant, yue_Hans, yue_Hant) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de la familia Marian, la arquitectura empleada por el proyecto OPUS-MT para traduccion automatica neuronal. Consta de 78 millones de parametros y utiliza un embedding compartido entre encoder, decoder y la capa de salida, lo que reduce el numero de parametros unicos. El empaquetado de Kjarni conserva ese embedding una sola vez en lugar de duplicarlo, y unifica los dos tokenizadores SentencePiece originales en un unico fichero `tokenizer.json`.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la model card original de Helsinki-NLP, que no se ha incluido en la informacion disponible. La innovacion tecnica de esta distribucion es el empaquetado nativo: segun el autor, en 11 frases de prueba la salida de Kjarni en CPU y GPU coincide palabra por palabra con la de transformers ejecutando el modelo original, tanto con la busqueda por haces propia del modelo como con decodificacion greedy.

## Capacidades

- Traduccion de texto de ingles a chino (direccion unica; para la inversa existe `opus-mt-zh-en`).
- Generacion de chino mandarin en caracteres simplificados (`zh`, `Chinese`, `cmn_Hans`).
- Generacion de chino mandarin en caracteres tradicionales (`cmn_Hant`).
- Generacion de cantonés en caracteres simplificados (`yue_Hans`) y tradicionales (`yue_Hant`).
- Seleccion de la variante linguistica mediante un token de idioma al inicio de la entrada, que la libreria Kjarni inserta automaticamente.
- Ejecucion local sin Python, sin servidor y sin conexion a la nube, mediante libreria nativa.
- API disponible en linea de comandos, Python, Rust, C#, C++ (C++23) y Go.
- No soporta tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento; es exclusivamente un modelo de traduccion.

## Casos de uso

- Traduccion de documentacion tecnica EN-ZH en herramientas de escritorio: el modelo se integra como libreria nativa y permite traducir ficheros o fragmentos sin enviar contenido a servicios externos, lo que resulta adecuado para material con requisitos de confidencialidad.
- Localizacion de interfaces de usuario en aplicaciones moviles o de escritorio: con 78 millones de parametros y un repositorio de 0,3 GB, el modelo cabe en el paquete de distribucion de una aplicacion y puede ejecutarse en el dispositivo del usuario.
- Traduccion de correspondencia y mensajes de atencion al cliente: la API en Python, Rust, C# o Go permite integrar la traduccion en un backend existente sin anadir un runtime de Python.
- Procesamiento por lotes de textos EN-ZH en pipelines de datos: la linea de comandos `kjarni translate` permite automatizar la traduccion de corpus en scripts de shell o sistemas CI/CD.
- Traduccion de subtitulos o contenido editorial con variante regional: la seleccion explicita de `cmn_Hant`, `yue_Hans` o `yue_Hant` permite adaptar la salida a publicos de Taiwan, Hong Kong o comunidades cantonoparlantes.
- Traduccion en entornos con conectividad limitada o air-gapped: al descargarse una sola vez y ejecutarse localmente, el modelo funciona sin acceso a Internet tras la instalacion.
- Prototipado rapido de funciones de traduccion en aplicaciones Rust o C++: la disponibilidad de bindings nativos evita introducir una capa Python en proyectos de sistemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta una verificacion de equivalencia: en 11 frases de prueba, la salida de Kjarni en CPU y GPU coincide palabra por palabra con la de transformers ejecutando el modelo original, con busqueda por haces y con decodificacion greedy. No se aportan metricas BLEU, chrF ni comparaciones cuantitativas con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 78 millones de parametros en safetensors (0,3 GB de repositorio), la huella en memoria es del orden de cientos de megabytes.
- GPU recomendadas: no disponible; el autor indica ejecucion tanto en CPU como en GPU sin especificar modelos concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: libreria nativa Kjarni (linea de comandos, Python, Rust, C#, C++, Go). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kjarni-ai/opus-mt-en-zh | 78.008.297 | no disponible | en, zh (4 variantes) | Apache 2.0 | safetensors |
| Helsinki-NLP/opus-mt-en-zh | no disponible en la informacion | no disponible | en, zh | Apache 2.0 | no disponible |
| kjarni-ai/opus-mt-zh-en | no disponible en la informacion | no disponible | zh, en | Apache 2.0 (segun repositorio hermano) | safetensors |

La comparativa se limita al modelo original de Helsinki-NLP y al paquete inverso de la misma familia Kjarni, ya que no se dispone de datos de otros sistemas de traduccion EN-ZH en la informacion proporcionada. La diferencia principal frente al original es el empaquetado (safetensors unificado y tokenizador unico) y la ejecucion nativa sin Python.

## Limitaciones y advertencias

- Modelo de direccion unica: solo traduce de ingles a chino; para la inversa debe usarse `opus-mt-zh-en`.
- No es un modelo generativo general: no admite tool calling, razonamiento, codigo ni conversacion; su unica funcion es la traduccion.
- Riesgo de alucinacion y errores de traduccion inherentes a un modelo neuronal de 78 millones de parametros, especialmente en textos largos, tecnicos o con ambiguedad.
- La seleccion de variante linguistica depende de que la libreria Kjarni inserte el token de idioma correcto; un uso incorrecto del token puede producir la variante equivocada.
- No se dispone de informacion sobre sesgos especificos, composicion del dataset de entrenamiento ni evaluacion de calidad en la informacion proporcionada; deben consultarse en la model card original de Helsinki-NLP.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara no estar afiliado ni respaldado por la Universidad de Helsinki.
- Requiere Kjarni 0.8.9 o posterior; versiones anteriores no son compatibles.
- La descarga inicial del modelo (aproximadamente 300 MB) es necesaria en el primer uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kjarni-ai/opus-mt-en-zh
- Modelo original: https://huggingface.co/Helsinki-NLP/opus-mt-en-zh
- Modelo inverso (ZH-EN): https://huggingface.co/kjarni-ai/opus-mt-zh-en
- Documentacion de Kjarni: https://kjarni.ai
- Repositorio de transformers: https://github.com/huggingface/transformers
- Paper OPUS-MT (Tiedemann y Thottingal, EAMT 2020): no disponible como enlace directo en la informacion proporcionada.
