# fluxions/vui-nano-1.1-mlx

## Resumen

vui-nano 1.1 MLX es la version para el motor de voz en Swift de Fluxions de vui-nano 1.1, un modelo de sintesis de voz conversacional (text-to-speech) de 300 millones de parametros desarrollado por fluxions. El problema que resuelve es la generacion de audio hablado de 24 kHz con capacidad de clonacion de voz directamente en dispositivo, sin depender de la nube: el repositorio esta empaquetado en formato MLX para ejecutarse en iPhone, iPad y Mac mediante Swift.

El modelo es un fine-tune del modelo base `fluxions/vui` y combina un modelo de voz cuantizado en int8, un decodificador de codecs a audio, un codificador de voces para clonar a partir de una grabacion y un marcador de agua opcional basado en AudioSeal. La relevancia practica esta en que permite desplegar TTS con voces predefinidas o clonadas en hardware Apple de consumo, con un tamano de repositorio de 0,9 GB.

La distribucion de licencias es mixta (Apache 2.0 para el modelo vui-nano y licencias propias para las voces), lo que condiciona el uso comercial segun la voz elegida. El soporte linguistico se limita al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo text-to-speech conversacional con modelo de voz, codificador de audio y codificador de voz; detalles internos no disponibles |
| Parametros totales | 300 millones (modelo de voz descrito como 300M) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (modelo TTS; no se especifica ventana de tokens de texto) |
| Tipos de cuantizacion | int8 para el modelo de voz (`safetensors_int8_f16`, pesos int8 con escalas en f16); f16 para codificador y voces |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `apache-2.0-and-voice-licences` (vui-nano en Apache 2.0; codec y codificador de voz de Qwen3-TTS en Apache 2.0; AudioSeal en MIT; tokenizer SmolLM2 en Apache 2.0; cada voz con su licencia propia) |
| Formato de pesos | Safetensors cuantizados (int8/f16) y safetensors f16, en formato MLX |
| Libreria | mlx (MLX Swift para iOS y macOS) |
| Frecuencia de salida | Audio a 24 kHz |
| Tamano del repositorio | 0,9 GB |
| Modelo base | fluxions/vui |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna de la red neuronal (atencion, capas ni composicion del bloque de voz). Lo que si detalla es la descomposicion del paquete de inferencia: un modelo de voz `tts_vui-nano-1.1.safetensors_int8_f16.safetensors` (300M de parametros, cuantizado en int8), un decodificador de codecs `codec_decoder_f16.safetensors` que convierte codigos en audio a 24 kHz, un codificador de voz `voice_encoder.safetensors` que construye una voz a partir de una grabacion, un marcador de agua opcional `audioseal_wm_streaming.safetensors`, el tokenizador de texto y una carpeta `prompts/` con las voces predefinidas.

Los componentes auxiliares provienen de terceros y se han convertido a MLX: el codec y el codificador de voz proceden de Qwen3-TTS (Alibaba Cloud, Apache 2.0), el marcador de agua de AudioSeal (Meta Platforms, MIT) y el tokenizador de SmolLM2 (Hugging Face, Apache 2.0). No se han publicado en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de ajuste por preferencias (RLHF o DPO).

## Capacidades

- Sintesis de voz (text-to-speech) en ingles con salida a 24 kHz.
- Clonacion de voz a partir de una grabacion mediante el codificador de voz incluido.
- Voces predefinidas incluidas en el repositorio (14 voces: harry, rhian, june, miles, hugh, ellie, alba, oliver, clara, rose, callum, jenny, ivy, roadman y geeza).
- Marcado de agua opcional y en streaming con AudioSeal para identificar audio sintetico.
- Ejecucion en dispositivo en iPhone, iPad y Mac mediante MLX Swift, sin servicio en la nube.
- Interaccion de tipo conversacional (el modelo se describe como "conversational text-to-speech"), si bien no se detallan mecanismos de turnos.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio de entrada.

## Casos de uso

