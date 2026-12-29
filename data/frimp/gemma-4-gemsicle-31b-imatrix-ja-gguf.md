# FriMP/Gemma-4-Gemsicle-31B-imatrix-ja-GGUF

## Resumen

Gemma-4-Gemsicle-31B-imatrix-ja-GGUF es una cuantización GGUF en formato Q4_K_M de 30.697.345.596 parámetros (aproximadamente 30,7 mil millones) publicada por el usuario FriMP a partir del modelo Blazed-Forge/Gemma-4-Gemsicle-31B, que a su vez deriva de google/gemma-4-31B-it. El trabajo diferencial es el cálculo de una matriz de importancia (imatrix) específica para conversación y roleplay en japonés, usada después para guiar la cuantización Q4_K_M.

La publicación responde a un problema concreto de los modelos multilingües cuantizados: las imatrix calculadas con corpus mayoritariamente en inglés degradan el rendimiento en japonés. FriMP calibra con 512 fragmentos de 512 tokens (unos 260.000 tokens) de texto japonés que mezcla instrucción-respuesta general con roleplay, incluyendo contenido creativo, de personaje y NSFW.

El resultado es relevante porque el autor publica una evaluación reproducible con llama-perplexity que muestra mejoras en PPL sobre la versión Q4_K_M estática en conversación con plantilla de chat (japonés e inglés), aunque con un empeoramiento notable en texto sin plantilla. El repositorio ocupa 18,7 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-31B-it; metadatos del repo sin detalle de arquitectura) |
| Parametros totales | 30.697.345.596 (aproximadamente 30,7B, segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M con imatrix (unica publicada en este repo; el autor indica que otras cuantizaciones no se verificaron) |
| Idiomas soportados | ja (etiqueta de idioma del repo); la evaluacion cubre japones e ingles con plantilla de chat |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (imatrix-Q4_K_M); el calibratorio proviene de un GGUF Q8_0 y la conversion se aplico a un GGUF BF16 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en la informacion proporcionada. Los metadatos identifican el linaje: google/gemma-4-31B-it como base, Blazed-Forge/Gemma-4-Gemsicle-31B como modelo intermedio y esta publicacion como cuantizacion del segundo. El pipeline aparece como "no disponible".

El proceso tecnico documentado por el autor es exclusivamente de cuantizacion: se calcula una imatrix a partir de un GGUF Q8_0 del modelo original, alimentandolo con 512 fragmentos de 512 tokens (aproximadamente 260.000 tokens) extraidos aleatoriamente de un conjunto de datos japones de instruccion-respuesta y roleplay (creativo, de personaje y NSFW). Despues se cuantiza el GGUF BF16 original a Q4_K_M usando esa imatrix. No se reportan datos sobre tokens de preentrenamiento, composicion del dataset de entrenamiento ni tecnicas de alineacion como RLHF o DPO para el modelo base.

## Capacidades

- Generación de texto conversacional en japonés mediante la plantilla de chat de Gemma 4.
- Roleplay y personajes en japonés, que es el caso de uso objetivo declarado por el autor.
- Instrucción-respuesta general en japonés, al incluir ese subconjunto en la calibración.
- Conversación en inglés, aunque el modelo no está etiquetado como multilingüe en el repo; la evaluación publicada obtiene mejor PPL en inglés que en japonés.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` del Hub).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio, matemáticas ni código en la información proporcionada.

## Casos de uso

- Chat conversacional en japonés en local: el repositorio está diseñado para cargarse con llama.cpp u otros runners GGUF y atender conversaciones multi-turno con la plantilla de chat de Gemma 4, donde el autor reporta PPL 53,63 frente a 56,23 de la cuantización estática.
- Roleplay y personajes con presets: la calibración incluye explícitamente datos de roleplay creativo, de personaje y NSFW, lo que reduce la pérdida de calidad en este tipo de diálogos frente a una imatrix centrada en inglés.
- Servicios de chat autoalojados en GPU de consumo: un GGUF Q4_K_M de ~30,7B y 18,7 GB de repo permite servir en una sola RTX 4090 con 24 GB o en dos GPUs consumer, evitando depender de APIs externas.
- Evaluación y comparación de cuantizaciones: el repo publica comandos y resultados con llama-perplexity en cuatro corpus (RP japonés e inglés con y sin plantilla, y wikitext-2), lo que permite replicar el experimento en otras imatrix antes de fijar una cuantización en producción.
- Generación de respuestas en japonés en aplicaciones con requisitos de privacidad: al ser datos y pesos descargables con licencia Apache 2.0, la inferencia puede ejecutarse íntegramente on-premise sin enviar conversaciones a terceros.
- Prototipado de personajes o asistentes de nicho en japonés: un investigador puede evaluar la diferencia de calidad de una imatrix especializada frente a la estática y frente a la versión i1 de mradermacher sin gastar cuotas de API.

## Benchmarks y rendimiento

El autor publica únicamente resultados de perplejidad (llama-perplexity) comparando la cuantización Q4_K_M estática sin imatrix con la Q4_K_M generada con su imatrix japonesa. La evaluación usa corpus de roleplay en japonés e inglés distintos del conjunto de calibración.

| Corpus de evaluacion | Q4_K_M estatica (sin imatrix) | Q4_K_M con imatrix ja | Mejora |
|---|---:|---:|---|
| RP en japones (plantilla de chat Gemma 4) | 56,23 | 53,63 | -2,60 PPL |
| RP en ingles (plantilla de chat Gemma 4) | 27,21 | 25,94 | -1,27 PPL |
| RP en japones (texto sin plantilla) | 59,52 | 73,13 | +13,61 PPL (empeora) |
| wikitext-2 test (texto sin plantilla) | 428,99 | 532,45 | +103,46 PPL (empeora) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica que la validacion de PPL se hizo solo sobre Q4_K_M y que otras cuantizaciones no se verificaron, y señala que la misma degradacion en texto sin plantilla aparece en la version i1 de mradermacher calibrada en inglés.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 18,7 GB; la inferencia en Q4_K_M requiere ese orden de VRAM para cargar los pesos en GPU, mas el espacio de la ventana de contexto. La longitud de contexto no esta disponible, por lo que el margen adicional para clave-valor no puede calcularse con los datos proporcionados.
- GPU recomendadas: A100 u H100 para servicios concurrentes; dos RTX 4090 (24 GB cada una) o una GPU profesional con 32 GB o mas para cargar el modelo en una sola maquina.
- GPU de consumo: cabe en dos RTX 4090 o en configuraciones equivalentes de 48 GB; no cabe en una RTX 4090 individual con 24 GB sin descargar capas a RAM o usar una cuantizacion menor (no validada por el autor).
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, llama-server) son los runners naturales al ser GGUF con imatrix; la etiqueta endpoints_compatible indica compatibilidad con endpoints del Hub. vLLM y TGI dependen de si soportan GGUF, extremo que no consta en la informacion disponible.
- Latencia y throughput: no disponibles; el autor solo publica perplejidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FriMP/Gemma-4-Gemsicle-31B-imatrix-ja-GGUF (este) | ~30,7B | no disponible | PPL RP ja 53,63 / RP en 25,94 (Q4_K_M con imatrix) | apache-2.0 | GGUF Q4_K_M, 0 descargas al registro |
| Blazed-Forge/Gemma-4-Gemsicle-31B-GGUF (Q4_K_M estatico) | ~30,7B | no disponible | PPL RP ja 56,23 / RP en 27,21 | apache-2.0 (heredada del modelo base) | GGUF estatico sin imatrix |
| mradermacher/Gemma-4-Gemsicle-31B-i1-GGUF | ~30,7B | no disponible | no disponible; el autor indica que muestra la misma degradacion en texto sin plantilla | no disponible en la informacion proporcionada | GGUF con imatrix calibrada en inglés |
| google/gemma-4-31B-it | del orden de 31B | no disponible | no disponible | no disponible en la informacion proporcionada | modelo base original |

## Limitaciones y advertencias

- La imatrix japonesa mejora la PPL solo en formato conversacional con plantilla de chat; en texto crudo sin plantilla empeora (RP japones de 59,52 a 73,13; wikitext-2 de 428,99 a 532,45). Es una cuantización para chat, no para generación libre en bruto.
- Solo se valida Q4_K_M; el autor declara que otras cuantizaciones no se verificaron.
- El dataset de calibración incluye contenido NSFW y de roleplay adulto; el sesgo y las recomendaciones de seguridad pueden estar moldeados por esa mezcla.
- El idioma etiquetado es solo ja; el soporte de inglés existe en la práctica (la evaluación lo cubre), pero el resto de idiomas no ha sido evaluado.
- La licencia apache-2.0 se declara siguiendo el modelo base y el intermediario; conviene verificar los términos del modelo original google/gemma-4-31B-it antes de un uso comercial, extremo que no aparece en la información proporcionada.
- La arquitectura, la longitud de contexto y los datos de entrenamiento del modelo base no están disponibles en la información proporcionada; no hay benchmarks de tareas que permitan estimar rendimiento fuera de perplejidad.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin señales de adopción comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FriMP/Gemma-4-Gemsicle-31B-imatrix-ja-GGUF
- Modelo intermedio: https://huggingface.co/Blazed-Forge/Gemma-4-Gemsicle-31B
- Cuantización GGUF estática de referencia: https://huggingface.co/Blazed-Forge/Gemma-4-Gemsicle-31B-GGUF
- Cuantización i1 con imatrix en inglés: https://huggingface.co/mradermacher/Gemma-4-Gemsicle-31B-i1-GGUF
- Modelo base original: https://huggingface.co/google/gemma-4-31B-it
