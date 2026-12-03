# alkove-ai/alkove-spot-1

## Resumen

alkove-spot-1 es un modelo de deteccion de palabras clave (keyword spotting) de vocabulario abierto desarrollado por alkove-ai, pensado para ejecutarse en el propio dispositivo. A diferencia de un detector de wake word clasico, que exige entrenar un modelo por palabra, Spot localiza en tiempo real cualquier palabra que se le indique por texto, ya sea una wake word, un comando o una palabra dentro de una frase, a partir de audio mono a 16 kHz. El modelo forma parte de Alkove, un SDK de voz on-device que agrupa aislamiento, wake word, huella de voz, actividad de voz y pronunciacion.

Tecnicamente, Spot no es un transformer de gran tamano sino una cadena compacta: reutiliza el plan `speech` de alkove-cue-1, anade una base compartida entre idiomas y una cabeza pequena por idioma que emite log-probabilidades sobre 65 fonemas (mas el blank de CTC). La deteccion se realiza convirtiendo la palabra objetivo en fonemas con alkove-lex-1 y buscando esa secuencia en el flujo de salida. Cubre 11 idiomas (frances, ingles, espanol, portugues, italiano, catalan, rumano, aleman, neerlandes, polaco y sueco) y esta publicado con licencia Apache-2.0.

Su relevancia actual reside en el despliegue: los pesos ocupan 0.55 MB para la base compartida y 0.34 MB por idioma, con cuantizacion int8 y 4 bits, y el motor (Rust, Apache-2.0) corre nativo, en WebAssembly y en microcontroladores como el ESP32-S3. Esto permite wake words y comandos de voz personalizados sin servidor, sin reentrenamiento y con latencia de 90 ms desde el audio hasta la salida de fonemas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cadena de capas sobre alkove-cue-1 (plan `speech`) + base compartida + cabeza por idioma; salida CTC sobre 65 fonemas |
| Parametros totales | no disponible (pesos: 0.55 MB base + 0.34 MB por idioma + 264 KB cabeza de idioma) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (procesamiento por tramas de 480 muestras, 30 ms, con estado de sesion) |
| Tipos de cuantizacion | int8 y 4 bits (base); 4 bits (cabezas por idioma); int8 (cabeza de idioma) |
| Idiomas soportados | fr, en, es, pt, it, ca, ro, de, nl, pl, sv |
| Licencia | Apache-2.0 |
| Formato de pesos | `.alk` (formato propio documentado), con manifiestos JSON |

## Arquitectura y entrenamiento

El modelo se organiza en tres etapas que se ejecutan por cada bloque de 480 muestras (30 ms de audio a 16 kHz). Primero, el plan `speech` de alkove-cue-1 recibe el audio `[1, 480]` y produce una trama `[1, 1, 192]` junto con una probabilidad de voz activa `[1, 1]`. Despues, una base compartida entre todos los idiomas transforma esa trama en una representacion `h` de 192 dimensiones. Por ultimo, una cabeza pequena por idioma emite `logp`, un vector de 66 valores con las log-probabilidades del blank de CTC y de los 65 fonemas. La latencia acumulada es de 90 ms desde el audio hasta la salida de fonemas (una trama de 30 ms por etapa).

La innovacion principal es la separacion entre representacion acustica compartida y cabezas ligeras por idioma, lo que permite cargar solo las cabezas de los idiomas necesarios y mantener el consumo muy bajo. La deteccion de palabras no se aprende de forma supervisada por palabra: se realiza por busqueda de una secuencia fonemica (obtenida con alkove-lex-1 o escrita a mano) sobre el flujo de `logp`, con un umbral por palabra ajustado a una tasa de falsas alarmas objetivo. La opcion *only after a pause* usa la salida `speech` para aceptar una palabra solo si nadie hablaba justo antes, lo que elimina la mayoria de falsos positivos en mitad de frases. El motor mantiene el estado de cada sesion entre llamadas, inicializado a ceros. No se detallan en la informacion disponible el numero de tokens de audio de entrenamiento, la composicion exacta del dataset ni si hubo etapas de ajuste fino especificas.

## Capacidades

- Deteccion de palabras clave de vocabulario abierto: localiza cualquier palabra introducida por texto sin entrenamiento adicional.
- Reconocimiento de fonemas: salida de log-probabilidades sobre 65 fonemas con blank de CTC.
- Deteccion de actividad de voz: probabilidad de que alguien este hablando, con un paso de retardo (30 ms).
- Funcionamiento multilingue en 11 idiomas, con cabeza de identificacion de idioma cuando se cargan dos o mas.
- Deteccion en tiempo real con tramas de 30 ms y latencia de 90 ms hasta la salida de fonemas.
- Ejecucion on-device: nativa, en WebAssembly, en Android, en iOS y en microcontroladores ESP32-S3.
- Soporte de umbral por palabra para una tasa de falsas alarmas elegida.
- Opcion de aceptacion solo tras pausa para filtrar falsos positivos en mitad de frase.
- No incluye generacion de texto, razonamiento, codigo, vision ni tool calling.

## Casos de uso

