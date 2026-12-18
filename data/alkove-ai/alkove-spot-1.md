# alkove-ai/alkove-spot-1

## Resumen

alkove-spot-1 es un modelo de deteccion de palabras clave (keyword spotting) de vocabulario abierto desarrollado por alkove-ai, disenado para detectar cualquier palabra escrita por el usuario (wake words, comandos o palabras dentro de una frase) sin necesidad de entrenar un modelo especifico. Forma parte del SDK de voz on-device Alkove, que cubre aislamiento de voz, wake word, huella vocal, actividad de voz y pronunciacion, ejecutandose en navegador, telefono o microcontrolador sin enviar audio a ningun servidor.

El modelo opera sobre audio de 16 kHz mono en tramas de 480 muestras (30 ms) y produce log-probabilidades sobre 65 fonemas mas el token blank (CTC), ademas de una probabilidad de actividad de voz (`speech`). Soporta 11 idiomas (frances, ingles, espanol, portugues, italiano, catalan, rumano, aleman, neerlandes, polaco y sueco) mediante una base compartida de 0,55 MB y cabezas por idioma de 0,34 MB cada una, con pesos en int8 y 4 bits, lo que lo hace apto para despliegue en microcontroladores como el ESP32-S3.

Su relevancia actual radica en que resuelve el problema de la deteccion de palabras arbitrarias en tiempo real con huella de memoria minima (menos de 1 MB por idioma) y licencia Apache-2.0, sin depender de modelos de reconocimiento de voz completos ni de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal por tramas sobre las primeras capas de alkove-cue-1 (plan `speech`), con base compartida y cabezas por idioma; salida CTC sobre 65 fonemas + blank |
| Parametros totales | no disponible (tamano en disco: base 0,55 MB, cabeza por idioma 0,34 MB, cabeza de idioma 264 KB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; procesamiento por tramas de 30 ms (480 muestras a 16 kHz) con estado de sesion persistente |
| Tipos de cuantizacion | int8 y 4 bits (pesos cuantizados en los ficheros `.alk`) |
| Idiomas soportados | fr, en, es, pt, it, ca, ro, de, nl, pl, sv |
| Licencia | Apache-2.0 |
| Formato de pesos | `.alk` (formato propio documentado), con manifiestos `.json` |

## Arquitectura y entrenamiento

alkove-spot-1 se construye a partir de las primeras capas de alkove-cue-1 (su plan `speech`), que procesa audio de 16 kHz en tramas de 30 ms y emite un vector de 192 dimensiones junto con una probabilidad de actividad de voz. Sobre esa representacion se aplica una base compartida entre todos los idiomas que produce el vector `h` de 192 dimensiones (con 60 ms de retardo respecto al audio) y, a continuacion, una cabeza pequena por idioma que emite log-probabilidades sobre 66 clases (blank CTC + 65 fonemas), con 90 ms de retardo total. Existe ademas una cabeza de identificacion de idioma (`alkove-spot-1-lang.alk`, 264 KB en int8) que se carga solo cuando se usan dos o mas idiomas.

La deteccion de una palabra concreta se realiza convirtiendo la palabra a fonemas con alkove-lex-1 (o escribiendolos manualmente) y buscando esa secuencia en el flujo de `logp` del idioma correspondiente. El SDK de Alkove ejecuta solo las cabezas necesarias para las palabras configuradas y fija un umbral por palabra para una tasa de falsas alarmas determinada. La opcion "only after a pause" utiliza la salida `speech` para aceptar una palabra solo si nadie estaba hablando justo antes, lo que elimina la mayoria de falsas alarmas en mitad de frases. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Deteccion de palabras clave de vocabulario abierto: cualquier palabra escrita por el usuario, sin reentrenamiento.
- Deteccion de wake words y comandos de voz en tiempo real a partir de audio de 16 kHz.
- Deteccion de palabras en mitad de una frase, no solo al inicio del enunciado.
- Reconocimiento de fonemas: salida CTC sobre 65 fonemas con log-probabilidades.
- Deteccion de actividad de voz (VAD) integrada mediante la salida `speech`.
- Identificacion del idioma del enunciado entre los idiomas cargados (cabeza `lang`).
- Soporte multilingue en 11 idiomas con cabezas independientes por idioma.
- Ejecucion on-device en Rust nativo, WebAssembly, Android, iOS y microcontroladores (ESP32-S3 via ESPHome).
- Procesamiento en una sola hebra con estado de sesion persistente entre llamadas.

## Casos de uso

- Wake word en asistentes de voz on-device: el modelo detecta la palabra de activacion definida por el usuario en tiempo real con 90 ms de retardo y sin enviar audio a la nube, lo que permite integrarlo en dispositivos de bajo consumo.
- Comandos de voz en microcontroladores: en un ESP32-S3 se ejecuta un idioma a la vez desde un unico fichero de 0,55 MB + 0,34 MB, habilitando control por voz de dispositivos del hogar sin conexion.
- Deteccion de palabras clave en navegador: mediante WebAssembly y el SDK de Alkove (paquete npm), se pueden detectar palabras en el microfono del navegador para aplicaciones web de dictado o accesibilidad.
- Filtrado de falsas alarmas en entornos ruidosos: la opcion "only after a pause" usa la salida `speech` para aceptar una palabra solo si nadie hablaba justo antes, reduciendo falsos positivos en mitad de conversaciones.
- Alineacion de texto con voz: combinando la salida de fonemas con alkove-lex-1 se puede seguir un texto mientras el usuario lo lee en voz alta, util en aplicaciones de aprendizaje de idiomas o lectura asistida.
- Aplicaciones moviles de activacion por voz: los SDK de Android y Swift permiten integrar la deteccion de wake words y comandos en apps nativas con consumo minimo de memoria.
- Sistemas de transcripcion selectiva: detectar palabras concretas (nombres, terminos tecnicos) en un flujo de audio para activar transcripcion completa solo cuando aparecen, ahorrando computo.
- Control de calidad de pronunciacion: comparando la secuencia de fonemas detectada con la esperada se puede evaluar la pronunciacion de palabras concretas en 11 idiomas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre MOCKS (fr, en, es, it) y Common Voice (ca, pt, de, nl, pl), con unas 40 palabras tipadas por idioma:

| Metrica | Valor (%) |
|---|---|
| Recall a 1 falsa alarma por hora, media | 84,7 |
| Recall a 0,5 falsas alarmas por hora, media | 79,0 |
| Recall a 1 falsa alarma por hora, solo tras pausa, media | 89,5 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB por idioma (base 0,55 MB + cabeza 0,34 MB; cabeza de idioma 264 KB adicional si se usan dos o mas idiomas). No requiere GPU.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU, WebAssembly y microcontroladores.
- Cabe en cualquier dispositivo consumer: si, incluidos microcontroladores como el ESP32-S3.
- Opciones de despliegue: motor Alkove en Rust (nativo o WebAssembly), SDK de Alkove para navegador (npm), paquete Python `alkove`, SDK de Android, paquete Swift para iOS y componente ESPHome para ESP32-S3.
- Latencia y throughput: el modelo procesa tramas de 30 ms con 90 ms de retardo total desde el audio hasta la salida `logp`; no se dispone de datos de throughput publicados.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Como referencia cualitativa, los sistemas clasicos de keyword spotting (como los basados en Porcupine o Snowboy) suelen requerir entrenamiento por palabra clave y no ofrecen vocabulario abierto ni soporte multilingue con cabezas de menos de 1 MB; sin embargo, no se han encontrado datos verificables para establecer una comparativa numerica.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alkove-spot-1 | no disponible (0,55 MB base + 0,34 MB por idioma) | no aplica (tramas de 30 ms) | Recall 84,7 % a 1 FA/h (autor) | Apache-2.0 | Hugging Face, SDK Alkove |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- El modelo no realiza reconocimiento de voz completo: solo emite fonemas y probabilidad de actividad de voz; la deteccion de palabras requiere un buscador de secuencias externo (el SDK de Alkove o una implementacion propia).
- La deteccion depende de la calidad de la conversion de palabras a fonemas mediante alkove-lex-1; errores en esa conversion degradan el recall.
- El rendimiento puede variar segun el idioma, el ruido ambiental y el acento; los datos publicados son medias sobre unos 40 palabras por idioma.
- La licencia Apache-2.0 permite uso comercial, pero el modelo depende de alkove-cue-1 para las primeras capas, por lo que hay que revisar tambien la licencia y los terminos de ese modelo.
- El formato `.alk` es propio y requiere el motor Alkove; no es directamente compatible con llama.cpp, vLLM, TGI u otros motores de inferencia habituales.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluacion en condiciones de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/alkove-ai/alkove-spot-1
- alkove-cue-1: https://huggingface.co/alkove-ai/alkove-cue-1
- alkove-lex-1: https://huggingface.co/alkove-ai/alkove-lex-1
- Demo en navegador (aislamiento de voz y wake word): https://huggingface.co/spaces/alkove-ai/voice-isolation-wake-word
- Demo de alineacion de texto: https://huggingface.co/spaces/alkove-ai/text-alignment-whisper-detection
- Sitio de Alkove: https://alkove.ai
- Motor Alkove (Rust): https://github.com/alkove-ai/alkove/tree/main/crates/engine
- Formato `.alk`: https://github.com/alkove-ai/alkove/blob/main/crates/engine/FORMAT.md
- SDK Android: https://github.com/alkove-ai/alkove/tree/main/android
- Paquete Swift (iOS): https://github.com/alkove-ai/alkove/tree/main/ios
- Componente ESPHome: https://github.com/alkove-ai/alkove/tree/main/integrations/esphome
- Paquete npm: https://www.npmjs.com/package/alkove
- Paquete Python: https://pypi.org/project/alkove/
