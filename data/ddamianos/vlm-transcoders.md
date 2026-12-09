# ddamianos/vlm-transcoders

## Resumen

`ddamianos/vlm-transcoders` es una colección de transcoders MLP por capa (transcoders de interpretabilidad, emparentados con los sparse autoencoders) entrenados sobre cuatro modelos base: Gemma-3-4B-IT, Gemma-3-12B-IT, Qwen2.5-VL-3B-Instruct y Qwen2.5-VL-7B-Instruct. No es un modelo generativo: cada transcoder aprende a mapear la entrada de la MLP de una capa concreta a la salida de esa misma MLP, lo que permite descomponer y analizar las representaciones internas del modelo base. El autor es `ddamianos` y la licencia es Apache 2.0.

La relevancia de esta publicación está en que cubre tanto modelos de texto (Gemma-3) como modelos visión-lenguaje (Qwen2.5-VL), lo que facilita estudiar circuitos multimodales con una herramienta de interpretabilidad mecanicista estandarizada. Cada transcoder usa una expansión de 16x con activación TopK de k=64, y el repositorio se organiza por modelo base y por capa, con un `config.json` que declara los puntos de enganche (hook points) y las dimensiones.

El tamaño del repositorio es de 184 GB, coherente con almacenar decenas de transcoders por modelo. El modelo base no es necesario para cargar los transcoders, pero sí para ejecutar la inferencia sobre la que se aplican. No se han publicado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transcoder MLP por capa (expansión 16x, TopK k=64) |
| Parametros totales | No disponible (depende de capa y modelo base; d_in y d_sae por capa en la tabla siguiente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` por capa) |

Detalle por modelo base:

| Carpeta | Modelo base | Capas | d_in | d_sae |
|---|---|---|---|---|
| `gemma-3-4b-it/` | google/gemma-3-4b-it | 34 | 2560 | 40960 |
| `gemma-3-12b-it/` | google/gemma-3-12b-it | 48 | 3840 | 61440 |
| `qwen2.5-vl-3b-instruct/` | Qwen/Qwen2.5-VL-3B-Instruct | 36 | 2048 | 32768 |
| `qwen2.5-vl-7b-instruct/` | Qwen/Qwen2.5-VL-7B-Instruct | 28 | 3584 | 57344 |

## Arquitectura y entrenamiento

Cada transcoder es una capa lineal con expansión 16x respecto a la dimensión de entrada de la MLP del modelo base, seguida de una activación TopK con k=64. La función objetivo es reconstruir la salida de la MLP a partir de su entrada, de modo que las activaciones dispersas del transcoder actúan como features interpretables de la computación de esa capa. El repositorio incluye un `config.json` por capa con los hook points, `d_in`, `d_sae` y `top_k`.

El caso de Qwen2.5-VL-7B es especial: la carpeta corresponde al modelo híbrido usado en el paper asociado, donde la capa 3 es un coder reentrenado y el resto son transcoders estándar. No se detallan en la model card el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO, ya que se trata de artefactos de interpretabilidad y no de un modelo generativo. Tampoco se especifican innovaciones como decodificación especulativa o atención lineal, por no ser aplicables.

## Capacidades

- Análisis de interpretabilidad mecanicista: descomposición de la computación de la MLP de una capa concreta en features dispersas (TopK k=64).
- Reconstrucción de activaciones: cada transcoder aproxima la salida de la MLP a partir de su entrada, permitiendo estudiar qué información transforma cada capa.
- Cobertura multimodal: incluye transcoders para modelos visión-lenguaje (Qwen2.5-VL-3B y 7B) y para modelos de texto (Gemma-3-4B y 12B).
- Cobertura por capa: 34, 48, 36 y 28 capas respectivamente, lo que permite análisis capa a capa y comparativas entre profundidades.
- Integración con `huggingface_hub`: descarga selectiva de una capa (`hf_hub_download`) o de un modelo completo (`snapshot_download` con `allow_patterns`).
- No soporta tool calling, function calling, agentes ni generación de texto: no es un modelo generativo.
- Capacidades multilingües: no disponibles como propiedad del artefacto (dependen del modelo base).

## Casos de uso

- Auditoría de representaciones internas: cargar los transcoders de varias capas de Gemma-3-4B y comparar qué features se activan ante distintas entradas, para localizar la capa donde emerge una capacidad concreta.
- Estudio de circuitos multimodales: usar los transcoders de Qwen2.5-VL-7B para analizar cómo se transforman las representaciones en capas donde convergen información visual y textual.
- Detección de features tóxicas o sesgadas: inspeccionar las activaciones TopK de capas intermedias para identificar features asociadas a contenido sensible antes de desplegar el modelo base.
- Investigación reproducible: el formato por capa con `config.json` y `model.safetensors` facilita reproducir experimentos y comparar resultados entre laboratorios.
- Análisis del híbrido del paper: estudiar la capa 3 reentrenada de Qwen2.5-VL-7B frente al transcoder estándar para evaluar el efecto del reentrenamiento.
- Docencia en interpretabilidad: usar los transcoders de Gemma-3-4B (34 capas, d_in 2560) como ejemplo manejable para enseñar sparse autoencoders y transcoders en un curso.
- Comparativa entre arquitecturas: contrastar los transcoders de Gemma-3 y Qwen2.5-VL para estudiar diferencias en la estructura de features entre familias de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamaño del transcoder cargado y del modelo base sobre el que se aplica.
- El repositorio completo ocupa 184 GB, por lo que se recomienda descarga selectiva por capa o por modelo base.
- GPU recomendadas: no disponibles; para análisis de una sola capa con Gemma-3-4B (d_in 2560, d_sae 40960) basta una GPU consumer con suficiente VRAM para el modelo base y el transcoder.
- Cabe en GPU consumer: probable para modelos base pequeños (Gemma-3-4B, Qwen2.5-VL-3B) con cuantización del modelo base, aunque no se especifican requisitos exactos.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el uso previsto es mediante `huggingface_hub` y código de interpretabilidad propio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Modelos base cubiertos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ddamianos/vlm-transcoders | Transcoder MLP por capa | Gemma-3-4B/12B, Qwen2.5-VL-3B/7B | No disponible | Apache 2.0 | Hugging Face |
| Sparse autoencoders (SAE) de Gemma Scope | SAE por capa | Gemma-2 | No disponible | No disponible en esta ficha | Hugging Face |
| TranscoderTrove | Transcoder por capa | Modelos GPT-2 y Pythia | No disponible | No disponible en esta ficha | Hugging Face |

La comparativa con alternativas concretas no está disponible en la información proporcionada; los nombres de la columna derecha son referencias de categoría y deben verificarse antes de citarse.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para texto, código, matemáticas ni visión de forma directa; solo para análisis de representaciones.
- La calidad de la interpretabilidad depende de la fidelidad de reconstrucción del transcoder, que no se cuantifica en la model card.
- El repositorio no declara idiomas soportados; cualquier conclusión multilingüe depende del modelo base.
- El tamaño de 184 GB exige planificar el almacenamiento y usar descargas selectivas.
- La capa 3 de Qwen2.5-VL-7B es un coder reentrenado, por lo que no es directamente comparable con el resto de capas del mismo modelo.
- No se documentan sesgos, tasas de alucinación ni restricciones de uso comercial más allá de la licencia Apache 2.0.
- No hay benchmarks publicados que permitan validar el rendimiento de los transcoders frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ddamianos/vlm-transcoders
- Modelo base Gemma-3-4B-IT: https://huggingface.co/google/gemma-3-4b-it
- Modelo base Gemma-3-12B-IT: https://huggingface.co/google/gemma-3-12b-it
- Modelo base Qwen2.5-VL-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Modelo base Qwen2.5-VL-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
