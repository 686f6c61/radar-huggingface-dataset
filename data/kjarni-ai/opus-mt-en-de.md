# kjarni-ai/opus-mt-en-de

## Resumen

opus-mt-en-de empaquetado por kjarni-ai es una redistribucion del modelo de traduccion automatica Helsinki-NLP/opus-mt-en-de, desarrollado originalmente por el grupo de investigacion en tecnologia del lenguaje de la Universidad de Helsinki. El modelo resuelve la tarea de traduccion directa de ingles a aleman mediante una arquitectura transformer encoder-decoder de tipo Marian, con 74,4 millones de parametros totales y una ventana de contexto limitada a nivel de frase.

La relevancia de esta version concreta no esta en los pesos, que son identicos al original, sino en el empaquetado: los pesos se almacenan en formato safetensors con el embedding compartido guardado una sola vez, y los dos tokenizadores SentencePiece originales se han convertido en un unico `tokenizer.json`. Esto permite ejecutar el modelo de forma local a traves de la libreria Kjarni, que ofrece bindings nativos en Rust, Python, C#, C++ y Go sin necesidad de runtime de Python, servidor ni servicio en la nube.

El modelo esta pensado para traduccion de frase a frase en entornos locales o embebidos, con un peso de descarga de aproximadamente 300 MB y un repositorio de 1,0 GB. Es una pieza de infraestructura mas que un modelo de proposito general: no genera texto libre ni razona, solo traduce en la direccion en y a de.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | 74.468.597 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de traduccion por frases) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), aleman (de) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Marian, la arquitectura de traduccion automatica neuronal desarrollada en el marco del proyecto OPUS-MT y descrita por Tiedemann y Thottingal en EAMT 2020. Se trata de un transformer encoder-decoder clasico con atencion multi-cabeza, disenado especificamente para traduccion supervisada de un par de idiomas. Los pesos son exactamente los de Helsinki-NLP/opus-mt-en-de: esta version no ha sido reentrenada ni afinada.

Los detalles de entrenamiento (numero de tokens, composicion del corpus, si hubo tecnicas de refinamiento) corresponden al modelo original y no se reproducen en la model card de esta redistribucion; deben consultarse en la model card de Helsinki-NLP/opus-mt-en-de. La unica modificacion tecnica documentada es el reempaquetado: consolidacion del embedding compartido en safetensors y fusion de los dos tokenizadores SentencePiece en un unico fichero `tokenizer.json`. El autor afirma que, sobre un conjunto de 16 frases de prueba, la salida de Kjarni en CPU y GPU coincide exactamente con la de transformers ejecutando el modelo original.

## Capacidades

