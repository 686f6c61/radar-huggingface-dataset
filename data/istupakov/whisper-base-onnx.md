# istupakov/whisper-base-onnx

## Resumen

Whisper Base ONNX es una exportación a formato ONNX Runtime del modelo de reconocimiento automático del habla (ASR) Whisper Base de OpenAI, publicada por el desarrollador istupakov. El objetivo no es proponer un modelo nuevo, sino ofrecer una versión optimizada para inferencia con ONNX Runtime dentro del ecosistema onnx-asr, de forma que el modelo pueda ejecutarse en CPU, CUDA, TensorRT, WebGPU o MLX sin depender del stack original de PyTorch. El repositorio ocupa aproximadamente 0,5 GB e incluye tanto la variante FP32 por defecto como una exportación pre-cuantizada a INT8.

El modelo hereda las capacidades del Whisper Base original: transcripción de voz en 99 idiomas, detección automática de idioma y soporte de segmentación mediante VAD para grabaciones largas. La arquitectura es la del transformer encoder-decoder de Whisper, con 74 millones de parámetros en su variante base, y una ventana de audio de 30 segundos por invocación. La licencia Apache 2.0 del modelo original se mantiene, lo que facilita su uso comercial y su integración en productos.

Su relevancia actual radica en la portabilidad: al estar exportado a ONNX, el modelo puede desplegarse en entornos donde PyTorch no está disponible o resulta costoso, y combinarse con un VAD (como Silero VAD) para transcribir audio de larga duración con marcas temporales de inicio y fin por segmento. Es una pieza práctica para pipelines de subtitulado, transcripción por lotes y asistentes de voz en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) exportado a ONNX Runtime |
| Parametros totales | 74 millones (variante base de Whisper) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos por invocación; segmentación de audio largo mediante VAD |
| Tipos de cuantizacion | FP32 (por defecto) e INT8 pre-cuantizado |
| Idiomas soportados | 99 idiomas, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP32 e INT8) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper Base: un transformer encoder-decoder con atención multi-cabeza estándar, entrenado originalmente por OpenAI sobre pares audio-texto multilingües y con una ventana fija de 30 segundos de audio. El repositorio no reentrena el modelo; se limita a exportarlo a ONNX Runtime con beam search, incluidos los tokenizer asociados y los IDs de entrada forzados del decodificador, tal como describe la guía de conversión del autor. Por tanto, los datos de entrenamiento, el volumen de tokens y el proceso de alineación o ajuste fino son los del Whisper Base original y no se detallan en esta ficha.

La innovación técnica relevante es la propia exportación: el grafo ONNX permite ejecución con distintos proveedores de ejecución (CPU, CUDA, TensorRT, WebGPU, MLX) y habilita la cuantización INT8 como alternativa pre-empaquetada. Además, la integración con onnx-asr añade la posibilidad de encadenar un modelo VAD (Silero VAD) para segmentar audio largo y devolver marcas temporales de cada segmento, lo que resuelve la limitación de la ventana de 30 segundos sin reentrenar el modelo.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en 99 idiomas.
- Detección automática del idioma de entrada, con opción de forzar un idioma concreto.
- Segmentación de grabaciones largas mediante VAD, con tiempos de inicio y fin por segmento en segundos.
- Ejecución en múltiples backends de ONNX Runtime: CPU, CUDA, TensorRT, WebGPU y MLX, según la variante de exportación.
- Cuantización INT8 para reducir requisitos de memoria y mejorar el rendimiento en CPU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo puramente ASR.
- No incluye capacidades de visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Subtitulado automático de vídeo: el modelo transcribe la pista de audio y, combinado con el VAD, devuelve segmentos con marcas de tiempo que se pueden convertir directamente en ficheros SRT o VTT.
- Transcripción de reuniones y llamadas: con la segmentación por VAD se procesan grabaciones de una hora o más dividiéndolas en fragmentos de voz, evitando el límite de 30 segundos por invocación.
- Atención al cliente por voz: integrado en un pipeline de ASR previo a un LLM, permite transcribir consultas telefónicas en varios idiomas y derivar el texto al sistema de respuesta.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de un archivo multimedia corporativo para habilitar búsqueda por texto sobre el contenido hablado.
- Aplicaciones de accesibilidad: generación de transcripciones en tiempo casi real en dispositivos sin GPU, gracias a la variante INT8 y al backend CPU de ONNX Runtime.
- Despliegue en el navegador o en el edge: la exportación a WebGPU o MLX permite ejecutar la transcripción localmente sin enviar audio a un servidor, útil por motivos de privacidad.
- Prototipado rápido de pipelines ASR: la instalación con `pip install "onnx-asr[cpu,hub]"` y la carga del modelo con `onnx_asr.load_model("whisper-base")` permiten validar un flujo de transcripción en pocas líneas de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 74 millones de parámetros; en FP32 ocupa del orden de 0,3 GB de pesos y en INT8 aproximadamente la mitad, aunque el consumo real depende del backend y del tamaño de lote.
- GPU recomendadas: cualquier GPU con soporte de CUDA para el proveedor CUDA de ONNX Runtime; TensorRT puede aportar aceleración adicional en GPUs NVIDIA modernas. En GPUs Apple, la variante MLX.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 2 GB de memoria libre, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: onnx-asr (con backends CPU, CUDA, TensorRT, WebGPU y MLX), ONNX Runtime directamente y llama.cpp no aplica por no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Whisper Base ONNX (este modelo) | 74 M | 30 s por invocación, VAD para audio largo | 99 | Apache 2.0 | ONNX (FP32/INT8) |
| openai/whisper-base | 74 M | 30 s por invocación | 99 | Apache 2.0 | PyTorch (safetensors/bin) |
| openai/whisper-small | 244 M | 30 s por invocación | 99 | Apache 2.0 | PyTorch |
| openai/whisper-tiny | 39 M | 30 s por invocación | 99 | Apache 2.0 | PyTorch |

La diferencia principal frente a las variantes originales de OpenAI es el formato y el runtime: este repositorio ofrece el mismo modelo en ONNX con cuantización INT8 pre-empaquetada y segmentación VAD integrada vía onnx-asr. Frente a whisper-small o whisper-tiny, la elección depende del compromiso entre precisión y coste computacional; whisper-base ocupa un punto intermedio en la familia.

## Limitaciones y advertencias

- Al ser una exportación de Whisper Base, hereda sus sesgos y errores de transcripción, especialmente en acentos poco representados, audio con ruido de fondo y solapamiento de hablantes.
- Riesgo de alucinación en pasajes de silencio o música: Whisper puede generar texto inventado cuando no hay habla clara; el uso de VAD mitiga parcialmente este problema.
- La ventana de 30 segundos por invocación obliga a segmentar audio largo; sin VAD, las grabaciones extensas no se procesan correctamente.
- El rendimiento varía notablemente entre idiomas; los 99 idiomas declarados no implican la misma calidad en todos ellos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base original y citar adecuadamente a OpenAI y al autor de la exportación.
- No es un modelo de lenguaje: no admite instrucciones en texto, tool calling ni razonamiento; su único cometido es la transcripción.
- La disponibilidad de backends acelerados (CUDA, TensorRT, WebGPU, MLX) depende de la variante de exportación concreta y del entorno de ejecución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/istupakov/whisper-base-onnx
- Modelo base original: https://huggingface.co/openai/whisper-base
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de onnx-asr: https://istupakov.github.io/onnx-asr/
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de conversión a ONNX: https://istupakov.github.io/onnx-asr/conversion/#openai-whisper-with-onnxruntime-export
