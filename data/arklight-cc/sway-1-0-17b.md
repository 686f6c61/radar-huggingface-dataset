# arklight-cc/sway-1-0.17B

## Resumen

sway-1-0.17B es un modelo de conversion de audio en movimiento facial y corporal para avatares, desarrollado por arklight-cc. Su entrada es audio de una conversacion de dos voces (la del avatar y la del interlocutor) y su salida son canales numericos con nombre (cabeza, cuerpo, mirada, parpadeo, cejas, sonrisa y boca) a 37,5 fotogramas por segundo. No es un mapeo determinista de sonido a pose: muestrea una de entre varias trayectorias plausibles de movimiento.

El modelo combina un motor de unos 5,6 M de parametros almacenado en `engine.bin` (float32 plano con su descriptor `engine.json`) y un codificador de audio de unos 164 M de parametros en formato GGUF (`omni/omni12_f16.gguf`), que son las 12 primeras capas del codificador W2V de Meta `facebook/omniASR-W2V-300M` convertidas a GGUF en f16. En total, unos 0,17 B de parametros. El repositorio ocupa 0,4 GB.

La relevancia actual reside en su enfoque de tiempo real y streaming: el entrenamiento aplica un enmascaramiento de la voz del interlocutor (`OMASK`, con 0,3 s de adelanto) que reproduce exactamente la informacion disponible en una llamada en directo, de modo que el modelo no "ve" el futuro de la otra voz durante la inferencia. El motor se distribuye como ejecutable Rust sin dependencias de crates y funciona sobre ggml/Vulkan, con mediciones realizadas en una RTX 3050 de 6 GB. Es un modelo muy nicho y poco adoptado (89 descargas, 1 like en el momento de la consulta), orientado a desarrolladores de avatares y agentes conversacionales con animacion procedural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixta: prior de tokens de movimiento (GRU de 2 capas, hidden 384), tokenizador residual VQ (dos grupos: cabeza/cuerpo K=256 y cara K=128), modelo de parpadeo (GRU de riesgo + GRU generador de forma), cabeza de boca (features de audio a 8 canales cada 20 ms), clasificadores lineales de emocion (7 clases) y sonrisa; codificador de audio W2V de Meta truncado a 12 capas |
| Parametros totales | 164.280.832 (unos 0,17 B): ~5,6 M en `engine.bin` + ~164 M en el codificador de audio GGUF |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible; el codificador de audio opera en streaming con bloques de 0,4 s, 4 s de audio pasado y 0,5 s de futuro |
| Tipos de cuantizacion | GGUF f16 para el codificador de audio (matrices y convoluciones en f16; normas, sesgos y primera convolucion en f32); `engine.bin` en float32 plano |
| Idiomas soportados | en, ja |
| Licencia | sway-1-weights (licencia propia, categoria "other"; uso, modificacion y redistribucion libres con tres condiciones detalladas en LICENSE.md). El GGUF del codificador de audio es Apache-2.0 (encoder de Meta, convertido, no entrenado en este repo). El codigo en https://github.com/arklight-cc/sway-engine es AGPL-3.0-or-later |
| Formato de pesos | GGUF (`omni/omni12_f16.gguf`) y binario plano float32 (`engine.bin` + `engine.json`) |

## Arquitectura y entrenamiento

El sistema se divide en dos piezas. El codificador de audio (`omni12_f16.gguf`) procesa el audio en streaming en bloques de 0,4 s con 4 s de contexto pasado y 0,5 s de futuro, y entrega caracteristicas que alimentan a la cabeza de boca y a los clasificadores de emocion y sonrisa. Sobre esas caracteristicas y los eventos de actividad de voz, el motor (`engine.bin`) genera los canales de movimiento: un prior GRU de 2 capas con hidden 384 elige tokens de movimiento aproximadamente cada 0,96 s; un tokenizador VQ residual con dos grupos (cabeza/cuerpo con K=256 y cara con K=128) decodifica esos tokens en poses; un modelo de parpadeo basado en GRU de riesgo decide cuando parpadear y un GRU pequeno genera una forma de parpadeo nueva cada vez (no almacena parpadeos grabados); y la cabeza de boca produce 8 canales cada 20 ms directamente desde las caracteristicas de audio. Dos modelos lineales pequenos mapean voz a emocion (7 clases) y a nivel de sonrisa.

El entrenamiento del movimiento usó el dataset Seamless Interaction de Meta (conversaciones de dos personas, splits train y train2, 528 streams, con datos FAU de cara, rotacion de cabeza, mirada y cuerpo SMPL-H), con seleccion de modelo sobre el split de validacion y sin usar el split de test. Ademas se usaron los datasets `facebook/seamless-interaction` y `otoearth/otoSpeech-video-full-duplex-21h`. La innovacion tecnica clave es el enmascaramiento en tiempo real (`OMASK`, lead de 0,3 s): durante el entrenamiento la voz del interlocutor se enmascara a lo que ya seria conocido en ese instante de una llamada en vivo, de modo que el regimen de entrenamiento coincide con el de inferencia. El clasificador de emocion usado para escalar la amplitud de movimiento se entreno con CREMA-D, JVNV y habla cotidiana de otoSpeech (como "neutral"), y los ratios de escalado de cabeza y cuerpo se midieron en BEAT.

