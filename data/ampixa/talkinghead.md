# ampixa/talkinghead

## Resumen

ampixa-talkinghead es un modelo de generacion de video talking-head a partir de una unica fotografia y un clip de audio, es decir, un sistema de lip-sync audio-driven con pipeline image-to-video. Lo desarrolla Ampixa y se distribuye bajo licencia Apache-2.0. El modelo resuelve el problema de animar un rostro estatico de forma sincronizada con una locucion, generando video en tiempo real en hardware de consumo: Apple silicon (Core ML) y GPUs NVIDIA (TensorRT), con un peso de descarga de apenas 168-169 MB por plataforma.

La propuesta diferencial es la eficiencia: alcanza 25-27 fps en un Apple M4 Pro (36,5 ms/frame), 25 fps en un M3 Pro (39,9 ms/frame) y 25 fps en una RTX 3050 Ti de portatil con TensorRT (40,0-40,5 ms/frame), con un pico de memoria de aproximadamente 1,7 GB durante la inferencia. Ademas ofrece una ruta web completa en el navegador mediante ONNX Runtime Web y WebGPU, aunque en ese caso no es en tiempo real (unos 245 ms/frame en M4 Pro).

El modelo esta construido y evaluado especificamente para nepalí e ingles, y deriva de Ditto (Apache-2.0) y de LivePortrait / S2G-MDDiffusion (MIT). No es un modelo de lenguaje: es un generador de video condicionado por audio, por lo que sus capacidades se centran en la sintesis facial y el lip-sync, no en texto, razonamiento o codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de redes neuronales para talking-head: modelos de setup facial, audio y movimiento, mas un renderizador (Core ML / ONNX-TensorRT / PyTorch); derivado de Ditto y LivePortrait / S2G-MDDiffusion |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo audio-driven, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos Core ML, ONNX y PyTorch; no se documentan niveles de cuantizacion) |
| Idiomas soportados | nepalí (ne) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML, ONNX, PyTorch; pesos por plataforma (common/, coreml/, onnx/, realtime/, full/, web/) |
| Tamano del repo | 0,6 GB |
| Descarga por maquina | 169 MB (Apple silicon), 168 MB (NVIDIA) |
| Memoria pico | ~1,7 GB durante `speak()` |
| Pipeline | image-to-video |

## Arquitectura y entrenamiento

El sistema se organiza en varias etapas: un modulo de setup facial (crop del rostro, con MediaPipe, Apache-2.0), modelos de audio y de movimiento, y un renderizador final. Se ofrecen dos variantes de renderizado: una en tiempo real (Core ML para Apple silicon, ONNX con motores TensorRT construidos en el primer uso para NVIDIA, y un fallback en PyTorch) y una de calidad completa en PyTorch para uso offline o en CPU. La version web empaqueta todas las redes como ONNX para onnxruntime-web con WebGPU.

El modelo deriva de Ditto (antgroup/ditto-talkinghead, Apache-2.0) y de LivePortrait / S2G-MDDiffusion (MIT), segun el fichero NOTICE del repositorio de codigo. No se detalla en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en un modelo de sintesis de video). La innovacion tecnica destacable es la optimizacion para tiempo real en hardware de consumo, con un render loop de 36,5 ms/frame en M4 Pro y de 40 ms/frame en una RTX 3050 Ti, y una comprobacion de precision integrada que, en macOS 14, descarta el Neural Engine y usa la GPU porque la salida del Neural Engine es incorrecta en esa version del sistema.

## Capacidades

- Generacion de video talking-head a partir de una unica foto y un clip de audio (lip-sync audio-driven).
- Inferencia en tiempo real en Apple silicon (macOS 14 o posterior; M4 Pro, M3 Pro) mediante Core ML.
- Inferencia en tiempo real en GPUs NVIDIA mediante TensorRT (motores compilados en el primer uso).
- Ejecucion en navegador con WebGPU, WebCodecs y JSPI (Chrome o Edge recientes), procesando todo en la GPU del visitante sin subir datos.
- Fallback en PyTorch para CPU y renderizado de calidad completa offline.
- Soporte de dos idiomas: nepalí e ingles.
- API Python sencilla: `Avatar("photo.jpg").speak("speech.wav", "out.mp4")`.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de texto, codigo o matematicas.

## Casos de uso

