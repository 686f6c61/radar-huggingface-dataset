# ego-ai/Gemma-4-31B-Persona-Voice-GGUF

## Resumen

Gemma-4-31B-Persona-Voice es un ajuste fino (fine-tune) del modelo Gemma 4 31B de Google, desarrollado por ego-ai y orientado especificamente a conversaciones de voz con un tono humano y natural. No es un modelo de voz de extremo a extremo, sino el componente de generacion de texto de una arquitectura en cascada (speech-to-speech) denominada open-cascade, que combina LiveKit para la gestion de la sala, NVIDIA Parakeet para reconocimiento de voz, este modelo para generar las respuestas y Breeze TTS 2 para la sintesis de voz. Su proposito es ofrecer una alternativa local y de codigo abierto a servicios propietarios de conversacion en tiempo real como GPT-Live.

El modelo parte de una base de aproximadamente 30.700 millones de parametros (30.697.345.596 segun los metadatos del Hub) y se distribuye en formato GGUF para su uso con llama.cpp, con un tamano de repositorio de 115,1 GB que incluye varias cuantizaciones. La variante Q4_K_M ocupa 18,7 GB y cabe en una GPU de 24 GB, lo que lo hace viable en hardware de consumo alto o en un Mac con 48 GB o mas de memoria unificada. Esta afinado especificamente para respuestas habladas breves y naturales, y se entreno con el modo de razonamiento (thinking) desactivado.

Su relevancia actual radica en que demuestra que un pipeline de voz conversacional completamente local puede competir con soluciones comerciales: segun la model card, en llamadas ciegas con personas reales fue preferido 17 a 9 frente a GPT-Live, y un juez automatico lo eligio el 72% de las veces frente a GPT-Live y el 68% frente a Gemma 4 31B base. Todo ello con una licencia Apache 2.0 que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 4 31B; detalles internos no disponibles) |
| Parametros totales | 30.697.345.596 (~30,7 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (valor usado en el ejemplo de llama-server con `-c 16384`; maximo nativo no disponible) |
| Tipos de cuantizacion | GGUF, incluida Q4_K_M (18,7 GB); otras variantes disponibles en el repositorio; cuantizacion con imatrix |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); la model card menciona tambien disponibilidad en vLLM / MLX / BF16 para el modelo base |
| Modelo base | ego-ai/Gemma-4-31B-Persona-Voice (a su vez fine-tune de Gemma 4 31B) |
| Tamano del repositorio | 115,1 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Gemma 4 31B mas alla de su naturaleza transformer y su numero de parametros. Lo que si se especifica es el proceso de ajuste: se trata de un fine-tune orientado a generar respuestas habladas naturales en el contexto de llamadas telefonicas, entrenado con el modo de razonamiento desactivado. La model card indica que el modelo fue "tuned with thinking off", por lo que se recomienda usar `--reasoning off` en llama.cpp y no emplear las etiquetas think propias de la plantilla de chat.

El entrenamiento esta claramente orientado a la naturalidad conversacional mas que a tareas de razonamiento o codigo. Las evaluaciones presentadas se centran en comparaciones ciegas con lineas reales de llamadas telefonicas grabadas, usando un juez automatico que evalua si una respuesta podria haber sido dicha por una persona real. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La cuantizacion se realizo con imatrix, una tecnica de cuantizacion optimizada por matriz de importancia.

## Capacidades

- Generacion de texto conversacional en ingles con un registro natural, casual y humano, optimizado para turnos breves de conversacion hablada.
- Interpretacion de personajes (roleplay) a partir de un prompt de sistema de una sola linea, como demuestran los ejemplos del pirata tendero y del amigo.
- Respuestas contextualmente apropiadas en dialogos multi-turno dentro de una llamada telefonica.
- Integracion como componente de generacion de texto en un pipeline speech-to-speech en cascada (open-cascade).
- Compatibilidad con la API de OpenAI a traves de llama-server, lo que facilita su integracion en clientes existentes.
- Soporte de plantilla de chat propia mediante `--jinja`, con el modo de razonamiento desactivado.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio nativo, matematicas avanzadas ni codigo como objetivos del ajuste.

## Casos de uso