## Capacidades

- Generacion de movimiento de cabeza (yaw, pitch, roll, con rango aproximado de ±25 grados) y de cuerpo a partir de audio de voz.
- Generacion de mirada (gaze.x, gaze.y en rango -1 a 1, aproximadamente ±0,52), parpadeo (canal `eyesClosed` de 0 a 1) y microexpresiones de ojos (`eyeSmile`, hasta 0,6).
- Animacion de boca: `mouth` (apertura 0 a 1) y `mouthForm` (-1 a 1, positivo sonrisa, negativo comisuras hacia abajo).
- Cejas independientes izquierda y derecha con tres subcanales: `y`, `angle` y `form`.
- Deteccion de emocion de voz en 7 clases y estimacion de nivel de sonrisa, usadas para modular la amplitud de movimiento.
- Procesamiento en streaming con entrada por lineas JSON (eventos `audio`, `vad`, `tag`, `cut`, `tick`, `reset`, `stop`) y salida de fotogramas a 37,5 fps con 0,3 s de adelanto por defecto.
- Soporte de etiquetas de emocion externas por turno (`tag`, con peso `w`) para forzar la emocion de la siguiente frase del avatar.
- Ajuste de la tasa de parpadeo mediante `--blink-rate` (por defecto 0,35; 1 equivale a la tasa de entrenamiento).
- Generacion estocastica: el modelo muestrea entre multiples movimientos plausibles, no produce una pose fija por audio.
- No incluye detector de actividad de voz; el llamador debe enviar los eventos `vad`.
- No incluye reconocimiento de voz ni generacion de audio: solo produce los canales de movimiento.

## Casos de uso

- Avatares en llamadas en tiempo real: el modelo esta disenado para conversaciones de dos voces y maneja el audio del interlocutor con el mismo enmascaramiento temporal que en entrenamiento, por lo que se puede integrar en un pipeline de videollamada donde el motor recibe ambos flujos a 16 kHz y emite fotogramas a 37,5 fps con 0,3 s de adelanto.
- Agentes conversacionales con cara animada: la salida en canales numericos con nombre (`head.*`, `gaze.*`, `mouth`, `brows.*`) se mapea directamente a blendshapes o huesos de un rig en Unity, Unreal o un visor web, sin necesidad de un modelo generativo de imagen por fotograma.
- Dobles digitales y presentadores virtuales: el modelo puede animar la cabeza, el cuerpo y los ojos de un presentador a partir de la voz sintetizada, con parpadeo procedimental generado por GRU de riesgo en lugar de parpadeos grabados, lo que evita repeticiones visibles.
- Personajes no jugables en videojuegos: la latencia de 0,3 s de adelanto y la ejecucion en una GPU consumer de 6 GB permiten animar dialogos de NPC con un coste de computo muy bajo comparado con pipelines de captura facial o modelos de video generativo.
- Telepresencia y voz a avatar para accesibilidad: personas que solo pueden aportar voz pueden obtener una representacion animada con mirada, cejas y sonrisa, con soporte de etiquetas de emocion externas para enfatizar el tono de una frase.
- Investigacion en animacion procedural audiovisual: el modelo sirve como referencia reproducible de un sistema de speech-to-motion con VQ residual, GRU de riesgo para parpadeo y enmascaramiento causal del interlocutor; los datasets de entrenamiento y los scripts de conversion estan documentados en el repositorio de codigo.
- Locucion y doblaje automatizado en japones e ingles: el modelo declara soporte para en y ja y usa un codificador de audio multilingue (Omnilingual W2V truncado), por lo que puede animar locuciones en ambos idiomas con la misma arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (ni MMLU, ni HumanEval, ni GSM8K, ni metricas especificas de animacion como error de pose o FID) y solo aporta mediciones de hardware: inferencia en tiempo real sobre una RTX 3050 de 6 GB a traves del dispositivo `Vulkan0` de ggml. No se indican cifras de latencia o throughput concretas mas alla del adelanto de 0,3 s y los 37,5 fps de salida.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 0,4 GB y el codificador de audio GGUF pesa unos 329 MB, por lo que el peso en memoria es inferior a 1 GB.
- GPU recomendadas: el autor midio el tiempo real en una RTX 3050 de 6 GB mediante Vulkan0 de ggml. No hay datos publicados para A100, H100 ni RTX 4090.
- GPU consumer: cabe con holgura en cualquier GPU con 6 GB o menos de VRAM; la RTX 3050 de 6 GB es el caso validado.
- Opciones de despliegue: el motor propio `sway_engine` (Rust, sin crates, compilado desde `rust/sway_engine` del repo de codigo) sobre ggml; requiere copiar `omni_lib.dll`, las DLL de ggml y `ts/assets/frontend.json` junto al ejecutable. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: salida de fotogramas a 37,5 fps con un adelanto (`lead`) de 0,3 s por defecto respecto al audio mas reciente; no se publican cifras de throughput ni de latencia por bloque.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la informacion proporcionada. El sistema no es un modelo de lenguaje ni un modelo generativo de video, sino un motor de speech-to-motion con canales de animacion facetada y corporal, una categoria en la que la busqueda no aporta alternativas con las que comparar parametros, contexto, licencia y disponibilidad. Los unicos componentes identificables son el codificador de audio de origen, `facebook/omniASR-W2V-300M` de Meta (del que este repo incluye las 12 primeras capas en GGUF f16 bajo Apache-2.0), y los datasets de entrenamiento `facebook/seamless-interaction` y `otoearth/otoSpeech-video-full-duplex-21h`.

