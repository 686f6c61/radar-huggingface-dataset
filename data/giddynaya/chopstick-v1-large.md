# giddynaya/Chopstick-v1-Large

## Resumen

Chopstick v1 Large es un modelo de voz a voz (speech-to-speech) en tiempo real desarrollado por el usuario independiente giddynaya. Se trata de un ensamblaje de tres componentes: LiquidAI LFM3-Audio 2B como modelo de audio-lenguaje que escucha y razona, Gradium Phonon 31m para la síntesis de voz con 42 voces en ingles, y Moonshine Tiny para la deteccion de turnos de palabra. El resultado es un sistema conversacional que recibe audio y devuelve audio, con un tamano total de aproximadamente 1,4 GB.

La relevancia del proyecto radica en que elimina la etapa intermedia de transcripcion (speech-to-text) presente en su predecesor Chopstick v1: el modelo escucha la voz directamente y genera la respuesta hablada, lo que reduce la latencia y evita propagar errores de reconocimiento. Es un modelo experimental, orientado a ejecucion local en un ordenador con Python, con soporte de tool calling, razonamiento previo a la respuesta y conversacion multilingue (19 idiomas para reconocimiento y traduccion).

El modelo se distribuye en formato GGUF cuantizado (Q4_K_M para el componente principal) y se ejecuta mediante el servidor de llama.cpp, lo que permite su despliegue en hardware de consumo sin GPU dedicada de gran capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio-language model (LFM3-Audio) + TTS (Phonon 31m) + detector de turnos (Moonshine Tiny) |
| Parametros totales | 1.728.801.600 (~1,73 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (componente LFM3-Audio), q8 (Phonon 31m), 8-bit (Moonshine Tiny) |
| Idiomas soportados | Ingles (conversacion); reconocimiento, traduccion y voz propia en 19 idiomas: arabe, chino, danes, neerlandes, ingles (americano y britanico), finlandes, frances, aleman, griego, hebreo, italiano, japones, coreano, polaco, portugues, espanol, sueco y turco |
| Licencia | other (mixed-see-notice) |
| Formato de pesos | GGUF |
| Modelo base | LiquidAI/LFM3-Audio-2B, gradium/phonon-31m-en |
| Pipeline | audio-to-audio |
| Tamano del repositorio | 1,4 GB |
| Descargas | 847 |

## Arquitectura y entrenamiento

Chopstick v1 Large no es un modelo entrenado desde cero, sino un ensamblaje de modelos preentrenados. El componente principal es LiquidAI LFM3-Audio 2B, un modelo de audio-lenguaje que procesa audio directamente mediante su encoder de audio y codec, cuantizado a Q4_K_M (1272 MB). La sintesis de voz la realiza Gradium Phonon 31m en cuantizacion q8 (75 MB) con 42 voces en ingles. La deteccion de turnos de palabra corre a cargo de Moonshine Tiny en streaming a 8 bits (45 MB), que no participa en la generacion de la respuesta: solo indica cuando el usuario empieza y deja de hablar.

El funcionamiento clave consiste en que LFM3-Audio, por defecto, responde con voz propia, pero Chopstick v1 Large lo fuerza a generar texto excluyendo los tokens con los que el modelo conmutaria a habla (y, en conversacion, el token que inicia una ronda de razonamiento). Ese texto se entrega a Phonon frase a frase segun se va escribiendo. Cada turno se conserva en la conversacion como audio, no como transcripcion, de modo que no se arrastran errores de reconocimiento. El servidor de llama.cpp (b11960 o posterior) se ejecuta como proceso hijo en un puerto local porque el binding de Python de llama.cpp aun no soporta audio; el servidor mantiene la conversacion en su cache para que cada turno solo lea el audio nuevo.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en los modelos base.

## Capacidades

- Conversacion hablada en tiempo real con voz Phonon (42 voces en ingles) o con la voz propia del modelo (opcion `voice="lfm3"`).
- Streaming full-duplex con interrupcion del usuario (eventos `audio`, `text`, `user`, `interrupted`, `done`).
- Reconocimiento de voz en 19 idiomas, con deteccion automatica de idioma si no se especifica.
- Traduccion de voz entre idiomas (`model.translate(audio, rate, "fr", "en")`).
- Preguntas sobre una grabacion (`model.ask(audio, rate, "Is the speaker calm or upset?")`).
- Sintesis de voz (text-to-speech) en ingles con 42 voces y en otros idiomas.
- Chat escrito (`model.chat(...)`).
- Modo de razonamiento previo a la respuesta (`thinking=True` en `generate`, `chat` y `ask`, o `llm.thinking` en `config.json`).
- Tool calling / function calling: las herramientas son funciones de Python que el modelo decide invocar, tambien durante una conversacion en vivo, e incorpora el resultado a su respuesta.
- Conversacion multilingue: ingles para la conversacion; 19 idiomas para reconocimiento, traduccion y voz propia.

## Casos de uso

- Asistente de voz local en escritorio: el modelo permite mantener una conversacion hablada full-duplex con interrupcion, ejecutandose integramente en un Apple M1 Max con una latencia del primer audio de unos 840 ms, sin enviar audio a servicios en la nube.
- Atencion al cliente automatizada por voz: al conservar cada turno como audio en la cache del servidor de llama.cpp, el sistema mantiene el contexto conversacional sin acumular transcripciones erroneas, lo que reduce el riesgo de respuestas incoherentes en conversaciones largas.
- Traduccion simultanea de voz: con `model.translate(audio, rate, origen, destino)` y soporte para 19 idiomas, puede integrarse en herramientas de interpretacion para reuniones o viajes.
- Analisis de grabaciones: la funcion `model.ask` permite formular preguntas directas sobre un audio (por ejemplo, determinar el estado emocional del hablante o extraer informacion concreta) sin transcribirlo previamente.
- Automatizacion con herramientas: mediante `model.add_tool`, el modelo puede invocar funciones Python (consultas meteorologicas, APIs internas) durante una conversacion hablada y verbalizar el resultado, lo que lo hace adecuado para asistentes de operaciones o soporte tecnico.
- Generacion de voz para contenidos: la sintesis TTS con 42 voces en ingles y soporte en otros idiomas permite crear locuciones o audios de respuesta en aplicaciones interactivas.
- Prototipado de interfaces conversacionales: el paquete `chopstick-large[web]` levanta una interfaz web en `http://127.0.0.1:8010` con un boton "Start call", util para evaluar el modelo en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento publicados son de latencia: el primer audio tras una pregunta tarda aproximadamente 840 ms en un Apple M1 Max (frente a 560-830 ms de Chopstick v1). No se dispone de datos de throughput ni de precision en tareas de reconocimiento o traduccion.

## Requisitos de hardware

- VRAM/RAM estimada: el modelo completo ocupa aproximadamente 1,4 GB en disco (1272 MB para LFM3-Audio Q4_K_M, 75 MB para Phonon 31m q8 y 45 MB para Moonshine Tiny 8-bit). El consumo en memoria durante la inferencia no esta documentado, pero por el tamano de los pesos cuantizados es compatible con equipos de consumo.
- GPU recomendadas: no disponible. El unico entorno probado es un Apple M1 Max; no se especifican requisitos de GPU NVIDIA o AMD.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 1,4 GB, aunque no hay confirmacion del autor.
- Opciones de despliegue: llama.cpp (`llama-server`, b11960 o posterior) como proceso hijo, mas el paquete Python `chopstick-large` (instalable via `pip install "chopstick-large[web] @ git+https://github.com/GiddyNaya/chopstick-large"`). La variable de entorno `CHOPSTICK_LLAMA_SERVER` permite indicar la ruta del servidor. No se mencionan vLLM, Ollama ni TGI.
- Latencia: primer audio tras una pregunta en aproximadamente 840 ms en Apple M1 Max. Throughput no disponible.
- Estado: experimental; probado en una sola maquina y sin port a movil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Chopstick v1 Large | ~1,73 B (total) | no disponible | Audio-to-audio (LFM3-Audio + Phonon + Moonshine) | Ingles conversacion; 19 idiomas en reconocimiento/traduccion | other (mixed-see-notice) | GGUF, Python en ordenador |
| Chopstick v1 | no disponible | no disponible | Speech-to-text (Moonshine Tiny) + LLM (LFM2.5 1.2B) + TTS (Phonon 31m) | Ingles | no disponible | 852 MB; Python, iOS, Android y navegador |
| LiquidAI LFM3-Audio 2B | ~2 B | no disponible | Audio-language model | no disponible | no disponible | Modelo base de este proyecto |

La diferencia principal frente a Chopstick v1 es el enfoque: v1 transcribe la voz antes de que el LLM la lea, mientras que v1 Large escucha la voz directamente, lo que anade tool calling, razonamiento previo y soporte multilingue, a costa de perder los ports a movil y navegador y de un tamano mayor (1,4 GB frente a 852 MB). No se dispone de datos de benchmarks que permitan comparar la calidad de ambos.

## Limitaciones y advertencias

- Estado experimental: el autor indica explicitamente que es experimental, que solo se ejecuta desde Python en un ordenador, que no hay port a movil y que se ha probado en una unica maquina (Apple M1 Max).
- Licencia mixta: la licencia es "other" con nombre "mixed-see-notice" y enlace a un fichero NOTICE; es imprescindible revisar dicho fichero antes de cualquier uso comercial, ya que las condiciones de los modelos base (LFM3-Audio, Phonon, Moonshine) pueden imponer restricciones.
- Idioma: la conversacion solo esta soportada en ingles; el resto de los 19 idiomas se limita a reconocimiento, traduccion y voz propia del modelo.
- Dependencia de llama.cpp: requiere `llama-server` b11960 o posterior con soporte de audio; el binding de Python de llama.cpp aun no soporta audio, por lo que se ejecuta como proceso hijo en un puerto local.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; al tratarse de un modelo de audio-lenguaje cuantizado a Q4_K_M, la precision puede verse afectada por la cuantizacion.
- Sin datos de sesgos: no se dispone de informacion sobre sesgos conocidos del modelo.
- Contexto no documentado: no se indica la longitud de contexto de LFM3-Audio, lo que dificulta estimar el limite de conversaciones largas.
- Tool calling: no se documentan limites de numero de herramientas, esquemas soportados ni manejo de errores en la invocacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/giddynaya/Chopstick-v1-Large
- Repositorio de codigo: https://github.com/GiddyNaya/chopstick-large
- Repositorio de Chopstick v1: https://github.com/GiddyNaya/chopstick
- Modelo Chopstick v1: https://huggingface.co/giddynaya/Chopstick-v1
- Aviso de licencia: https://huggingface.co/giddynaya/Chopstick-v1-Large/blob/main/NOTICE
- Modelo base LFM3-Audio: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Modelo base Phonon: https://huggingface.co/gradium/phonon-31m-en
- llama.cpp: https://github.com/ggml-org/llama.cpp
