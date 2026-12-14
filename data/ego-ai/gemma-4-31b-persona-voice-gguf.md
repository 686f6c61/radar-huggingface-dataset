# ego-ai/Gemma-4-31b-Persona-Voice-GGUF

## Resumen

Gemma-4-31B-Persona-Voice es un ajuste fino del modelo Gemma 4 de 31.000 millones de parámetros, desarrollado por ego-ai y orientado específicamente a conversaciones de voz naturales en tiempo real (speech-to-speech). El modelo no procesa audio directamente: actúa como el componente de generación de respuestas dentro de una cascada de voz compuesta por LiveKit (gestión de salas), NVIDIA Parakeet (reconocimiento de voz) y Breeze TTS 2 (síntesis de voz), orquestada por el framework open-cascade del mismo autor.

El objetivo del modelo es producir respuestas habladas que suenen a una persona real en una llamada telefónica: turnos cortos, tono natural, registro coloquial y capacidad de mantener un personaje definido mediante un prompt de sistema de una línea. Según la model card, en pruebas ciegas con llamantes humanos el sistema completo fue preferido 17 a 9 frente a GPT-Live, y un juez automático eligió las respuestas de este ajuste sobre GPT-Live el 72 % de las veces.

La relevancia actual reside en que ofrece una alternativa totalmente local a servicios propietarios de voz conversacional: el GGUF Q4_K_M ocupa 18,7 GB y cabe en una GPU de 24 GB, con una latencia mediana de respuesta de 1,83 s en A100 y 2,02 s en un Mac Studio con 48 GB de memoria unificada. Se distribuye bajo licencia Apache 2.0, aunque solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4); detalles internos no disponibles |
| Parametros totales | 30.697.345.596 (aproximadamente 30,7 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens en la configuración de referencia (`-c 16384`); máximo nativo no disponible |
| Tipos de cuantizacion | GGUF con cuantización por imatrix; Q4_K_M confirmado (18,7 GB); otras variantes disponibles en el repositorio |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base también se ofrece en BF16, vLLM y MLX |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo base ego-ai/Gemma-4-31B-Persona-Voice, que a su vez deriva de Gemma 4 de 31.000 millones de parámetros. La model card no detalla la arquitectura interna del transformer ni la composición del dataset de ajuste fino, y tampoco especifica si se emplearon técnicas de RLHF o DPO. Lo que sí se documenta es la intención del ajuste: adaptar el estilo de generación a respuestas habladas de llamada telefónica, con turnos breves, registro conversacional y coherencia de personaje.

Un detalle técnico relevante es que el modelo fue ajustado con el modo de razonamiento desactivado ("thinking off"), y la configuración recomendada usa `--jinja --reasoning off` para emplear la plantilla de chat propia del modelo sin etiquetas think. La distribución GGUF se generó con cuantización por imatrix, una técnica que ajusta la precisión de cada tensor según su importancia, lo que permite comprimir a Q4_K_M manteniendo calidad aceptable para conversación. El modelo se integra en una arquitectura de cascada (STT → LLM → TTS) en lugar de ser un modelo de audio extremo a extremo.

## Capacidades

- Generación de texto conversacional orientada a diálogo hablado: respuestas cortas, naturales y con registro coloquial.
- Mantenimiento de personajes (roleplay) a partir de un prompt de sistema breve, con consistencia de tono y estilo.
- Conversaciones multi-turno dentro de una ventana de 16.384 tokens, suficiente para llamadas de varios minutos con historial.
- Servidor compatible con la API de OpenAI mediante llama.cpp (`llama-server`), lo que facilita la integración con clientes existentes.
- Soporte de plantilla de chat propia (Jinja) y control explícito del modo de razonamiento (desactivado por recomendación del autor).
- Integración con el framework open-cascade para llamadas de voz completas con LiveKit, Parakeet y Breeze TTS 2.
- Capacidades multilingües: solo inglés declarado; no se documenta soporte de otros idiomas.
- No se documentan capacidades de visión, audio nativo, tool calling ni function calling en la información disponible.

## Casos de uso

- Agentes de voz para atención al cliente: el modelo genera respuestas naturales y breves que se sintetizan con TTS, adecuadas para gestionar consultas rutinarias en llamadas con tono humano y baja latencia (1,8-2,2 s por turno).
- Recepcionista virtual o centralita telefónica: con un prompt de sistema de una línea se define el rol (por ejemplo, recepcionista de una tienda) y el modelo mantiene el personaje durante toda la llamada dentro de la ventana de 16k tokens.
- Prácticas de conversación y simulación de entrevistas: el ajuste permite interpretar entrevistadores, clientes o interlocutores con personalidad definida, útil para formación de equipos comerciales.
- Personajes para experiencias interactivas o videojuegos: el modelo mantiene voces y estilos consistentes (pirata, amigo, etc.) con respuestas cortas que encajan en diálogos en tiempo real.
- Asistente personal por voz en local: desplegado con llama.cpp en una GPU de 24 GB o en un Mac con 48 GB, permite conversaciones privadas sin enviar audio ni texto a servicios externos.
- Pruebas de concepto de speech-to-speech: al ser el componente LLM de open-cascade, sirve como base para experimentar con sustituciones de STT y TTS (cada pieza es intercambiable vía `.env`).
- Evaluación comparativa de modelos conversacionales: útil como referencia de ajuste fino para medir calidad de respuestas habladas frente a modelos generalistas.

## Benchmarks y rendimiento

Los datos publicados por el autor son evaluaciones propias de conversación, no benchmarks académicos estándar (MMLU, HumanEval, GSM8K no están disponibles).

| Metrica | Resultado |
|---|---|
| Preferencia en llamadas ciegas humanas (sistema completo vs GPT-Live) | 17 a 9 a favor de open-cascade + voz Cartesia |
| Puntuación "suena como persona real" (llamantes humanos) | 4,00 vs 3,68 sobre GPT-Live |
| Preferencia de juez automático vs GPT-Live | 72 % (77 respuestas, 10 llamadas) |
| Respuestas que pasan como turno real (juez automático) | 82 % vs 32 % de GPT-Live |
| Preferencia de juez automático vs Gemma 4 31B base | 68 % (193 respuestas, 21 llamadas) |
| Latencia mediana de respuesta (GPT-Live) | 1,79 s |
| Latencia mediana de respuesta (A100 80 GB) | 1,83 s |
| Latencia mediana de respuesta (Mac Studio, totalmente local) | 2,02 s |
| Latencia mediana de respuesta (A40 48 GB) | 2,17 s |

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M ocupa 18,7 GB, por lo que requiere al menos 24 GB de VRAM para inferencia cómoda con contexto de 16k.
- GPU recomendadas: NVIDIA A100 80 GB y A40 48 GB son las configuraciones medidas por el autor; una RTX 4090 (24 GB) es suficiente para el Q4_K_M, aunque no se publican cifras de latencia para ella.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (RTX 3090, RTX 4090) usando Q4_K_M.
- Mac: el autor indica que 48 GB o más de memoria unificada permiten ejecutar la llamada completa en local (Mac Studio medido).
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja --reasoning off -ngl 999 -fa on -c 16384`), vLLM, MLX y BF16 según la model card; también mediante open-cascade para la pila de voz completa.
- Latencia y throughput: latencia mediana de respuesta de 1,83 s en A100 y 2,02 s en Mac local; throughput en tokens por segundo no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-Persona-Voice (este) | 30,7 mil millones | 16.384 tokens (config. recomendada) | Voz conversacional, ajuste fino para llamadas | Apache 2.0 | GGUF, BF16, vLLM, MLX |
| GPT-Live | no disponible | no disponible | Voz conversacional propietaria | Propietaria | Servicio en la nube |
| Gemma 4 31B (base) | 31 mil millones | no disponible | Modelo generalista | Licencia Gemma (no disponible en detalle) | Pesos abiertos |

La comparación con GPT-Live se basa en las evaluaciones del propio autor (preferencia 17 a 9 en llamadas ciegas, 72 % en juicio automático), por lo que debe tomarse como evidencia interna y no como benchmark independiente. Frente al Gemma 4 31B base, el ajuste fue preferido el 68 % de las veces en respuestas conversacionales, lo que indica una especialización clara en estilo hablado a costa, previsiblemente, de rendimiento en tareas generales.

## Limitaciones y advertencias

- Solo inglés declarado: no se documenta soporte de castellano ni de otros idiomas, lo que limita su uso en mercados hispanohablantes sin un ajuste adicional.
- Riesgo de alucinación inherente a los modelos generativos; en un contexto de llamada telefónica, una respuesta inventada puede afectar a la confianza del usuario.
- Las métricas de calidad y velocidad provienen del autor del modelo y de evaluaciones internas con muestras pequeñas (10-21 llamadas), sin validación independiente.
- El modelo fue ajustado con el razonamiento desactivado; activar el modo thinking puede degradar el estilo conversacional para el que fue entrenado.
- Las llamadas de prueba en la página del autor se graban y se conservan (audio, palabras y tiempos), lo que plantea consideraciones de privacidad si se usa ese servicio alojado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 puede arrastrar condiciones adicionales de la licencia Gemma; conviene verificar la cadena de licencias antes de desplegar en producción.
- No se documentan capacidades de tool calling ni function calling, por lo que no es adecuado para agentes que necesiten invocar APIs externas de forma estructurada.
- El rendimiento en latencia depende de la pila completa (STT + LLM + TTS); la cifra de 1,83 s corresponde al sistema open-cascade, no solo al modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ego-ai/Gemma-4-31b-Persona-Voice-GGUF
- Modelo base: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice
- Repositorio open-cascade: https://github.com/egotv/open-cascade
- Demo en navegador: https://oc.egoai.com/
- Conexión de cliente propio: https://oc.egoai.com/#connect
- Discord del proyecto: https://discord.gg/MTSG8Cw72
- Vídeo de ejemplo de llamada: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice/resolve/main/video/one-call.mp4