| Aspecto | sway-1-0.17B | Alternativas comparables |
|---|---|---|
| Parametros | ~0,17 B (~5,6 M de motor + ~164 M de encoder) | no disponible |
| Contexto / ventana | Streaming: bloques de 0,4 s, 4 s de pasado, 0,5 s de futuro | no disponible |
| Salida | Canales numericos a 37,5 fps (cabeza, cuerpo, mirada, parpadeo, cejas, sonrisa, boca) | no disponible |
| Licencia | sway-1-weights (pesos), Apache-2.0 (encoder GGUF), AGPL-3.0-or-later (codigo) | no disponible |
| Disponibilidad | Hugging Face, 89 descargas, 1 like; codigo en GitHub | no disponible |

## Limitaciones y advertencias

- Modelo muy poco adoptado: 89 descargas y 1 like en el momento de la consulta, sin ecosistema de terceros ni resultados de benchmarks publicados; la evaluacion debe hacerse por cuenta propia.
- Solo dos idiomas declarados (en y ja); no hay informacion sobre el comportamiento con otras lenguas ni con acentos o ruido de fondo.
- Requiere un detector de actividad de voz externo: el motor no lo incluye y depende de eventos `vad` enviados por el llamador para cada voz.
- Requiere reconstruir el motor `sway_engine` desde el repositorio de codigo Rust, copiar DLLs de ggml y `omni_lib.dll` y disponer de `ts/assets/frontend.json`; no hay paquete listo para usar ni integracion con frameworks de despliegue estandar.
- Salida estocastica: al muestrear entre movimientos plausibles, no hay garantia de repetibilidad; el control fino del resultado puede requerir fijar semilla (`--seed`).
- La tasa de parpadeo por defecto (0,35) es menor que la de entrenamiento (1,0); usar los valores por defecto cambia el comportamiento respecto al entrenamiento.
- Los rangos de salida estan acotados de forma empirica (cabeza alrededor de ±25 grados, `eyeSmile` hasta 0,6, `brows.form` de -1 a 0, `body.yaw` con rango del 99 % de aproximadamente -15 a +12 grados): el rig debe tolerar y recortar esos limites.
- Restricciones de licencia: los pesos usan la licencia propia sway-1-weights con tres condiciones descritas en LICENSE.md, que deben revisarse antes de uso comercial; el codigo del motor es AGPL-3.0-or-later, con las obligaciones de copyleft que ello implica; el encoder GGUF es Apache-2.0 y conserva su NOTICE.
- El entrenamiento solo uso los splits train y train2 del dataset de Meta (528 streams) y el split de test nunca se uso, pero no se publican metricas de generalizacion ni de evaluacion subjetiva.
- El mapeo de los canales numericos a un avatar concreto no esta resuelto por el modelo: cada canal debe conectarse manualmente a blendshapes o huesos del rig.
- Riesgo de alucinacion en el sentido de generar movimiento no correlacionado con el audio: al ser un modelo generativo con VQ residual, puede producir gestos plausibles pero no fieles al contenido de la voz; no se documentan tasas de fallo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arklight-cc/sway-1-0.17B
- Model card en japones (referenciada en el README): README.ja.md dentro del repositorio del modelo
- Codigo (motor, entrenamiento, exportacion): https://github.com/arklight-cc/sway-engine
- Licencia de pesos: LICENSE.md dentro del repositorio del modelo
- Licencia del encoder GGUF: omni/LICENSE-Apache-2.0.txt y omni/NOTICE.txt dentro del repositorio del modelo
- Dataset de entrenamiento: https://huggingface.co/datasets/facebook/seamless-interaction
- Dataset de entrenamiento: https://huggingface.co/datasets/otoearth/otoSpeech-video-full-duplex-21h
- Codificador de audio de origen (Meta Omnilingual ASR W2V): facebook/omniASR-W2V-300M (no se proporciona URL directa en la informacion disponible)
- Scripts de conversion citados: scripts/omni_convert.py y scripts/omni_to_gguf.py en el repositorio de codigo
