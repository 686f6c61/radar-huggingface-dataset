# kjarni-ai/opus-mt-en-zh

## Resumen

`opus-mt-en-zh` de kjarni-ai es un paquete de traduccion automatica ingles-chino basado en el modelo Marian de Helsinki-NLP (`Helsinki-NLP/opus-mt-en-zh`). No es un modelo nuevo: los pesos de traduccion son identicos a los del original y el trabajo de kjarni-ai se limita al empaquetado para su ejecucion local mediante Kjarni, una libreria nativa que no requiere entorno Python, servidor ni servicio en la nube.

El modelo tiene 78.008.297 parametros y un tamano de repositorio de 0,3 GB. La arquitectura es de tipo transformer encoder-decoder (Marian), con pesos almacenados en safetensors y los dos tokenizadores SentencePiece originales convertidos en un unico `tokenizer.json`.

Su relevancia radica en la distribucion: permite traduccion offline en aplicaciones de escritorio, moviles o entornos sin conectividad, con bindings para linea de comandos, Python, Rust, C#, C++ y Go. La licencia es Apache 2.0, la misma que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | 78.008.297 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) y chino (zh, cmn_Hans, cmn_Hant, yue_Hans, yue_Hant) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es Marian, una arquitectura transformer encoder-decoder desarrollada en el marco del proyecto OPUS-MT de la Universidad de Helsinki. El paquete conserva los pesos de traduccion sin modificaciones y solo cambia el empaquetado: los pesos se almacenan en safetensors con el embedding compartido almacenado una sola vez en lugar de duplicado, y los dos tokenizadores SentencePiece se convierten en un unico `tokenizer.json`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card remite a la ficha original de `Helsinki-NLP/opus-mt-en-zh` para los detalles de entrenamiento, benchmarks y limitaciones. Segun el autor, en 11 frases de prueba la salida de Kjarni en CPU y GPU coincide palabra por palabra con la de `transformers` ejecutando el modelo original, tanto con la busqueda por haz propia del modelo como con decodificacion voraz.

## Capacidades

- Traduccion de texto de ingles a chino en una unica direccion; para la direccion inversa existe el modelo separado `opus-mt-zh-en`.
- Generacion de varias variantes de chino seleccionadas mediante un token al inicio de la entrada que Kjarni anade automaticamente: mandarin en caracteres simplificados (`zh`, `Chinese`, `cmn_Hans`), mandarin en caracteres tradicionales (`cmn_Hant`), cantonés en simplificado (`yue_Hans`) y cantonés en tradicional (`yue_Hant`).
- Ejecucion local sin entorno Python, servidor ni servicio en la nube, mediante una libreria nativa.
- Bindings oficiales para linea de comandos, Python, Rust, C#, C++ (C++23) y Go.
- Descarga automatica del modelo en el primer uso.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion offline en aplicaciones de escritorio: el modelo se integra como libreria nativa (Rust, C++, C#) en herramientas de escritorio que deben traducir contenido ingles a chino sin conexion a internet, algo util en entornos air-gapped o con conectividad intermitente.
- Localizacion de interfaces y documentacion: traduccion por lotes de cadenas de interfaz y manuales de producto de ingles a chino simplificado o tradicional, eligiendo la variante mediante el codigo de destino (`cmn_Hans`, `cmn_Hant`).
- Atencion al cliente en mercados de habla china: traduccion en tiempo real de mensajes de soporte en ingles a mandarin o cantonés dentro de aplicaciones de mensajeria, sin enviar datos a servicios en la nube.
- Procesamiento de contenido en pipelines de datos: traduccion de articulos, correos o registros en ingles a chino dentro de flujos automatizados, con la ventaja de que el modelo pesa unos 300 MB y puede desplegarse en servidores modestos.
- Soporte a aplicaciones moviles o embebidas: al no requerir runtime de Python ni servidor, el modelo puede empaquetarse en aplicaciones que necesitan traduccion puntual de ingles a chino en el dispositivo.
- Traduccion de soporte a comunidades de habla cantonesa: uso de las variantes `yue_Hans` y `yue_Hant` para adaptar contenido a audiencias de Hong Kong, Macao o comunidades cantonoparlantes.
- Prototipado rapido en investigacion: evaluacion de traduccion ingles-chino en entornos de desarrollo sin PyTorch, usando los bindings de Python o Go para integrar el traductor en scripts de analisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que en 11 frases de prueba la salida de Kjarni coincide palabra por palabra con `transformers` ejecutando el modelo original, tanto con busqueda por haz como con decodificacion voraz, pero no se aportan metricas de calidad de traduccion (BLEU, COMET, etc.) ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo tiene 78 millones de parametros y el repositorio ocupa 0,3 GB, por lo que en precision completa o media el consumo de memoria es muy reducido y cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) es mas que suficiente.
- Cabe en GPU consumer: si, dado el tamano del modelo.
- Opciones de despliegue: libreria nativa Kjarni (0.8.9 o superior) con bindings para linea de comandos, Python, Rust, C#, C++ y Go. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El autor menciona ejecucion en CPU y GPU con salida identica a `transformers`, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/opus-mt-en-zh | 78.008.297 | no disponible | en, zh (varias variantes) | Apache 2.0 | Hugging Face, libreria Kjarni |
| Helsinki-NLP/opus-mt-en-zh | no disponible en la informacion | no disponible | en, zh | Apache 2.0 | Hugging Face, transformers |
| kjarni-ai/opus-mt-zh-en | no disponible en la informacion | no disponible | zh, en | no disponible en la informacion | Hugging Face |

La comparativa se limita a los modelos mencionados en la informacion proporcionada: el original de Helsinki-NLP (mismos pesos, empaquetado distinto) y el modelo inverso `opus-mt-zh-en` del mismo autor. No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; la model card remite a la ficha original de Helsinki-NLP.
- Riesgo de alucinacion: no documentado; al tratarse de un modelo de traduccion, el riesgo principal es de traducciones incorrectas o poco naturales, no de contenido inventado.
- Limitaciones de contexto o idioma: el modelo solo traduce de ingles a chino; para la direccion inversa es necesario usar `opus-mt-zh-en`. La longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, la misma que el modelo original.
- Caveats para produccion: el modelo requiere Kjarni 0.8.9 o posterior; la salida coincide con `transformers` segun el autor, pero no se han publicado benchmarks de calidad de traduccion. Kjarni y este empaquetado no estan afiliados ni respaldados por la Universidad de Helsinki. El modelo se descarga en el primer uso (unos 300 MB).

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/kjarni-ai/opus-mt-en-zh)
- [Modelo original Helsinki-NLP/opus-mt-en-zh](https://huggingface.co/Helsinki-NLP/opus-mt-en-zh)
- [Modelo inverso opus-mt-zh-en](https://huggingface.co/kjarni-ai/opus-mt-zh-en)
- [Sitio de Kjarni](https://kjarni.ai)
- [Guia: traduccion offline en Python sin PyTorch](https://kjarni.ai/blog/offline-translation-python/)
- [Repositorio Kjarni en GitHub](https://github.com/kjarni-ai/kjarni)
- [Releases de Kjarni](https://github.com/kjarni-ai/kjarni/releases/latest)
- [Paquete Go de Kjarni](https://github.com/kjarni-ai/kjarni-go)
- [Transformers (Hugging Face)](https://github.com/huggingface/transformers)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