- Lectura de articulos en iOS: integrar el motor en una app de lectura para sintetizar noticias o articulos a partir de texto, usando la cuantizacion int8 para mantener el consumo de memoria bajo en iPhone.
- Asistentes de voz locales en macOS: un asistente de escritorio puede generar respuestas habladas sin enviar texto a la nube, aprovechando la ejecucion on-device con MLX Swift.
- Accesibilidad para personas con discapacidad visual: narracion de interfaz y de notificaciones en el dispositivo, con la ventaja de que el audio no sale del terminal.
- Generacion de voces personalizadas con consentimiento: clonacion de la voz de un usuario con su permiso mediante el codificador de voz, para doblaje o audiolibros.
- Locucion de contenido en ingles: produccion de audiolibros, tutoriales o narraciones con una de las 14 voces incluidas, respetando la licencia y atribucion de la voz elegida.
- Pruebas de interfaces conversacionales: uso de las voces `roadman` y `geeza` (registradas expresamente para vui) en prototipos de chatbots de voz durante desarrollo.
- Marcado de audio sintetico en pipelines de moderacion: aplicar el marcador de agua AudioSeal de forma opcional para rastrear contenido generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM y memoria unificada: el repositorio completo ocupa 0,9 GB; el modelo de voz en int8 y f16 supone una huella de inferencia muy inferior a 1 GB, aunque la cifra exacta de memoria en ejecucion no esta publicada.
- Dispositivos objetivo: iPhone, iPad y Mac con el motor de voz Swift de Fluxions sobre MLX. No se listan modelos concretos de chip (M-series o A-series) en la informacion disponible.
- GPU dedicadas (NVIDIA, AMD): no se documenta soporte, ya que el formato empaquetado es MLX y no GGUF u otro formato de inferencia generica. Para Python se remite al modelo base `fluxions/vui`.
- Opciones de despliegue: MLX Swift en iOS y macOS; inferencia Python con `fluxions/vui`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| vui-nano 1.1 MLX (este modelo) | 300M (modelo de voz) | No disponible | Ingles | Apache 2.0 mas licencias por voz | Repositorio MLX para Apple | On-device, clonacion de voz, marcador de agua opcional |
| fluxions/vui (modelo base) | 300M segun descripcion de vui-nano | No disponible | Ingles | No disponible en esta ficha | Hugging Face | Version para Python del mismo modelo |
| Qwen3-TTS (origen del codec y del codificador) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face y Alibaba Cloud | Componente de codec y clonacion reutilizado por vui-nano |
| AudioSeal (Meta) | No disponible | No disponible | No aplica (marcado de agua de audio) | MIT | Hugging Face y Meta | Componente de marcado opcional |

No se dispone de datos comparativos de rendimiento (MOS, latencia, similitud de voz) frente a otros sistemas TTS en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo admite ingles; no hay soporte multilingue ni de castellano.
- No hay benchmarks publicados que permitan evaluar calidad de sintesis, naturalidad, similitud de clonacion ni latencia.
- La arquitectura interna y la composicion del entrenamiento no se documentan, lo que dificulta auditar sesgos o procedencia de datos.
- Riesgo de uso indebido de la clonacion de voz: la model card exige clonar solo con permiso de la persona propietaria de la voz.
- Licencias heterogeneas: el modelo vui-nano es Apache 2.0, pero cada voz tiene su propia licencia y atribucion obligatoria (por ejemplo, las voces del CSTR VCTK son CC BY 4.0, las de Kyutai Unmute son CC0 con terminos de donante, Jenny tiene licencia de uso comercial con atribucion e ivy es dominio publico). Hay que mostrar el credito donde se ofrezca la voz.
- Las voces `harry` y `rhian` proceden de un lanzamiento de voz propio y su reutilizacion depende de los terminos del lanzamiento.
- El codificador y el codec provienen de Qwen3-TTS y el marcador de AudioSeal, por lo que sus condiciones de uso se heredan.
- El formato MLX limita el despliegue a hardware Apple; no es portable directamente a CUDA.
- No se documenta control de emociones, prosodia ni longitud maxima de texto de entrada.
- Riesgo de alucinacion en TTS: no se han publicado metricas de tasa de errores de pronunciacion ni de lectura incorrecta de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fluxions/vui-nano-1.1-mlx
- Seccion de licencias del modelo: https://huggingface.co/fluxions/vui-nano-1.1-mlx#licences
- Modelo base (version Python): https://huggingface.co/fluxions/vui
- Voces donadas de Kyutai: https://huggingface.co/kyutai/tts-voices
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Dataset Jenny: https://github.com/dioco-group/jenny-tts-dataset
- LJ Speech Dataset: https://keithito.com/LJ-Speech-Dataset/
- Sitio de Fluxions: https://fluxions.ai
