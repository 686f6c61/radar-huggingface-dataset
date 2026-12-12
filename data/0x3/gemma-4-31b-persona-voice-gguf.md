# 0x3/Gemma-4-31B-Persona-Voice-GGUF

## Resumen

Gemma-4-31B-Persona-Voice es un ajuste fino (fine-tune) del modelo Gemma 4 31B, desarrollado por ego-ai, orientado especificamente a conversaciones de voz naturales y humanas en llamadas telefonicas. La version aqui descrita es la cuantizacion GGUF publicada por el usuario 0x3, pensada para su ejecucion local con llama.cpp dentro de la pila de codigo abierto open-cascade, que combina LiveKit para la sala, NVIDIA Parakeet para reconocimiento automatico del habla, este modelo para generar las respuestas y Breeze TTS 2 para sintesis de voz. El objetivo es ofrecer una alternativa completamente local a servicios propietarios de speech-to-speech como GPT-Live.

El modelo cuenta con 30.697.345.596 parametros (aproximadamente 31.000 millones) y esta afinado especificamente para producir respuestas habladas breves, naturales y con caracter conversacional, en lugar de respuestas escritas formales. Segun la model card, fue ajustado con el modo de razonamiento desactivado y esta optimizado para baja latencia, un requisito critico en conversaciones en tiempo real. El repositorio GGUF ocupa 115,1 GB e incluye multiples niveles de cuantizacion.

La relevancia actual radica en que demuestra que un pipeline de voz conversacional completo puede ejecutarse en hardware de consumo (una GPU de 24 GB con la cuantizacion Q4_K_M de 18,7 GB, o un Mac con 48 GB o mas de memoria unificada) con latencias de respuesta comparables a las de servicios en la nube. La licencia Apache 2.0 facilita su adopcion tanto en investigacion como en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), ajuste fino para voz conversacional; arquitectura exacta del backbone no disponible en la informacion proporcionada |
| Parametros totales | 30.697.345.596 (aproximadamente 30,7 mil millones) |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 16.384 tokens en la configuracion recomendada de llama.cpp (`-c 16384`); contexto maximo nativo no disponible |
| Tipos de cuantizacion | GGUF en varios tamanos; Q4_K_M confirmado (18,7 GB); resto de niveles no detallados en la informacion disponible; cuantizacion con imatrix |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base tambien se distribuye en BF16, vLLM y MLX segun la model card |
| Modelo base | ego-ai/Gemma-4-31B-Persona-Voice |
| Tamano del repositorio | 115,1 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Gemma 4 31B de ego-ai, que a su vez parte de la familia Gemma 4 de Google. La model card no detalla la composicion exacta del dataset de ajuste fino ni el numero de tokens utilizados, pero si indica que el entrenamiento se realizo con el modo de razonamiento (thinking) desactivado, de forma que el modelo responde de manera directa y conversacional sin generar cadenas de razonamiento internas. Esta decision es coherente con el caso de uso: en una llamada telefonica, la latencia adicional de un modo thinking degradaria la experiencia.

La innovacion principal no reside en la arquitectura del transformer sino en el proceso de ajuste fino orientado a naturalidad conversacional. Segun la model card, se evaluo con un juez automatico que comparaba las respuestas del modelo con lineas reales extraidas de llamadas telefonicas grabadas. El ajuste fino fue seleccionado sobre GPT-Live en el 72 % de las comparaciones (77 respuestas de 10 llamadas) y sobre el Gemma 4 31B base en el 68 % (193 respuestas). Ademas, el 82 % de sus respuestas fueron clasificadas como plausibles de haber sido dichas por una persona real, frente al 32 % de GPT-Live. El modelo se integra en open-cascade, una pila modular donde cada componente (STT, LLM, TTS) es sustituible mediante variables de entorno.

## Capacidades

- Generacion de texto conversacional en ingles, optimizada para turnos breves y naturales propios de una llamada telefonica.
- Respuestas con personalidad configurable mediante prompt de sistema (amigo cercano, comerciante pirata, personajes de rol, etc.).
- Integracion en pipelines de speech-to-speech completos a traves de open-cascade (STT con NVIDIA Parakeet, TTS con Breeze TTS 2).
- Soporte de plantilla de chat propia (Jinja) y compatibilidad con la API de OpenAI a traves de llama-server.
- Modo de razonamiento desactivable; el modelo fue afinado con thinking off y se recomienda usarlo asi.
- Capacidad de mantener conversaciones multi-turno dentro de la ventana de contexto configurada (16.384 tokens en la configuracion recomendada).
- Soporte de roleplay y caracterizacion, segun los ejemplos de la model card (pirata, amigo, etc.).
- No se documentan capacidades de vision, audio nativo, tool calling ni function calling en la informacion proporcionada.

## Casos de uso

