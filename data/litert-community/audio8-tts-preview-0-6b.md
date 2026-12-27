# litert-community/Audio8-TTS-Preview-0.6b

## Resumen

Audio8-TTS-Preview-0.6b (LiteRT) es la conversion a LiteRT (`.tflite`) del modelo de sintesis de voz Edge0/Audio8-TTS-Preview-0.6b, publicada por la comunidad litert-community. Es un modelo text-to-speech de 0,6 mil millones de parametros, derivado de la estirpe de Fish Audio S2 Pro, que ofrece clonado de voz zero-shot en 11 idiomas y genera audio nativo a 44,1 kHz. El objetivo principal es la inferencia completamente en dispositivo (on-device), tanto en CPU como en GPU movil.

El paquete incluye cuatro grafos `.tflite` (slow AR en int8 e int4, fast AR en int8 y decodificador de codec en fp16 o int8), un codificador de codec adicional para registro de voces, el tokenizador del fabricante y un script Python que reproduce el bucle de generacion y el muestreador originales. La relevancia actual reside en que permite ejecutar un sistema de TTS conversacional con clonado de voz en telefonos y portatiles sin conexion, con factores de tiempo real (RTF) cercanos a 0,86-0,90 medidos en un Galaxy S26.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DualAR (speech LM): transformer "slow" de 24 capas + transformer "fast" de 4 capas + codec neuronal RVQ con transformer ventaneado de 8 capas y ConvNet causal de upsampling |
| Parametros totales | Aproximadamente 0,6 mil millones |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (max_seq_len); ventanas de audio de 128 o 192 frames (5,9 s o 8,9 s) por llamada al decodificador |
| Tipos de cuantizacion | int8 dinamico por canal, int4 blockwise-32 OCTAV, fp16 (decodificador de codec) e int8 PT2E (decodificador alternativo) |
| Idiomas soportados | en, zh, yue, ja, ko, de, fr, es, it, nl, pl (11 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT `.tflite` (grafos separados por componente); tokenizador en `tokenizer.json` |

## Arquitectura y entrenamiento

Audio8 TTS es un speech LM DualAR siguiendo la linea de Fish Audio S2 Pro. El transformer "slow", de 24 capas, predice un token semantico cada 46 ms (frame), manteniendo una cache KV de 2048 tokens como entrada y salida del grafo; en su salida emite 4097 logits (4096 tokens semanticos mas el token de fin de voz) y el estado oculto normalizado que condiciona al transformer "fast". El transformer "fast", de 4 capas, se invoca 10 veces por frame para predecir una a una las diez codebooks del codec (posicion 0 toma el estado oculto del slow; posiciones 1-9 toman el token previo de codebook). Finalmente, el codec neuronal (RVQ, con transformer ventaneado de 8 capas y ConvNet de upsampling causal) convierte los frames en audio a 44,1 kHz.

No se han publicado en la informacion disponible detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. Como innovacion tecnica destacable, la version LiteRT preserva el formato de prompt y el muestreador del fabricante (temperature 0,7, top-p 0,9, top-k 50, maximo 512 frames por defecto, con redibujado sensible a repeticiones) y soporta cuantizacion blockwise OCTAV int4 para reducir el slow AR a 386 MB. Se incluyen tambien pesos fp16 e int8 del decodificador, con una comprobacion en tiempo de carga para decidir si el decodificador corre en GPU (OpenCL o Metal) o cae a CPU.

## Capacidades

- Generacion de voz text-to-speech a 44,1 kHz nativo, con calidad de muestreo completa.
- Clonado de voz zero-shot a partir de un clip de 0,5-10 s y su transcripcion exacta.
- Generacion sin voz de referencia (modo sin referencia).
- Soporte multilingue en 11 idiomas (ingles, chino, cantonés, japones, coreano, aleman, frances, espanol, italiano, neerlandes y polaco).
- Dos voces de referencia empaquetadas (LibriSpeech dev-clean en ingles y ejemplo de Fun-ASR en japones).
- Ejecucion completamente en dispositivo en CPU (grafos AR y decodificador) y GPU movil (decodificador de codec en OpenCL/Metal).
- Script host en Python que reproduce el bucle de generacion y muestreador originales, con prefill por trozos y decodificacion de codec ventaneada.
- Aplicacion Android de ejemplo con registro de voz de 10 s y reproduccion directa.

## Casos de uso

- Asistentes de voz sin conexion en Android: la aplicacion de ejemplo y los grafos LiteRT permiten sintetizar frases en el propio dispositivo sin enviar texto a la nube; con RTF de 0,86-0,90 en un Galaxy S26 la latencia es compatible con interaccion conversacional.
- Lectura de notificaciones y accesibilidad: el modelo puede convertir texto en audio en tiempo real para usuarios con discapacidad visual, con voces clonadas para mantener una voz personal consistente.
- Clonado de voz para audiolibros o contenido personal: con un clip de 0,5-10 s y transcripcion exacta se registra una voz reutilizable en local, evitando subir muestras biometricas a servidores externos.
- Integracion en pipelines de automatizacion de voz (IVR): el modo sin referencia y los 11 idiomas permiten generar respuestas grabadas en varios idiomas dentro de un sistema de atencion telefonica.
- Prototipado de agentes conversacionales en portatiles: el script Python y los grafos LiteRT se ejecutan en escritorio con 4 hilos de CPU, sirviendo para validar prompts y parametros del muestreador antes de portar a movil.
- Generacion de audio para videojuegos y aplicaciones interactivas en dispositivo: la ventana de 128-192 frames (5,9-8,9 s) por llamada encaja con lineas de dialogo cortas y permite streaming de salida por ventanas.
- Evaluacion de cuantizacion en TTS: al ofrecer slow AR en int8 e int4 y decodificador en fp16 e int8, se puede medir la perdida de calidad objetivo y subjetiva entre configuraciones en el mismo dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos son metricas de rendimiento en dispositivo medidas por la comunidad: en un Galaxy S26 con LiteRT 2.2.0 (2026-11-02) y el decodificador de codec en GPU, una frase en ingles de 18 tokens produjo 5,99 s de voz con RTF 0,857 (mediana de 6 ejecuciones en dos procesos, rango 0,828-1,229); una frase japonesa de 14 tokens produjo 3,44 s con RTF 0,900 (rango 0,880-0,904). El tiempo de carga fue de 10,9 a 12,4 s, de los cuales 7,8-8,2 s corresponden a la comprobacion del decodificador (una llamada de 128 frames en CPU tardo 2,84-2,85 s frente a 0,91-0,96 s en GPU).

## Requisitos de hardware

- VRAM o RAM estimada para inferencia: el slow AR ocupa 552 MB (int8) o 386 MB (int4), el fast AR 68 MB, el decodificador de codec 262 MB (fp16) o 132 MB (int8), y el codificador de voz 419 MB (solo para registro de voces). El repositorio completo pesa 2,6 GB.
- GPU recomendadas: GPU moviles con OpenCL o Metal compatibles con LiteRT 2.2.0 o superior (validado en Galaxy S26 y Apple M4 Max para el decodificador). Para el conjunto completo no se especifican modelos de escritorio concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo y en dispositivos moviles: el decodificador fp16 (262 MB) es el componente mas pesado; el conjunto de grafos AR corre en CPU con 4 hilos por defecto.
- Opciones de despliegue: `ai-edge-litert` en Python (escritorio), aplicacion Android de ejemplo en `android/`, y otros runtimes compatibles con `.tflite` no documentados en la informacion disponible. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput estimados: RTF 0,857 en ingles y 0,900 en japones en Galaxy S26 con decodificador en GPU; carga de 10,9-12,4 s; el decodificador en CPU es 3 veces mas lento (2,84 s frente a 0,95 s por 128 frames).

## Comparativa con modelos similares

No se proporciona informacion sobre modelos comparables en el material disponible; por tanto, la comparativa cuantitativa no esta disponible. Como referencia estructural, el propio modelo se define como parte de la linea Fish Audio S2 Pro, y el modelo base Edge0/Audio8-TTS-Preview-0.6b (Apache-2.0) es la contraparte sin convertir a LiteRT, pero no se dispone de sus metricas.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Empaquetado |
|---|---|---|---|---|---|
| Audio8-TTS-Preview-0.6b (LiteRT) | ~0,6 B | 2048 tokens | 11 | Apache-2.0 | `.tflite` (int8/int4/fp16) |
| Edge0/Audio8-TTS-Preview-0.6b | ~0,6 B (base) | no disponible | 11 | Apache-2.0 | no disponible |
| Alternativas de TTS comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Alucinacion y artefactos de audio: como todo modelo generativo de voz, puede producir prosodia irrelevante o contenido inesperado; el muestreador de redibujado sensible a repeticiones mitiga parte del problema, pero no lo elimina.
- Sesgos conocidos: no se documentan evaluaciones de sesgo en la informacion disponible; los datasets de referencia sugeridos (LibriSpeech y un ejemplo de Fun-ASR) no son representativos de todos los idiomas listados.
- Limitaciones de contexto: la longitud maxima es de 2048 tokens y el decodificador procesa ventanas de 128 o 192 frames (5,9 o 8,9 s) por llamada; textos muy largos requieren encadenar ventanas, lo que puede introducir discontinuidades.
- Restricciones de licencia: el modelo y los grafos se publican bajo Apache-2.0, pero la voz de referencia en ingles procede de LibriSpeech dev-clean (CC BY 4.0) y la japonesa de FunAudioLLM/Fun-ASR-Nano-2512 (Apache-2.0), por lo que su reutilizacion comercial debe respetar esas condiciones; el clonado de voces de terceros requiere consentimiento.
- Caveat importante de produccion: los dos decodificadores fp16 fueron reemplazados el 2026-11-02 por versiones reescritas; las versiones publicadas primero (commit 56fcb491) daban salida incorrecta en el acelerador GPU de LiteRT (OpenCL y Metal). Ademas, el arranque incluye una comprobacion del decodificador que anade 7,8-8,2 s de latencia y, si falla, el decodificador se ejecuta en CPU con triple de coste.
- El nombre indica "Preview": se trata de un modelo en version preliminar, sin garantias de estabilidad de la API de grafos ni de soporte a largo plazo.
- Solo se documenta la generacion en 11 idiomas; no se especifican calidades por idioma ni cobertura de variantes regionales distintas del cantonés.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Audio8-TTS-Preview-0.6b
- Modelo base: https://huggingface.co/Edge0/Audio8-TTS-Preview-0.6b
- Aplicacion Android de ejemplo: https://huggingface.co/litert-community/Audio8-TTS-Preview-0.6b/tree/main/android
- Commit con los decodificadores originales (56fcb491): https://huggingface.co/litert-community/Audio8-TTS-Preview-0.6b/tree/56fcb491ebf03eb3a1a66615fedf6744015dd4c7
- Pila de ejecucion LiteRT (`ai-edge-litert`): https://pypi.org/project/ai-edge-litert/