- Wake word personalizable en asistentes de voz: el usuario escribe la palabra de activacion y Spot la detecta sin reentrenar, con umbral ajustado a una falsa alarma por hora; adecuado porque el modelo no depende de una lista fija de wake words.
- Comandos de voz en electrodomesticos y dispositivos del hogar: sobre un ESP32-S3 se carga un solo idioma (0.55 MB de base mas 0.34 MB de cabeza) y se ejecuta desde un unico fichero mediante el componente ESPHome, sin conexion a servidor.
- Interfaces web sin instalacion: el SDK de Alkove en WebAssembly permite deteccion de palabras en el navegador con microfono, util para demos, formularios por voz o accesibilidad.
- Aplicaciones moviles de notas y dictado por comandos: los SDK de Android y Swift ejecutan Spot en el telefono; la busqueda de palabras concretas en el flujo de fonemas permite activar acciones sin enviar audio a la nube.
- Control por voz en entornos con ruido de conversacion: la opcion *only after a pause* eleva el recall a 89.5 % a 1 falsa alarma por hora al aceptar palabras solo cuando nadie hablaba justo antes, lo que reduce activaciones accidentales en frases continuas.
- Filtrado y analisis de audio en pipelines de datos: la salida de fonemas y la probabilidad de voz permiten segmentar y etiquetar grabaciones por palabra clave en procesos por lotes nativos con el paquete de Python.
- Sistemas de activacion multilingue: cargando varias cabezas y la cabeza de idioma (264 KB) se detecta la misma palabra o comandos en distintos idiomas dentro de una misma sesion.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre MOCKS (fr, en, es, it) y Common Voice (ca, pt, de, nl, pl), con aproximadamente 40 palabras escritas por idioma:

| Metrica | Valor (%) |
|---|---|
| Recall a 1 falsa alarma por hora, media | 84.7 |
| Recall a 0.5 falsas alarmas por hora, media | 79.0 |
| Recall a 1 falsa alarma por hora, solo tras pausa, media | 89.5 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos de keyword spotting.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para CPU. Los pesos suman 0.55 MB (base) mas 0.34 MB por idioma y 264 KB para la cabeza de idioma.
- Memoria: el modelo completo con un idioma cabe holgadamente en unos pocos MB de RAM junto con el motor y el estado de sesion.
- GPU: no requiere GPU; no se documenta soporte de aceleracion por GPU.
- Consumer: si, funciona en CPU de movil y de escritorio; en microcontroladores ESP32-S3 se ejecuta un idioma a la vez desde un unico fichero.
- Despliegue: motor Alkove en Rust (nativo y WebAssembly), SDK de Alkove para navegador (npm), paquete `alkove` de Python, SDK de Android, paquete Swift para iOS y componente ESPHome.
- Latencia: 90 ms desde el audio hasta la salida de fonemas (tres etapas de 30 ms); la probabilidad de voz llega con 30 ms de retardo.
- Throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de keyword spotting de vocabulario abierto con datos de parametros, contexto o rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados.
- La deteccion depende de la conversion a fonemas con alkove-lex-1 o de una transcripcion fonemica manual; errores en esa conversion degradan el recall.
- El recall medio del 84.7 % a 1 falsa alarma por hora implica que una parte de las apariciones de la palabra no se detecta; en produccion conviene ajustar el umbral segun la tolerancia a fallos.
- La cobertura se limita a los 11 idiomas con cabeza disponible; no hay soporte para otros idiomas.
- El modelo no genera texto ni razona: solo produce fonemas y probabilidad de voz, por lo que no sustituye a un ASR completo.
- El formato de pesos es propio (`.alk`) y requiere el motor Alkove; no se publican pesos en safetensors ni GGUF.
- En microcontroladores como el ESP32-S3 solo se ejecuta un idioma a la vez.
- No se documentan sesgos especificos ni el impacto de acentos o variedades dialectales en el rendimiento.
- Licencia Apache-2.0: permite uso comercial con atribucion y conservacion del aviso de copyright (NOTICE); no se identifican restricciones adicionales en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alkove-ai/alkove-spot-1
- Demo en el navegador: https://huggingface.co/spaces/alkove-ai/alkove
- alkove-cue-1 (plan `speech`): https://huggingface.co/alkove-ai/alkove-cue-1
- alkove-lex-1 (conversion a fonemas): https://huggingface.co/alkove-ai/alkove-lex-1
- Sitio de Alkove: https://alkove.ai
- Motor Alkove (Rust): https://github.com/alkove-ai/alkove/tree/main/crates/engine
- Formato `.alk`: https://github.com/alkove-ai/alkove/blob/main/crates/engine/FORMAT.md
- Repositorio principal: https://github.com/alkove-ai/alkove
- SDK de Android: https://github.com/alkove-ai/alkove/tree/main/android
- Paquete Swift (iOS): https://github.com/alkove-ai/alkove/tree/main/ios
- Componente ESPHome: https://github.com/alkove-ai/alkove/tree/main/integrations/esphome
- SDK de navegador (npm): https://www.npmjs.com/package/alkove
- Paquete de Python: https://pypi.org/project/alkove/
