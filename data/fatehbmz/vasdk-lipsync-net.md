# fatehbmz/vasdk-lipsync-net

## Resumen

LipSyncNet (ID `fatehbmz/vasdk-lipsync-net`) es una red neural convolucional muy pequena (64 000 pesos, fichero ONNX de 306 KB) que convierte audio de voz en pesos de 15 visemas Oculus/Meta cada 20 ms, para animar la boca de un avatar tipo talking-head. Lo desarrolla el autor `fatehbmz` como componente del framework C++ VASDK para asistentes de voz, donde sigue a la voz sintetizada del asistente.

El modelo no necesita texto ni transcripcion: parte de muestras de audio mono a 16 kHz directamente, con el espectrograma mel integrado en el propio grafo, y produce una matriz `[1, n, 15]` de pesos que suman 1 por fotograma. Segun el autor es aproximadamente 120 veces mas rapido que el habla en un hilo de CPU Apple M-series, con 80 ms de look-ahead y comportamiento identico sea cual sea el tamano de los bloques de audio.

Es relevante porque demuestra que la sincronizacion labial por visemas se puede resolver con un modelo diminuto (0,0 GB en el repo, sin GPU) y streaming determinista, entrenado solo con 14,4 horas de grabaciones y 3,9 horas de voz sintetica en ingles, mandarin y japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional sobre el tiempo (CNN), con espectrograma mel integrado |
| Parametros totales | 64 000 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | No es un modelo de lenguaje: ventana de audio de 11 872 muestras (0,742 s) mas 1 280 muestras de look-ahead (80 ms) |
| Tipos de cuantizacion | no disponible (pesos float32 en ONNX) |
| Idiomas soportados | en, zh, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (306 KB) |

Interfaz del ONNX:

| | Nombre | Forma | Significado |
|---|---|---|---|
| Entrada | `audio` | `[1, 11872 + 320 x (n - 1)]`, float32 | Mono, 16 kHz, rango [-1, 1] |
| Salida | `weights` | `[1, n, 15]`, float32 | `n` bocas, una cada 20 ms; los pesos de cada una suman 1 |

Orden de los 15 pesos: `sil PP FF TH DD kk CH SS nn RR aa E I O U`. Constantes de inferencia: `CONTEXT = 11872`, `STEP = 320`, `LOOK_AHEAD = 1280` muestras (tambien en los metadatos del modelo).

## Arquitectura y entrenamiento

Arquitectura convolucional sobre el eje temporal que opera sobre muestras de 16 kHz y calcula internamente el espectrograma mel (no hay extraccion de caracteristicas externa). Genera un fotograma de visemas cada 320 muestras (20 ms) con una ventana de 11 872 muestras y un look-ahead de 1 280 muestras. El desplazamiento temporal implica descartar los cuatro primeros fotogramas de la salida (`LOOK_AHEAD // STEP`), ya que `weights[i]` corresponde a los 20 ms que empiezan en `i * 20 - 80 ms`. Para streaming, se arranca con `CONTEXT - STEP` ceros y se conserva esa misma cola entre llamadas.

Entrenamiento supervisado con etiquetas de visemas derivadas de alineadores forzados, sobre 14,4 horas de grabaciones y 3,9 horas de voz sintetica:

| Fuente | Uso | Licencia |
|---|---|---|
| FLEURS (Conneau et al., Google): ingles, mandarin y japones | voz grabada | CC BY 4.0 |
| Modelos de Montreal Forced Aligner (McAuliffe et al.) | instante de cada sonido en las grabaciones | CC BY 4.0 |
| Kokoro-82M (hexgrad) | voz sintetica, con sus duraciones de sonido como etiquetas | Apache 2.0 |

No se documenta RLHF, DPO ni ajuste por preferencias; no aplica a un modelo de sincronizacion labial.

## Capacidades

- Conversion de audio de voz a 15 pesos de visemas Oculus/Meta cada 20 ms (50 fps de animacion de boca).
- Funcionamiento sin texto ni transcripcion: depende de los sonidos, no de las letras, por lo que sirve con cualquier voz y cualquier sistema de escritura.
- Inferencia autocontenida: entrada directa de muestras float32 de 16 kHz, con espectrograma mel embebido.
- Streaming con 80 ms de look-ahead y resultados independientes del tamano de los bloques de entrada.
- Soporte de tres idiomas: ingles, mandarin y japones.
- Muy bajo coste computacional y de almacenamiento (64 000 pesos, 306 KB), adecuado para integracion en C++ (VASDK) o via ONNX Runtime.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente.

## Casos de uso

- Asistentes de voz con avatar: en VASDK el modelo sigue la voz sintetizada del asistente y traduce el audio a gestos de boca en tiempo real a 50 Hz, sin GPU ni extraccion de caracteristicas.
- Avatares de agentes conversacionales en produccion: al ser streaming con 80 ms de look-ahead y comportamiento estable ante cambios de tamano de bloque, se acopla a un bucle de audio por chunks sin recomputar todo el historial.
- Personajes animados para aplicaciones moviles o embebidas: con 306 KB y 64 000 pesos cabe en dispositivos donde un modelo generativo de video o un wav2vec2 no es viable, y funciona en un hilo de CPU.
- Doblaje y localizacion: reanimar la boca de un personaje usando la pista de voz resultante (ingles, mandarin o japones) sin necesitar el guion ni el texto original.
- Videojuegos y experiencias interactivas: los pesos de visema se mapean directamente a blendshapes de boca tipo Oculus/Meta, con coste despreciable frente al render.
- Prototipado e investigacion en visemas: baseline reproducible con ONNX y un fragmento de codigo de 10 lineas para comparar codificadores de audio y alineadores.
- Sistemas de accesibilidad y senalizacion visual: mostrar cierres de labios y contacto labio-dental en avatares de aula o quioscos, donde el autor reporta hasta 96-98 % de cierres mostrados con voces Kokoro.

