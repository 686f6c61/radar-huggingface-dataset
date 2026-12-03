# Maxinger15/LunaraHome-Gemma4-E4B-GGUF

## Resumen

LunaraHome Gemma4-E4B es un ajuste fino de Gemma 4 E4B orientado a un caso de uso muy concreto: actuar como cerebro de asistente de voz para Home Assistant y Music Assistant. Lo desarrolla Maxinger15 como proyecto personal (no es un producto oficial de Google, Home Assistant ni Music Assistant) y convierte peticiones cotidianas en aleman e ingles en llamadas a herramientas (tool calls) de dichos sistemas, permaneciendo en silencio cuando la frase no va dirigida al asistente.

El modelo parte de la familia Gemma 4, en su variante E4B, con 7.463.013.674 parametros totales segun los safetensors del modelo base. La distribucion publicada es exclusivamente en formato GGUF (Q6_K, Q4_K_M y un drafter MTP opcional en Q8_0), pensada para llama.cpp y compatible con endpoints OpenAI.

Su relevancia practica esta en la relacion entre rendimiento y coste: segun el benchmark propio del autor, la cuantizacion Q6_K resuelve el 85,4 % de 1.812 casos frente al 38,1 % del modelo base sin entrenar, con un tiempo de aproximadamente 0,45 s por peticion en una RTX 4090. Es, por tanto, un modelo pequeno, rapido y especializado, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 4 E4B); detalles internos no disponibles |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens (valor usado en el ejemplo de despliegue con `-c 8192`); maximo nativo no disponible |
| Tipos de cuantizacion | Q6_K, Q4_K_M y MTP Q8_0 (drafter) |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache 2.0 (base Gemma, tokenizer y plantilla); contribuciones propias del autor bajo MIT |
| Formato de pesos | GGUF (llama.cpp); el modelo base BF16 esta en otro repositorio |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Gemma 4 E4B base. No se detalla en la informacion disponible la arquitectura interna mas alla de su origen en la familia Gemma 4, ni el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor indica que entreno sobre un dataset propio de comandos del hogar, acciones relevantes para la seguridad y falsos disparadores (frases que parecen ordenes pero no lo son), en aleman e ingles.

Las cuantizaciones se generaron con una importance matrix (imatrix) calculada a partir de los dialogos de entrenamiento en aleman e ingles, lo que mejora la fidelidad de los pesos cuantizados respecto a una cuantizacion generica. Se incluye ademas un drafter MTP (multi-token prediction) entrenado por Google para el modelo base sin modificar, utilizable con decodificacion especulativa en llama.cpp; el autor advierte que la aceleracion sobre este ajuste fino puede ser menor que sobre el base. La referencia de entrenamiento es Home Assistant 2026.9.3.

## Capacidades

- Generacion de texto conversacional con plantilla de chat compatible con el endpoint OpenAI de llama.cpp (`--jinja`).
- Tool calling / function calling para Home Assistant y Music Assistant: el modelo recibe el system prompt real, las entidades expuestas y las herramientas ofrecidas, y emite la llamada correspondiente.
- Deteccion de silencio: devuelve una respuesta vacia cuando la frase no va dirigida al asistente.
- Manejo de falsos disparadores: segun el autor, permanece en silencio en los 50 casos de falsos disparadores reales de su benchmark.
- Capacidades multilingues limitadas a aleman e ingles.
- Modo de razonamiento desactivable (`--reasoning off` en el ejemplo de despliegue).
- Decodificacion especulativa mediante el drafter MTP opcional.

## Casos de uso

- Control por voz del hogar: el modelo recibe la transcripcion de una frase en aleman o ingles y emite la tool call de Home Assistant adecuada (encender luces, ajustar termostatos, activar escenas), con latencia de aproximadamente 0,45 s por peticion en una RTX 4090.
- Reproduccion musical por comandos: integrado con Music Assistant, traduce peticiones como poner un artista o una lista a la llamada de reproduccion correspondiente.
- Filtrado de falsos positivos en asistentes de voz: al devolver respuesta vacia cuando la frase no es una orden, evita activaciones no deseadas en entornos con conversaciones de fondo.
- Automatizaciones con confirmacion: el modelo propone la accion y la capa de integracion mantiene la confirmacion al usuario, tal como recomienda el autor para acciones sensibles.
- Asistente local en hardware de consumo: al ocupar 6,17 GB en Q6_K o 5,30 GB en Q4_K_M, puede desplegarse en una GPU consumer con suficiente VRAM, sin depender de la nube.
- Prototipado de integraciones domoticas: sirve como banco de pruebas para pipelines de voz a herramienta antes de invertir en modelos mayores, dado su bajo coste de inferencia.
- Despliegue en ingles o aleman para demos de asistentes de hogar: el soporte bilingue cubre los dos idiomas del dataset de entrenamiento.

