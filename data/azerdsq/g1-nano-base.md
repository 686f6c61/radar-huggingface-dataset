# AZERDSQ/G1-nano-base

## Resumen

G1-nano-base es un modelo de lenguaje causal de tipo decoder-only con 60 millones de parametros, entrenado desde cero por el usuario AZERDSQ. Su interes principal es el contexto de entrenamiento: se ha entrenado en una unica NVIDIA Jetson con 8 GB de memoria unificada, manteniendo el mismo numero de parametros que su predecesor G0 Nano pero aumentando la ventana de contexto nativa de 1024 a 2048 tokens mediante un reajuste de la profundidad y del estado de atencion.

La arquitectura sigue el esquema de Llama: 14 capas, dimension oculta de 576, atencion GQA con 9 cabezas de consulta y 1 cabeza de clave/valor, RoPE con theta de 10000, SwiGLU con capa intermedia de 1664 y RMSNorm. Los embeddings estan compartidos con la cabeza de lenguaje y el vocabulario es de 16.384 tokens con SentencePiece. Es un checkpoint base, sin ajuste por instrucciones ni formato de chat; para conversacion existe el hermano G1-nano-instruct.

Su relevancia es acotada pero clara: sirve como referencia reproducible de entrenamiento de un LM desde cero en hardware de consumo y como modelo de investigacion para experimentos de contexto, arquitectura GQA o pipelines de generacion muy ligeros. No compite con modelos de miles de millones de parametros en calidad factual o razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (GQA, RoPE, SwiGLU, RMSNorm) |
| Parametros totales | 60.031.296 (embeddings compartidos con la cabeza LM) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (nativa) |
| Tipos de cuantizacion | no disponible de forma explicita; formato GGUF para Ollama |
| Idiomas soportados | ingles (unicamente) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0.2 GB) |

Detalles adicionales de arquitectura: 14 capas, hidden size 576, 9 cabezas de consulta y 1 de clave/valor con head_dim 64, FFN SwiGLU de hidden 1664, vocabulario de 16.384 tokens con SentencePiece, RoPE con theta de 10000.

## Arquitectura y entrenamiento

Es un Transformer causal decoder-only de inspiracion Llama con atencion grouped-query (GQA) y un unico head de clave/valor frente a nueve de consulta, lo que reduce el estado KV y facilita contextos largos. Emplea RoPE para codificacion posicional, SwiGLU en la capa feed-forward, RMSNorm y embeddings atados a la cabeza de salida. El repositorio usa una implementacion propia de Transformer, por lo que requiere `trust_remote_code=True` al cargarlo con Transformers.

El preentrenamiento se realizo con prediccion de siguiente token sobre texto web y libros en ingles. El hardware fue una unica NVIDIA Jetson con 8 GB de memoria unificada. No se ha publicado el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. La comparacion con G0 Nano indica que el cambio de diseno se centro en ganar contexto nativo sin incrementar el recuento de parametros.

## Capacidades

- Generacion de texto por continuacion en ingles (checkpoint base).
- Contexto nativo de 2048 tokens para completar prompts largos.
- Prediccion causal de siguiente token entrenada sobre texto web y libros.
- No dispone de ajuste por instrucciones ni de plantilla de chat; se requiere G1-nano-instruct para conversacion.
- Sin soporte documentado de tool calling, function calling ni uso como agente.
- Sin capacidades multimodales (vision, audio) ni modo de razonamiento explicito.
- Inferencia limitada a una sola secuencia; no soporta inferencia por lotes con padding.
- Multilingue: no; solo ingles.

## Casos de uso

- Aprendizaje y educacion en entrenamiento de LM: su tamano de 60M y su receta documentada permiten reproducir y analizar el efecto de cambios arquitectonicos (GQA, contexto de 2048) en una Jetson o en una GPU de gama media.
- Investigacion sobre atencion GQA y estado KV: la configuracion de 9 cabezas de consulta frente a 1 de clave/valor lo convierte en un objeto de estudio manejable para medir ahorro de memoria y efecto en la perplejidad.
- Generacion de texto en dispositivos muy restringidos: con 60M de parametros puede ejecutarse en CPU o en GPUs integradas, util para completar plantillas o autocompletado en entornos sin GPU dedicada.
- Benchmarking de nuevos esquemas de cuantizacion o aceleracion: sirve como modelo de juguete para validar pipelines de cuantizacion, kernels o backends antes de pasar a modelos mayores.
- Base para experimentos de ajuste supervisado o DPO: el checkpoint base (sin instrucciones) es un punto de partida limpio para probar pipelines de fine-tuning sobre datos propios y evaluar con lm-evaluation-harness.
- Pruebas de integracion y CI de infraestructura de inferencia: su ligereza permite ejecutar tests automaticos de carga (Transformers, Ollama) y de generacion en pipelines de desarrollo sin incurrir en costes de GPU.
- Generacion de datos sinteticos simples o completado de corpus: util para ampliar datasets de investigacion con textos cortos donde la precision factual no es critica.

