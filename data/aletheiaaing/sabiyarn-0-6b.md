# AletheiaAING/sabiyarn-0.6B

## Resumen

SabiYarn-0.6B es un modelo de lenguaje base (pretrained, no instruction-tuned) de 650,2 millones de parámetros desarrollado por AletheiaAING, orientado a lenguas africanas con ingles, frances y arabe como idiomas acompanantes. Emplea una arquitectura transformer densa de 40 capas con hidden size 1024, atencion con 16 cabezas de consulta y 8 de clave-valor, y un vocabulario de 81.920 tokens BPE a nivel de byte construido especificamente para lenguas africanas.

Su relevancia radica en la cobertura linguistica: 19 idiomas etiquetados, entre ellos yoruba, igbo, hausa, pcm, swahili, amharico, tigrina, zulu, xhosa, shona, kinyarwanda, twi, akan, ewe, fon y wolof. Fue entrenado con 33.700 millones de tokens y una longitud de secuencia de 512 tokens, con formatos de prompt simples para traduccion y pares instruccion-respuesta, aunque no ha recibido ajuste de instrucciones.

Es un checkpoint de investigacion con 0 descargas y 0 likes en el momento de la consulta, con codigo personalizado (`trust_remote_code=True` obligatorio), licencia no disponible y pesos en fp32 de 2,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (SabiYarn dense), 40 capas, hidden size 1024, FFN 3584 con SwiGLU |
| Parametros totales | 650.205.184 (650,2 M), embeddings de entrada y salida atados |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens de entrenamiento (entradas mas largas no probadas) |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32; la model card sugiere cargar en bf16) |
| Idiomas soportados | yo, ig, ha, pcm, sw, am, ti, zu, xh, sn, rw, tw, ak, ee, fon, wo, en, fr, ar (19) |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors`, fp32, 2,6 GB) |
| Atencion | 16 cabezas de consulta, 8 de clave-valor, head size 64, QK-norm por cabeza |
| Posiciones | Rotary base 500.000 en 30 capas; sin rotacion posicional en cada cuarta capa |
| Vocabulario | 81.920 tokens BPE a nivel de byte |
| Tokens de entrenamiento | 33.700 millones (33.705.951.232) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 40 capas con ancho oculto de 1024 y feed-forward de 3584 con activacion SwiGLU. La atencion usa 16 cabezas de consulta y 8 de clave-valor (GQA) con head size 64 y normalizacion QK por cabeza. Las posiciones se codifican con rotary embeddings de base 500.000 en 30 de las 40 capas, mientras que cada cuarta capa carece de rotacion posicional, una variante poco comun que probablemente busca mejorar la generalizacion en secuencias. Los embeddings de entrada y salida estan atados, lo que explica que 650,2 M de parametros incluyan un vocabulario de 81.920 tokens.

El entrenamiento consumio 33.700 millones de tokens en una sola pasada sin repeticiones en la fase final: 27,79 B procedentes de una muestra estratificada del corpus multilingue con etiquetas de idioma exactas por documento, y 3,52 B de una mezcla de fases anteriores tomada de otros tres shards del mismo corpus. La model card no menciona RLHF, DPO ni ningun tipo de ajuste por preferencias; el modelo es estrictamente base. Los datos de preentrenamiento se formatearon con etiquetas simples: `<translate>`, `<prompt>` con `<response>`, etiquetas de idioma de tres letras entre angulos y `</s>` (id 2) como fin de documento. La model card advierte que etiquetas presentes en el vocabulario como `<|system|>`, `<|user|>`, `<|assistant|>`, `<tool_call>`, `<think>` y otras tareas no aparecieron (o casi nunca) en el entrenamiento, por lo que carecen de significado aprendido en este checkpoint.

## Capacidades

- Generacion de texto autoregresiva en 19 idiomas, con especial enfasis en lenguas africanas.
- Traduccion mediante el formato `<translate>TEXTO<codigo>`; la direccion hacia ingles es la mas fiable, mientras que la traduccion desde ingles hacia lenguas pequenas es inestable en zero-shot.
- Pares instruccion-respuesta mediante el formato `<prompt>INSTRUCCION<response>`, aunque sin ajuste de instrucciones real.
- Continuacion de texto libre en los idiomas cubiertos.
- No soporta tool calling ni function calling: las etiquetas correspondientes no se vieron en entrenamiento.
- No soporta modo de razonamiento (etiquetas think sin significado aprendido).
- No dispone de capacidades de vision ni audio.
- No es un modelo conversacional: el chat template incluido en el repositorio (`chat_template.jinja`) es para fine-tuning posterior, no para uso directo en chat.
- Multilingue con etiquetas de idioma de tres letras (`<yor>`, `<hau>`, `<ibo>`, `<swh>`, `<twi>`, `<eng>`, `<afr>`, `<fra>`, `<tir>`, `<amh>`, etc.).

## Casos de uso

- Traduccion hacia ingles desde lenguas africanas: el modelo es mas fiable en esta direccion; se usaria con el formato `<translate>TEXTO<eng>` y decodificacion greedy para procesar documentos, noticias o transcripciones en yoruba, hausa, swahili o amharico.
- Fine-tuning para tareas especificas en lenguas de bajos recursos: al ser un base model con vocabulario BPE disenado para lenguas africanas, sirve como punto de partida para ajustar clasificacion, resumen o QA con etiquetas como `<summarize>`, `<qa>` o `<classify>` que el modelo aun no ha aprendido.
- Generacion de texto en lenguas africanas para aumentacion de datos: continuacion de frases y parrafos en yoruba, igbo, zulu o xhosa para construir corpus sinteticos de entrenamiento o evaluacion.
- Investigacion linguistica comparada: analisis de representaciones y perplejidad en 19 idiomas con un vocabulario compartido de 81.920 tokens, util para estudiar transferencia entre lenguas africanas y lenguas de altos recursos.
- Prototipado de asistentes multilingues regionales: combinado con un fine-tuning sobre el chat template incluido, puede convertirse en un asistente conversacional ligero para swahili, hausa o amharico en entornos con recursos limitados.
- Educacion y alfabetizacion digital: generacion de ejercicios, completado de frases y textos de practica en lenguas africanas con un modelo de 650 M que cabe en GPU de consumo.
- Traduccion asistida con ejemplos few-shot: la model card recomienda incluir varios ejemplos en el mismo formato antes de la entrada real para mejorar la traduccion desde ingles hacia lenguas pequenas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una medicion interna de perdida por token en 30 pasajes retenidos en cinco idiomas: aproximadamente 3,4 sin `</s>` inicial y entre 5,9 y 7,2 con `</s>` inicial, lo que demuestra que un token de inicio de secuencia degrada la generacion.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 1,3 GB en bf16 (650 M parametros x 2 bytes) mas overhead de activaciones y cache KV; en fp32 serian unos 2,6 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100 y similares.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas; tambien en CPU con cuantizacion.
- Opciones de despliegue: transformers con `trust_remote_code=True` (comprobado en transformers 4.51.3, 4.57.1, 5.0.0, 5.14.1 y 5.27.1). No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible, y la arquitectura personalizada (`configuration_sabiyarn.py`, `modeling_sabiyarn.py`) complica su integracion en motores de inferencia que no carguen codigo remoto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas en la informacion proporcionada. Como referencia estructural, el modelo comparte categoria con otros transformers densos de ~0,5-1 B orientados a lenguas de bajos recursos, pero no se han facilitado metricas comparativas.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SabiYarn-0.6B | 650,2 M | 512 | 19 | No disponible | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones: no sigue ordenes de forma fiable ni mantiene conversaciones; las etiquetas de chat (`<|user|>`, `<|assistant|>`) no tienen significado aprendido.
- La traduccion desde ingles hacia lenguas pequenas es inestable en zero-shot: la salida puede desviarse del texto fuente o repetirse.
- La longitud de contexto entrenada es de 512 tokens; entradas mas largas no han sido probadas y el comportamiento fuera de ese rango es incierto.
- No debe anteponerse `<s>` ni `</s>` al prompt: la perdida se duplica (de ~3,4 a 5,9-7,2 por token) porque el modelo nunca vio ese contexto.
- Riesgo de alucinacion alto en tareas generativas por ser un modelo de 650 M sin alineamiento; no apto para producción sin evaluacion y fine-tuning.
- Sesgos conocidos: no disponibles en la informacion proporcionada, pero cabe esperar sesgos derivados del corpus multilingue no documentado en detalle.
- Licencia no disponible: no se puede confirmar el uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Requiere `trust_remote_code=True` y archivos de codigo personalizados (`configuration_sabiyarn.py`, `modeling_sabiyarn.py`), lo que implica revisar el codigo antes de ejecutarlo y limita la portabilidad a motores de inferencia estandar.
- El vocabulario contiene etiquetas de tareas (`<ner>`, `<summarize>`, `<qa>`, ``, etc.) que no fueron entrenadas y no deben usarse como si funcionaran.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AletheiaAING/sabiyarn-0.6B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
