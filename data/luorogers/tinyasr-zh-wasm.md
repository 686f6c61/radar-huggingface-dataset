# LuoRogers/tinyasr-zh-wasm

## Resumen

`tinyasr-zh-wasm` es un repositorio espejo (mirror) no oficial de los activos de reconocimiento automático del habla (ASR) para chino de [dkaraush/tinyasr](https://github.com/dkaraush/tinyasr), un proyecto de código abierto asociado a Telegram. El repo empaqueta dos ficheros: un modelo Zipformer cuantizado en INT4 en formato `tzf.gz` (35,52 MiB) y un modelo Silero VAD en ONNX comprimido (1,85 MiB), pensados para su descarga automática desde [BiliSponsorCut](https://github.com/LuoRogers/BiliSponsorCut).

El interés práctico del repositorio es que ofrece un conjunto listo para usar de ASR de bajo coste computacional, con cuantización INT4 y despliegue orientado a WebAssembly, lo que permite ejecución en navegador o en entornos con recursos limitados. El pipeline combina detección de actividad de voz (Silero VAD) y transcripción con una arquitectura Zipformer.

No se trata de un modelo original: el autor del repositorio (LuoRogers) redistribuye activos upstream bajo licencia MIT. La información publicada no incluye detalles de entrenamiento, benchmarks ni parámetros exactos del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (ASR); Silero VAD para deteccion de actividad de voz |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (`zh.tzf.gz`, cuantizado) |
| Idiomas soportados | chino (`zh`) |
| Licencia | MIT |
| Formato de pesos | `tzf.gz` (formato tinyasr, contenedor comprimido) y ONNX comprimido (`silero_vad.onnx.gz`) |

## Arquitectura y entrenamiento

El modelo de transcripción emplea una arquitectura Zipformer, una familia de redes para ASR basada en atención y convolución con codificadores jerárquicos diseñados para reducir coste computacional frente a Transformers convencionales. En este repo los pesos se distribuyen cuantizados en INT4 y comprimidos en gzip, con una extensión `.tzf` específica de `tinyasr`. El componente de segmentación de voz es Silero VAD en formato ONNX.

No se dispone de información sobre el corpus de entrenamiento, número de tokens, horas de audio, técnicas de regularización, ni de si hubo etapas de ajuste supervisado adicionales. El README indica explícitamente que el repositorio es un espejo no oficial y remite a la licencia y atribución del proyecto upstream; no se proporcionan hiperparámetros ni detalles de entrenamiento.

## Capacidades

- Reconocimiento automático del habla (ASR) en chino.
- Detección de actividad de voz (VAD) para recorte y segmentación de audio mediante Silero VAD.
- Ejecución en WebAssembly, orientada a despliegue en navegador o entornos sandbox.
- Inferencia con pesos cuantizados en INT4, adecuada para dispositivos con recursos limitados.
- Integración con el pipeline de `tinyasr` y con la extensión BiliSponsorCut.
- Procesamiento de audio local sin dependencia de servicios en la nube.

## Casos de uso

- Transcripción local de vídeos cortos: el modelo Zipformer INT4 más Silero VAD permite generar subtítulos en chino a partir de audio en movimientos como BiliSponsorCut, sin enviar datos a servicios externos.
- Detección de voz en grabaciones largas: Silero VAD segmenta automáticamente las zonas con habla, reduciendo el coste de transcripción sobre silencios y ruido de fondo.
- Subtitulado en el navegador: al empaquetarse en WASM, el pipeline puede ejecutarse en cliente web para transcribir notas de voz o clips cortos.
- Higiene de audio en pipelines de edición: el componente VAD permite recortar entrevistas o podcasts antes de aplicar transcripción o resumen automático.
- Automatización de accesibilidad para contenido educativo en chino: generación de transcripciones de clases grabadas con coste bajo y sin necesidad de GPU dedicada.
- Prototipado de asistentes de voz offline en chino: la combinación VAD + ASR cuantizado permite construir prototipos locales en portátiles o dispositivos embebidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo principal pesa 35,52 MiB comprimido en INT4; el pico de VRAM en inferencia debería ser modesto (unos pocos cientos de MiB incluyendo buffers y runtime), pero no se han publicado medidas exactas.
- GPU recomendadas: no se especifican. Al ser INT4 y estar orientado a WASM, el modelo apunta a CPU o GPU de gama baja.
- ¿Cabe en GPU de consumo? Los tamaños indicados sugerirían que sí cabe en cualquier GPU de consumo, e incluso en CPU, pero no hay confirmación oficial de latencia ni throughput.
- Despliegue: orientado a `tinyasr` sobre WebAssembly; no se mencionan vLLM, llama.cpp, TGI ni Ollama (son runtimes para LLM, no para Zipformer ASR). Silero VAD puede ejecutarse con ONNX Runtime.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinyasr-zh-wasm (este repo) | no disponible | no disponible | no disponible | MIT | Hugging Face + hf-mirror, espejo de dkaraush/tinyasr |
| Silero VAD | no disponible | no disponible | no disponible | no disponible en este repo (requiere consultar upstream) | Paquete ONNX incluido aqui |
| Otros ASR chino open source (p. ej. Whisper, SenseVoice, Paraformer) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un espejo no oficial: el autor del repositorio no es el desarrollador original del modelo; la licencia y atribución deben consultarse en `dkaraush/tinyasr`.
- Uso limitado al idioma chino (`zh`); no hay soporte multilingüe declarado.
- Sin benchmarks ni métricas de precisión publicadas en esta ficha, por lo que no se puede evaluar la calidad de transcripción sin pruebas propias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria.
- El tamaño del repo indica 0,0 GB pese a los ficheros listados; los tamaños exactos deben verificarse al descargar.
- La cuantización INT4 puede degradar la precisión del reconocimiento frente a pesos en mayor precisión (no cuantificada en la información disponible).
- Al ejecutarse por WASM, la latencia y el soporte de formatos de audio dependen del entorno anfitrión (navegador, Runtime de WASM, políticas de memoria).
- Riesgo de alucinación del ASR en audio ruidoso o longitudes largas si el VAD segmenta de forma inadecuada.

## Enlaces

- Hugging Face: https://huggingface.co/LuoRogers/tinyasr-zh-wasm
- Mirror de descarga internacional: https://huggingface.co/LuoRogers/tinyasr-zh-wasm/resolve/main
- Mirror de descarga en China: https://hf-mirror.com/LuoRogers/tinyasr-zh-wasm/resolve/main
- Repositorio upstream: https://github.com/dkaraush/tinyasr
- Integración: https://github.com/LuoRogers/BiliSponsorCut