## Benchmarks y rendimiento

Datos del benchmark propio del autor (1.812 casos, no es una evaluacion independiente):

| Metrica | LunaraHome E4B Q6_K | LunaraHome 26B-A4B v0.1 | Gemma 4 E4B base |
|---|---|---|---|
| Casos resueltos (global) | 85,4 % | 78,9 % | 38,1 % |
| Casos de silencio (104) | todos | no disponible | no disponible |
| Falsos disparadores reales (50) | todos | no disponible | no disponible |
| Conocimiento general | 27,5 % | 35,6 % | no disponible |
| Tiempo por peticion (RTX 4090) | ~0,45 s | 1,02 s | no disponible |

El autor senala que la cuantizacion Q4_K_M tiene ligeramente mas fallos que Q6_K, principalmente en acciones de seguridad. No se han publicado resultados de benchmarks independientes (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6,2 GB para Q6_K y 5,3 GB para Q4_K_M solo en pesos; anadir margen para contexto y cache KV (el ejemplo usa 8.192 tokens de contexto).
- GPU recomendadas: RTX 4090 para el rendimiento medido (~0,45 s por peticion); cualquier GPU consumer con 8 GB o mas de VRAM deberia poder cargar Q4_K_M.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB de VRAM para Q4_K_M y algo mas para Q6_K con contexto amplio.
- Opciones de despliegue: llama.cpp (`llama-server`) con `-ngl 99`, `--jinja` y `--reasoning off`; endpoint compatible con OpenAI; decodificacion especulativa opcional con `-md` y `--spec-type draft-mtp`.
- Latencia y throughput: ~0,45 s por peticion en RTX 4090 segun el autor; throughput agregado no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark propio | Licencia | Formato |
|---|---|---|---|---|---|
| LunaraHome Gemma4-E4B (Q6_K) | 7,46 B | 8.192 (uso) | 85,4 % de 1.812 casos | Apache 2.0 / MIT | GGUF |
| LunaraHome 26B-A4B v0.1 | no disponible (26B nominal, A4B) | no disponible | 78,9 % | no disponible | GGUF (Q4_0) |
| Gemma 4 E4B base | 7,46 B | no disponible | 38,1 % | Apache 2.0 | BF16 |

La comparativa se limita a los modelos incluidos en la informacion proporcionada; no se dispone de datos para comparar con otros ajustes finos de tool calling de la misma categoria.

## Limitaciones y advertencias

- Seguridad: el autor no ha revisado 8 casos de seguridad en los que el modelo empeora respecto al base, como desarmar una alarma o apagar una cerradura en lugar de cerrarla. No debe controlar cerraduras, alarmas, puertas o valvulas sin supervision.
- Confirmaciones: deben mantenerse en la capa de integracion, no delegarse al modelo.
- Benchmark no independiente: los resultados provienen de casos propios del autor y no garantizan el comportamiento en todos los hogares.
- Cobertura limitada a aleman e ingles; no hay soporte declarado de otros idiomas.
- Conocimiento general inferior al modelo de 26B (27,5 % frente a 35,6 %), por lo que no es adecuado como modelo de proposito general.
- La cuantizacion Q4_K_M presenta mas fallos en acciones de seguridad que Q6_K.
- El drafter MTP fue entrenado para el modelo base sin modificar; su aceleracion sobre este ajuste fino puede ser menor.
- Proyecto personal sin soporte oficial de Google, Home Assistant ni Music Assistant; la licencia de las fuentes de entrenamiento se detalla en THIRD_PARTY_NOTICES.md.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Maxinger15/LunaraHome-Gemma4-E4B-GGUF
- Modelo base BF16: https://huggingface.co/Maxinger15/LunaraHome-Gemma4-E4B
- Detalles de evaluacion: EVALUATION.md (en el repositorio)
- Licencias de terceros: THIRD_PARTY_NOTICES.md (en el repositorio)
- Discord del proyecto: https://discord.gg/AfEasaASzB
