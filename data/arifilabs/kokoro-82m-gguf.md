# ArifiLabs/Kokoro-82M-GGUF

## Resumen

Kokoro-82M-GGUF es una conversión al formato GGUF del modelo de síntesis de voz hexgrad/Kokoro-82M, publicada por ArifiLabs para su motor de inferencia nativo en C++20 denominado llama-voice.cpp. El modelo original es un sistema text-to-speech de aproximadamente 97,3 millones de parámetros (etiquetado comercialmente como "82M") que sintetiza habla natural en 9 idiomas con 54 voces predefinidas. Esta versión empaqueta en un único archivo autocontenido los pesos del modelo, los paquetes de voz y el sistema de conversión grafema-fonema (G2P), eliminando dependencias de Python y de instalaciones de espeak o phonemizer.

La relevancia de esta ficha radica en que traslada un TTS de referencia a un formato desplegable en entornos sin stack Python, incluyendo GPUs integradas y CPU. El autor reporta carga perezosa de 160 ms con descarga automática de VRAM cuando el modelo está inactivo, además de normalización de prosa hablada y sustituciones de pronunciación personalizadas sin coste de tokens ni VRAM adicional.

Arquitectura, datos de entrenamiento y detalles de entrenamiento del modelo original no se detallan en la información proporcionada; esta ficha describe exclusivamente la conversión GGUF y las capacidades que la model card atribuye al modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS de hexgrad/Kokoro-82M; la model card no detalla la arquitectura interna) |
| Parametros totales | 97.325.144 (pesos safetensors); etiquetado comercial como 82M |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo TTS, no generativo de texto) |
| Tipos de cuantizacion | F16 (216,0 MiB) y Q8_0 (162,2 MiB) |
| Idiomas soportados | en, es, fr, hi, it, ja, pt, zh (la model card menciona 9 idiomas y 54 voces; la lista de metadatos recoge 8 códigos) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con paquetes de voz y G2P embebidos en el mismo archivo) |

## Arquitectura y entrenamiento

La información proporcionada no describe la arquitectura interna del modelo original hexgrad/Kokoro-82M ni los datos de entrenamiento empleados (número de tokens, composición del corpus, uso de RLHF o DPO). Lo que sí se documenta es el proceso de conversión: ArifiLabs genera builds nativos en C++20 sobre ggml, empaquetando en un único archivo GGUF los pesos del modelo, los 54 paquetes de voz y el sistema G2P, para su uso con el motor llama-voice.cpp.

La innovación técnica destacable de esta conversión es la integración del pipeline completo de TTS en un binario sin dependencias de Python ni de espeak/phonemizer, junto con carga perezosa (160 ms) y liberación automática de VRAM en reposo. También se incluye normalización de prosa hablada (por ejemplo, expansión de años, siglas como `API` o notación como `72°`) y un mecanismo de sustituciones de pronunciación personalizadas que, según el autor, no consume tokens de LLM ni VRAM adicional. Los archivos incorporan verificación SHA-256 en la descarga.

## Capacidades

- Síntesis de voz (text-to-speech) en 9 idiomas con 54 voces predefinidas empaquetadas en el archivo GGUF.
- Conversión grafema-fonema (G2P) integrada, sin necesidad de espeak ni phonemizer externos.
- Normalización de prosa hablada: expansión de años, siglas, unidades y símbolos antes de la síntesis.
- Sustituciones de pronunciación personalizadas configurables por el usuario.
- Inferencia local en GPU o CPU mediante llama-voice.cpp, con carga perezosa y descarga automática de VRAM.
- Servidor compatible con el endpoint OpenAI `/v1/audio/speech`.
- Integración con Home Assistant mediante el protocolo Wyoming y consola de voz web incluida en el motor.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz para domótica: el servidor llama-voice-server expone Wyoming y `/v1/audio/speech`, lo que permite conectar el modelo a Home Assistant para respuestas habladas locales sin enviar audio a la nube; encaja por su licencia Apache-2.0 y su bajo consumo.
- Síntesis de voz en aplicaciones de escritorio sin Python: el binario llama-voice-cli permite generar WAV desde línea de comandos en sistemas donde no se quiere instalar un stack Python; el archivo GGUF autocontenido simplifica el despliegue.
- Narración de contenido multilingüe: con 54 voces en 9 idiomas, se pueden generar audiolibros o locuciones en inglés, español, francés, hindi, italiano, japonés, portugués y chino desde un único modelo.
- Prototipado en hardware de gama baja: los archivos F16 (216 MiB) y Q8_0 (162,2 MiB) caben en GPUs integradas; el autor reporta unos 291 ms de tiempo hasta el primer audio (TTFA) con Q8_0 en una Radeon 780M, lo que lo hace viable en equipos sin GPU dedicada.
- Generación de avisos y mensajes leídos en aplicaciones: la normalización de prosa hablada maneja años, siglas y símbolos, útil para leer notificaciones, precios o temperaturas sin preprocesado manual.
- Personalización de pronunciación en marca: las sustituciones de pronunciación permiten fijar cómo se leen nombres de producto, siglas o términos técnicos, algo relevante en asistentes corporativos.
- Servicios de voz autoalojados: al liberar VRAM cuando está inactivo, el modelo puede convivir con otros procesos en la misma GPU en despliegues de bajo tráfico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta métricas operativas de la conversión:

