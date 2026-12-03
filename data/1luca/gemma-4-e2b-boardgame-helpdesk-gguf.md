# 1luca/gemma-4-E2B-boardgame-helpdesk-GGUF

## Resumen

Gemma 4 E2B board-game rules helpdesk es un ajuste fino mediante LoRA del modelo google/gemma-4-E2B-it, desarrollado por el usuario 1luca, orientado a un asistente de soporte para una plataforma online de juegos de mesa. El modelo responde preguntas de jugadores utilizando exclusivamente los fragmentos de reglamento recuperados por un pipeline RAG (ChromaDB con embeddinggemma) e insertados en el prompt, en el idioma del jugador (neerlandes o ingles). Rechaza preguntas fuera de tema, sobre otros juegos o que no puedan responderse con las fuentes proporcionadas.

El modelo se distribuye unicamente como archivo GGUF cuantizado en IQ4_XS (2,59 GB), pensado para ejecutarse en servidores solo-CPU con 4 a 6 vCPU y 8 GB de RAM, con un consumo medido de 2,77 GB en Ollama. El ajuste se realizo con LoRA de rango 64 sobre el prompt exacto de produccion, y el autor reporta una mejora sustancial frente a la version anterior (v6) en fidelidad a las fuentes y en control de alucinaciones.

Su relevancia practica reside en el enfoque: un modelo pequeno (4.628 millones de parametros segun safetensors), especializado en una tarea estrecha mediante RAG y fine-tuning, que alcanza calidad de respuesta alta en su dominio sin necesidad de GPU. La licencia Apache 2.0 facilita su reutilizacion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; detalles de atencion no disponibles) |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens (configurado para produccion) |
| Tipos de cuantizacion | IQ4_XS con embeddings por capa y de tokens en Q4_K (unico archivo publicado) |
| Idiomas soportados | Neerlandes (nl), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (gemma4-e2b-v9-team-IQ4_XS.gguf) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un transformer de la familia Gemma 4 con 4.628 millones de parametros. El ajuste se realizo con LoRA de rango 64 sobre el prompt exacto que envia el chatbot de produccion: un unico mensaje de usuario sin mensaje de sistema, con cinco fragmentos de 500 caracteres recuperados de ChromaDB mediante embeddinggemma:300m-qat-q8_0 (distancia coseno, filtrado por juego, top 5). La mitad de los datos de entrenamiento empleo la linea de instruccion bilingue (responder en el idioma del jugador) y la otra mitad la linea original en neerlandes; ambas obtuvieron puntuaciones equivalentes (4,49 frente a 4,48).

El pipeline de datos divide los reglamentos Markdown de cada juego con RecursiveCharacterTextSplitter (tamano de chunk 500 caracteres, solapamiento 50). El autor justifica la cuantizacion IQ4_XS: en pruebas ciegas, 4 bits no mostro perdida medible frente a 8 bits (4,25 frente a 4,34, diferencia no significativa), y IQ4_XS con embeddings de 4 bits igualo a Q4_K_M (4,47 frente a 4,34), con 0,8 GB menos de tamano y lecturas de prompt entre un 40 y un 60 por ciento mas rapidas en CPU. La tabla de embeddings por capa ocupa unos 1,9 GB del modelo, por lo que bajar de 4 bits aporta poco.

## Capacidades

- Generacion de texto conversacional en neerlandes e ingles, respondiendo en el idioma del jugador.
- Respuesta fundamentada exclusivamente en el contexto RAG proporcionado en el prompt (grounded answering), con abstencion cuando la evidencia falta o esta fuera de dominio.
- Rechazo de preguntas fuera de tema, de preguntas sobre otros juegos y de preguntas no cubiertas por los fragmentos.
- Explicacion de reglas generales y de funcionalidades de la plataforma, paso a paso.
- Razonamiento aritmetico sencillo en situaciones de juego (68 preguntas de este tipo en la evaluacion).
- Manejo de trampas adversariales de alucinacion (36 casos evaluados).
- No dispone de tool calling, function calling, modo thinking, vision ni audio segun la informacion disponible.
- No soporta agentes multi-paso: esta disenado para una unica llamada con contexto inyectado.

## Casos de uso

- Soporte automatizado de reglas en una plataforma de juegos de mesa: el modelo recibe los cinco fragmentos relevantes del reglamento y responde al jugador en su idioma; es su caso de uso nativo y el que se entreno explicitamente.
- Despliegue en infraestructura sin GPU: con 2,77 GB de RAM en Ollama y unos 39 tokens por segundo en 6 hilos de CPU, permite servir un chatbot de soporte en servidores modestos de 8 GB de RAM.
- Filtrado y abstención en produccion: su tasa de abstencion del 76 por ciento cuando falta evidencia lo hace adecuado como primera linea de atencion, derivando a humano los casos no cubiertos.
- Explicacion de funcionalidades de plataforma: responde preguntas de tipo how-to sobre la plataforma (22 casos evaluados) usando los fragmentos correspondientes.
- Asistente bilingue neerlandes/ingles: util para plataformas con audiencia mixta en Paises Bajos y Flandes, con deteccion implicita del idioma del jugador (99,7 por ciento de respuestas en el idioma correcto en la evaluacion).
- Base para prototipos RAG de dominio estrecho: el enfoque (LoRA rango 64 sobre prompt de produccion, cuantizacion IQ4_XS) sirve como plantilla replicable para otros dominios documentales.
- Moderacion de alcance: rechaza preguntas sobre otros juegos (12 casos evaluados), lo que puede usarse para mantener el asistente circunscrito a un catalogo concreto.

