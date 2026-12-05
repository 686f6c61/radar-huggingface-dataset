# adventists-ai/DuplexJev-B-Qwen3-ASR-0.6B-Qwen3-4B

## Resumen

DuplexJev-B-Qwen3-ASR-0.6B-Qwen3-4B es un conector de audio a decisión desarrollado por Adventists.ai que acopla un codificador de voz congelado Qwen3-ASR-0.6B a un LLM tambien congelado Qwen3-4B. Su particularidad es que no genera texto libre: cada pregunta formulada por el usuario se resuelve como una distribucion de un solo token sobre un conjunto cerrado de opciones, sin pasos de decodificacion autoregresiva y permitiendo evaluar muchas preguntas en un unico forward pass. Esto lo convierte en una pieza orientada a sistemas de voz full-duplex de baja latencia, donde el modelo debe decidir rapidamente cuestiones como si el usuario ha terminado de hablar o que intencion tiene.

El modelo es la variante de tamano "edge" de la familia DuplexJev presentada en el paper "Batched Speech Decisions Without Decoding" (Jin et al., enviado a ICASSP 2027), cuyos conectores de mayor tamano se basan en Qwen3-32B. El conector entrenable es diminuto: 12,6 millones de parametros sobre un total de aproximadamente 4220 millones (codificador + LLM + conector). La variante B aqui descrita solo ha recibido alineamiento de contenido (destilacion de transcripciones en las rondas R1 y R2), sin entrenamiento paralinguistico, por lo que las salidas de genero y emocion estan a nivel de azar.

Es relevante para desarrolladores que construyen asistentes de voz con deteccion de turno, clasificacion de intencion o enrutamiento rapido, porque ofrece un mecanismo de decision por token con latencias de decenas de milisegundos en GPU y porque sirve como punto de partida para fine-tuning propio de decisiones sobre habla, sin necesidad de reentrenar el LLM ni el codificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio Qwen3-ASR-0.6B (congelado) + proyector SwiGLU con frame stacking + LLM Qwen3-4B (congelado) |
| Parametros totales | 4220 M (aproximado, segun model card); 12.586.752 en safetensors del repo (conector entrenable) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card indica que no se han probado cuantizaciones ni NPUs on-device) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache-2.0 para los pesos del conector; los modelos base conservan sus propias licencias |
| Formato de pesos | safetensors, con codigo remoto personalizado (custom_code) para transformers |

## Arquitectura y entrenamiento

La arquitectura es un emparejamiento encoder-LLM de tipo speech-LLM: el codificador Qwen3-ASR-0.6B procesa el audio a 12,5 Hz, se apilan dos frames (frame stacking) para obtener 6,25 tokens de audio por segundo, y la ultima capa del codificador se proyecta mediante un proyector SwiGLU (variante B) al espacio de embeddings de Qwen3-4B. Tanto el codificador como el LLM permanecen congelados; unicamente se entrena el conector. La innovacion clave es la supervision de un solo token: cada pregunta con sus opciones se transforma en una distribucion sobre los tokens candidatos, de modo que una decision se obtiene en un unico forward pass sin decodificacion autoregresiva, y multiples preguntas se resuelven en lote.

El entrenamiento sigue la receta del paper: destilacion de transcripciones en las rondas R1 y R2 sobre dos paquetes disjuntos de 500.000 enunciados de la mezcla Ultravox v0.6, con 32.000 pasos por ronda y batch global de 16. Esta variante B no incluye entrenamiento paralinguistico, por lo que genero y emocion quedan a nivel de azar. No se documentan en la informacion disponible detalles sobre RLHF, DPO ni composicion exacta del dataset mas alla de la mezcla citada.

## Capacidades

- Decisiones de habla por token: responde preguntas de opcion cerrada sobre un enunciado de audio en un solo forward pass, sin decodificacion.
- Deteccion de turno: puede responder si el usuario ha terminado de hablar ("finished" / "not finished").
- Clasificacion de intencion: enrutamiento entre categorias como clima, medios, navegacion, telefono o chit-chat.
- Procesamiento por lotes de preguntas: varias preguntas sobre el mismo audio se resuelven simultaneamente.
- Soporte bilingue chino-ingles, con preguntas y opciones formuladas en el idioma del audio.
- Capacidad de QA hablado limitada: alcanza 79 % en qa100 con el protocolo del paper.
- No soporta tool calling, function calling, agentes multi-paso, vision ni audio generativo.
- No soporta modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Deteccion de fin de turno en asistentes de voz: el modelo responde "finished" / "not finished" sobre el audio entrante, lo que permite a un sistema full-duplex decidir cuando ceder la palabra al usuario sin esperar silencios fijos.
- Enrutamiento de intencion en altavoces inteligentes: clasificar el comando del usuario entre categorias predefinidas (clima, medios, navegacion, telefono) en un unico forward pass, reduciendo la latencia frente a un pipeline ASR + LLM generativo.
- Clasificacion rapida de comandos de voz en dispositivos edge: con 12,6 M parametros entrenables y la posibilidad de ejecutarse en CPU (5,4 s en 8 hilos para 10 preguntas sobre un clip de 4,5 s), es adecuado para prototipos en hardware modesto.
- Filtrado y triaje de audio en pipelines de atencion al cliente: decidir si una locucion contiene una queja, una consulta o una peticion de agente antes de invocar un LLM mayor, ahorrando coste computacional.
- Punto de partida para fine-tuning de decisiones especificas: al estar solo alineado en contenido, sirve como base para entrenar clasificadores de habla propios (por ejemplo, dominio de llamada o urgencia) con un conector pequeno.
- Investigacion en speech-to-decision: permite reproducir y extender la receta del paper con un modelo de 4B en lugar de 32B, facilitando experimentos en una sola GPU pequena.
- Enrutamiento bilingue en aplicaciones de voz: con preguntas y opciones en chino o ingles, puede clasificar intenciones en entornos multilingues de esos dos idiomas.

