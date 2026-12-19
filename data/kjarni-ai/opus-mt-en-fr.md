# kjarni-ai/opus-mt-en-fr

## Resumen

`kjarni-ai/opus-mt-en-fr` es un empaquetado del modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-fr`, desarrollado originalmente por el Grupo de Investigacion en Tecnologia del Lenguaje de la Universidad de Helsinki. No se trata de un modelo nuevo: los pesos de traduccion son identicos a los del original y solo cambia el formato de distribucion, orientado a ejecutarse localmente con la libreria Kjarni sin necesidad de Python, servidor ni servicio en la nube.

El modelo es un transformer encoder-decoder de arquitectura Marian, con 75.193.466 parametros y una direccion unica de traduccion (ingles a frances). El repositorio ocupa 0,3 GB y el modelo pesa aproximadamente 300 MB, descargandose en el primer uso. La relevancia de este empaquetado reside en su portabilidad: ofrece bindings nativos en Python, Rust, C#, C++ y Go, y permite traduccion offline en entornos donde no se quiere desplegar un runtime de Python ni dependencias de PyTorch.

La licencia es Apache 2.0, la misma que el modelo original, lo que facilita su integracion en productos comerciales. El proyecto Kjarni no esta afiliado ni respaldado por la Universidad de Helsinki.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | 75.193.466 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, fr (direccion en a fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 0,3 GB |
| Modelo base | Helsinki-NLP/opus-mt-en-fr |
| Libreria | kjarni |
| Pipeline | translation |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer encoder-decoder de la familia Marian, la arquitectura empleada por Helsinki-NLP para la coleccion OPUS-MT. Consta de 75.193.466 parametros y traduce exclusivamente de ingles a frances. El empaquetado de Kjarni no modifica los pesos ni el entrenamiento: solo reorganiza el almacenamiento en safetensors (manteniendo una sola copia del embedding compartido en lugar de duplicarlo) y convierte los dos tokenizadores SentencePiece originales en un unico `tokenizer.json`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card remite a la ficha original de Helsinki-NLP para esos detalles. Como innovacion tecnica del empaquetado, se indica que en 11 frases de prueba la salida de Kjarni en CPU y GPU coincide palabra por palabra con `transformers` ejecutando el modelo original, tanto con la busqueda por haz propia del modelo como con decodificacion greedy.

## Capacidades

- Traduccion de texto de ingles a frances, en una unica direccion (para la inversa existe `opus-mt-fr-en`).
- Ejecucion local sin runtime de Python, sin servidor y sin servicio en la nube.
- Bindings nativos en Python, Rust, C#, C++ (C++23) y Go, ademas de interfaz de linea de comandos.
- Decodificacion con busqueda por haz propia del modelo o decodificacion greedy.
- No dispone de tool calling, razonamiento multi-paso, modo thinking, vision ni audio: es un modelo de traduccion puro.
- Capacidad multilingue limitada a los dos idiomas del par en-fr.

## Casos de uso

- Traduccion offline en aplicaciones de escritorio: el modelo se descarga una vez (unos 300 MB) y traduce localmente sin conexion, lo que resulta adecuado para herramientas instaladas en equipos sin acceso a red o con requisitos de privacidad.
- Localizacion de interfaces y cadenas de producto: con la CLI `kjarni translate` o los bindings de Python se pueden traducir ficheros de recursos en ingles a frances dentro de un pipeline de build, sin levantar un servicio externo.
- Traduccion en el borde (edge) o en dispositivos con recursos limitados: al no requerir Python ni PyTorch y pesar unos 300 MB, encaja en contenedores pequenos o entornos embebidos donde un runtime de ML completo seria excesivo.
- Traduccion de documentacion tecnica y soporte: para articulos, manuales o tickets en ingles que deban publicarse en frances, el modelo ofrece una traduccion de calidad razonable con latencia baja en CPU.
- Integracion en servicios backend en Rust, Go o C#: los bindings nativos permiten incorporar traduccion en un microservicio existente sin anadir una dependencia de Python, reduciendo la superficie de despliegue.
- Procesamiento por lotes de corpus en-fr: para conjuntos de frases o parrafos en investigacion o analisis, la ejecucion local con decodificacion greedy permite procesar volumenes sin coste por API.
- Traduccion de contenido generado por usuarios en foros o comentarios: al ejecutarse en local, se evita enviar texto potencialmente sensible a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha original de `Helsinki-NLP/opus-mt-en-fr` para los datos de evaluacion. El unico dato de rendimiento reportado es una comprobacion de equivalencia: en 11 frases de prueba, la salida de Kjarni en CPU y GPU coincide palabra por palabra con `transformers` sobre el modelo original, con busqueda por haz y con decodificacion greedy.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 75 millones de parametros y pesos en safetensors de unos 300 MB, el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con al menos 1 GB de VRAM libre es suficiente (por ejemplo, RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en practicamente cualquier modelo actual; tambien funciona en CPU, segun la propia model card.
- Opciones de despliegue: libreria Kjarni (CLI, Python, Rust, C#, C++, Go) con libreria nativa y sin runtime de Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/opus-mt-en-fr | 75.193.466 | no disponible | en, fr | Apache 2.0 | Hugging Face, libreria Kjarni |
| Helsinki-NLP/opus-mt-en-fr | no disponible en la informacion | no disponible | en, fr | Apache 2.0 | Hugging Face (modelo base) |
| kjarni-ai/opus-mt-fr-en | no disponible en la informacion | no disponible | fr, en | no disponible en la informacion | Hugging Face (direccion inversa) |

La comparativa se limita al modelo base y a la variante de direccion inversa citada en la model card; no se dispone de datos de otros modelos de traduccion en la informacion proporcionada.

## Limitaciones y advertencias

- Traduce solo de ingles a frances; para la direccion inversa hay que usar `opus-mt-fr-en`.
- No es un modelo nuevo: los pesos son los de `Helsinki-NLP/opus-mt-en-fr`, por lo que hereda sus sesgos, errores y limitaciones, que la model card remite a consultar en la ficha original.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto en la documentacion proporcionada.
- Requiere Kjarni 0.8.9 o posterior; el modelo no se distribuye como un checkpoint estandar de `transformers`.
- El proyecto Kjarni no esta afiliado ni respaldado por la Universidad de Helsinki.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base original.
- La model card no documenta cuantizaciones ni requisitos de hardware detallados, por lo que el despliegue en produccion debe validarse con pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kjarni-ai/opus-mt-en-fr
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-fr
- Variante inversa: https://huggingface.co/kjarni-ai/opus-mt-fr-en
- Web de Kjarni: https://kjarni.ai
- Guia de traduccion offline en Python sin PyTorch: https://kjarni.ai/blog/offline-translation-python/
- Repositorio y releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Repositorio Kjarni: https://github.com/kjarni-ai/kjarni
- Libreria Go: https://github.com/kjarni-ai/kjarni-go
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Referencia de `transformers`: https://github.com/huggingface/transformers