## Benchmarks y rendimiento

Evaluado sobre 20 grabaciones del test de FLEURS por idioma y sobre voces sinteticas no vistas en entrenamiento. F1 es la media de los 15 visemas; "cierres mostrados" mide cierres de labios (p, b, m) y sonidos labio-dental (f, v) que el avatar ensena realmente.

| Voz | F1 | Cierres mostrados | Cierres mostrados correctos |
|---|---|---|---|
| Ingles, grabado | 50 % | 79 % | 49 % |
| Mandarin, grabado | 60 % | 88 % | 41 % |
| Japones, grabado | 52 % | 63 % | 30 % |
| Ingles, Kokoro | 68 % | 96 % | 83 % |
| Mandarin, Kokoro | 69 % | 94 % | 84 % |
| Japones, Kokoro | 80 % | 98 % | 83 % |
| Ingles, Pocket TTS | 50 % | 79 % | 62 % |
| Ingles, NeuTTS Mini | 58 % | 81 % | 80 % |

Las etiquetas de referencia provienen de un alineador automatico con una precision de unos 20 ms, de modo que el 100 % no es alcanzable. No hay benchmarks publicados de MMLU, HumanEval, GSM8K ni similares, porque el modelo no es de lenguaje. Rendimiento: segun el autor, unas 120 veces mas rapido que el habla en un hilo de CPU Apple M-series.

## Requisitos de hardware

- VRAM estimada: practicamente nula; 306 KB de pesos en float32 y ventanas de audio de unas 11 872 muestras. No requiere GPU.
- GPU recomendadas: no aplica; puede ejecutarse en CPU, y en GPU solo por coherencia del pipeline (A100, H100, RTX 4090 no aportan ventaja significativa).
- Cabe en cualquier consumer GPU y en CPU de escritorio, movil o embebida; el propio autor lo referencia en un hilo de CPU Apple M-series.
- Opciones de despliegue: ONNX Runtime (Python, C++, movil); integracion directa en C++ en VASDK; cualquier runtime compatible con ONNX (directml, openvino, CoreML via conversion).
- Latencia y throughput: look-ahead de 80 ms y un fotograma cada 20 ms de audio; el autor indica ~120x tiempo real en un hilo de CPU. No se publican numeros absolutos de milisegundos por llamada.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos de visemas; se resumen las alternativas mas cercanas conocidas del ecosistema, sin datos comparativos oficiales.

| Modelo | Enfoque | Parametros | Idiomas | Licencia | Estado en la informacion disponible |
|---|---|---|---|---|---|
| LipSyncNet (`fatehbmz/vasdk-lipsync-net`) | CNN de audio a 15 visemas, ONNX, streaming | 64 000 | en, zh, ja | Apache 2.0 | 0 descargas, 0 likes; fichero de 306 KB |
| Modelos de visemas del SDK Oculus/Meta | Libreria perceptual de 15 visemas en el propio SDK | no disponible | no disponible | propietaria | no disponible |
| Codificadores de audio auto-supervisados (tipo wav2vec2) + cabezal de visemas | Representacion de audio grande mas cabezal entrenado | millones | multilingue segun checkpoint | variable | no disponible en la informacion proporcionada |
| Kokoro-82M | TTS (no visemas), usado aqui como fuente de datos sinteticos | 82 millones | en, zh, ja | Apache 2.0 | no disponible |

La diferencia esencial frente a alternativas de video o audio auto-supervisado es de escala: tres ordenes de magnitud menos parametros y sin GPU.

## Limitaciones y advertencias

- Cierra los labios con demasiada frecuencia en grabaciones reales, especialmente con ruido.
- No puede ver lo que no se oye: por ejemplo, cierres de labios en silencio antes de una "p".
- Solo entrenado y probado en ingles, mandarin y japones; otros idiomas funcionaran en la medida en que compartan sonidos.
- Canto, susurro y voces infantiles no estaban en el entrenamiento.
- En audio de 8 kHz, "s", "f" y "th" suenan practicamente igual, lo que degrada la sincronizacion.
- La evaluacion depende de un alineador automatico con unos 20 ms de error; los porcentajes de F1 no son comparables con métricas humanas de precision temporal.
- FLEURS no identifica hablantes, por lo que algunos locutores grabados pueden aparecer tanto en entrenamiento como en test (posible fuga de datos y sobreestimacion).
- Los resultados con voces sinteticas (Kokoro, Pocket TTS, NeuTTS Mini) son sensiblemente mejores que con voz grabada; no deben extrapolarse a microfono real en produccion sin validacion propia.
- Licencia Apache 2.0: uso comercial permitido con atribucion y conservacion del aviso; los datos fuente (FLEURS y MFA, CC BY 4.0) imponen sus propias condiciones de atribucion.
- Repo con 0 descargas y 0likes, creado el 2026-12-25: sin validacion externa de la comunidad; conviene auditar el ONNX y fijar un hash antes de integrarlo.
- Uso previsto exclusivamente visual (sincronizacion de boca); no sustituye a un modelo de reconocimiento de voz ni a un TTS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fatehbmz/vasdk-lipsync-net
- Framework VASDK: https://github.com/fatehmtd/VASDK
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Montreal Forced Aligner (modelos): https://huggingface.co/MontrealCorpusTools
- Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