## Benchmarks y rendimiento

Evaluacion del autor sobre 332 preguntas de 12 juegos no vistos en entrenamiento, en neerlandes e ingles, con el prompt de produccion, calificadas a ciegas por Claude Haiku en escala 0 a 5 (313 preguntas con respuestas distintas):

| Modelo | Puntuacion /5 | Margen 95 % | Correctas | Inventa un dato | Idioma incorrecto |
|---|---:|---:|---:|---:|---:|
| v6 (reglas completas en system prompt) | 3,99 | 0,17 | 85,6 % | 11,8 % | 18 respuestas |
| v9-team (este modelo) | 4,49 | 0,11 | 93,0 % | 4,5 % | 1 respuesta |

Diferencia pareada: +0,50 ± 0,19 (88 victorias, 176 empates, 49 derrotas).

Desglose por tipo de pregunta (v6 frente a v9):

| Tipo de pregunta | Casos | v6 | v9 |
|---|---:|---:|---:|
| Regla necesaria ausente en los fragmentos | 36 | 2,28 | 4,31 |
| Fuera de tema | 16 | 2,75 | 5,00 |
| No esta en las reglas | 40 | 4,20 | 4,88 |
| Explicar el juego | 24 | 3,46 | 3,83 |
| Situacion con aritmetica | 68 | 4,12 | 4,25 |
| Regla variante distinta de un juego conocido | 59 | 4,51 | 4,63 |
| Dato factual | 36 | 4,69 | 4,67 |
| How-to de plataforma | 22 | 4,59 | 4,45 |
| Rechazo de otro juego | 12 | 4,67 | 4,50 |
| Trampas adversariales de alucinacion | 36 | 4,44 | 4,31 |

Las cuatro ultimas filas son equivalentes dentro del ruido. Comprobaciones automaticas sobre las 332 respuestas: idioma correcto en el 99,7 por ciento (v6: 94,6 por ciento) y abstencion ante evidencia ausente o fuera de reglas en el 76 por ciento (v6: 55 por ciento).

Rendimiento medido en CPU (6 hilos, Ollama): aproximadamente 0,9 s hasta el primer token, 39 tokens por segundo y 3,4 s para una respuesta RAG completa.

## Requisitos de hardware

- VRAM/RAM en inferencia: 2,77 GB con Ollama en CPU (archivo IQ4_XS de 2,59 GB).
- Entorno objetivo del autor: servidores solo-CPU con 4 a 6 vCPU y 8 GB de RAM.
- GPU: no se documenta uso en GPU; al ser GGUF cuantizado en 4 bits, cabe en cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050 en adelante), aunque no hay cifras publicadas.
- Despliegue: Ollama (recomendado por el autor, con OLLAMA_FLASH_ATTENTION=1 y OLLAMA_MAX_LOADED_MODELS=2) y llama.cpp (llama-server con -t 6 -c 4096 -fa on --jinja). No se mencionan vLLM ni TGI.
- Latencia y throughput: 0,9 s al primer token, 39 tok/s, 3,4 s por respuesta completa en 6 hilos de CPU.
- Nota de red: usar 127.0.0.1 en lugar de localhost; en Windows, localhost anadia unos 2 s por peticion en las pruebas del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (v9-team) | 4.628 M | 4.096 | LoRA + RAG sobre Gemma 4 E2B | Apache 2.0 | GGUF IQ4_XS |
| Base google/gemma-4-E2B-it | 4.628 M | no disponible | Modelo general instruction-tuned | no disponible en la informacion | safetensors y otros |
| v6 (version anterior del autor) | no disponible | no disponible | Reglas completas en system prompt, sin RAG | no disponible | no disponible |

La unica comparacion cuantitativa publicada es contra la version anterior v6 (3,99 frente a 4,49 sobre 5). No hay datos de benchmarks frente a otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Dominio muy estrecho: solo responde sobre reglas y funcionalidades de la plataforma de juegos de mesa para la que fue entrenado; fuera de ese ambito se abstiene o rechaza.
- Dependencia del prompt exacto: fue entrenado y evaluado con un unico mensaje de usuario sin system prompt y un formato concreto de contexto; desviarse de ese formato puede degradar la calidad.
- Solo dos idiomas (neerlandes e ingles); no se garantiza comportamiento en castellano ni en otros idiomas.
- Contexto limitado a 4.096 tokens y respuestas de maximo 512 tokens, con temperatura 0.
- Riesgo de alucinacion residual: 4,5 por ciento de respuestas con datos inventados en la evaluacion del autor, aunque muy inferior al 11,8 por ciento de la version anterior.
- La evaluacion la realizo el propio autor con Claude Haiku como juez ciego; no hay validacion independiente ni benchmarks estandar (MMLU, HumanEval, GSM8K).
- Solo se publica una cuantizacion (IQ4_XS); no hay safetensors del adaptador LoRA ni otras variantes en el repo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base google/gemma-4-E2B-it puede tener sus propias condiciones que conviene verificar.
- Sin soporte de tool calling ni de agentes multi-paso; no apto para flujos que requieran invocar funciones o razonamiento encadenado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1luca/gemma-4-E2B-boardgame-helpdesk-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
