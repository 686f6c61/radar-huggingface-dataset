# alkove-ai/alkove-spot-1-preview

## Resumen

alkove-spot-1-preview es un modelo de detección de palabras clave de vocabulario abierto (open-vocabulary keyword spotting) desarrollado por alkove-ai, pensado para ejecutarse en el dispositivo (on-device) dentro del SDK de voz Alkove. A diferencia de los detectores de wake word tradicionales, que requieren entrenar un modelo por palabra, este modelo convierte cualquier palabra escrita por el desarrollador o el usuario en una secuencia de fonemas y la busca en un flujo continuo de probabilidades fonéticas, sin reentrenamiento. Detecta palabras en siete idiomas (francés, inglés, español, italiano, portugués, catalán y rumano) a partir de audio mono a 16 kHz y, además, estima la probabilidad de que haya alguien hablando (voice activity detection).

El modelo es extremadamente compacto: pesa 2,8 MB con pesos de 4 bits e int8, y procesa audio en tiempo real con un consumo de CPU muy bajo (unos 7,5 ms por segundo de audio en un Galaxy Z Fold8 y unos 13 ms por segundo en un Apple M1 Max, con un solo hilo). Se distribuye en formato propietario `.alk` para el motor Alkove (Rust, Apache-2.0), que funciona de forma nativa o en WebAssembly, y se integra mediante SDKs para navegador, Python, Android y Swift.

Esta versión es una preview (0.5 y anteriores) reemplazada por alkove-spot-1 a partir de Alkove 0.6; se mantiene por compatibilidad con versiones anteriores, que la descargan en una revisión fija. Su relevancia actual reside en que demuestra un enfoque de detección de palabras por fonemas viable en el navegador y en el móvil, con métricas de falsa alarma controladas, sin enviar audio a ningún servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico con salida CTC de fonemas (58 fonemas + blank) y salida de actividad de voz; arquitectura concreta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa audio por tramas de 480 muestras (30 ms) con estado recurrente de 19 672 floats |
| Tipos de cuantizacion | 4 bits e int8 |
| Idiomas soportados | fr, en, es, it, pt, ca, ro |
| Licencia | Apache-2.0 |
| Formato de pesos | `.alk` (formato propietario del motor Alkove, documentado); manifiesto JSON y `phonemes.json` |
| Tamano del modelo | 2,8 MB |
| Frecuencia de muestreo | 16 kHz mono, float32 en el rango -1..1 |
| Entrada / salida | `audio` [1, 480] → `logp` [1, 1, 59] y `speech` [1, 1] |
| Libreria | alkove |

## Arquitectura y entrenamiento

El modelo emite, por cada trama de 30 ms, un vector de log-probabilidades sobre un blank CTC y 58 fonemas (salida `logp`, con 3 pasos de retardo, 90 ms), además de una probabilidad de que haya habla (salida `speech`, con 1 paso de retardo, 30 ms). La detección de una palabra se realiza fuera del modelo: se fonetiza la palabra con alkove-lex-1-preview, se busca esa secuencia en el flujo de `logp` y el SDK fija un umbral por palabra para una tasa de falsa alarma objetivo. La opción *only after a pause* usa la salida `speech` para aceptar una palabra solo si nadie hablaba justo antes, lo que elimina la mayoría de falsas alarmas en mitad de frases.

El motor mantiene estado entre llamadas (19 672 floats, inicializados a cero), lo que permite procesar audio de forma continua y en streaming. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; se trata de un modelo acústico, no de un modelo generativo de lenguaje. La evaluación se realizó sobre MOCKS (fr, en, es, it; CC BY 4.0 / MPL 2.0) y los conjuntos de test de Common Voice (ca, pt; CC0), con 40 palabras por idioma fonetizadas únicamente con alkove-lex.

## Capacidades

- Detección de palabras clave de vocabulario abierto: cualquier palabra escrita por el desarrollador o el usuario, sin entrenamiento específico.
- Funciona con wake words, comandos de voz, nombres de productos o contactos y palabras en mitad de una frase.
- Reconocimiento de fonemas con salida CTC de 58 fonemas más blank.
- Detección de actividad de voz (VAD) mediante la salida `speech`.
- Procesamiento en tiempo real en streaming, trama a trama, con estado persistente entre llamadas.
- Ejecución on-device: nativa o en WebAssembly, en un solo hilo, sin envío de audio a servidores.
- Siete idiomas: francés, inglés, español, italiano, portugués, catalán y rumano.
- Integración con alkove-lex para fonetizar palabras y con alkove-focus para ignorar otras voces.
- No realiza transcripción: solo encuentra las palabras que se le indican.

## Casos de uso

