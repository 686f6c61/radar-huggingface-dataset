# Dijo-404/madhan-tts

## Resumen
Madhan TTS es un paquete de voz en navegador para el pipeline Kural TTS, construido a partir de un ajuste fino del modelo base Qwen/Qwen3-TTS-12Hz-0.6B-Base. Lo publica el usuario Dijo-404 y contiene el checkpoint ajustado compilado en un bundle web Fusor Q7 (manifest.json, parts/, tokenizer.json) que se ejecuta en la CPU del navegador mediante el runtime qwen3-tts-wasm, no en PyTorch. El propósito es sintetizar voz clonada a partir de un perfil de referencia (grabación y transcripción) preparado por el pipeline Kural 4000.

El modelo base es un TTS de 0,6 mil millones de parámetros con representación de audio a 12 Hz, orientado a síntesis de voz y clonación. El ajuste fino se realizó con 160 actualizaciones de optimizador más 20 actualizaciones de recuperación con conciencia INT4, y el checkpoint resultante se compiló con el perfil de cuantización q7. La relevancia actual radica en su enfoque de despliegue: inferencia de voz en navegador sin GPU, con verificación SHA-256 del perfil de referencia antes de la reproducción.

El repositorio ocupa 1,5 GB e incluye el bundle Q7, el perfil reference.json y muestras de audio. La licencia del modelo base cubre los pesos, pero no concede permiso para redistribuir la grabación de voz personal de referencia.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de texto a voz Qwen3-TTS (12 Hz) ajustado; bundle compilado Fusor Q7 para WebAssembly |
| Parametros totales | 0,6 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q7 (perfil de compilacion Fusor); se mencionan actualizaciones de recuperacion INT4 durante el ajuste |
| Idiomas soportados | no disponibles (el pipeline Kural 4000 se describe como pipeline de entrenamiento en ingles) |
| Licencia | no disponible en los metadatos; la model card indica que la licencia incluida cubre los pesos del modelo base y no autoriza redistribuir la referencia de voz personal |
| Formato de pesos | Bundle Fusor Q7 para navegador (manifest.json, parts/, tokenizer.json); el checkpoint ajustado tambien existe como checkpoint independiente en Dijo-404/madhan-tts-finetuned |

## Arquitectura y entrenamiento
El modelo deriva de Qwen/Qwen3-TTS-12Hz-0.6B-Base en la revision 5d83992436eae1d760afd27aff78a71d676296fc. El ajuste fino del checkpoint Madhan se llevó a cabo con 160 actualizaciones de optimizador y 20 actualizaciones adicionales de recuperación con conciencia INT4, dando lugar al checkpoint con SHA-256 2c5def49e6883fb0e5540bb457fc37c9b8d33b31bafa10fe0ad749b09852b8a3. Este checkpoint se compiló con `qwen3-tts compile` de qwen3-tts-wasm (fusor-ai 33b1c20) usando el perfil q7.

El pipeline Kural 4000 prepara el perfil de voz (reference.json) a partir de una grabación y su transcripción. Para futuros checkpoints, el pipeline independiente en inglés emplea Qwen3-TTS 1.7B Base como profesor, Whisper y Nemotron para el filtrado de contenido, y la misma revisión de Qwen3-TTS 0.6B Base para el ajuste selectivo y la exportación a ONNX. En un piloto CUDA separado con 40 actualizaciones de optimizador, la pérdida de validación pasó de 3,133192 a 2,929692 sobre 12 clips fijos, pero la revisión auditiva consideró insuficiente el parecido y ese checkpoint no se publicó.

