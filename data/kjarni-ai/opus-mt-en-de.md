# kjarni-ai/opus-mt-en-de

## Resumen

`kjarni-ai/opus-mt-en-de` es un paquete redistribuido del modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-de`, desarrollado originalmente por el Language Technology Research Group de la Universidad de Helsinki dentro del proyecto OPUS-MT. El modelo traduce de ingles a aleman y esta empaquetado para ejecutarse localmente mediante Kjarni, una libreria nativa que no requiere Python, servidor ni servicio en la nube.

Los pesos de traduccion son identicos a los del modelo original; solo cambia el empaquetado: los pesos se almacenan en formato safetensors (con el embedding compartido sin duplicar) y los dos tokenizadores SentencePiece se convierten en un unico `tokenizer.json`. El modelo ocupa aproximadamente 300 MB, tiene 74.468.597 parametros y se distribuye bajo licencia CC BY 4.0.

Su relevancia actual radica en que ofrece traduccion EN-DE offline con una unica libreria nativa, con enlaces para Python, Rust, C#, C++ y Go, y con salida verificada como identica a la de `transformers` sobre un conjunto de 16 frases de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | 74.468.597 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, de |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (tokenizer en `tokenizer.json`) |
| Tamano del repo | 1.0 GB |
| Direccion de traduccion | en -> de (unica direccion) |
| Libreria | kjarni (0.9.5 probada) |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-en-de`, un modelo de traduccion neuronal basado en la arquitectura Marian, es decir, un transformer encoder-decoder entrenado para traduccion automatica. El empaquetado de Kjarni no modifica los pesos ni el entrenamiento: solo convierte el almacenamiento a safetensors, evita duplicar el embedding compartido y unifica los dos tokenizadores SentencePiece en un unico `tokenizer.json`.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card remite a la ficha original de `Helsinki-NLP/opus-mt-en-de` para detalles de entrenamiento, benchmarks y limitaciones. Como innovacion de empaquetado, destaca la verificacion de equivalencia: sobre 16 frases de prueba, la salida de Kjarni en CPU y GPU coincide exactamente con la de `transformers` ejecutando el modelo original.

## Capacidades

- Traduccion de texto de ingles a aleman (direccion unica; para DE->EN existe `opus-mt-de-en`).
- Ejecucion local sin Python, servidor ni servicio en la nube, mediante una libreria nativa.
- Integracion en multiples lenguajes: Python, Rust, C#, C++ (C++23) y Go.
- Interfaz de linea de comandos (`kjarni translate`) y API programatica (`Translator`).
- Descarga automatica del modelo en el primer uso (aproximadamente 300 MB).
- No dispone de tool calling, function calling, modo agente, vision, audio ni modo de razonamiento; su unica tarea es la traduccion.

## Casos de uso

- Traduccion offline en aplicaciones de escritorio: el modelo se integra como libreria nativa en una aplicacion local y traduce texto EN-DE sin conexion ni dependencia de Python, lo que simplifica el despliegue en entornos aislados.
- Traduccion de documentacion tecnica en pipelines de compilacion: mediante la CLI o la API de Rust/Go se puede traducir contenido EN-DE de forma determinista durante el proceso de build, sin llamadas a servicios externos.
- Procesamiento de registros y logs multilingues: en sistemas que generan mensajes en ingles y necesitan version alemana para auditoria o soporte, el modelo traduce localmente sin enviar datos a terceros.
- Traduccion en dispositivos con recursos limitados: con unos 300 MB de modelo y ejecucion en CPU, es adecuado para portatiles, contenedores pequenos o entornos edge donde no cabe un modelo de traduccion de mayor tamano.
- Localizacion de interfaces y cadenas de texto: la API `Translator` permite traducir cadenas EN-DE de forma programatica dentro de herramientas de localizacion, con salida equivalente a la del modelo de referencia.
- Traduccion de correos o mensajes en herramientas internas: al ser un modelo pequeno y rapido en CPU, puede servir para traducir automaticamente mensajes EN-DE en aplicaciones corporativas sin exponer contenido a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica unicamente que, sobre un conjunto de 16 frases de prueba, la salida de Kjarni en CPU y GPU coincide exactamente con la de `transformers` ejecutando el modelo original. Para metricas de calidad de traduccion (BLEU, COMET, etc.) se remite a la ficha original de `Helsinki-NLP/opus-mt-en-de`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo pesa aproximadamente 300 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es suficiente, y tambien funciona en CPU.
- Cabe en GPU consumer: si, dado el tamano de aproximadamente 300 MB.
- Opciones de despliegeme: libreria nativa Kjarni (CLI, Python, Rust, C#, C++, Go); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| kjarni-ai/opus-mt-en-de | 74.468.597 | no disponible | en, de | CC BY 4.0 | safetensors | Empaquetado Kjarni, ~300 MB, sin Python |
| Helsinki-NLP/opus-mt-en-de | no disponible en esta ficha | no disponible | en, de | CC BY 4.0 | no disponible | Modelo original; mismos pesos |
| kjarni-ai/opus-mt-de-en | no disponible | no disponible | de, en | no disponible | no disponible | Direccion inversa DE->EN del mismo proyecto |

La comparativa se limita a los modelos mencionados en la informacion disponible; no se aportan datos de benchmarks comparativos.

## Limitaciones y advertencias

- Traduce solo en una direccion (EN->DE); para DE->EN debe usarse `opus-mt-de-en`.
- No es un modelo nuevo: los pesos son los de `Helsinki-NLP/opus-mt-en-de`; cualquier limitacion del original aplica igualmente.
- No se dispone de datos sobre sesgos, riesgo de alucinacion o limitaciones de contexto en la informacion proporcionada; se remite a la ficha original.
- La licencia CC BY 4.0 permite uso comercial con atribucion; es obligatorio acreditar al proyecto OPUS-MT y a la Universidad de Helsinki.
- Kjarni y este empaquetado no estan afiliados ni respaldados por la Universidad de Helsinki.
- La libreria se probo con Kjarni 0.9.5; versiones distintas pueden requerir verificacion.
- No dispone de capacidades de generacion abierta, razonamiento, tool calling ni vision; su unico proposito es la traduccion.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/opus-mt-en-de
- Modelo original: https://huggingface.co/Helsinki-NLP/opus-mt-en-de
- Modelo inverso DE->EN: https://huggingface.co/kjarni-ai/opus-mt-de-en
- Guia de traduccion offline: https://kjarni.ai/blog/offline-translation-python/
- Documentacion de Kjarni: https://kjarni.ai
- Repositorio Kjarni: https://github.com/kjarni-ai/kjarni
- Releases: https://github.com/kjarni-ai/kjarni/releases/latest
- Libreria Go: https://github.com/kjarni-ai/kjarni-go
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Transformers: https://github.com/huggingface/transformers
