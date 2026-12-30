# masterofnone00/qwen3-4b-marx-persona

## Resumen

`qwen3-4b-marx-persona` es un adaptador LoRA (formato PEFT) sobre el modelo Qwen3-4B, publicado por el usuario masterofnone00, que hizo afinado por SFT para que el modelo responda en primera persona como Karl Marx. El objetivo es un asistente conversacional con una personalidad y un marco analitico concretos: materialismo historico, critica de la economia politica y lucha de clases, usando las categorias de El capital. La version 2 se entrena desde cero sobre 1.800 conversaciones revisadas, e incorpora 150 respuestas de debate contra otros dos filosofos.

Es relevante ahora porque ilustra una practica habitual en el ecosistema open source: derivar personajes o estilos conversacionales mediante LoRA de rango bajo sobre un modelo pequeno cuantizado en 4 bits, evitando el coste de un ajuste completo. El repositorio ocupa 0,5 GB y solo contiene los pesos del adaptador, que deben cargarse sobre `unsloth/Qwen3-4B-unsloth-bnb-4bit`.

Se trata de un experimento de uso personal: 31 descargas, ningun like, sin licencia especificada y sin evaluacion cuantitativa. El autor solo reporta una comparacion manual entre versiones con 63 respuestas leidas a ojo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3-4B; transformer decoder-only |
| Parametros totales | No disponible (adaptador LoRA de rango 32, alpha 32; el repo ocupa 0,5 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en el repo; heredada del modelo base Qwen3-4B |
| Tipos de cuantizacion | Base de referencia en 4 bits (bitsandbytes); tambien hay version merged 16 bits y GGUF |
| Idiomas soportados | Ingles (tag `en` en la model card); el repositorio indica "no disponibles" en metadatos |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); versiones alternativas merged y GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 32 sobre `unsloth/Qwen3-4B-unsloth-bnb-4bit`, entrenado con QLoRA mediante Unsloth y TRL. El autor indica 3 epocas y tasa de aprendizaje 2e-4, conservando el checkpoint con menor perdida en conversaciones retenidas. La version 2 se entrena desde cero (no continua la version 1) sobre un dataset de 1.800 conversaciones revisadas, en lugar de las 1.500 de la v1, y anade 150 respuestas de debate en las que el personaje replica a otros dos filosofos.

No se documenta el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo fases de RLHF o DPO. El entrenamiento se apoya en un system prompt especifico que define el personaje, exige respuestas de 120 palabras o menos y prohibe inventar citas, fechas o numeros de pagina; el autor indica que el modelo se entreno principalmente con ese prompt. Las respuestas de entrenamiento, senala el propio autor, fueron escritas o reescritas en gran parte por un modelo de IA y no se verificaron una a una contra fuentes.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat (soporte de `apply_chat_template`).
- Interpretacion de personaje: responde en primera persona como Karl Marx, con registro polemico y analisis por materialismo historico y lucha de clases.
- Manejo explicito del system prompt de entrenamiento, incluido el limite de extension (120 palabras) y la instruccion de no fabricar citas.
- Generacion con modo thinking desactivado segun el ejemplo de la model card (`enable_thinking=False`); el modelo base Qwen3 soporta etiquetas think, pero el adaptador no documenta uso de ese modo.
- Responde en ingles; no hay evidencia de capacidades multilingues tras el ajuste.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso. El ajuste es preferentemente estilistico y de personalidad, por lo que estas capacidades del base pueden degradarse.

## Casos de uso

- Prototipos de personajes historicos en chats educativos: un docente o museo puede desplegar un asistente conversacional que explique conceptos de economia politica desde la voz de Marx, usando el adaptador sobre Qwen3-4B en una GPU pequena y con el system prompt recomendado para acotar respuestas a 120 palabras.
- Simulacion de debates filosoficos: el autor entreno explicitamente 150 turnos de polemica contra otros filosofos, de modo que el adaptador sirve para montar un banco multi-agente con varios personajes y turnos alternos en un entorno offline.
- Generacion de material de divulgacion con estilo marxista: redaccion de articulos breves, guiones o publicaciones en redes donde se quiera una prosa polemica y categorias de El capital, siempre con revision humana por el riesgo de datos inventados.
- Demos de bajo coste en un portatil con GPU consumer: al ser un LoRA de 0,5 GB sobre base en 4 bits, se puede cargar con `peft` y `bitsandbytes` en una RTX 3060 o superior, sin servidor ni infraestructura dedicada.
- Investigacion sobre deriva de personaje: como caso de estudio reproducible (rango, epocas y dataset publicos) para medir rotura de caracter, alucinacion biografica y sesgo en evaluaciones propias de comportamiento.
- Pruebas comparativas de formatos de despliegue: el mismo version 2 existe como merged 16 bits y GGUF, lo que permite comparar cualitativamente la salida del adaptador frente al modelo fusionado y cuantizado en llama.cpp.
- Base para futuros ajustes: el adaptador puede usarse como punto de partida o de referencia para experimentar con rango, datasets y prompts en tareas de roleplay en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor aporta unicamente una comparacion manual entre v1 y v2 sobre 19 preguntas y 2 prompts de debate, tres veces cada uno, a temperatura 0,4, con lectura visual y sin puntuacion de benchmark:

| Metrica | v1 | v2 |
|---|---|---|
| Avisos estereotipados del tipo "no vivi para ver..." | 31 de 63 respuestas | 0 de 63 respuestas |
| Longitud media en 19 preguntas | 97 palabras | 111 palabras |

El propio autor advierte que los ficheros merged y GGUF pueden responder de forma ligeramente distinta.

## Requisitos de hardware

- VRAM estimada en inferencia: el adaptador anade muy poca memoria sobre el base; con el base en 4 bits (bitsandbytes) se estima un consumo tipico en torno a 3-4 GB de VRAM mas el contexto y el cache KV, aunque el repositorio no publica medidas.
- GPU recomendadas: cualquier NVIDIA compatible con bitsandbytes (requisito explicito del autor para el base 4 bits), por ejemplo RTX 3060 12 GB, RTX 4090, A10G, A100 o H100. El autor indica que el base 4 bits necesita GPU NVIDIA.
- GPU consumer: si cabe en tarjetas consumer de gama media con 8 GB o mas; para inferencia pura conviene usar la version GGUF del mismo version 2 con llama.cpp u Ollama.
- Opciones de despliegue: `transformers` + `peft` + `bitsandbytes` segun el ejemplo de la model card; llama.cpp u Ollama con el repo `qwen3-4b-marx-persona-GGUF`; integracion directa con `transformers` usando el modelo fusionado de 16 bits (`qwen3-4b-marx-persona-merged`). No se documenta compatibilidad con vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-4b-marx-persona (este) | LoRA rango 32 sobre Qwen3-4B | No disponible (la del base) | Sin benchmarks; solo comparacion manual v1/v2 | No disponible | Hugging Face, 31 descargas, 0 likes |
| Qwen3-4B base (unsloth 4 bits) | 4B | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Publico en Hugging Face |
| qwen3-4b-marx-persona-merged | mismo modelo fusionado en 16 bits | No disponible (la del base) | Ligeramente distinto al adaptador segun el autor | No disponible | Publico en Hugging Face |
| qwen3-4b-marx-persona-GGUF | mismo modelo en GGUF | No disponible (la del base) | Ligeramente distinto al adaptador segun el autor | No disponible | Publico en Hugging Face |

No se dispone de datos para comparar con otros adaptadores de personalidad o roleplay de la misma categoria dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion biografica: el autor documenta que inventa detalles sobre su propia vida, incluido un ejemplo en que afirma haber visto a los trabajadores de Shanghai. No conviene fiarse de fechas, hechos ni citas.
- Rotura de personaje: ante la pregunta "Are you Qwen?" con el system prompt, dos de tres respuestas dijeron ser Marx pero mencionaron un modelo de lenguaje de Alibaba.
- Deriva ideologica o de personaje: en la prueba de debate llego a afirmar que los trabajadores serian complices de su propia explotacion si aceptaban jornadas mas largas.
- Contenido no autentico: muchas respuestas de entrenamiento fueron escritas o reescritas por una IA y no verificadas contra fuentes; no debe citarse la salida como palabras de Karl Marx.
- Respuestas sesgadas por diseno: es un modelo pequeno que representa un papel y defiende una postura; no es un analisis equilibrado ni asesoramiento.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se conoce si el uso comercial esta permitido; ademas el modelo base tiene su propia licencia que hay que revisar aparte.
- Idioma: entrenado en ingles; no hay garantia de calidad en castellano ni en otras lenguas.
- Dependencia del system prompt: el modelo se entreno mayoritariamente con un prompt concreto; fuera de el, el comportamiento puede degradarse.
- Sin evaluacion cuantitativa: no hay benchmarks y el autor pide no tomar las salidas como consejo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/masterofnone00/qwen3-4b-marx-persona
- Dataset de entrenamiento: https://huggingface.co/datasets/masterofnone00/karl-marx-train
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-unsloth-bnb-4bit
- Version fusionada en 16 bits: https://huggingface.co/masterofnone00/qwen3-4b-marx-persona-merged
- Version GGUF: https://huggingface.co/masterofnone00/qwen3-4b-marx-persona-GGUF
