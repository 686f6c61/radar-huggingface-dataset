# kjarni-ai/opus-mt-en-de

## Resumen

`kjarni-ai/opus-mt-en-de` es un reempaquetado del modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-de`, desarrollado originalmente por el Language Technology Research Group de la Universidad de Helsinki dentro del proyecto OPUS-MT. El modelo traduce de ingles a aleman y esta pensado para ejecutarse de forma local mediante Kjarni, una libreria nativa que no requiere entorno Python, servidor ni servicio en la nube.

No se trata de un modelo nuevo: los pesos de traduccion son identicos a los del original. Lo que cambia es el empaquetado. Los pesos se almacenan en formato safetensors con el embedding compartido guardado una sola vez en lugar de duplicado, y los dos tokenizadores SentencePiece se convierten en un unico `tokenizer.json`. Segun el autor, la salida en CPU y GPU coincide exactamente con la de transformers ejecutando el modelo original sobre un conjunto de 16 frases de prueba.

Arquitectura Marian (transformer encoder-decoder) con 74.468.597 parametros y aproximadamente 300 MB de descarga en el primer uso. Es relevante para desarrolladores que necesitan traduccion EN-DE embebida en aplicaciones nativas (Rust, C++, C#, Go, Python) sin dependencias de Python ni infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | 74.468.597 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | en (origen), de (destino) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Libreria | kjarni |
| Tamano del repo | 1.0 GB |
| Modelo base | Helsinki-NLP/opus-mt-en-de |

## Arquitectura y entrenamiento

El modelo subyacente es un Marian, la arquitectura de traduccion automatica neuronal desarrollada por Microsoft Research y adoptada por el proyecto OPUS-MT de la Universidad de Helsinki. Se trata de un transformer encoder-decoder clasico con atencion completa, disenado especificamente para traduccion. El reempaquetado de Kjarni no modifica los pesos ni el entrenamiento; unicamente reorganiza el almacenamiento (safetensors con embedding compartido unico) y unifica los tokenizadores SentencePiece de origen y destino en un solo fichero `tokenizer.json`.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del corpus ni si se aplicaron tecnicas de RLHF o DPO; la model card remite a la model card original de Helsinki-NLP para esos datos. La innovacion tecnica de esta version es exclusivamente de empaquetado y despliegue: una libreria nativa unica que elimina la necesidad de runtime Python, servidor o servicio cloud.

## Capacidades

- Traduccion de texto de ingles a aleman, unica direccion (para DE-EN existe `opus-mt-de-en`).
- Ejecucion local nativa sin Python, servidor ni conexion a la nube.
- Integracion mediante CLI, Python, Rust, C#, C++ (C++23) y Go.
- Traduccion de frases y parrafos de texto plano.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision, audio ni capacidades multimodales.
- Capacidad multilingue limitada estrictamente al par en-de.

## Casos de uso

- Traduccion embebida en aplicaciones de escritorio: integrar el modelo via la libreria Kjarni en una app nativa en Rust, C++ o C# para traducir contenido EN-DE sin depender de APIs externas ni de conectividad.
- Procesamiento por lotes en pipelines de datos: traducir grandes volumenes de documentacion tecnica o textos EN a DE en local, aprovechando que el modelo es pequeno (unos 300 MB) y no requiere GPU dedicada.
- Herramientas CLI para desarrolladores: usar `kjarni translate` en scripts de build o en tareas de localizacion automatizada de ficheros de recursos y cadenas de interfaz.
- Traduccion de soporte al cliente: procesar tickets o mensajes en ingles hacia aleman antes de su enrutamiento, con latencia baja al ejecutarse en CPU.
- Localizacion de documentacion de proyectos open source: traducir README y guias de ingles a aleman de forma reproducible y sin coste por caracter.
- Entornos con requisitos de privacidad: traducir textos sensibles en maquinas aisladas o air-gapped, ya que todo el procesamiento ocurre localmente sin salida a servicios cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica que la salida en CPU y GPU coincide exactamente con la de transformers ejecutando el modelo original sobre un conjunto de 16 frases de prueba; no se aportan metricas BLEU, METEOR ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 74,5 M de parametros en safetensors el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso GPUs integradas son mas que suficientes.
- Cabe en GPU consumer: si, en practicamente todas, incluidas GPUs de gama baja.
- Ejecucion en CPU: soportada explicitamente por Kjarni.
- Opciones de despliegue: libreria Kjarni (CLI, Python, Rust, C#, C++, Go). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/opus-mt-en-de | 74,5 M | no disponible | en-de | CC BY 4.0 | Hugging Face, via Kjarni |
| Helsinki-NLP/opus-mt-en-de | no disponible en la informacion | no disponible | en-de | CC BY 4.0 | Hugging Face, via transformers |
| opus-mt-de-en (kjarni-ai) | no disponible en la informacion | no disponible | de-en | CC BY 4.0 | Hugging Face, via Kjarni |

La comparativa principal es con el modelo original de Helsinki-NLP, del que este es un reempaquetado con pesos identicos. La diferencia practica radica en el ecosistema de ejecucion (Kjarni nativo frente a transformers con Python) y en el formato de pesos (safetensors unificado frente al empaquetado original).

## Limitaciones y advertencias

- Modelo de traduccion unidireccional: solo traduce de ingles a aleman.
- No es un modelo generativo general: no sirve para razonamiento, codigo, matematicas ni conversacion.
- Riesgo de alucinacion y errores de traduccion inherente a los sistemas de traduccion automatica neuronales, especialmente en terminologia especializada y textos ambiguos.
- No se dispone de informacion sobre sesgos especificos en la informacion proporcionada; deben consultarse las limitaciones documentadas en la model card original de Helsinki-NLP.
- Licencia CC BY 4.0: permite uso comercial con atribucion. Es necesario citar a los autores originales (Tiedemann y Thottingal, EAMT 2020) y respetar los terminos de la licencia.
- El autor de este empaquetado no esta afiliado ni respaldado por la Universidad de Helsinki.
- No se documentan opciones de cuantizacion ni soporte en motores de inferencia alternativos (vLLM, llama.cpp, Ollama, TGI), lo que limita la portabilidad fuera del ecosistema Kjarni.
- Requiere Kjarni 0.3.0 o superior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/opus-mt-en-de
- Modelo original: https://huggingface.co/Helsinki-NLP/opus-mt-en-de
- Modelo inverso (DE-EN): https://huggingface.co/kjarni-ai/opus-mt-de-en
- Documentacion de Kjarni: https://kjarni.ai
- Repositorio de transformers: https://github.com/huggingface/transformers
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Paper OPUS-MT (Tiedemann y Thottingal, EAMT 2020): no disponible como enlace directo en la informacion proporcionada