## Benchmarks y rendimiento

Evaluacion zero-shot sobre conjuntos de test completos con `lm-evaluation-harness` 0.4.11 y metrica `acc`:

| Tarea | G1-nano-base | G1-nano-instruct |
|---|---:|---:|
| LAMBADA (OpenAI) | 22,90 % | 23,09 % |
| PIQA | 59,25 % | 60,34 % |
| WinoGrande | 51,54 % | 52,57 % |
| ARC-Easy | 42,26 % | 42,13 % |
| ARC-Challenge | 18,34 % | 20,48 % |
| HellaSwag | 27,03 % | no disponible |
| SciQ | 63,90 % | 63,80 % |
| Media | 40,75 % | 43,74 % (media de 6 tareas) |

## Requisitos de hardware

- Inferencia en precision completa: unos 240 MB de pesos (60M de parametros en fp32) mas estado KV; en fp16/bf16 alrededor de 120 MB.
- Cuantizacion: en 8 bits aproximadamente 60 MB y en 4 bits en torno a 30 MB; el modelo cabe sin problema en cualquier GPU de consumo (GTX 1050, RTX 3050, RTX 4090) y en GPUs integradas o en CPU.
- Entrenamiento del modelo original: una unica NVIDIA Jetson con 8 GB de memoria unificada.
- Opciones de despliegue: Transformers (con `trust_remote_code=True`), Ollama (`ollama run azerdsq/g1-nano-base`) y formatos GGUF derivados.
- Inferencia por lotes con padding: no soportada; solo generacion de una secuencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; con este tamano son bajos incluso en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G1-nano-base | 60M | 2048 | Ingles | Apache 2.0 | Hugging Face y Ollama |
| G1-nano-instruct | 60M | 2048 | Ingles | Apache 2.0 | Hugging Face |
| G0 Nano | similar a 60M (dato no confirmado) | 1024 | Ingles | no disponible | no disponible |
| Otros LM de ~60M (p. ej. GPT-Neo 125M, pythia-70M) | 70M–125M | 1024–2048 | Ingles | varia (MIT, Apache) | Hugging Face |

En rendimiento, el modelo obtiene una media de 40,75 % en las tareas evaluadas, lo que es coherente con su tamano; la comparativa numerica frente a otras alternativas no esta publicada en la informacion proporcionada.

## Limitaciones y advertencias

- Capacidad factual limitada: con 60M de parametros las completaciones pueden ser fluidas pero incorrectas; riesgo alto de alucinacion.
- Solo ingles: no se contempla soporte multilingue ni castellano.
- Ventana de contexto de 2048 tokens: no admite documentos extensos ni conversaciones largas.
- Sin ajuste por instrucciones ni formato de chat: no responde a preguntas ni sigue instrucciones de forma fiable; para ello se necesita G1-nano-instruct.
- Inferencia de una sola secuencia: no hay soporte documentado de inferencia por lotes con padding.
- Requiere `trust_remote_code=True` por implementacion de Transformer propia: conviene auditar el codigo del repositorio antes de ejecutarlo en produccion.
- Uso desaconsejado para decisiones de alto impacto, verificacion factual, asesoramiento medico o legal ni acciones autonomas.
- Licencia Apache 2.0: permite uso comercial, pero solo se publican pesos, tokenizer y codigo de inferencia; los datos y el codigo de entrenamiento no estan incluidos, lo que limita la reproducibilidad total.
- Datos de entrenamiento (tokens, composicion, sesgos) no documentados, por lo que los sesgos pueden ser desconocidos.

## Enlaces

- Hugging Face: https://huggingface.co/AZERDSQ/G1-nano-base
- G1-nano-instruct: https://huggingface.co/AZERDSQ/G1-nano-instruct
- Organizacion en Hugging Face: https://huggingface.co/AZERDSQ
- Ollama: https://ollama.com/azerdsq/g1-nano-base
