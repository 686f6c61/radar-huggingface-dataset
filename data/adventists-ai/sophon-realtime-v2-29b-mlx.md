# adventists-ai/Sophon-Realtime-v2-29B-MLX

## Resumen
Sophon-Realtime-v2-29B-MLX es una adaptacion para Apple Silicon del modelo de voz full-duplex Sophon-Realtime v2, desarrollado por adventists-ai. Se trata de un asistente de voz que recibe audio directamente y genera audio de respuesta sin pasos intermedios de transcripcion: no hay speech-to-text ni text-to-speech separados en el flujo principal, sino que un unico modelo de 27B de parametros actua como juez de turno, motor de razonamiento y generador de habla. Esta version MLX, cuantizada a 4 bits, permite ejecutarlo localmente en un Mac con memoria unificada.

El paquete incluye el modelo de lenguaje DuplexJev-27B cuantizado a 4 bits (14 GB), una torre de audio y proyector en bf16 (0,75 GB) y un talker Sophon-TTS-Flash r15 con las voces v2 en bf16 (4,2 GB). El repositorio ocupa 24,3 GB y requiere unos 23 GB de memoria en ejecucion. La relevancia actual radica en que los motores de inferencia como vLLM y vLLM-Omni dependen de GPU CUDA, por lo que esta build incorpora su propio motor para MLX y lleva la conversacion de voz full-duplex a hardware de consumo Apple.

El modelo soporta 14 idiomas (en, zh, ja, ko, de, fr, es, ru, it, pt, vi, th, ar, yue), incluye cancelacion de eco, clonacion de voz y etiquetas de sonido opcionales como risa o suspiro. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Full-duplex audio-to-audio; LM DuplexJev-27B como juez de turno, razonador y hablante, con torre de audio y talker Sophon-TTS-Flash r15 |
| Parametros totales | 29B nominales (27B en el modelo de lenguaje) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (group size 64, 4,5 bits por peso) para el thinker; bf16 para torre de audio y talker |
| Idiomas soportados | en, zh, ja, ko, de, fr, es, ru, it, pt, vi, th, ar, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
La arquitectura es un sistema full-duplex de audio a audio en el que un unico modelo de lenguaje de 27B de parametros (DuplexJev-27B) cumple tres funciones simultaneas: decidir cuando ha terminado el turno del usuario, razonar la respuesta y generarla. El audio entra directamente al modelo a traves de una torre de audio y un proyector en bf16, sin transcripcion intermedia. La salida de voz la produce un talker separado, Sophon-TTS-Flash r15, con las voces v2 y pesos identicos a los de la release para GPU, ejecutado mediante mlx-audio con el modelo `qwen3_tts`. El thinker esta cuantizado a 4 bits con group size 64 y 4,5 bits por peso, lo que lo reduce a 14 GB.

El motor implementa el paradigma "speak early, commit late": el hablante empieza de inmediato y escribe clausula a clausula, de modo que cada clausula ve la parte del pensamiento que ya ha llegado y la conclusion espera a que el razonamiento termine. La deteccion de turno combina un VAD de energia de 20 ms para localizar pausas con una consulta al modelo en cada pausa para decidir si el usuario ha acabado; una pausa a mitad de frase no se toma como fin de turno y tras 2 s de silencio se responde igualmente. El texto se inyecta al talker mientras el hablante aun escribe, de forma que cada frase se pronuncia de una sola respiracion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades
- Conversacion de voz full-duplex con deteccion de turno delegada al propio modelo, no a un VAD externo.
- Razonamiento mientras habla: el hablante empieza antes de terminar de pensar y la conclusion espera al razonamiento completo.
- Interrupcion por parte del usuario: la reproduccion se detiene si el usuario habla encima.
- Entrada mixta de voz y texto: mientras `live.py` corre se puede escribir y el mensaje se responde por voz, manteniendo el hilo de la conversacion.
- Clonacion de voz a partir de una grabacion de 3 a 12 s de un solo hablante, mediante el speaker encoder del talker (24 MB).
- Etiquetas de sonido opcionales: `[laughter]`, `[sigh]`, `[breath]` y `<strong>word</strong>`, que el modelo puede escribir por si mismo con el prompt de etiquetas.
- Multilingue en 14 idiomas, con prompts de sistema especificos para ingles y chino.
- Cancelacion de eco integrada (`aec.py`) para usar altavoces sin auriculares.
- Modo offline de una pregunta y una respuesta (`infer.py`).