- Agentes de voz para atencion al cliente: el modelo puede gestionar conversaciones telefonicas multi-turno con respuestas naturales y breves, integrandose en open-cascade con LiveKit para la gestion de la sala y la senalizacion. Su latencia mediana de 1,83 s en A100 lo hace viable para interacciones en tiempo real.
- Recepcionista virtual para pequenos negocios: con un prompt de sistema adecuado, el modelo puede adoptar un tono profesional y gestionar consultas habituales (horarios, reservas, preguntas frecuentes) en una llamada local sin enviar datos a la nube.
- Personajes interactivos y experiencias de rol: la model card demuestra su uso como personaje con personalidad definida en una sola linea de prompt (por ejemplo, un comerciante pirata que responde "Rubbish" a una oferta), lo que lo hace adecuado para juegos conversacionales, experiencias de entretenimiento y demos interactivas.
- Lineas de compania o acompanamiento conversacional: el ajuste fino prioriza respuestas que suenan humanas (82 % clasificadas como plausibles de una persona real), lo que lo hace adecuado para aplicaciones de bienestar, compania o practica de idiomas donde la naturalidad es el criterio principal.
- Pruebas de concepto de voz totalmente locales: investigadores que necesiten un pipeline de speech-to-speech sin dependencias de servicios externos pueden desplegar el modelo con llama.cpp y open-cascade en un Mac con 48 GB o en una GPU de 24 GB, sustituyendo cada componente via `.env`.
- Evaluacion de modelos conversacionales: el modelo sirve como referencia para comparar naturalidad de respuestas habladas frente a modelos propietarios, usando el mismo protocolo de juez automatico descrito en la model card.
- Integracion en aplicaciones con API compatible con OpenAI: al exponer llama-server una API compatible, el modelo puede conectarse a clientes existentes cambiando unicamente la URL base y el nombre del modelo.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---|---|
| Preferencia en llamadas ciegas (humanos) | 17 a 9 frente a GPT-Live (casi 2 a 1) | open-cascade + voz Cartesia |
| Puntuacion de naturalidad (humanos) | 4,00 frente a 3,68 de GPT-Live | Llamadas ciegas |
| Preferencia de juez automatico frente a GPT-Live | 72 % (77 respuestas, 10 llamadas) | Respuestas comparadas con lineas reales |
| Preferencia de juez automatico frente a Gemma 4 31B base | 68 % (193 respuestas, 21 llamadas) | Respuestas comparadas con lineas reales |
| Respuestas plausibles de una persona real | 82 % (modelo) frente a 32 % (GPT-Live) | Juez automatico |
| Latencia mediana de respuesta (A100 80 GB) | 1,83 s | GPT-Live: 1,79 s |
| Latencia mediana de respuesta (Mac totalmente local) | 2,02 s | open-cascade completo |
| Latencia mediana de respuesta (A40 48 GB) | 2,17 s | open-cascade completo |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la cuantizacion Q4_K_M ocupa 18,7 GB y cabe en una GPU de 24 GB. Los demas niveles de cuantizacion no estan detallados en la informacion disponible, pero el repositorio completo ocupa 115,1 GB.
- GPU recomendadas: NVIDIA A100 80 GB (latencia mediana de 1,83 s) y NVIDIA A40 48 GB (2,17 s) segun la model card; una GPU de 24 GB es suficiente para Q4_K_M.
- Cabe en GPU de consumo: si, con la cuantizacion Q4_K_M en tarjetas de 24 GB (por ejemplo, RTX 3090 o RTX 4090). En Mac, se necesita un equipo con 48 GB o mas de memoria unificada para ejecutar la llamada completa de forma local (Mac Studio citado en la model card).
- Opciones de despliegue: llama.cpp mediante `llama-server` (recomendado, con `--jinja --reasoning off -ngl 999 -fa on -c 16384`), open-cascade para el pipeline completo de voz, y el modelo base en BF16 con vLLM o MLX.
- Latencia y throughput: latencia mediana de respuesta de 1,83 s en A100, 2,02 s en Mac local y 2,17 s en A40; throughput no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-Persona-Voice (este) | 30,7 mil millones | 16.384 tokens (config. recomendada) | Voz conversacional local | Apache 2.0 | GGUF, BF16, vLLM, MLX |
| GPT-Live | No disponible | No disponible | Speech-to-speech propietario | Propietaria | Solo servicio en la nube |
| Gemma 4 31B base | 30,7 mil millones (aproximado) | No disponible | LLM generalista | No disponible en la informacion proporcionada | No disponible |

La comparacion disponible se limita a metricas de naturalidad y latencia en llamadas: el modelo supera a GPT-Live en preferencia humana (17 a 9) y en puntuacion de naturalidad (4,00 frente a 3,68), y empata en latencia (1,83 s frente a 1,79 s). Frente al Gemma 4 31B base, un juez automatico prefiere sus respuestas en el 68 % de los casos. No se dispone de comparaciones con otros modelos de voz de codigo abierto en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se documenta soporte multilingue.
- Esta afinado para conversacion hablada; su rendimiento en tareas de razonamiento formal, codigo o matematicas no esta documentado y probablemente sea inferior al de un modelo generalista del mismo tamano.
- El modo thinking fue desactivado durante el ajuste fino; usarlo con razonamiento activado puede degradar la calidad de las respuestas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en dominios factuales; en un contexto telefonico, las respuestas erroneas pueden afectar directamente al usuario.
- Sesgos no documentados en la model card; al estar entrenado principalmente para conversacion natural en ingles, puede reflejar sesgos presentes en los datos de ajuste fino.
- Las metricas de preferencia y naturalidad provienen de evaluaciones internas del autor (juez automatico y llamadas ciegas con pocas muestras: 10 y 21 llamadas), por lo que deben interpretarse con cautela.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los componentes de la pila open-cascade (Parakeet, Breeze TTS 2) tienen sus propias licencias que deben verificarse por separado.
- El modelo se distribuye como cuantizacion GGUF realizada por un tercero (0x3); la calidad de la cuantizacion no esta avalada por el autor original.
- El servicio de demostracion de ego-ai graba las llamadas (audio, palabras y tiempos), segun advierte la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0x3/Gemma-4-31B-Persona-Voice-GGUF
- Modelo base: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice
- Repositorio open-cascade: https://github.com/egotv/open-cascade
- Demo en navegador: https://oc.egoai.com/
- Conexion de cliente propio: https://oc.egoai.com/#connect
- Discord: https://discord.gg/MTSG8Cw72
- Video de ejemplo de llamada: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice/resolve/main/video/one-call.mp4