## Benchmarks y rendimiento

| Evaluacion (%) | Protocolo del paper | Defaults de duplexjev 0.2.1 |
|---|---:|---:|
| qa100 (QA hablado) | 79 | 77 |
| qa100, Qwen3-4B leyendo la transcripcion | 82 | – |
| ZJU-ML (QA hablado, real + TTS) | 57 | – |
| Genero, 800 enunciados reales | 52,5 | 54,0 |
| Emocion, 4 clases, 800 enunciados | 27,9 | 27,1 |

Como referencia, los conectores basados en Qwen3-32B alcanzan 90 en qa100, 89,9 en genero y 90,0 en emocion. La latencia de un evento de decision (10 preguntas, un clip de 4,5 s, un forward pass, PyTorch sin cuantizar) es de 54 ms en una H200 en bf16 y de 5427 ms en 8 hilos de CPU Xeon Platinum 8558 en fp32.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con aproximadamente 4220 M parametros totales en bf16, la inferencia requiere del orden de 8-9 GB de VRAM para los pesos, mas overhead de activaciones.
- GPU recomendadas: H200 (medida reportada de 54 ms por decision); cualquier GPU con al menos 8-10 GB de VRAM deberia poder alojar los pesos en bf16.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4070), aunque no se han publicado mediciones especificas.
- Despliegue: paquete `duplexjev` (`pip install "duplexjev[speech]>=0.2.1"`), que carga el modelo via transformers con codigo remoto personalizado; requiere transformers 4.51-4.55 o la version corregida del codificador para transformers >= 5.
- Latencia y throughput: 54 ms por evento de decision en H200 bf16; 5427 ms en 8 hilos de CPU sin cuantizar. No se han probado NPUs on-device ni cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| DuplexJev-B-Qwen3-ASR-0.6B-Qwen3-4B | ~4220 M (12,6 M entrenables) | no disponible | Decision por token sobre audio, encoder y LLM congelados | Apache-2.0 (conector) |
| DuplexJev con Qwen3-32B | no disponible | no disponible | Misma receta, mayor LLM; 90 en qa100, 89,9 genero, 90,0 emocion | no disponible |
| Qwen3-4B (solo texto) | ~4000 M | no disponible | LLM generativo de texto, sin entrada de audio | propia de Qwen |

No se dispone de informacion sobre otros modelos comparables de decision por token sobre habla en la documentacion proporcionada.

## Limitaciones y advertencias

- Evaluado sobre habla leida o actuada y conjuntos de prueba pequenos (100-800 elementos); no se ha evaluado en streaming.
- Los LLM pequenos responden mal a preguntas de conocimiento incluso leyendo la transcripcion; el QA hablado esta acotado por el propio Qwen3-4B.
- Genero y emocion estan a nivel de azar en esta variante (52,5 % y 27,9 %), por lo que no deben usarse para decisiones sobre personas; las etiquetas de emocion provienen de corpus actuados.
- El conector solo funciona con el codificador y el LLM indicados; no es intercambiable.
- Algunos corpus de entrenamiento (por ejemplo WenetSpeech, CoVoST 2) tienen licencia solo para uso no comercial; deben revisarse antes de un uso comercial.
- Con transformers >= 5 existia un fallo de inicializacion del embedding posicional sinusoidal del codificador, corregido el 2026-11-30; si se uso antes, hay que limpiar la cache de codigo remoto y reevaluar.
- Sensibilidad al fraseo de las preguntas y opciones en QA hablado con LLM pequeno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adventists-ai/DuplexJev-B-Qwen3-ASR-0.6B-Qwen3-4B
- Codificador: https://huggingface.co/adventists-ai/Qwen3-ASR-0.6B-Encoder
- LLM base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio de codigo y scripts: https://github.com/adventists-ai/duplexjev
- Organizacion en Hugging Face: https://huggingface.co/adventists-ai