- Traduccion directa de ingles a aleman, frase a frase.
- Ejecucion local sin Python, sin servidor y sin servicio en la nube, a traves de la libreria Kjarni.
- Bindings nativos en Rust, Python, C#, C++ (C++23) y Go.
- Interfaz de linea de comandos (`kjarni translate`) para uso puntual o en scripts.
- Descarga automatica del modelo en el primer uso (aproximadamente 300 MB).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene modo de pensamiento, vision ni audio.
- No es un modelo multilingue: solo cubre el par en-de en esa direccion.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir parrafos y secciones de manuales de ingles a aleman dentro de un pipeline de documentacion, invocando la CLI o el binding de Python sin depender de APIs externas.
- Localizacion de interfaces y cadenas de aplicacion: al ejecutarse como libreria nativa en Rust, C#, C++ o Go, se puede integrar directamente en el proceso de build o en el propio producto para traducir textos de UI en tiempo de ejecucion.
- Procesamiento por lotes de correos o tickets: un script puede recorrer un directorio de mensajes en ingles y generar versiones en aleman de forma offline, sin coste por token ni envio de datos a terceros.
- Traduccion en entornos con requisitos de privacidad: al no requerir nube ni servidor, encaja en despliegues donde el texto no puede salir de la maquina, como documentacion interna o comunicaciones sensibles.
- Traduccion embebida en aplicaciones de escritorio o moviles: el tamano reducido (74,4 M de parametros, descarga de unos 300 MB) permite incluirlo como dependencia de una aplicacion nativa para traducir contenido bajo demanda.
- Generacion de subtitulos o transcripciones bilingues: combinado con un sistema de reconocimiento de voz que produzca texto en ingles, el modelo puede producir la version alemana frase a frase en un flujo por turnos.
- Preprocesado en pipelines de datos: util para crear corpus paralelos en-de o para normalizar contenido antes de alimentar otros sistemas, dado su bajo coste de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta redistribucion remite a la model card original de Helsinki-NLP/opus-mt-en-de para datos de evaluacion, y solo documenta una comprobacion de equivalencia funcional sobre 16 frases de prueba frente a transformers, sin cifras de BLEU, COMET ni metricas similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 74,4 M de parametros, los pesos en precision completa ocupan del orden de 300 MB, por lo que la huella es muy reducida.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo no requiere A100 ni H100. Una RTX 4090 o incluso GPUs de gama baja lo ejecutan sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual, y tambien en CPU.
- Opciones de despliegue: la via documentada es la libreria Kjarni (CLI, Python, Rust, C#, C++ y Go). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El autor solo indica que la salida en CPU y GPU coincide con la de transformers sobre 16 frases de prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/opus-mt-en-de | 74,4 M | no disponible | en, de | CC BY 4.0 | Hugging Face, via Kjarni |
| Helsinki-NLP/opus-mt-en-de | no disponible en la informacion | no disponible | en, de | CC BY 4.0 | Hugging Face, transformers |
| kjarni-ai/opus-mt-de-en | no disponible en la informacion | no disponible | de, en | no disponible en la informacion | Hugging Face, via Kjarni |

La comparativa mas directa es con el modelo original de Helsinki-NLP, del que esta version deriva: mismos pesos, misma licencia y misma tarea, con la diferencia del empaquetado en safetensors y la integracion con Kjarni. Para la direccion inversa existe opus-mt-de-en del mismo autor de empaquetado. No se dispone de datos de benchmarks que permitan comparar rendimiento de traduccion con otras alternativas.

## Limitaciones y advertencias

- Solo traduce en la direccion ingles a aleman; para la inversa hay que usar el modelo opus-mt-de-en.
- No es un modelo generativo de proposito general: no responde preguntas, no razona ni mantiene conversaciones.
- La ventana de contexto no esta documentada; como modelo Marian de traduccion por frases, no esta disenado para documentos largos de una sola pasada.
- Riesgo de traducciones literales o perdida de matices en textos muy idiomaticos, jerga o dominios especializados; no hay datos de evaluacion publicados en esta ficha que lo cuantifiquen.
- Los sesgos del modelo son los del corpus de entrenamiento original de OPUS-MT, no documentados en esta redistribucion.
- Licencia CC BY 4.0: permite uso comercial con atribucion. Es necesario citar a los autores originales (Tiedemann y Thottingal, EAMT 2020) y respetar los terminos de la licencia.
- Kjarni y este empaquetado no estan afiliados ni respaldados por la Universidad de Helsinki.
- Dependencia de la libreria Kjarni y su version (probado con Kjarni 0.8.9) para el uso documentado; no se detallan otras vias de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/opus-mt-en-de
- Modelo original: https://huggingface.co/Helsinki-NLP/opus-mt-en-de
- Modelo inverso (de a en): https://huggingface.co/kjarni-ai/opus-mt-de-en
- Documentacion de Kjarni: https://kjarni.ai
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Binding de Go: https://github.com/kjarni-ai/kjarni-go
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Repositorio de transformers: https://github.com/huggingface/transformers
- Paper OPUS-MT (Tiedemann y Thottingal, EAMT 2020): no disponible como enlace directo en la informacion proporcionada