- Wake word personalizable en el navegador: el usuario escribe la palabra de activación y el SDK la detecta en el micrófono mediante WebAssembly, sin reentrenar ni descargar modelos adicionales y sin enviar audio al servidor.
- Comandos de voz en aplicaciones móviles: con los SDK de Android y Swift, el modelo detecta comandos concretos (por ejemplo, "siguiente", "cancelar") en tiempo real con un consumo de CPU mínimo, adecuado para dispositivos de gama media.
- Activación por nombre de producto o contacto: en asistentes o apps de mensajería, el modelo permite detectar el nombre de un contacto en mitad de una frase para iniciar una acción, gracias al modo *only after a pause* que reduce falsas alarmas.
- Control por voz en dispositivos embebidos o de bajo consumo: el tamaño de 2,8 MB y el procesamiento en un solo hilo permiten integrarlo en hardware limitado, como wearables o electrodomésticos conectados.
- Filtrado y segmentación de audio previo a ASR: la salida `speech` actúa como VAD para activar un sistema de transcripción solo cuando hay habla, ahorrando cómputo y batería.
- Atención al cliente y kioscos interactivos: detección de palabras de activación o de comandos en varios idiomas (fr, en, es, it, pt, ca, ro) en el propio dispositivo, lo que reduce la latencia y mejora la privacidad.
- Aplicaciones de accesibilidad: activación de funciones por palabras clave pronunciadas por el usuario, con umbrales ajustables por palabra para controlar la tasa de falsas alarmas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) para detección de palabras clave de vocabulario abierto. 40 palabras por idioma, fonetizadas con alkove-lex; el umbral se fija en la mitad de los hablantes y se mide el recall en la otra mitad.

| Recall | fr | en | es | it | ca | pt | media |
|---|---|---|---|---|---|---|---|
| a 1 falsa alarma/hora | 89,9 | 66,9 | 69,9 | 78,8 | 91,3 | 85,3 | **80,4 %** |
| a 0,5 falsas alarmas/hora | 85,3 | 62,2 | 61,9 | 74,0 | 86,8 | 72,2 | **73,7 %** |

Modo *only after a pause* (palabra dicha tras 300 ms sin habla), a 1 falsa alarma/hora: **85,9 %** de media (fr, en, es, it, ca, pt); a 0,5: 81,3 %. Rumano está soportado pero su conjunto de test de Common Voice es demasiado corto para fijar umbrales a estas tasas, por lo que queda fuera de la tabla.

Rendimiento de ejecución declarado:

| Plataforma | Consumo |
|---|---|
| CPU nativa, 1 hilo, Galaxy Z Fold8 (Android 17) | ~7,5 ms por segundo de audio |
| CPU nativa, 1 hilo, Apple M1 Max (macOS) | ~13 ms por segundo de audio |

## Requisitos de hardware

- VRAM: no aplica; el modelo (2,8 MB) se ejecuta en CPU, no requiere GPU.
- GPU recomendadas: no aplica; el motor está optimizado para CPU en un solo hilo.
- Cabe en cualquier dispositivo consumer: móviles Android e iOS, navegadores (WebAssembly) y equipos de sobremesa.
- Opciones de despliegue: motor Alkove (Rust, nativo o WebAssembly), SDK de navegador (`alkove` en npm), paquete Python (`alkove` en PyPI), SDK de Android y paquete Swift para iOS.
- Latencia: salida `logp` con 3 pasos de retardo (90 ms) y `speech` con 1 paso (30 ms).
- Throughput: aproximadamente 7,5 ms de CPU por segundo de audio en un Galaxy Z Fold8 y 13 ms por segundo en un Apple M1 Max, lo que deja amplio margen para tiempo real.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables en la información proporcionada para modelos de detección de palabras clave de vocabulario abierto con las mismas condiciones de evaluación (tasas de falsa alarma por hora, 40 palabras por idioma). Los modelos de wake word tradicionales suelen requerir entrenamiento por palabra y no ofrecen vocabulario abierto, por lo que la comparación directa no está disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alkove-spot-1-preview | no disponible (2,8 MB) | no aplica (streaming) | 80,4 % recall a 1 FA/h (media 6 idiomas) | Apache-2.0 | Hugging Face, motor Alkove |
| Alternativas de wake word cerradas | no disponible | no aplica | no disponible | variable | no disponible |
| Alternativas de vocabulario abierto | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una versión preview: los pesos y la interfaz pueden cambiar antes de la versión 1; ha sido reemplazada por alkove-spot-1 para Alkove 0.6 y posteriores.
- No realiza transcripción; solo detecta las palabras que se le proporcionan.
- El rendimiento varía notablemente por idioma: el recall a 1 falsa alarma/hora va del 66,9 % en inglés al 91,3 % en catalán, lo que condiciona su uso en producción según el idioma.
- El rumano está soportado pero no evaluado con umbrales a estas tasas de falsa alarma por falta de datos de test suficientes.
- La precisión depende de la fonetización con alkove-lex; palabras con pronunciaciones ambiguas o variantes no cubiertas pueden reducir el recall.
- Requiere el motor y el SDK de Alkove; el formato `.alk` es propietario y no es directamente compatible con otros runtimes de inferencia.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar el archivo NOTICE por requisitos de atribución.
- El modelo está pensado para audio de 16 kHz mono; otras frecuencias o canales requieren preprocesado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alkove-ai/alkove-spot-1-preview
- Versión sucesora: https://huggingface.co/alkove-ai/alkove-spot-1
- Modelo de fonetización: https://huggingface.co/alkove-ai/alkove-lex-1-preview
- Demo en el navegador: https://huggingface.co/spaces/alkove-ai/alkove
- Sitio de Alkove: https://alkove.ai
- Motor Alkove (Rust): https://github.com/alkove-ai/alkove/tree/main/crates/engine
- Formato `.alk`: https://github.com/alkove-ai/alkove/blob/main/crates/engine/FORMAT.md
- SDK de Android: https://github.com/alkove-ai/alkove/tree/main/android
- Paquete Swift (iOS): https://github.com/alkove-ai/alkove/tree/main/ios
- Paquete npm: https://www.npmjs.com/package/alkove
- Paquete Python: https://pypi.org/project/alkove/