| Metrica | Valor reportado |
|---|---|
| Tamano F16 | 216,0 MiB |
| Tamano Q8_0 | 162,2 MiB |
| TTFA Q8_0 en Radeon 780M iGPU | ~291 ms |
| Carga perezosa | 160 ms |
| Paridad WER Q8_0 vs F16 | 0,00% (según el autor) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño de los archivos (162-216 MiB) el modelo es muy ligero y cabe holgadamente en GPUs integradas.
- GPU recomendadas: el autor demuestra funcionamiento en una AMD Radeon 780M (iGPU). No se especifican requisitos para A100, H100 o RTX 4090, aunque por tamaño deberían ser sobradamente suficientes.
- GPU de consumo: sí cabe en GPUs integradas y en cualquier GPU dedicada de consumo; el ejemplo validado es una iGPU Radeon 780M.
- Opciones de despliegue: llama-voice.cpp (CLI y servidor), con backend Vulkan mencionado en los tags; endpoint compatible con OpenAI `/v1/audio/speech`; integración Wyoming para Home Assistant.
- Latencia y throughput: TTFA de ~291 ms con Q8_0 en Radeon 780M según el autor; throughput no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables, por lo que la comparación se limita a características verificables del formato y la licencia.

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kokoro-82M-GGUF (ArifiLabs) | 97,3 M | 9 (54 voces) | Apache-2.0 | GGUF | Conversión C++/ggml, sin Python |
| hexgrad/Kokoro-82M (original) | 97,3 M | 9 (54 voces) | Apache-2.0 | Pesos originales (PyTorch) | Modelo base; requiere stack Python |
| Otras alternativas TTS | No disponible | No disponible | No disponible | No disponible | No se aportan datos comparativos |

## Limitaciones y advertencias

- Es un modelo exclusivamente de síntesis de voz: no genera texto, no razona y no soporta tool calling ni agentes.
- No se documentan sesgos conocidos del modelo original ni del proceso de conversión; al ser un TTS, los riesgos principales son de calidad de voz y de representación lingüística, no verificables con la información disponible.
- Riesgo de alucinación en el sentido de pronunciación incorrecta o entonación anómala en textos fuera de dominio; la model card no aporta tasas de error más allá de la paridad WER entre cuantizaciones.
- La lista de idiomas de los metadatos recoge 8 códigos (en, es, fr, hi, it, ja, pt, zh) mientras la model card menciona 9 idiomas; conviene verificar la cobertura real antes de desplegar en producción.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar también las condiciones del modelo base hexgrad/Kokoro-82M y del motor llama-voice.cpp.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y las fechas de creación y actualización son posteriores a la fecha actual; la madurez y el soporte de la conversión no están contrastados por la comunidad.
- Depende de un motor específico (llama-voice.cpp) para aprovechar las ventajas de carga perezosa y servidor; otros runtimes GGUF pueden no soportar el formato de voz embebido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/Kokoro-82M-GGUF
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Motor de inferencia: https://github.com/ArifiLabs/llama-voice.cpp
- Perfil del autor en Hugging Face: https://huggingface.co/ArifiLabs
- Bundle de voz para domótica: https://huggingface.co/ArifiLabs/llama-voice-gguf
- Muestras de audio: https://huggingface.co/ArifiLabs/Kokoro-82M-GGUF/resolve/main/samples/af_heart_spoken_prose.wav, https://huggingface.co/ArifiLabs/Kokoro-82M-GGUF/resolve/main/samples/bm_george_studio.wav, https://huggingface.co/ArifiLabs/Kokoro-82M-GGUF/resolve/main/samples/ef_dora_spanish.wav
