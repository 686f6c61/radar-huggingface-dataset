# arklight-cc/sway-1-0.17B

## Resumen

sway-1-0.17B es un modelo de conversión de audio a movimiento (speech-to-motion) desarrollado por arklight-cc, orientado a la animación procedural de avatares en tiempo real. A partir de dos flujos de audio simultáneos (la voz del avatar y la del interlocutor), genera canales numéricos con nombre para cabeza, cuerpo, mirada, parpadeo, cejas, sonrisa y boca a 37,5 fotogramas por segundo. No es un mapeo determinista de sonido a pose: muestrea una de entre varias trayectorias de movimiento plausibles.

El modelo se compone de dos piezas: un motor de unos 5,6 millones de parámetros en `engine.bin` (GRU de prior de chunks, tokenizador residual VQ de movimiento, modelo de parpadeo por GRU de riesgo, cabeza de boca y clasificadores lineales de emoción y sonrisa) y un codificador de audio de unos 164 millones de parámetros (`omni12_f16.gguf`), que son las 12 primeras capas de Omnilingual ASR W2V-300M de Meta, convertidas a GGUF f16. En conjunto suman unos 0,17B de parámetros.

Su relevancia radica en que aborda un problema poco cubierto por los modelos generativos habituales: la animación facial y corporal de avatares conversacionales con latencia de streaming y con un enmascarado de la voz del otro interlocutor que reproduce lo que se conocería en una llamada en vivo. La licencia de los pesos permite uso comercial con tres condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (prior de chunks de 2 capas, hidden 384) + residual VQ (2 grupos: cabeza/cuerpo K=256, cara K=128) + GRU de riesgo para parpadeo + GRU generador de forma de parpadeo + cabeza de boca + clasificadores lineales de emoción y sonrisa; codificador de audio W2V (12 capas, Omnilingual ASR W2V-300M) |
| Parametros totales | 164.280.832 (metadatos del Hub): ~5,6M en `engine.bin` + ~164M en el codificador de audio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio: bloques de 0,4 s, 4 s de pasado y 0,5 s de futuro; lead de 0,3 s) |
| Tipos de cuantizacion | GGUF f16 para el codificador de audio; `engine.bin` en float32 plano |
| Idiomas soportados | en, ja |
| Licencia | sway-1-weights (uso comercial permitido con tres condiciones); el GGUF del codificador de audio es Apache-2.0; el código es AGPL-3.0-or-later |
| Formato de pesos | `engine.bin` (float32 plano) + `engine.json` (mapa de tensores y configuración) + GGUF (`omni12_f16.gguf`) |

## Arquitectura y entrenamiento

El modelo es un sistema híbrido de dos etapas. El codificador de audio toma la señal de voz en modo streaming (bloques de 0,4 s, con 4 s de pasado y 0,5 s de futuro) y extrae características; a esas características se añaden 46 características de prosodia calculadas a mano. Sobre ellas actúan un prior de chunks (GRU de 2 capas con hidden size 384) que selecciona tokens de movimiento aproximadamente cada 0,96 s, y un tokenizador residual VQ con dos grupos (cabeza/cuerpo con K=256 y cara con K=128). La boca se genera con una cabeza específica que produce 8 canales cada 20 ms, el parpadeo con un GRU de riesgo más un GRU que sintetiza una forma de parpadeo nueva en cada evento (no se almacenan parpadeos grabados), y la emoción (7 clases) y el nivel de sonrisa se estiman con modelos lineales pequeños.

El entrenamiento de movimiento usa el dataset Seamless Interaction de Meta (conversaciones de dos personas, con datos FAU de cara, rotación de cabeza, mirada y cuerpo SMPL-H; splits train y train2, 528 streams, selección con val y sin usar test). La emoción se entrena con CREMA-D, JVNV y otoSpeech (como "neutral"), y su salida escala la amplitud de movimiento de cabeza y cuerpo con ratios medidos en BE. Una innovación destacable es el enmascarado en tiempo real (`OMASK`, lead de 0,3 s): durante el entrenamiento la voz del otro interlocutor se enmascara a lo que ya se conocería en ese instante de una llamada en vivo, de modo que entrenamiento e inferencia ven la otra voz de la misma forma. El codificador de audio no se entrena aquí: es una conversión de las 12 primeras capas de `facebook/omniASR-W2V-300M`.

## Capacidades

- Generación de movimiento de avatar a partir de audio de voz, con canales numéricos con nombre: `head.yaw/pitch/roll`, `body.yaw/pitch/roll`, `gaze.x/y`, `eyesClosed`, `eyeSmile.left/right`, `mouth`, `mouthForm`, `brows.left/right` (`y`, `angle`, `form`).
- Salida a 37,5 fps en streaming, con frames enviados hasta `lead` segundos (0,3 s por defecto) por delante del audio más reciente.
- Procesamiento de dos flujos de audio simultáneos (`self` y `other`), con enmascarado de la voz del interlocutor coherente con una llamada en vivo.
- Control opcional de emoción mediante etiquetas (`tag` con clase y peso) para la siguiente frase del avatar.
- Clasificación de emoción de voz en 7 clases y estimación de nivel de sonrisa.
- Parpadeo estocástico con tasa configurable (`--blink-rate`, por defecto 0,35; 1 equivale a la tasa entrenada).
- Muestreo de múltiples movimientos plausibles (no es un mapeo fijo de sonido a pose).
- Soporte de eventos VAD externos por flujo (el modelo no incluye detector de actividad de voz).
- Interfaz por líneas JSON en stdin/stdout, con eventos `audio`, `vad`, `tag`, `cut`, `tick`, `reset` y `stop`.
- No incluye visión, tool calling, agentes ni generación de texto.