- Creacion de contenido para redes sociales: a partir de un retrato y una locucion grabada se genera un video con lip-sync en tiempo real en un portatil con Apple silicon, lo que permite iterar rapidamente sin infraestructura de GPU dedicada.
- Doblaje y localizacion de video: dado un rostro del presentador y una pista de audio en ingles o nepalí, se produce una version sincronizada, util para adaptar contenido entre esos dos idiomas.
- Avatares conversacionales en tiempo real: combinado con un TTS como sanoTTS (usado en las demos), el modelo puede animar un avatar en una aplicacion interactiva, gracias a los 25-27 fps y al pico de ~1,7 GB de memoria.
- Demostraciones en navegador sin subida de datos: el pipeline web (WebGPU) procesa todo en la GPU del visitante, adecuado para aplicaciones de privacidad donde la foto y el audio no deben salir del dispositivo.
- Animacion de material artistico: las demos incluyen pinturas de dominio publico animadas con voces, lo que sirve para museos, editoriales o contenido educativo, aunque el modelo rinde peor con pinturas estilizadas y barbas densas.
- Generacion offline por lotes: la variante de calidad completa en PyTorch permite renderizar clips en CPU o GPU sin requisitos de tiempo real para produccion de video pregrabado.
- Prototipado rapido de producto: la instalacion via pip y el paquete ligero (168-169 MB) facilitan integrar la funcionalidad de talking-head en una aplicacion existente con pocas lineas de codigo.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Render loop, Apple M4 Pro (Core ML) | 36,5 ms/frame (≈27 fps) |
| Render loop, Apple M3 Pro (Core ML) | 39,9 ms/frame (25 fps) |
| Render loop, RTX 3050 Ti portatil (TensorRT) | 40,0-40,5 ms/frame (25 fps; solo redes 25,7 ms) |
| Navegador, M4 Pro (WebGPU) | ~245 ms/frame (un clip de 10 s tarda ~1 min) |
| Lip sync (build de calidad completa) | SyncNet LSE-C 5,23 frente a 5,31 de Ditto (15 casos nepalí + ingles) |
| Lip sync (renderizador en tiempo real) | 0,51 por debajo de Ditto en una prueba de 7 casos |
| Lip sync en navegador | LSE-C 5,66 vs 5,44 y 4,54 vs 4,63 en las mismas entradas que el paquete Python |

## Requisitos de hardware

- VRAM/memoria: pico de ~1,7 GB durante `speak()`; descarga de 168-169 MB por plataforma.
- Apple silicon: macOS 14 o posterior; medido en M4 Pro (36,5 ms/frame) y M3 Pro (39,9 ms/frame) con Core ML. En macOS 14 el decodificador usa la GPU en lugar del Neural Engine por un problema de precision.
- NVIDIA: medido en RTX 3050 Ti de portatil con TensorRT (40 ms/frame). Los motores TensorRT se construyen en el primer uso.
- Cabe en GPU de consumo: si, tanto en Apple silicon como en una RTX 3050 Ti de portatil.
- Opciones de despliegue: paquete Python (`pip install`), Core ML, ONNX Runtime con TensorRT, PyTorch (fallback y calidad completa) y onnxruntime-web con WebGPU en navegador.
- Navegador: requiere Chrome o Edge recientes con WebGPU, WebCodecs y JSPI; no es tiempo real (~245 ms/frame en M4 Pro).
- Throughput: 25-27 fps en las plataformas nativas medidas; ~4 fps en navegador con M4 Pro.

## Comparativa con modelos similares

| Modelo | Enfoque | Tiempo real | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ampixa-talkinghead | Talking-head audio-driven, Core ML / TensorRT / WebGPU | Si (25-27 fps nativo) | nepalí, ingles | Apache-2.0 | Hugging Face, pip, demo web |
| Ditto (antgroup/ditto-talkinghead) | Talking-head audio-driven | no disponible en la informacion | no disponible | Apache-2.0 | GitHub |
| LivePortrait | Animacion facial por retargeting | no disponible en la informacion | no disponible | MIT | Repositorio publico |

La comparacion cuantitativa disponible se limita al lip-sync frente a Ditto: el build de calidad completa obtuvo SyncNet LSE-C 5,23 frente a 5,31 de Ditto en 15 casos, y el renderizador en tiempo real quedo 0,51 por debajo de Ditto en una prueba de 7 casos. No se dispone de datos de benchmarks frente a LivePortrait ni a otros sistemas de talking-head en la informacion proporcionada.

## Limitaciones y advertencias

- Funciona mejor con una foto frontal y la boca cerrada; los dientes visibles impiden que la boca se cierre correctamente al hablar.
- Rendimiento debil con pinturas estilizadas de barbas densas o pinceladas marcadas, con rostros muy pequenos en planos de cuerpo entero y con perfiles.
- El lip-sync no iguala a Ditto: el renderizador en tiempo real queda 0,51 por debajo en la prueba de 7 casos, por lo que hay una concesion de calidad frente al build completo.
- En navegador no es tiempo real (~245 ms/frame en M4 Pro) y exige navegadores muy recientes con WebGPU, WebCodecs y JSPI.
- En macOS 14 el Neural Engine produce salidas incorrectas y se descarta en favor de la GPU.
- Solo se ha construido y evaluado para nepalí e ingles; no hay evidencia de soporte para otros idiomas.
- Riesgo de uso indebido: el autor prohibe explicitamente su uso para suplantar a personas reales o hacerles decir cosas que no dijeron.
- Licencia Apache-2.0 permite uso comercial, pero se deben respetar los avisos de Ditto (Apache-2.0), LivePortrait / S2G-MDDiffusion (MIT) y MediaPipe (Apache-2.0) recogidos en el NOTICE.
- No se documentan sesgos especificos ni tasas de alucinacion (no aplica en el sentido de generacion de texto), pero al ser un modelo generativo de video puede producir artefactos faciales en entradas fuera de distribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ampixa/talkinghead
- Codigo en GitHub: https://github.com/Ampixa/talkinghead
- Demo en navegador: https://ampixa.com/talkinghead
- Demo de video: https://huggingface.co/ampixa/talkinghead/resolve/main/demo/hero.mp4
- TTS usado en las demos: https://huggingface.co/ampixa/sanoTTS
- Dataset de audio de las demos (FLEURS): https://huggingface.co/datasets/google/fleurs
- Ditto (modelo base): https://github.com/antgroup/ditto-talkinghead
