# infosave/SmolLM2-1.7B-Instruct-Turbo-cmf

## Resumen

SmolLM2-1.7B-Instruct-Turbo-cmf es una cuantizacion en formato CMF del modelo SmolLM2-1.7B-Instruct de Hugging Face, publicada por el usuario infosave y disenada para ejecutarse en CPU con un motor de inferencia en Rust llamado cortiq. El objetivo es ofrecer un modelo de chat en ingles de 1,7 mil millones de parametros que quepa en servidores con poca memoria: con el fichero por defecto (4 bits con GPTQ y embeddings en 8 bits) el repositorio ocupa 2,7 GB y el fichero principal 942 MB.

La innovacion principal es la gestion de la memoria del contexto largo en CPU: segun la model card, un prompt de 7 000 tokens consume 1,53 GB en total (pesos incluidos), frente a 4,08 GB si se mantiene todo el K/V, y genera a 31,1 tokens por segundo frente a 11,7 en 8 vCPU. El modelo mantiene la licencia Apache 2.0 del modelo base y esta orientado a despliegues ligeros, extraccion de informacion en documentos largos y tareas de chat basicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM2-1.7B-Instruct) |
| Parametros totales | 1,7 mil millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; la model card demuestra prompts de hasta 5 950 tokens |
| Tipos de cuantizacion | q8_2f (8 bits) y q4tp (4 bits con GPTQ, embeddings en 8 bits; predeterminado) |
| Idiomas soportados | ingles (segun metadatos del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (fichero propietario de cortiq); no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del SmolLM2-1.7B-Instruct de Hugging Face, un transformer autoregresivo de 1,7 B de parametros entrenado originalmente para generacion de texto y chat en ingles. No se dispone de informacion sobre la composicion del dataset de entrenamiento ni sobre si se aplico RLHF o DPO en el modelo base.

La aportacion tecnica del fichero CMF es la gestion del cache K/V en CPU: el contexto largo se mantiene en una cantidad fija de RAM (1,53 GB para 7 000 tokens, pesos incluidos) en lugar de crecer con el K/V completo. En GPU (Metal, CUDA, Vulkan) el mismo fichero se ejecuta con el K/V completo. La model card reporta una perplejidad de 7,98 en WikiText-2 para la variante q8_2f y 8,38 para la q4tp, frente a 7,95 de los pesos originales en el mismo texto (4 096 tokens, K/V completo).

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles con plantilla de chat propia.
- Razonamiento basico y respuesta a preguntas factuales (por ejemplo, capitales y datos sencillos).
- Generacion de codigo, con ejemplos de funciones en Python en la model card.
- Extraccion de informacion estructurada en JSON a partir de texto libre (fechas, lugares, precios).
- Clasificacion de sentimiento y reescritura de texto (por ejemplo, formalizacion de frases).
- Traduccion basica desde ingles a otros idiomas (la model card muestra un ejemplo a frances).
- Recuperacion de informacion enterrada en contextos largos: 48 de 48 codigos y contrasenas localizados en textos de 2 000 a 5 950 tokens.
- Servidor compatible con la API de OpenAI mediante `cortiq serve`, con soporte de streaming.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Extraccion de datos en documentos largos: el modelo puede localizar codigos, claves o referencias dentro de textos de hasta casi 6 000 tokens manteniendo un consumo de RAM fijo de 1,53 GB, lo que lo hace adecuado para procesar informes o articulos en servidores sin GPU.
- Clasificacion y etiquetado de texto: tareas de analisis de sentimiento o categorizacion de resenas y comentarios, con respuestas concisas y coste de computo muy bajo en CPU.
- Extraccion de entidades a JSON: conversion de texto no estructurado (fechas, lugares, precios) en objetos JSON para pipelines de datos, aprovechando la capacidad demostrada en la model card.
- Chat de atencion al cliente de baja complejidad: conversaciones multi-turno en ingles con respuestas breves, desplegado con `cortiq serve` y la API compatible con OpenAI, sin necesidad de GPU.
- Generacion de codigo auxiliar: creacion de funciones sencillas en Python o explicaciones de fragmentos de codigo en entornos de desarrollo con recursos limitados.
- Servidor de inferencia en hardware modesto: despliegue en maquinas con 8 vCPU y poca RAM gracias al fichero q4tp de 942 MB y al consumo fijo de memoria para contexto largo.
- Traduccion y reescritura de textos cortos: tareas de post-edicion o formalizacion de mensajes en ingles, con latencia baja en CPU.

## Benchmarks y rendimiento

| Metrica | q8_2f | q4tp | Pesos originales |
|---|---|---|---|
| Perplejidad WikiText-2 (4 096 tokens, K/V completo) | 7,98 | 8,38 | 7,95 |
| Tamano del fichero | 1 716 MB | 942 MB | no disponible |
| Recuperacion de codigos en contexto largo (48 de 48) | no disponible | 48/48 | 48/48 |
| RAM total con 7 000 tokens en CPU | no disponible | 1,53 GB | 4,08 GB (K/V completo) |
| Velocidad en 8 vCPU | no disponible | 31,1 tok/s | 11,7 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: 942 MB para el fichero q4tp y 1 716 MB para el q8_2f en disco; en CPU, 1,53 GB de RAM total con 7 000 tokens de contexto (pesos incluidos).
- GPU recomendadas: no se especifican modelos concretos; el motor cortiq soporta Metal (macOS), CUDA (con compilacion `--features cuda`), Vulkan y DX12.
- Cabe en cualquier GPU de consumo y en CPU: el caso de uso principal es CPU con poca RAM (8 vCPU reportados en las pruebas).
- Opciones de despliegue: `cortiq` (CLI y servidor compatible con OpenAI, version 0.9.42 o superior); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato CMF es propietario.
- Latencia y throughput: 31,1 tok/s en CPU con 8 vCPU usando el fichero q4tp y decodificacion greedy, frente a 11,7 tok/s con el K/V completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SmolLM2-1.7B-Instruct-Turbo-cmf | 1,7 B | hasta ~6 000 tokens demostrados | Apache 2.0 | CMF | Cuantizado para CPU con RAM fija en contexto largo |
| SmolLM2-1.7B-Instruct (original) | 1,7 B | no disponible en la informacion | Apache 2.0 | safetensors | Modelo base; perplejidad 7,95 en WikiText-2 |
| Otros modelos de 1-2 B en GGUF | no disponible | no disponible | variable | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo pequeno (1,7 B): riesgo alto de alucinacion en preguntas factuales complejas y razonamiento multi-paso.
- Solo soporta ingles segun los metadatos; el ejemplo de traduccion al frances es una capacidad emergente no garantizada.
- El formato CMF es propietario de cortiq: no es compatible con ecosistemas estandar como llama.cpp, vLLM u Ollama, lo que limita la portabilidad.
- La cuantizacion q4tp introduce una perdida de calidad medible (perplejidad 8,38 frente a 7,95 del original).
- No hay documentacion sobre tool calling, function calling ni capacidades de agente.
- La gestion de contexto largo en CPU con RAM fija puede implicar mecanismos de descarte o compresion del K/V cuyos efectos en tareas que requieren atencion precisa a todo el contexto no estan documentados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base SmolLM2 debe verificarse por separado en cuanto a sus propios terminos.
- El repositorio tiene muy pocas descargas (199) y likes (1), por lo que el soporte de la comunidad es limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/SmolLM2-1.7B-Instruct-Turbo-cmf
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Repositorio del motor CMF/cortiq: https://github.com/infosave2007/cmf
- Releases de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
