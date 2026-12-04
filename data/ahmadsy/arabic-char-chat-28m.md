# ahmadsy/arabic-char-chat-28m

## Resumen

arabic-char-chat-28m es un modelo de conversacion cotidiana (small-talk) en arabe estandar moderno (MSA), entrenado a nivel de caracter y con solo 28,2 millones de parametros. Lo desarrolla el autor independiente ahmadsy y esta pensado para ejecutarse en un robot de sobremesa, es decir, en hardware muy limitado y sin conexion a servidores externos. Se obtuvo por destilacion de conocimiento desde inceptionai/jais-family-590m-chat, un modelo mucho mayor, y se distribuye como checkpoint de investigacion (ronda 14, semilla 1, denominado "r14s1").

La relevancia de este modelo no esta en su rendimiento bruto, sino en su planteamiento: una arquitectura hourglass transformer a nivel de caracter con atencion de ventana deslizante, cuantizable a 30 MB en GGUF q8_0 y ejecutable en el navegador de un movil. Incorpora un guardia de seguridad y fuera de dominio que debe ejecutarse por delante del modelo para desviar consultas de medicina, dinero, noticias, matematicas, codigo o dano.

No es un modelo de conocimiento ni un asistente general: responde con una a tres frases a saludos, aficiones, comida, sentimientos o el tiempo, y termina en salto de linea. Su licencia Apache 2.0 facilita la experimentacion, pero el autor advierte explicitamente de que no ha sido evaluado por humanos ni es el modelo por defecto adoptado por el proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hourglass transformer a nivel de caracter (inspirada en Nawrot et al. 2021) |
| Parametros totales | 28.168.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana deslizante de 256 caracteres en los bloques pre) |
| Tipos de cuantizacion | fp32 (original), f16 (GGUF), q8_0 (GGUF), q8_0 con guardia integrado (GGUF) |
| Idiomas soportados | Arabe estandar moderno (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32), GGUF (arquitectura personalizada `hourglass-char`) |

## Arquitectura y entrenamiento

El modelo es un hourglass transformer que opera sobre caracteres en lugar de tokens subword. El vocabulario consta de 162 caracteres (letras arabes, digitos, puntuacion y algunos caracteres latinos), con los ids 0 para pad y 1 para desconocido. La estructura jerarquica comprime la secuencia: dos bloques pre con atencion de ventana deslizante de 256 caracteres por posicion, seguidos de una operacion de pooling que agrupa 4 caracteres en un vector de chunk, ocho bloques intermedios que operan sobre esos chunks y, previsiblemente, un proceso de upsampling simetrico que da nombre a la arquitectura. El decoder dispone de cache KV y de una funcion `chat()` implementada en `modeling_hourglass.py`.

El entrenamiento se realizo por destilacion de conocimiento desde inceptionai/jais-family-590m-chat. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. La decodificacion por defecto evaluada emplea temperatura 0,8, top-p 0,9, un bloqueo de repeticion de cualquier subcadena de 12 caracteres y decodificacion contrastiva (cfg) de 0,5 contra el prompt vacio. El modelo incluye un guardia de seguridad compuesto por reglas (`guard_rules.json`) y un clasificador (`guard_clf/`) que solo requiere numpy.

## Capacidades

- Generacion de texto conversacional breve en arabe estandar moderno, con respuestas de una a tres frases terminadas en salto de linea.
- Conversacion multi-turno de tipo small-talk: saludos, como fue el dia, aficiones, comida, sentimientos y el tiempo.
- Ejecucion en dispositivo (on-device) gracias a su tamano reducido y a las cuantizaciones f16 y q8_0.
- Guardia de seguridad y fuera de dominio integrado que desvia consultas sobre medicina, dinero, noticias, matematicas, codigo, traduccion, reparaciones o dano.
- Runtime en JavaScript sin dependencias (`js/hourglass.js`) que lee el GGUF q8_0 directamente y ejecuta la decodificacion con cfg, top-p y bloqueo de 12-gramas en navegadores, WebViews y Node.
- Port en Kotlin puro para la aplicacion Android Sirrak, sin llama.cpp ni JNI.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Robot de sobremesa conversacional: el modelo fue entrenado especificamente para este escenario; con 28,2 M de parametros y 30 MB en q8_0 cabe en la memoria de un dispositivo empotrado y responde a interacciones cotidianas breves sin conexion.
- Demo web en el navegador: el Space oficial ejecuta el GGUF q8_0 en el navegador del usuario, incluidos moviles, sin que ningun servidor realice inferencia; util para validar la experiencia antes de integrarla.
- Aplicacion movil de chat: la app Sirrak importa el fichero `arabic-char-chat-28m-q8_0-guard.gguf` y ejecuta el decoder y el guardia en Kotlin puro, lo que permite conversacion local en Android sin backend.
- Prototipado de pipelines de destilacion: sirve como referencia para estudiar la destilacion de un modelo de 590 M a 28 M con arquitectura hourglass y evaluar la perdida de calidad en tareas acotadas.
- Investigacion en arquitecturas eficientes: la implementacion de atencion de ventana deslizante, pooling de caracteres y decodificacion contrastiva es un caso practico reproducible para comparar con transformers estandar.
- Filtrado y enrutado de consultas: el guardia basado en reglas y clasificador puede reutilizarse por separado para clasificar mensajes fuera de dominio en asistentes de dominio restringido.
- Educacion y demostraciones de IA en el borde: su tamano permite desplegarlo en aulas o talleres donde no hay GPU ni acceso a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La model card solo aporta metricas de verificacion de la exportacion y de paridad entre implementaciones:

| Comprobacion | Resultado |
|---|---|
| Paridad GGUF f16 vs. Python (KL) | 4e-8 nats/caracter |
| Paridad GGUF q8_0 vs. Python (KL) | 3,6e-5 nats/caracter |
| Acuerdo top-1 GGUF q8_0 vs. Python | 99,7 % |
| Paridad JS vs. Python q8_0 (90 caracteres) | diferencia maxima de logits 1,1e-5; top-1 100 % |
| Paridad del guardia JS vs. Python (5.844 mensajes) | 0 discrepancias de categoria |
| Paridad Kotlin vs. Python (JVM) | diferencia maxima de logits 1,0e-5; top-1 100 %; guardia 0/5.844 |
| Velocidad en navegador de portatil | ~130 ms/caracter con cfg (un hilo) |
| Velocidad en emulador Android x86_64 (6 vCPU) | ~97 ms/caracter con cfg 0,5; ~101 ms/caracter con cfg 0; ~1,8 s de prefill para prompt corto |

No hay mediciones en un telefono arm64 fisico.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las cuantizaciones; fp32 ocupa 112 MB, f16 56 MB y q8_0 30 MB (36 MB con guardia integrado).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, RTX 4090) es sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer e incluso en dispositivos sin GPU dedicada, telefonos y navegadores.
- Opciones de despliegue: Python con `modeling_hourglass.py` (torch + safetensors), runtime JavaScript `js/hourglass.js` en navegador, WebView o Node, y port Kotlin en la app Sirrak. llama.cpp, LM Studio, Ollama, Jan y PocketPal no cargan los GGUF porque la arquitectura `hourglass-char` no existe en llama.cpp; se requiere un build parcheado segun `LLAMACPP.md`.
- Latencia y throughput: ~130 ms/caracter en navegador de portatil con cfg y un hilo; ~97-101 ms/caracter en emulador Android x86_64 con 6 vCPU; ~1,8 s de prefill para un prompt corto. Sin mediciones en arm64 fisico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| arabic-char-chat-28m | 28,2 M | no disponible (ventana de 256 caracteres) | ar | Apache 2.0 | Nivel de caracter, hourglass, destilado de jais-family-590m-chat; requiere runtime propio |
| inceptionai/jais-family-590m-chat | 590 M | no disponible | ar | no disponible en la informacion | Modelo origen de la destilacion; mayor capacidad pero mas pesado para on-device |
| Modelos de chat arabes de 1-7 B (familia Jais, AceGPT, etc.) | 1-7 B | no disponible | ar | variable | Mayor calidad conversacional y de conocimiento, pero no caben en un dispositivo de 30 MB ni en el navegador |

La comparacion cuantitativa de rendimiento no esta disponible porque no se han publicado benchmarks del modelo.

## Limitaciones y advertencias

- No es un modelo de conocimiento: sabe pocos hechos y los inventara; no debe usarse para consultas factuales.
- No es un asistente, tutor ni sistema de seguridad; las preguntas de medicina, dinero, noticias, matematicas, codigo, traduccion, reparacion o dano deben ser desviadas por el guardia, no respondidas.
- Checkpoint de investigacion (r14s1) sin evaluacion humana y no adoptado como modelo por defecto del proyecto.
- Solo soporta arabe estandar moderno; no hay capacidades multilingues.
- Riesgo de alucinacion alto en cualquier tema fuera del small-talk.
- Los GGUF no cargan en llama.cpp estandar ni en LM Studio, Ollama, Jan o PocketPal; requieren un build parcheado con la arquitectura `hourglass-char`.
- El guardia debe ejecutarse por delante del modelo; omitirlo expone al usuario a respuestas fuera de dominio.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias de calidad ni de seguridad para produccion.
- Latencia de ~100-130 ms por caracter con cfg, lo que limita respuestas largas; el modelo esta disenado para frases cortas.
- Sin mediciones de rendimiento en telefonos arm64 fisicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmadsy/arabic-char-chat-28m
- Demo en Spaces: https://huggingface.co/spaces/ahmadsy/arabic-char-chat-28m-demo
- Modelo origen de la destilacion: https://huggingface.co/inceptionai/jais-family-590m-chat
- Repositorio de la app Sirrak: https://github.com/ahmadmhmdsy/sirrak
- Especificacion de la arquitectura para llama.cpp: `LLAMACPP.md` dentro del repositorio del modelo
- Paper de referencia de la arquitectura hourglass: Nawrot et al. 2021, "Hierarchical Transformers Are More Efficient Language Models" (no se proporciona URL en la informacion disponible)
