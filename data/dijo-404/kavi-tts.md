# Dijo-404/kavi-tts

## Resumen
Kavi TTS es un paquete de voz para navegador que combina un checkpoint afinado de Qwen3-TTS-12Hz-0.6B-Base con un perfil de referencia de voz (grabacion y transcripcion) y lo compila a un bundle WebAssembly en cuantizacion Q7 mediante la libreria fusor-ai. Lo publica el usuario Dijo-404 y esta disenado para la libreria Kural TTS, que sintetiza voz en el CPU del navegador a partir de ese perfil.

El modelo resuelve la clonacion de voz ligera y desplegable en cliente: no requiere GPU ni backend de inferencia en servidor, ya que el bundle (`manifest.json`, `parts/`, `tokenizer.json`) se carga directamente en el navegador. El texto de chat se genera por separado (por ejemplo con OpenRouter) y Kural TTS solo se encarga de la sintesis de voz.

Es relevante ahora porque demuestra un flujo completo de fine-tuning selectivo, exportacion a ONNX y compilacion a WebAssembly con pesos Q7 para un modelo TTS de 0,6B parametros y 12 Hz de tasa de frames, con verificacion de integridad SHA-256 del perfil de voz antes de la reproduccion. El repositorio ocupa 1,5 GB y tiene 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de texto a voz basado en Qwen3-TTS-12Hz-0.6B-Base (arquitectura interna no detallada) |
| Parametros totales | 0,6B (segun el identificador del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q7 (unica cuantizacion publicada en este bundle) |
| Idiomas soportados | no disponible (la pipeline Kural 4000 se describe como de entrenamiento en ingles) |
| Licencia | no disponible en metadatos; la model card indica que se incluye la licencia del modelo base Qwen y que no concede permiso para redistribuir la referencia de voz personal |
| Formato de pesos | Bundle Fusor Q7 para WebAssembly (`manifest.json`, `parts/`, `tokenizer.json`); checkpoint afinado tambien exportado a ONNX en el pipeline |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen3-TTS-12Hz-0.6B-Base` en la revision `5d83992436eae1d760afd27aff78a71d676296fc`. Sobre esa base se realizo un fine-tuning selectivo y se exporto a ONNX dentro del pipeline Kural 4000, que usa Qwen3-TTS 1.7B Base como profesor, Whisper y Nemotron para el filtrado de contenido, y la misma revision de 0.6B Base para el ajuste. El checkpoint afinado resultante (`c66d7c43479e09a8af47c64336128dcb71f73a134c998119677e13b129385fe9`) se compilo con `qwen3-tts compile` de qwen3-tts-wasm (fusor-ai `33b1c20`) usando el perfil `q7`.

En el piloto CUDA de Madhan se realizaron 40 actualizaciones de optimizador sobre Qwen3-TTS 0.6B Base, con una perdida de validacion que paso de 3,133192 a 2,929692 en 12 clips fijos; la revision auditiva concluyo que la semejanza era insuficiente y el checkpoint quedo en almacenamiento local. La sintesis se condiciona con un perfil de referencia (`reference.json`) que contiene grabacion y transcripcion, con SHA-256 `f5153086de4ac831bf6821c32841f1737a382a1b36aa520d8b826869498f747d`. No se detallan innovaciones como decodificacion especulativa ni atencion lineal.

## Capacidades
- Sintesis de voz (text-to-speech) condicionada por un perfil de referencia de voz y transcripcion.
- Clonacion de voz ligera a partir de una grabacion de referencia.
- Ejecucion en el CPU del navegador mediante WebAssembly, sin GPU.
- Carga de pesos Q7 empaquetados en un bundle Fusor con verificacion SHA-256 del perfil.
- Integracion con Kural TTS, que descarga el bundle desde la carpeta `q7/` del repositorio afinado.
- Generacion de texto de chat delegada a un servicio externo (por ejemplo OpenRouter); el modelo no genera texto.
- No se documentan tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso
- Asistente conversacional en navegador: Kural TTS carga el bundle Q7 en el cliente y sintetiza las respuestas generadas por un LLM externo, evitando coste de GPU en servidor.
- Demo publica de voz personalizada: el repositorio incluye `samples/library-demo.mp3` y `.wav` para evaluar la voz Kavi antes de integrarla.
- Prototipado de interfaces de voz sin backend: el bundle WebAssembly permite probar la sintesis en una pagina web estatica con el runtime qwen3-tts-wasm fijado.
- Evaluacion de calidad de clonacion: el perfil `reference.json` y los samples permiten comparar la voz sintetizada con la referencia y decidir si cumple el requisito de semejanza.
- Pipeline de formacion de voces: el flujo Kural 4000 (profesor 1.7B, filtrado con Whisper y Nemotron, ajuste selectivo de 0.6B y exportacion ONNX) sirve de plantilla para crear nuevos checkpoints de voz.
- Verificacion de integridad en produccion: Kural TTS comprueba el SHA-256 del perfil fijado antes de la reproduccion, lo que permite auditar que la voz servida es la esperada.
- Experiencias offline en cliente: al ejecutarse en CPU del navegador, puede funcionar en entornos con conectividad limitada una vez descargado el bundle.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es la perdida de validacion del piloto CUDA (de 3,133192 a 2,929692 en 12 clips fijos), que no constituye un benchmark estandar.

## Requisitos de hardware
- Inferencia en CPU del navegador mediante WebAssembly; no requiere GPU.
- Tamano del repositorio: 1,5 GB, que incluye el bundle Q7, el perfil de referencia y los samples.
- No se especifican GPU recomendadas porque el despliegue previsto es en cliente.
- Opciones de despliegue: runtime qwen3-tts-wasm fijado y la libreria Kural TTS; el bundle no se puede cargar directamente en PyTorch.
- Latencia y throughput: no disponibles; la model card indica que los resultados varian segun el texto y el hardware.
- Para el reentrenamiento o exportacion se menciona un piloto CUDA, pero sin requisitos de VRAM detallados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kavi TTS (este) | 0,6B | no disponible | Q7, bundle WebAssembly Fusor | no disponible (licencia Qwen base incluida) | Hugging Face, 0 descargas, 1 like |
| Qwen3-TTS-12Hz-0.6B-Base | 0,6B | no disponible | safetensors (base) | licencia Qwen | Hugging Face (modelo base) |
| Qwen3-TTS-12Hz-0.6B-Base Web (fusorlabs) | 0,6B | no disponible | Q7, bundle WebAssembly | no disponible | Hugging Face (release base Q7) |
| Qwen3-TTS 1.7B Base | 1,7B | no disponible | no disponible | licencia Qwen | usado como profesor en Kural 4000 |

## Limitaciones y advertencias
- La revision auditiva del piloto CUDA considero insuficiente la semejanza de la voz clonada; la calidad de la clonacion no esta garantizada.
- Los resultados de la voz Q7 en navegador varian segun el texto y el hardware y requieren revision auditiva de semejanza y ritmo.
- El bundle no se puede cargar directamente en PyTorch; solo funciona con el runtime qwen3-tts-wasm fijado.
- La licencia del modelo base Qwen cubre los pesos, pero no concede permiso para redistribuir la referencia de voz personal.
- El archivo `reference.json` publico contiene la grabacion y transcripcion de referencia, con implicaciones de privacidad.
- No hay informacion sobre idiomas soportados ni sobre sesgos; el pipeline de entrenamiento se describe en ingles.
- Riesgo de alucinacion no aplicable a la sintesis, pero el texto de chat lo genera un LLM externo y sus errores se transmiten a la voz.
- Uso comercial: la licencia no esta disponible en los metadatos y debe consultarse la del modelo base antes de produccion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Dijo-404/kavi-tts
- Checkpoint afinado: https://huggingface.co/Dijo-404/kavi-tts-finetuned
- Release base Q7 de Fusor: https://huggingface.co/fusorlabs/qwen3-tts-12hz-0.6b-base-web/tree/5b70db4fa8c56549063892c301a2d8131e7b5d07
- Repositorio qwen3-tts-wasm: https://github.com/fusor-rs/qwen3-tts-wasm/tree/815d5bebf53ab83b4c4ee75b7461bbd14cb38f5d
- Kural TTS: https://github.com/Madan94/kural-tts
- Pipeline Kural 4000: https://github.com/TheCoalitionOfPlanets/kural-4000
- Piloto CUDA de Madhan: https://github.com/techytales/Voice_qwenSample/blob/246fa63830fa98612afab26af78944cfcb5c6399/docs/pilot-results.md#corrected-pilot
- Sample de audio (MP3): https://huggingface.co/Dijo-404/kavi-tts/resolve/main/samples/library-demo.mp3
- Sample de audio (WAV): https://huggingface.co/Dijo-404/kavi-tts/resolve/main/samples/library-demo.wav
- Perfil de referencia: https://huggingface.co/Dijo-404/kavi-tts/blob/a97470c29a9e45206cd9331bb09b0f7fc304b840/reference.json
- Muestra de voz entrenada: https://huggingface.co/Dijo-404/kavi-tts-finetuned/resolve/dda5a33e03a78f688afbc2b3ebea875be5f10582/samples/medium.wav