## Casos de uso

- Avatares conversacionales en tiempo real: el motor consume audio de ambos hablantes y emite frames a 37,5 fps con 0,3 s de adelanto, lo que permite animar un avatar 3D o 2D durante una llamada sin esperar a que termine la frase.
- Atención al cliente con agente virtual: el modelo puede animar la cara y la cabeza de un asistente mientras escucha y responde, y usar las etiquetas de emoción para modular la expresión de la siguiente frase.
- Videollamadas con avatar para personas que no quieren mostrar su cara: el flujo `self` toma la voz del usuario y el flujo `other` la del interlocutor, de modo que el avatar reacciona tanto al habla propia como a la ajena.
- Doblaje y localización de vídeo: se puede generar movimiento facial y de cabeza sincronizado con una pista de voz doblada en inglés o japonés, manteniendo la expresividad mediante los canales de boca, cejas y sonrisa.
- Streaming y VTubers: la salida por canales numéricos permite mapear directamente a blendshapes o huesos de un rig existente, con parpadeo configurable para ajustar la expresividad.
- Investigación en interacción multimodal: los datasets de entrenamiento (Seamless Interaction, otoSpeech) y el enmascarado OMASK hacen del modelo una base para estudiar cómo la voz del interlocutor influye en la dinámica de la mirada y la cabeza.
- Prototipado de interfaces de voz con presencia visual: al no requerir un LLM ni un TTS, se puede integrar en pipelines ligeros donde solo se necesita animación reactiva al audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona mediciones de tiempo real tomadas en una RTX 3050 de 6 GB mediante el dispositivo `Vulkan0` de ggml, sin cifras concretas de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible con cifras exactas; el repo ocupa 0,4 GB y el codificador GGUF pesa 328.928.800 bytes en f16, más `engine.bin` de 22,6 MB en float32, por lo que el peso total en memoria ronda los 350-400 MB.
- GPU recomendadas: la model card cita una RTX 3050 de 6 GB como hardware de referencia para tiempo real; no se indican A100, H100 ni otras.
- Cabe en GPU de consumo: sí, según la referencia de la RTX 3050 6 GB.
- Opciones de despliegue: `sway_engine serve` (Rust, compilado desde `rust/sway_engine` del repo de código, sin crates externos), con backend ggml (dispositivo `Vulkan0` en las mediciones); requiere copiar `omni_lib.dll`, las DLL de ggml y `ts/assets/frontend.json` junto al ejecutable. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; solo se indica que el objetivo es tiempo real a 37,5 fps con un `lead` de 0,3 s.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion disponible. La tarea (speech-to-motion en streaming con dos flujos de audio y salida por canales numéricos) no tiene alternativas de referencia citadas en la model card.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sway-1-0.17B | ~0,17B (5,6M motor + ~164M codificador) | no disponible | sway-1-weights (comercial con condiciones) | Hugging Face + repo de código |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no incluye detector de actividad de voz: el llamante debe enviar eventos `vad` por cada flujo, lo que traslada esa responsabilidad al integrador.
- No incluye el motor: hay que compilar `sway_engine` desde el repositorio de código y copiar las DLL de ggml y `omni_lib.dll` junto al ejecutable.
- La licencia de los pesos permite uso comercial, pero con tres condiciones descritas en `LICENSE.md`; el código es AGPL-3.0-or-later y el GGUF del codificador es Apache-2.0, por lo que hay que revisar las obligaciones de cada componente por separado.
- El codificador de audio no se entrena en este proyecto: es una conversión de las 12 primeras capas de `facebook/omniASR-W2V-300M`, con las obligaciones de atribución de Apache-2.0 (`NOTICE.txt`).
- Idiomas soportados limitados a inglés y japonés.
- La salida es estocástica: cada ejecución puede producir movimientos distintos ante el mismo audio, lo que complica la reproducibilidad exacta salvo fijando `--seed`.
- Los canales tienen rangos acotados (por ejemplo, `gaze` dentro de ±0,52, `eyeSmile` hasta 0,6, `brows.form` de −1 a 0) y el rango del 99% de `body.yaw` es aproximadamente −15 a +12 grados; no se debe esperar movimiento fuera de esos límites.
- El mapeo de canales a un avatar concreto queda a cargo del usuario; el modelo no incluye rig ni renderizado.
- No hay datos publicados de benchmarks, latencia ni throughput, por lo que las afirmaciones de tiempo real solo están respaldadas por la medición cualitativa en una RTX 3050.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí existe riesgo de movimientos poco plausibles o incoherentes con el habla en entradas de audio fuera de distribución (ruido, música, voces superpuestas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arklight-cc/sway-1-0.17B
- Repositorio de código (motor, entrenamiento, exportación): https://github.com/arklight-cc/sway-engine
- Licencia de los pesos: LICENSE.md en el repositorio del modelo
- README en japonés: README.ja.md en el repositorio del modelo
- Dataset Seamless Interaction (Meta): https://huggingface.co/datasets/facebook/seamless-interaction
- Dataset otoSpeech-video-full-duplex-21h: https://huggingface.co/datasets/otoearth/otoSpeech-video-full-duplex-21h
- Codificador de audio base: https://huggingface.co/facebook/omniASR-W2V-300M
