# juansebsol/tiny-voice

## Resumen

tiny-voice es un encoder de voz de tipo GE2E-64 desarrollado por juansebsol, orientado a keyword spotting few-shot en microcontroladores. Convierte un segundo de audio a 16 kHz en un vector de embedding de 64 dimensiones (una "huella" de la palabra pronunciada) mediante una red de 66.048 pesos cuantizada a int8. El modelo no reconoce palabras de serie: aprende a distinguir si dos grabaciones corresponden a la misma palabra, lo que permite ensenar palabras nuevas en el dispositivo con tan solo 8 repeticiones, sin reentrenamiento, sin conexion a internet y sin reflashear el firmware.

El objetivo de diseno es el M5Stack Core2 (ESP32 original a 240 MHz, sin instrucciones vectoriales). Los pesos ocupan 72.640 bytes y un reconocimiento cuesta unos 4 millones de multiplicaciones-acumulaciones, lo que se traduce en 227 ms medidos en el dispositivo. El proyecto se distribuye bajo licencia Apache 2.0 e incluye firmware en PlatformIO, un playground en TypeScript y dos implementaciones de referencia del front-end de audio (TypeScript y C++ sin dependencias) que coinciden bit a bit.

Se trata de una vista previa de investigacion: las cifras de precision se han medido con aritmetica entera identica a la del dispositivo, pero la validacion con microfono real en el Core2 se limita a un unico hablante y 12 palabras ensenadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de embeddings de voz tipo GE2E (encoder de 64 dimensiones) |
| Parametros totales | 66.048 pesos (int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de audio de 1 s (grabacion de 1,5 s, se conserva la ventana de 1 s mas fuerte) |
| Tipos de cuantizacion | int8 con escalas por canal (base64 en `model.json`), sesgos int32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.json` (pesos int8, formas de capa, escalas y regla de decision) |

## Arquitectura y entrenamiento

El modelo es un encoder GE2E-64 que transforma una representacion log-mel en un embedding de 64 numeros. El front-end de audio graba 1,5 s de audio mono a 16 kHz, selecciona la ventana de 1 s con mayor energia y calcula un espectrograma de 49 x 40 bandas Mel (ventanas Hann de 30 ms cada 20 ms, FFT de 512 puntos, 40 bandas Mel entre 60 y 7.800 Hz en dB, almacenadas en pasos de 0,5 dB). El encoder procesa ese espectrograma con aritmetica entera (int8 en pesos, int32 en sesgos, escalas por canal) y produce el vector de 64 dimensiones.

El entrenamiento se realizo sobre los conjuntos MLCommons/ml_spoken_words y google/speech_commands, segun las etiquetas del repositorio. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se empleo RLHF o DPO; estos datos figuran como no disponibles. La innovacion principal es el paradigma few-shot: el modelo aprende una metrica de similitud entre palabras en lugar de clasificar un vocabulario fijo. En el dispositivo, ensenar una palabra consiste en promediar 8 huellas y almacenar 64 numeros; reconocer consiste en comparar la huella de entrada con todas las almacenadas y aceptar la mas cercana solo si supera un umbral (`info.threshold`, por defecto 0,787) y una ventaja clara sobre la segunda (`info.margin`, 0,06).

## Capacidades

- Generacion de embeddings de voz de 64 dimensiones a partir de 1 s de audio, aptos para comparacion por similitud.
- Keyword spotting few-shot: ensenanza de palabras nuevas en el dispositivo con 8 repeticiones, incluidas palabras inventadas o nombres propios nunca vistos en entrenamiento.
- Deteccion de palabras no ensenadas: la regla de decision devuelve "not sure" cuando la confianza no alcanza el umbral o la ventaja sobre la segunda candidata es insuficiente.
- Almacenamiento de hasta 32 palabras ensenadas en el firmware de demostracion del M5Stack Core2.
- Ejecucion completamente en dispositivo (on-device) con aritmetica int8, sin conexion a internet ni reentrenamiento.
- Soporte de dos implementaciones de referencia del front-end (TypeScript y C++ sin dependencias) que coinciden bit a bit con el encoder.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Control por voz en microcontroladores: ensenar comandos como "turn on" o "turn off" en un M5Stack Core2 y ejecutar acciones locales sin conexion, gracias a los 227 ms por reconocimiento y al uso de 139.184 bytes de RAM.
- Dispositivos IoT sin conectividad: activacion por palabra clave en sensores remotos o industriales donde no hay red ni presupuesto para reflashear firmware al cambiar el vocabulario.
- Interfaces de accesibilidad de bajo coste: botones virtuales por voz para personas con movilidad reducida, con vocabulario personalizable por el propio usuario en 8 repeticiones por palabra.
- Juguetes y dispositivos educativos: ensenar nombres propios o palabras inventadas ("Jabba-dabba") en juguetes interactivos, aprovechando que el modelo no depende de un vocabulario preentrenado.
- Prototipado rapido en escritorio: usar el playground en TypeScript (`npm run playground`) para validar vocabularios y umbrales con el microfono del ordenador antes de desplegar en hardware.
- Investigacion en TinyML: banco de pruebas reproducible para estudiar cuantizacion int8, calibracion de umbrales y rendimiento de embeddings de voz en ESP32.
- Automatizacion de espacios de trabajo: comandos de voz locales para activar rutinas en un puesto de trabajo o mesa de laboratorio sin enviar audio a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card presenta mediciones propias en el M5Stack Core2:

| Metrica | Resultado |
|---|---|
| Tiempo por palabra en Core2 | 227 ms (40 ms de audio a espectrograma, 187 ms de red; mediana de 228 ms y maximo de 230 ms en 198 grabaciones reales) |
| RAM para reconocimiento | 139.184 bytes (64.000 de memoria de trabajo de la red, 48.000 de grabacion de 1,5 s, 17.324 de procesado de sonido, 9.860 para 32 palabras ensenadas) |
| Flash | 72.640 bytes de pesos; 83.776 con tablas de procesado de sonido y codigo del motor |
| RAM interna libre | 181.208 bytes en reposo (minimo observado 162.912) |
| Precision con el microfono del Core2 | Un hablante, sala silenciosa, 12 palabras ensenadas, 72 intentos ciegos y 30 de palabras no ensenadas: la palabra mas cercana fue correcta el 95,8% de las veces; la regla por defecto reconocio el 65,3%, respondio "not sure" el 33,3%, eligio mal el 1,4% y acepto 0 de 30 palabras no ensenadas |

Barrido de umbral medido en el Core2 (margen 0,06):

| Umbral | Palabra correcta reconocida | Palabra incorrecta | Palabras no ensenadas aceptadas |
|---|---|---|---|
| 0,70 | 77,8% | 1,4% | 1 de 30 |
| 0,75 | 72,2% | 1,4% | 0 de 30 |
| 0,787 (por defecto) | 65,3% | 1,4% | 0 de 30 |
| 0,80 | 61,1% | 1,4% | 0 de 30 |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo ocupa 72.640 bytes de pesos en flash y 139.184 bytes de RAM para reconocimiento en el ESP32.
- GPU recomendadas: no requiere GPU; el objetivo es ESP32 a 240 MHz sin instrucciones vectoriales (M5Stack Core2). En escritorio se ejecuta mediante el playground en TypeScript.
- Cabe en microcontrolador: si, en el ESP32 original del M5Stack Core2, con 181.208 bytes de RAM interna libre en reposo.
- Opciones de despliegue: firmware PlatformIO en `firmware/` con el modelo compilado; playground web en localhost:5180; integracion en codigo propio mediante las implementaciones de referencia en TypeScript y C++ sin dependencias.
- Latencia y throughput: 227 ms por reconocimiento medidos en el Core2 (mediana de 228 ms, maximo de 230 ms en 198 grabaciones reales).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Los modelos habituales de keyword spotting (por ejemplo, redes convolucionales entrenadas sobre Speech Commands) suelen clasificar un vocabulario fijo y no ofrecen aprendizaje few-shot en dispositivo; sin embargo, no se han aportado cifras de esos modelos en la documentacion disponible para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-voice (GE2E-64) | 66.048 (int8) | Ventana de audio de 1 s | 65,3% de reconocimiento con umbral por defecto en Core2 (un hablante) | Apache 2.0 | Hugging Face y GitHub |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Vista previa de investigacion: la precision con microfono real en el Core2 se ha medido con un unico hablante y 12 palabras ensenadas; una muestra tan pequena no permite fijar el umbral por defecto de forma definitiva.
- Confusion entre palabras acusticamente parecidas: "turn on" y "turn off" produjeron huellas con similitud 0,89 y causaron 5 casos limite y el unico error de palabra.
- Umbral calibrado en microfonos de portatil y telefono: en el microfono del Core2 resulta conservador (18 intentos reales por debajo de 0,787 frente a un maximo de 0,72 en palabras no ensenadas).
- Dependencia estricta del front-end: el preprocesado de audio debe coincidir exactamente con el de referencia o las huellas carecen de sentido.
- Solo ingles: el modelo esta etiquetado para ingles y no se documenta soporte multilingue.
- Sin capacidades de generacion de texto ni razonamiento; es exclusivamente un encoder de embeddings de voz.
- Riesgo de falsos positivos y negativos inherente a la deteccion por umbral; la regla de decision debe recalibrarse por dispositivo y entorno acustico.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el estado de investigacion desaconseja su uso en produccion sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/juansebsol/tiny-voice
- Repositorio GitHub: https://github.com/juansebsol/tiny-voice
- Documentacion del dispositivo: https://github.com/juansebsol/tiny-voice/blob/main/docs/DEVICE.md
- Front-end TypeScript: https://github.com/juansebsol/tiny-voice/blob/main/src/features/logmel.ts
- Motor en dispositivo (TypeScript): https://github.com/juansebsol/tiny-voice/blob/main/src/device/engine.ts
- Motor en C++: https://github.com/juansebsol/tiny-voice/tree/main/firmware/lib/tiny_voice/src
- Dataset MLCommons/ml_spoken_words: https://huggingface.co/datasets/MLCommons/ml_spoken_words
- Dataset google/speech_commands: https://huggingface.co/datasets/google/speech_commands
- Paper de referencia (arXiv 1804.03209, GE2E): https://arxiv.org/abs/1804.03209