## Casos de uso
- Asistente de voz local en un Mac: ejecutar `live.py` con microfono y altavoces permite una conversacion natural sin enviar audio a la nube, gracias a los 23 GB de memoria en ejecucion y a la cancelacion de eco integrada.
- Atencion al cliente con interrupcion: el motor detecta cuando el usuario corta la respuesta y la detiene, lo que encaja en escenarios de soporte donde el cliente corrige o amplia la pregunta a mitad de respuesta.
- Evaluacion y test automatizado de sistemas de voz: `sim.py` reproduce habla grabada a velocidad real y devuelve la conversacion como wav con canal izquierdo para el usuario y derecho para el modelo, util para benchmarks reproducibles.
- Prototipado de asistentes con voz personalizada: la clonacion con `--voice my_voice.wav` permite probar identidades de voz concretas en demos y aplicaciones internas con grabaciones de 3 a 12 s.
- Asistentes con expresividad: con `SOPHON_TAGS=1` el modelo inserta risas, suspiros o enfasis donde encajan, adecuado para experiencias conversacionales mas naturales en ingles y chino.
- Conversacion multimodal voz-texto: la mezcla de turnos hablados y escritos en `live.py` sirve para interfaces donde el usuario alterna dictado y teclado sin perder el contexto.
- Despliegue en hardware Apple de sobremesa: Mac Studio o Mac mini con 32 GB o mas pueden ejecutar el modelo en local para demos y pruebas de concepto sin GPU CUDA.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks completos en la informacion disponible. La model card menciona que la precision en Big Bench Audio es del 96 % con y sin el prompt de etiquetas, medida sobre la release para GPU, y que en una prueba de 8 turnos emocionales por idioma el modelo etiqueto 2 respuestas en ingles y 3 en chino. No se aportan cifras de MMLU, HumanEval, GSM8K ni latencia o throughput.

## Requisitos de hardware
- Mac con Apple Silicon y macOS 14 o superior. Probado en Mac Studio M2 Ultra de 192 GB con macOS 27.2 y en AWS EC2 `mac2-m1ultra` (M1 Ultra, 128 GB) con macOS 26.7.
- Unos 23 GB de memoria en ejecucion; deberia caber en un Mac de 32 GB, aunque el autor indica que no se ha probado.
- 20 GB de disco para los pesos.
- Microfono externo: Mac Studio y Mac mini no lo llevan integrado.
- Despliegue mediante el motor propio del paquete sobre mlx-lm 0.32.2, mlx-audio 0.6.9 y mlx 0.32.5, con Python 3.12. No usa vLLM ni llama.cpp en esta build.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Full-duplex | Licencia | Plataforma |
|---|---|---|---|---|---|
| Sophon-Realtime-v2-29B-MLX | 29B (27B LM) | no disponible | si | Apache 2.0 | Apple Silicon (MLX) |
| Sophon-Realtime-v2-29B (precision completa) | 29B | no disponible | si | Apache 2.0 | GPU CUDA |
| Sophon-Realtime-v2-29B-4bit | 29B | no disponible | si | Apache 2.0 | Una GPU de 32 GB |
| Sophon-Realtime-v2-29B-GGUF | 29B | no disponible | si | Apache 2.0 | llama.cpp |

Las tres builds alternativas pertenecen a la misma familia y comparten arquitectura y voces; la diferencia principal es el backend de inferencia y la cuantizacion. No se dispone de datos de rendimiento comparativo entre ellas en la informacion proporcionada.

## Limitaciones y advertencias
- Solo funciona en Apple Silicon con macOS 14 o superior; no es portable a GPU CUDA ni a CPU x86 en esta build.
- El requisito de 32 GB de RAM no esta verificado por el autor; en Macs de 32 GB el margen es ajustado.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de robustez.
- Riesgo de alucinacion inherente a un modelo de lenguaje de 27B; no se han publicado tasas de error.
- La clonacion de voz solo debe usarse con la propia voz o con permiso explicito del hablante.
- Las etiquetas de sonido estan desactivadas por defecto y su cobertura es limitada: 2 de 8 respuestas etiquetadas en ingles y 3 de 8 en chino en la prueba del autor.
- No se especifica la longitud de contexto, lo que impide planificar conversaciones largas con garantias.
- El repo tiene solo 154 descargas y 2 likes, por lo que la validacion comunitaria es escasa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B-MLX
- Modelo base en precision completa: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B
- Build 4-bit para una GPU de 32 GB: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B-4bit
- Build GGUF para llama.cpp: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B-GGUF
- Demo en vivo: https://huggingface.co/spaces/adventists-ai/Sophon-Realtime-v2
- Paper 1: https://arxiv.org/abs/2612.12517
- Paper 2: https://arxiv.org/abs/2612.14317
