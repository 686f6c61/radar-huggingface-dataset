# infosave/SmolLM2-360M-Instruct-Turbo-cmf

## Resumen

SmolLM2-360M-Instruct-Turbo-cmf es una cuantizacion en formato CMF del modelo SmolLM2-360M-Instruct de Hugging Face, publicada por el usuario infosave. El modelo base es un transformer de 360 millones de parametros disenado para generacion de texto en ingles, y esta version Turbo lo empaqueta en un unico fichero CMF pensado para el motor de inferencia `cortiq`, escrito en Rust sin dependencias de Python ni frameworks de ML.

Su relevancia radica en la gestion de memoria en CPU: segun la model card, un prompt de 7 000 tokens consume 567 MB en total (pesos incluidos) frente a 1,07 GB con la cache K/V completa, y la generacion alcanza 93,2 tok/s frente a 44,6 tok/s en 8 vCPU. Se ofrecen dos cuantizaciones: q8_2f (8 bits, 366 MB, perplexity 11,14 en WikiText-2) y q4tp (4 bits con GPTQ y embeddings en 8 bits, 214 MB, perplexity 11,86), frente a 11,11 del modelo original.

El modelo esta orientado a entornos con poca RAM (servidores modestos, telefonos, contenedores pequenos) y a casos de chat y procesamiento de textos largos en ingles, con soporte de API compatible con OpenAI a traves de `cortiq serve`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de SmolLM2-360M-Instruct) |
| Parametros totales | 360 M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 7 000 tokens verificados en CPU con memoria acotada; contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | q8_2f (8 bits, 366 MB) y q4tp (4 bits con GPTQ, embeddings en 8 bits, 214 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (fichero unico para `cortiq`); no se distribuye en safetensors ni GGUF en este repositorio |
| Tamano del repositorio | 0,6 GB |
| Libreria | cortiq |
| Modelo base | HuggingFaceTB/SmolLM2-360M-Instruct |
| Descargas | 270 |
| Likes | 1 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del SmolLM2-360M-Instruct de Hugging Face, un transformer pequeno de 360 millones de parametros orientado a chat en ingles. La model card no detalla el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), por lo que esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta publicacion no reside en el entrenamiento, sino en el formato CMF y en el motor `cortiq`: un runtime en Rust sin Python ni frameworks de ML que permite ejecutar el modelo en CPU con un consumo de RAM fijo independiente de la longitud del prompt. Segun la model card, en CPU la cache K/V se gestiona de forma acotada (7 000 tokens ocupan 567 MB incluyendo pesos), mientras que en GPU (Metal, CUDA, Vulkan) el mismo fichero se ejecuta con la cache K/V completa. El motor expone una API compatible con OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`, `/healthz`) y soporta streaming.

## Capacidades

- Generacion de texto y chat multi-turno en ingles con plantilla de chat propia.
- Razonamiento basico y sentido comun en tareas cortas (clasificacion de sentimiento, reescritura formal, listas de consejos).
- Generacion de codigo sencillo, como funciones Python (el ejemplo de la model card muestra una funcion `is_prime` correcta).
- Recuperacion de informacion en contextos largos: la model card reporta 39 aciertos de 48 codigos y contrasenas ocultos en textos de 2 000 a 5 950 tokens, frente a 38 del modelo con cache K/V completa.
- Procesamiento de documentos largos en CPU con memoria acotada (prompts de hasta 7 000 tokens verificados).
- Servidor HTTP compatible con OpenAI para integracion con clientes existentes (Python `openai`, curl).
- Decodificacion greedy (`--greedy`) y modo streaming.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de chat en servidores de baja memoria: el modelo puede atender conversaciones multi-turno en ingles en un contenedor con menos de 600 MB de RAM para prompts de hasta 7 000 tokens, lo que lo hace adecuado para VPS economicos o entornos edge.
- Extraccion de datos en documentos largos: la model card demuestra la recuperacion de codigos y contrasenas ocultos en textos de hasta 5 950 tokens; se usaria para localizar identificadores, claves o datos concretos en informes y articulos sin cargar la cache K/V completa.
- Clasificacion y moderacion de texto corto: tareas como clasificar el sentimiento de una resena o etiquetar mensajes se resuelven con prompts directos y baja latencia en CPU.
- Reescritura y mejora de textos: el ejemplo de la model card (convertir una frase informal en formal) sirve para normalizar correos, descripciones o mensajes en pipelines de procesamiento de texto.
- Generacion de fragmentos de codigo en herramientas locales: la capacidad demostrada con funciones Python permite integrarlo en editores o scripts de automatizacion que necesiten sugerencias basicas sin depender de la nube.
- Servicio local compatible con OpenAI: mediante `cortiq serve` se puede exponer el modelo en `127.0.0.1:8080` y conectarlo a clientes que ya hablan el protocolo OpenAI, util para prototipos y pruebas de integracion.
- Despliegue en telefonos y dispositivos con poca RAM: la model card menciona velocidades optimizadas para telefonos en cortiq 0.9.44, lo que permite asistentes offline en ingles.

## Benchmarks y rendimiento

| Metrica | q8_2f | q4tp | Modelo original |
|---|---:|---:|---:|
| Perplexity, WikiText-2 (4 096 tokens) | 11,14 | 11,86 | 11,11 |
| Tamano del fichero | 366 MB | 214 MB | no disponible |
| Tokens/s en CPU (8 vCPU, 7 000 tokens) | 93,2 | no disponible | 44,6 (cache K/V completa) |
| Memoria total con prompt de 7 000 tokens | 567 MB | no disponible | 1,07 GB (cache K/V completa) |
| Aciertos en recuperacion de codigos (48 casos, textos de 2 000 a 5 950 tokens) | 39 | no disponible | 38 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 366 MB de pesos para q8_2f y 214 MB para q4tp; en CPU, 567 MB totales con un prompt de 7 000 tokens segun la model card.
- GPU recomendadas: no se especifican modelos concretos; la model card indica que el mismo fichero funciona en GPU con Metal, CUDA (compilando con `--features cuda`) y Vulkan/DX12.
- Cabe en cualquier GPU consumer moderna y en telefonos; tambien en CPU de 8 vCPU con 93,2 tok/s en q8_2f.
- Opciones de despliegue: `cortiq` (CLI y servidor HTTP compatible con OpenAI), con binarios precompilados en la pagina de releases del proyecto; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 93,2 tok/s en CPU con 8 vCPU para q8_2f con prompt de 7 000 tokens; el modelo original con cache K/V completa da 44,6 tok/s en el mismo entorno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SmolLM2-360M-Instruct-Turbo-cmf (q8_2f) | 360 M | 7 000 tokens verificados en CPU | CMF | Apache 2.0 | 366 MB, perplexity 11,14, 93,2 tok/s en CPU |
| SmolLM2-360M-Instruct original | 360 M | no disponible | safetensors (Hugging Face) | Apache 2.0 | Perplexity 11,11; requiere framework Python o runtime compatible |
| SmolLM2-360M-Instruct-Turbo-cmf (q4tp) | 360 M | no disponible | CMF | Apache 2.0 | 214 MB, perplexity 11,86, cuantizacion 4 bits con GPTQ |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta multilinguismo.
- Modelo de 360 M de parametros: capacidad limitada para razonamiento complejo, matematicas avanzadas y tareas de codigo extensas; riesgo de alucinacion en preguntas factuales fuera de su dominio.
- La cuantizacion q4tp degrada la perplexity de 11,11 a 11,86; q8_2f la mantiene en 11,14.
- El formato CMF solo es utilizable con el motor `cortiq`; no hay conversion documentada a GGUF ni safetensors en este repositorio.
- La gestion acotada de cache K/V en CPU puede perder informacion en contextos muy largos; la model card reporta 39/48 aciertos frente a 38/48 del modelo con cache completa, sin garantia de comportamiento identico.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el modelo base y el motor tienen sus propias condiciones que deben revisarse.
- No se documentan capacidades de tool calling ni de agentes; no es adecuado para pipelines que dependan de function calling.
- El proyecto `cortiq` es de codigo abierto en Rust y requiere version 0.9.42 o superior (0.9.44 para las velocidades en telefonos); versiones anteriores pueden no ser compatibles con el fichero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/SmolLM2-360M-Instruct-Turbo-cmf
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Repositorio del proyecto CMF: https://github.com/infosave2007/cmf
- Pagina de releases con binarios: https://github.com/infosave2007/cmf/releases
- Crate `cortiq-core` en crates.io: https://crates.io/crates/cortiq-core
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