## Capacidades
- Síntesis de voz (text-to-speech) en el navegador sobre CPU, sin GPU.
- Clonación de voz condicionada por un perfil de referencia (grabación y transcripción).
- Ejecución mediante WebAssembly con el runtime qwen3-tts-wasm y el bundle Fusor Q7.
- Verificación de integridad del perfil de referencia mediante SHA-256 antes de la reproducción.
- Integración con Kural TTS, que descarga el bundle Q7 y puede obtener la referencia fijada desde el servidor sin token de Hugging Face.
- Generación de texto de chat delegada a OpenRouter de forma separada (no forma parte del modelo).
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso
- Voces personalizadas en aplicaciones web: el bundle Q7 se carga en el navegador y sintetiza voz clonada en la CPU del cliente, evitando enviar texto a un servidor de TTS y reduciendo la latencia de red.
- Asistentes conversacionales en navegador: Kural TTS combina la síntesis local con la generación de texto vía OpenRouter, de modo que el usuario escucha respuestas con una voz concreta sin desplegar infraestructura de inferencia.
- Demos y prototipos de clonación de voz: el repositorio incluye reference.json y muestras (library-demo.mp3, long/medium/short.wav) para evaluar el parecido y el ritmo antes de integrar el modelo.
- Accesibilidad y lectura de contenido: el modelo puede leer textos en la interfaz de una aplicación web directamente en el dispositivo, útil para usuarios con discapacidad visual o para consumo de contenido en entornos sin conexión estable.
- Evaluación de pipelines de ajuste TTS: los checkpoints y las muestras publicadas permiten comparar el efecto de 160 actualizaciones de ajuste más 20 de recuperación INT4 frente al modelo base.
- Integración en flujos de narración bajo demanda: al ejecutarse en el cliente, el modelo es adecuado para generar locuciones cortas en aplicaciones educativas o de lectura sin coste de servidor por petición.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos son de entrenamiento: pérdida de validación de 3,133192 a 2,929692 en el piloto CUDA de 40 actualizaciones sobre 12 clips fijos, con parecido insuficiente según la revisión auditiva.

## Requisitos de hardware
- Inferencia en la CPU del navegador mediante WebAssembly; no requiere GPU.
- El bundle Q7 y el repositorio completo ocupan 1,5 GB, por lo que el almacenamiento en cliente y el tiempo de descarga son relevantes.
- No se especifican requisitos mínimos de RAM ni de CPU; la model card advierte de que los resultados varían según el texto y el hardware.
- Opciones de despliegue: runtime qwen3-tts-wasm con el bundle Fusor Q7 en navegador; el checkpoint ajustado independiente está en Dijo-404/madhan-tts-finetuned y el pipeline Kural 4000 exporta a ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Madhan TTS (este) | 0,6B (base) | no disponible | sin benchmarks publicados | no disponible; la licencia del base cubre pesos, no la referencia de voz | bundle Q7 en navegador y checkpoint ajustado |
| Qwen3-TTS-12Hz-0.6B-Base | 0,6B | no disponible | no disponible en la informacion | licencia Qwen del modelo base | Hugging Face |
| Qwen3-TTS 1.7B Base | 1,7B | no disponible | usado como profesor en Kural 4000 | no disponible en la informacion | Hugging Face |
| fusorlabs/qwen3-tts-12hz-0.6b-base-web | 0,6B | no disponible | no disponible en la informacion | no disponible en la informacion | bundle Q7 base en Hugging Face |

## Limitaciones y advertencias
- El bundle no se puede cargar directamente en PyTorch; requiere el runtime qwen3-tts-wasm fijado.
- Los resultados de voz varían según el texto y el hardware y requieren revisión auditiva de parecido y ritmo.
- La licencia incluida cubre los pesos del modelo, pero no autoriza redistribuir la grabación de voz personal de referencia.
- El repositorio público contiene la grabación y la transcripción de referencia (reference.json), lo que plantea consideraciones de privacidad.
- El piloto CUDA de 40 actualizaciones no alcanzó un parecido suficiente según la revisión auditiva.
- No hay datos de idiomas soportados, sesgos, riesgo de alucinación ni benchmarks publicados.
- El modelo no genera texto de chat por sí mismo: la generación de texto se delega a OpenRouter.
- El proyecto tiene un único like y cero descargas en el momento de la consulta, lo que indica un nivel de madurez y soporte limitado.

## Enlaces
- https://huggingface.co/Dijo-404/madhan-tts
- https://huggingface.co/Dijo-404/madhan-tts-finetuned
- https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- https://huggingface.co/fusorlabs/qwen3-tts-12hz-0.6b-base-web
- https://github.com/TheCoalitionOfPlanets/kural-4000
- https://github.com/Madan94/kural-tts
- https://github.com/fusor-rs/qwen3-tts-wasm
- https://github.com/techytales/Voice_qwenSample/blob/246fa63830fa98612afab26af78944cfcb5c6399/docs/pilot-results.md
- https://huggingface.co/Dijo-404/madhan-tts/resolve/main/samples/library-demo.mp3
- https://huggingface.co/Dijo-404/madhan-tts/resolve/main/samples/library-demo.wav
- https://huggingface.co/Dijo-404/madhan-tts/resolve/main/samples/fine-tuned/long.wav
- https://huggingface.co/Dijo-404/madhan-tts/resolve/main/samples/fine-tuned/medium.wav
- https://huggingface.co/Dijo-404/madhan-tts/resolve/main/samples/fine-tuned/short.wav
