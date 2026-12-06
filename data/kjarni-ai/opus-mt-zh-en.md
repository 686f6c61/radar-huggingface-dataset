# kjarni-ai/opus-mt-zh-en

## Resumen

`kjarni-ai/opus-mt-zh-en` es un reempaquetado del modelo de traduccion automatica `Helsinki-NLP/opus-mt-zh-en`, desarrollado originalmente por el Language Technology Research Group de la Universidad de Helsinki dentro del proyecto OPUS-MT. El modelo traduce de chino a ingles y se distribuye ahora en formato safetensors y con un unico `tokenizer.json`, pensado para ejecutarse localmente mediante la libreria Kjarni sin necesidad de un runtime de Python, servidor ni servicio en la nube.

Se trata de un transformer encoder-decoder de arquitectura Marian, con 78.008.297 parametros totales (unos 78 millones), lo que lo situa en la categoria de modelos de traduccion ligeros y desplegables en CPU. El repositorio ocupa aproximadamente 0,3 GB y el modelo se descarga en el primer uso.

La relevancia de este paquete es practica: mantiene los pesos originales sin cambios y solo modifica el empaquetado (safetensors con embeddings compartidos almacenados una sola vez y tokenizadores SentencePiece unificados en `tokenizer.json`), lo que facilita su integracion en aplicaciones nativas en Rust, C++, C#, Go o Python a traves de la libreria Kjarni. No es un modelo nuevo ni aporta mejoras de calidad sobre el original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | 78.008.297 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,3 GB |
| Libreria de despliegue | kjarni |
| Modelo base | Helsinki-NLP/opus-mt-zh-en |
| Pipeline | translation |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de tipo Marian, la arquitectura empleada por la familia OPUS-MT de Helsinki-NLP para traduccion neuronal. Consta de 78 millones de parametros y traduce exclusivamente en la direccion chino a ingles; para la direccion inversa existe un modelo separado (`opus-mt-en-zh`). El reempaquetado de Kjarni no altera los pesos: unicamente guarda los embeddings compartidos una sola vez en safetensors y convierte los dos tokenizadores SentencePiece originales en un unico `tokenizer.json`.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales. La model card remite a la model card original de Helsinki-NLP para los datos de entrenamiento, benchmarks y limitaciones. El autor del paquete indica que, sobre 10 frases de prueba, la salida de Kjarni en CPU y GPU coincide palabra por palabra con la de `transformers` ejecutando el modelo original, tanto con la busqueda por haces propia del modelo como con decodificacion voraz.

## Capacidades

- Traduccion de texto de chino a ingles, en una unica direccion.
- Ejecucion local sin Python, sin servidor y sin servicios en la nube.
- API nativa disponible en Rust, C++, C#, Go y Python a traves de la libreria Kjarni.
- Uso por linea de comandos mediante `kjarni translate`.
- Decodificacion con busqueda por haces (beam search) propia del modelo y decodificacion voraz.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir articulos, manuales o notas de producto escritos en chino a ingles dentro de un pipeline de publicacion, al ser un modelo ligero que se ejecuta en CPU sin dependencias de Python.
- Localizacion de interfaces y cadenas de aplicacion: integrado mediante la API nativa de Kjarni en Rust, C++ o Go, permite traducir textos de interfaz de chino a ingles en tiempo de compilacion o en el propio dispositivo.
- Procesamiento de correspondencia y correos: traduccion de mensajes de soporte o correos recibidos en chino a ingles para su triaje, al poder ejecutarse localmente y evitar el envio de datos a terceros.
- Analisis de contenidos en redes sociales o foros: traduccion por lotes de comentarios y publicaciones en chino a ingles para su posterior clasificacion o analisis de sentimiento.
- Herramientas de escritorio y aplicaciones ofimaticas: al distribuirse como libreria nativa, se puede incrustar en editores o visores que ofrezcan traduccion bajo demanda sin conexion.
- Traduccion en entornos con requisitos de privacidad: dado que el modelo corre localmente y no requiere servicios en la nube, encaja en escenarios donde el texto no puede salir de la infraestructura propia.
- Prototipado de sistemas de traduccion: su tamano reducido (0,3 GB) y su facil instalacion permiten usarlo como linea base en experimentos de traduccion automatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del reempaquetado no incluye metricas de calidad (BLEU, COMET u otras); remite a la model card original de Helsinki-NLP para los datos de evaluacion. El unico dato de validacion aportado es la equivalencia de salida con `transformers` sobre 10 frases de prueba, en CPU y GPU, con busqueda por haces y decodificacion voraz.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 78 millones de parametros en safetensors y un repositorio de 0,3 GB, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente, y el modelo esta pensado para funcionar tambien en CPU.
- Cabe en GPU consumer: si, por su reducido tamano.
- Opciones de despliegue: libreria Kjarni (Rust, C++, C#, Go, Python) y linea de comandos `kjarni translate`; el modelo original puede ejecutarse con `transformers`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kjarni-ai/opus-mt-zh-en | 78 M | no disponible | zh, en | CC BY 4.0 | safetensors |
| Helsinki-NLP/opus-mt-zh-en | 78 M (mismo modelo) | no disponible | zh, en | CC BY 4.0 | safetensors / PyTorch |
| kjarni-ai/opus-mt-en-zh | no disponible | no disponible | en, zh | no disponible | safetensors |

La comparativa se limita al modelo original del que deriva y a su contraparte de direccion inversa empaquetada por el mismo autor; no se dispone de datos de rendimiento para comparar con otras alternativas de traduccion chino-ingles.

## Limitaciones y advertencias

- Modelo de una sola direccion: solo traduce de chino a ingles; para la direccion inversa hay que usar `opus-mt-en-zh`.
- No es un modelo nuevo: los pesos son identicos a `Helsinki-NLP/opus-mt-zh-en`; no incorpora mejoras de calidad respecto al original.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones especificas de contexto o dominio; la model card remite a la del modelo original.
- La licencia CC BY 4.0 permite uso comercial con atribucion; es necesario citar a los autores originales (Tiedemann y Thottingal, EAMT 2020).
- Requiere Kjarni 0.8.9 o posterior para su uso mediante la libreria.
- El proyecto Kjarni y este empaquetado no estan afiliados ni respaldados por la Universidad de Helsinki.
- No se documentan capacidades de contexto largo, tool calling ni agentes; su uso previsto es la traduccion de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/opus-mt-zh-en
- Modelo original: https://huggingface.co/Helsinki-NLP/opus-mt-zh-en
- Modelo de direccion inversa: https://huggingface.co/kjarni-ai/opus-mt-en-zh
- Documentacion de Kjarni: https://kjarni.ai
- Repositorio de transformers: https://github.com/huggingface/transformers
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Cita: Tiedemann, J. y Thottingal, S. (2020). OPUS-MT -- Building open translation services for the World. Proceedings of the 22nd Annual Conference of the European Association for Machine Translation (EAMT), Lisboa.
