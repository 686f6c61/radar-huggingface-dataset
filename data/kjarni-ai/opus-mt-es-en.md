# kjarni-ai/opus-mt-es-en

## Resumen

`kjarni-ai/opus-mt-es-en` es un paquete redistribuido del modelo de traduccion automatica `Helsinki-NLP/opus-mt-es-en`, desarrollado originalmente por el Language Technology Research Group de la Universidad de Helsinki dentro del proyecto OPUS-MT. Su funcion es traducir texto de espanol a ingles de forma unidireccional. El modelo no introduce cambios en los pesos: la aportacion de `kjarni-ai` es exclusivamente de empaquetado para el runtime Kjarni, una biblioteca nativa que permite ejecutar la traduccion en local sin Python, sin servidor y sin servicios en la nube.

La arquitectura es un transformer encoder-decoder de tipo Marian, con 78.008.297 parametros totales y un repositorio de 0,3 GB. Los pesos se almacenan en formato safetensors, con el embedding compartido guardado una sola vez, y los dos tokenizadores SentencePiece originales se han convertido en un unico `tokenizer.json`. El modelo esta publicado bajo licencia Apache 2.0 y soporta espanol e ingles.

Es relevante para desarrolladores que necesitan traduccion offline de baja latencia y tamano reducido, integrable en aplicaciones de escritorio, moviles o entornos sin GPU, mediante APIs nativas en Python, Rust, C#, C++ y Go, o desde linea de comandos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder Marian (seq2seq) |
| Parametros totales | 78.008.297 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | espanol (es), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-es-en`, un sistema de traduccion neuronal de tipo Marian basado en transformer encoder-decoder. El empaquetado de Kjarni conserva los pesos de traduccion sin modificaciones y solo altera la representacion: los pesos se serializan en safetensors con el embedding compartido almacenado una unica vez en lugar de duplicado, y los dos tokenizadores SentencePiece se fusionan en un unico `tokenizer.json`.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de RLHF o DPO, ni innovaciones tecnicas adicionales. La model card remite a la ficha original de `Helsinki-NLP/opus-mt-es-en` para los datos de entrenamiento, benchmarks y limitaciones. La verificacion reportada por el autor indica que, sobre 10 frases de prueba, la salida de Kjarni en CPU y GPU coincide palabra por palabra con la de `transformers` ejecutando el modelo original, tanto con busqueda por haz (beam search) propia del modelo como con decodificacion voraz (greedy).

## Capacidades

- Traduccion de texto unidireccional de espanol a ingles.
- Ejecucion local sin runtime de Python, sin servidor y sin servicio en la nube.
- Integracion mediante biblioteca nativa Kjarni (requiere version 0.8.9 o superior) con APIs en Python, Rust, C#, C++23 y Go.
- Uso desde linea de comandos con `kjarni translate`.
- Decodificacion con busqueda por haz del modelo o decodificacion voraz.
- Soporte de CPU y GPU, con resultados equivalentes segun la verificacion del autor.
- No dispone de tool calling, modo de razonamiento, vision, audio ni capacidades de agente.

## Casos de uso

- Traduccion offline en aplicaciones de escritorio: el modelo se descarga en la primera ejecucion (unos 300 MB) y permite traducir texto de espanol a ingles sin conexion a internet, lo que resulta adecuado para herramientas con requisitos de privacidad o entornos aislados.
- Procesamiento de documentos en pipelines locales: se puede integrar en scripts de linea de comandos o en servicios internos para traducir lotes de texto espanol a ingles antes de indexarlos o analizarlos, sin depender de APIs externas.
- Integracion en aplicaciones moviles o embebidas: al no requerir Python ni servidor y ocupar 0,3 GB, el modelo encaja en aplicaciones nativas escritas en C++, C#, Rust o Go que necesiten traduccion puntual de cadenas de interfaz o contenido.
- Normalizacion de datos multilingues para entrenamiento: util para convertir corpus en espanol a ingles como paso previo a la construccion de datasets o a la comparacion con fuentes en ingles.
- Traduccion de consultas o formularios en herramientas internas: un backend escrito en Go o Rust puede exponer la traduccion es-en para equipos que trabajen con contenido en espanol y necesiten salida en ingles, con latencia local y sin coste por peticion.
- Prototipado academico y evaluacion de sistemas de traduccion: al coincidir la salida con `transformers` sobre el modelo original, sirve como referencia reproducible en entornos sin PyTorch o sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha original de `Helsinki-NLP/opus-mt-es-en` para los datos de evaluacion.

## Requisitos de hardware

- El repositorio ocupa 0,3 GB y el modelo pesa aproximadamente 300 MB, por lo que cabe en memoria de cualquier equipo moderno.
- Inferencia en CPU viable: el autor verifica resultados equivalentes a `transformers` en CPU y GPU.
- VRAM estimada para GPU: no disponible de forma explicita; por el tamano de pesos (78 millones de parametros), el uso de memoria es reducido y cabe en cualquier GPU consumer.
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU consumer (por ejemplo, RTX 4090) o profesional (A100, H100) dispone de memoria mas que suficiente.
- Opciones de despliegue: runtime nativo Kjarni (bibliotecas para Python, Rust, C#, C++23 y Go) y linea de comandos `kjarni translate`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| kjarni-ai/opus-mt-es-en | 78.008.297 | no disponible | es, en | Apache 2.0 | safetensors, runtime Kjarni |
| Helsinki-NLP/opus-mt-es-en | no disponible en esta ficha | no disponible | es, en | Apache 2.0 | transformers (modelo original) |
| kjarni-ai/opus-mt-en-es | no disponible | no disponible | en, es | no disponible | safetensors, runtime Kjarni (direccion inversa) |

El modelo es, en pesos, identico a `Helsinki-NLP/opus-mt-es-en`; la diferencia frente al original es el empaquetado (safetensors con embedding compartido y tokenizador unificado) y el runtime nativo sin Python. `kjarni-ai/opus-mt-en-es` cubre la direccion inversa ingles a espanol.

## Limitaciones y advertencias

- Traduccion unidireccional: solo espanol a ingles; para ingles a espanol hay que usar `opus-mt-en-es`.
- No es un modelo nuevo: los pesos son los de `Helsinki-NLP/opus-mt-es-en`; cualquier limitacion del original se mantiene.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion o calidad en dominios especializados en la informacion proporcionada; se remite a la model card original.
- Longitud de contexto no disponible; no se debe asumir capacidad para textos muy largos sin verificar.
- Requiere Kjarni 0.8.9 o superior; no se documenta compatibilidad con otros runtimes como transformers, vLLM o llama.cpp.
- Licencia Apache 2.0: permite uso comercial, pero no hay afiliacion ni aval de la Universidad de Helsinki por parte de Kjarni.
- El modelo no dispone de tool calling, agentes ni modo de razonamiento; no debe usarse para tareas generativas generales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/opus-mt-es-en
- Modelo original: https://huggingface.co/Helsinki-NLP/opus-mt-es-en
- Modelo inverso: https://huggingface.co/kjarni-ai/opus-mt-en-es
- Web de Kjarni: https://kjarni.ai
- Guia de traduccion offline: https://kjarni.ai/blog/offline-translation-python/
- Repositorio Kjarni: https://github.com/kjarni-ai/kjarni
- Releases: https://github.com/kjarni-ai/kjarni/releases/latest
- Cliente Go: https://github.com/kjarni-ai/kjarni-go
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
