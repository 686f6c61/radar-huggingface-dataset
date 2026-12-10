# kjarni-ai/opus-mt-en-fr

## Resumen

`kjarni-ai/opus-mt-en-fr` es un reempaquetado del modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-fr` desarrollado por el grupo de investigacion en tecnologia del lenguaje de la Universidad de Helsinki. No se trata de un modelo nuevo: los pesos de traduccion son identicos al original y solo cambia el formato de distribucion para poder ejecutarse de forma local con la libreria Kjarni, sin necesidad de Python, servidor ni servicio en la nube.

El modelo realiza traduccion unidireccional de ingles a frances. Internamente es un transformer encoder-decoder de arquitectura Marian, con 75.193.466 parametros totales y un tamano de repositorio de aproximadamente 0,3 GB. Esta pensado para escenarios donde se necesita traduccion offline, de baja latencia y con una huella de instalacion reducida, integrable desde multiples lenguajes de programacion (CLI, Python, Rust, C#, C++ y Go).

La relevancia de este paquete radica en su enfoque de despliegue: los pesos se almacenan en safetensors con el embedding compartido guardado una sola vez, y los dos tokenizadores SentencePiece originales se convierten en un unico `tokenizer.json`. El autor afirma que, sobre 11 frases de prueba, la salida en CPU y GPU coincide palabra por palabra con transformers ejecutando el modelo original, tanto con beam search como con decodificacion greedy. La licencia es Apache 2.0, la misma que el modelo de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | 75.193.466 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es Marian, una arquitectura transformer encoder-decoder disenada especificamente para traduccion automatica neuronal. El paquete de Kjarni mantiene los pesos intactos y solo modifica el empaquetado: los pesos se guardan en safetensors con el embedding compartido almacenado una unica vez en lugar de duplicado, y los dos tokenizadores SentencePiece del modelo original se fusionan en un unico fichero `tokenizer.json`.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo original fue desarrollado por el grupo de la Universidad de Helsinki y presentado en el articulo OPUS-MT (EAMT 2020), que describe la construccion de servicios de traduccion abiertos. Toda la atribucion sobre entrenamiento y evaluacion corresponde a dicho grupo; Kjarni solo aporta el reempaquetado y el runtime nativo.

## Capacidades

- Traduccion de texto de ingles a frances, unidireccional.
- Ejecucion local sin Python, servidor ni servicio en la nube.
- Integracion desde CLI, Python, Rust, C#, C++ (C++23) y Go mediante la libreria Kjarni.
- Salida identica al modelo original con beam search propio y decodificacion greedy, segun las pruebas del autor sobre 11 frases.
- Modelo de aproximadamente 300 MB que se descarga en el primer uso.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir manuales y guias de ingles a frances en local, sin enviar contenido a servicios externos, lo que resulta adecuado para material confidencial.
- Localizacion de interfaces de aplicacion: integrado via la API de Kjarni en Rust, C# o Go, permite traducir cadenas de UI en tiempo de ejecucion sin dependencia de red.
- Procesamiento por lotes de correos o mensajes: al ejecutarse en CPU o GPU local, se pueden traducir grandes volumenes de texto sin coste por peticion ni limites de cuota.
- Traduccion en entornos con conectividad limitada: el modelo funciona completamente offline una vez descargado, lo que lo hace util en despliegues edge o en instalaciones aisladas.
- Preprocesamiento en pipelines de NLP: sirve como paso de traduccion previo a analisis posteriores (clasificacion, extraccion de entidades) cuando el resto del pipeline opera en frances.
- Herramientas de escritorio y plugins: al no requerir runtime de Python, puede embeberse en aplicaciones nativas que necesiten traduccion puntual sin anadir dependencias pesadas.
- Prototipado rapido de sistemas de traduccion: con una unica libreria y descarga de 300 MB, permite validar flujos de traduccion en minutos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una comparacion cualitativa: sobre 11 frases de prueba, la salida de Kjarni en CPU y GPU coincide palabra por palabra con transformers ejecutando el modelo original, tanto con beam search como con decodificacion greedy. No se aportan metricas BLEU, METEOR ni latencias medidas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 75 millones de parametros y pesos en safetensors de aproximadamente 0,3 GB, la huella es reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de memoria libre; el modelo es lo bastante pequeno para ejecutarse incluso en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (RTX 4090, RTX 3060, etc.) e incluso en CPU.
- Opciones de despliegue: runtime nativo de Kjarni (CLI, Python, Rust, C#, C++, Go). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kjarni-ai/opus-mt-en-fr | 75.193.466 | no disponible | en, fr | Apache 2.0 | safetensors |
| Helsinki-NLP/opus-mt-en-fr | no disponible en la informacion | no disponible | en, fr | Apache 2.0 | no disponible en la informacion |
| kjarni-ai/opus-mt-fr-en | no disponible en la informacion | no disponible | fr, en | no disponible en la informacion | no disponible en la informacion |

La comparativa se limita al modelo original del que deriva y a su contraparte de direccion inversa mencionada en la model card. No se dispone de datos de rendimiento comparativo con otras alternativas.

## Limitaciones y advertencias

- Traduccion unidireccional: solo ingles a frances; para la direccion inversa debe usarse `opus-mt-fr-en`.
- No es un modelo nuevo: los pesos son identicos al original de Helsinki-NLP; cualquier limitacion del modelo base se hereda.
- Riesgo de alucinacion y errores en frases ambiguas, terminologia especializada o textos muy largos, propio de los sistemas de traduccion neuronal.
- Longitud de contexto no documentada en la informacion disponible.
- Solo soporta dos idiomas (en, fr); no es multilingue.
- Requiere Kjarni 0.8.9 o posterior para su uso.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene revisar la model card original de Helsinki-NLP para advertencias adicionales sobre sesgos y evaluacion.
- Kjarni y este empaquetado no estan afiliados ni respaldados por la Universidad de Helsinki.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/opus-mt-en-fr
- Modelo original: https://huggingface.co/Helsinki-NLP/opus-mt-en-fr
- Modelo de direccion inversa: https://huggingface.co/kjarni-ai/opus-mt-fr-en
- Documentacion de Kjarni: https://kjarni.ai
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Cliente Go de Kjarni: https://github.com/kjarni-ai/kjarni-go
- Libreria transformers: https://github.com/huggingface/transformers
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