- Agentes de voz para atencion telefonica: el modelo genera respuestas breves y naturales dentro de un pipeline open-cascade, adecuado para recepcionistas virtuales, lineas de soporte o reservas, donde la naturalidad del turno importa mas que la precision tecnica.
- Personajes conversacionales interactivos: con un prompt de sistema de una linea se obtienen personajes coherentes (tendero pirata, amigo cercano) para experiencias de entretenimiento, juegos de rol por voz o demos interactivas.
- Sustitucion local de servicios propietarios de conversacion en tiempo real: equipos que quieran evitar dependencias de GPT-Live u otros servicios en la nube pueden desplegar el modelo en su propia GPU y mantener la latencia en torno a 1,8-2,2 segundos por turno.
- Prototipado de productos de voz en un Mac: con 48 GB o mas de memoria unificada se puede ejecutar la llamada completa de forma local, lo que resulta util para desarrollo y pruebas sin coste de infraestructura cloud.
- Investigacion en interaccion humano-maquina por voz: al ser un pipeline modular con cada componente sustituible via `.env`, sirve para experimentar con distintas combinaciones de STT, LLM y TTS manteniendo constante el generador de respuestas.
- Demostraciones y evaluaciones comparativas de naturalidad conversacional: el modelo esta disenado y evaluado para este escenario, por lo que es adecuado para estudios ciegos con usuarios o para benchmarking de calidad percibida en llamadas.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones subjetivas y de latencia realizadas por el autor, no benchmarks academicos estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Resultado | Contexto |
|---|---|---|
| Preferencia en llamadas ciegas con personas reales | 17 a 9 frente a GPT-Live | Llamadas reales |
| Puntuacion de naturalidad (escala no especificada) | 4,00 frente a 3,68 de GPT-Live | Evaluacion de personas reales |
| Preferencia de juez automatico frente a GPT-Live | 72% | 77 respuestas de 10 llamadas |
| Respuestas que pasan como turno real (juez automatico) | 82% frente al 32% de GPT-Live | Mismo conjunto |
| Preferencia de juez automatico frente a Gemma 4 31B base | 68% | 193 respuestas de 21 llamadas |
| Latencia mediana de respuesta (A100 80 GB) | 1,83 s | De fin del turno del interlocutor a inicio del audio de respuesta |
| Latencia mediana de respuesta (Mac Studio, totalmente local) | 2,02 s | Mismo criterio |
| Latencia mediana de respuesta (A40 48 GB) | 2,17 s | Mismo criterio |
| Latencia mediana de respuesta (GPT-Live) | 1,79 s | Referencia comercial |

No se han publicado resultados de benchmarks academicos estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la cuantizacion Q4_K_M ocupa 18,7 GB y cabe en una GPU de 24 GB; el repositorio completo (115,1 GB) contiene todas las variantes de cuantizacion.
- GPU recomendadas segun la model card: NVIDIA A100 80 GB (1,83 s de latencia mediana) y NVIDIA A40 48 GB (2,17 s).
- GPU de consumo: si, en tarjetas con 24 GB de VRAM o mas para la variante Q4_K_M; no se especifican modelos concretos de consumo mas alla de ese umbral.
- Mac: se indica que con 48 GB o mas de memoria unificada se ejecuta la llamada completa de forma local.
- Opciones de despliegue: llama.cpp (llama-server con API compatible con OpenAI), vLLM, MLX y BF16 (mencionados en la model card para el modelo base); open-cascade como orquestador del pipeline de voz.
- Parametros de inferencia recomendados: `--jinja --reasoning off -ngl 999 -fa on -c 16384`, temperatura 0,9 sin otros ajustes.
- Latencia y throughput: latencia mediana de respuesta de 1,83 s en A100, 2,02 s en Mac totalmente local y 2,17 s en A40; no se proporcionan cifras de throughput (tokens por segundo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-Persona-Voice (este) | ~30,7 mil millones | 16.384 tokens (uso recomendado) | Voz conversacional, fine-tune local | Apache 2.0 | GGUF en Hugging Face; vLLM/MLX/BF16 para el base |
| GPT-Live | no disponible | no disponible | Voz conversacional comercial | Propietaria | Servicio en la nube |
| Gemma 4 31B (base) | ~30,7 mil millones | no disponible | Modelo generalista | Licencia de Gemma (no disponible en detalle) | Hugging Face |

La comparacion con GPT-Live se basa en las evaluaciones del autor (preferencia 17 a 9 y latencia de 1,79 s frente a 1,83 s en A100). Frente a Gemma 4 31B base, el ajuste mejora la naturalidad en respuestas habladas (68% de preferencia del juez automatico) sin cambiar el tamano del modelo. No se dispone de datos para comparar con otras alternativas de voz conversacional de codigo abierto.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta capacidad multilingue.
- Esta especializado en conversacion hablada natural; su rendimiento en tareas de razonamiento, codigo o matematicas no se ha evaluado y probablemente sea inferior al del modelo base en esos dominios.
- Entrenado con el modo de razonamiento desactivado: usar thinking puede degradar la calidad de las respuestas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en contextos de atencion al cliente puede generar informacion incorrecta con tono convincente.
- Las metricas de calidad son evaluaciones subjetivas del autor (llamadas ciegas y juez automatico), no benchmarks academicos reproducibles; deben interpretarse con cautela.
- El modelo es solo el componente de texto del pipeline: para una llamada de voz completa se necesita ademas STT, TTS y orquestacion (open-cascade).
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma puede tener condiciones adicionales que conviene revisar.
- La pagina de prueba del autor graba las llamadas (audio, palabras y tiempos), lo que plantea consideraciones de privacidad si se usa ese servicio alojado.
- No se documentan sesgos especificos, pero al ser un fine-tune de un modelo entrenado principalmente con datos en ingles, es esperable un sesgo cultural y linguistico hacia ese idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice-GGUF
- Modelo base: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice
- Repositorio open-cascade: https://github.com/egotv/open-cascade
- Demo en navegador: https://oc.egoai.com/
- Instrucciones para conectar cliente propio: https://oc.egoai.com/#connect
- Discord del proyecto: https://discord.gg/MTSG8Cw72
