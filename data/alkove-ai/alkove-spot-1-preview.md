# alkove-ai/alkove-spot-1-preview

## Resumen

alkove-spot-1-preview es un modelo de deteccion de palabras clave de vocabulario abierto (open-vocabulary keyword spotting) desarrollado por Alkove, pensado para funcionar en el dispositivo (on-device) en tiempo real. A diferencia de los wake-word detectors clasicos, que solo reconocen una palabra fija entrenada de antemano, Spot detecta cualquier palabra que el desarrollador o el usuario escriba, convirtiendola antes a fonemas, sin necesidad de reentrenar el modelo.

Forma parte del SDK de voz de Alkove y esta disenado para ejecutarse en el navegador (WebAssembly) o en el telefono (Android, iOS) mediante un motor en Rust de un solo hilo, con pesos de 4 bits e int8 que ocupan 2,8 MB. Soporta siete idiomas: frances, ingles, espanol, italiano, portugues, catalan y rumano.

Es relevante porque demuestra que la deteccion de palabras clave de vocabulario abierto puede llevarse a entornos con recursos muy limitados (navegador, movil) sin enviar audio a un servidor. Se trata de una version preview: el autor indica que los pesos y la interfaz pueden cambiar antes de la version 1, y que ha sido sustituida por alkove-spot-1 en Alkove 0.6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo acustico con salida de log-probabilidades de fonemas y VAD; detalles internos no publicados) |
| Parametros totales | no disponible (pesos de 4 bits e int8, tamano de archivo 2,8 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (procesamiento por tramas de 480 muestras, 30 ms, con estado recurrente de 19672 floats) |
| Tipos de cuantizacion | 4 bits e int8 |
| Idiomas soportados | fr, en, es, it, pt, ca, ro |
| Licencia | Apache-2.0 |
| Formato de pesos | `.alk` (formato propietario del motor Alkove, documentado en el repositorio) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. Lo que se especifica es su interfaz: recibe audio mono a 16 kHz en tramas de 480 muestras (30 ms) en float32 y produce dos salidas por llamada. La primera, `logp`, es un vector de log-probabilidades de dimension 59 (indice 0 para el blank de CTC y 58 fonemas definidos en `phonemes.json`), con 3 pasos (90 ms) de latencia. La segunda, `speech`, es una probabilidad escalar de que alguien este hablando, con 1 paso (30 ms) de latencia. El motor mantiene un estado recurrente de 19672 floats entre llamadas, inicializado a ceros.

La deteccion de una palabra se realiza convirtiendo primero la palabra en fonemas (mediante alkove-lex-1-preview o a mano) y buscando esa secuencia en el flujo de `logp`. El SDK de Alkove realiza la busqueda y fija un umbral por palabra para una tasa de falsas alarmas objetivo. La opcion "only after a pause" usa la salida `speech` para aceptar una palabra solo si nadie hablaba justo antes, lo que elimina la mayoria de falsas alarmas en mitad de frases. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Deteccion de palabras clave de vocabulario abierto: cualquier palabra escrita por el desarrollador o el usuario, sin entrenamiento especifico.
- Deteccion de wake words, comandos de voz, nombres de productos o contactos y palabras en mitad de una frase.
- Deteccion de actividad de voz (VAD) mediante la salida `speech`.
- Reconocimiento de fonemas: salida de log-probabilidades sobre 58 fonemas mas el blank de CTC.
- Ejecucion en tiempo real sobre audio de 16 kHz, con latencia de 90 ms en la salida de fonemas y 30 ms en la de VAD.
- Soporte multilingue en siete idiomas: frances, ingles, espanol, italiano, portugues, catalan y rumano.
- Ejecucion on-device en un solo hilo: nativo en Rust, WebAssembly en el navegador, y SDK para Android, iOS y Python.
- No realiza transcripcion de voz (explicitamente fuera de alcance).

## Casos de uso

- Wake word personalizable en el navegador: el usuario escribe la palabra de activacion que desea y Spot la detecta en el microfono mediante WebAssembly, sin enviar audio a ningun servidor. Adecuado por su tamano de 2,8 MB y su ejecucion en un solo hilo.
- Comandos de voz en aplicaciones moviles: integracion mediante los SDK de Android y Swift para activar funciones concretas ("llamar", "parar", nombres de contactos) sin conexion, aprovechando la latencia de 30-90 ms.
- Deteccion de nombres de productos o marcas en audio: al ser de vocabulario abierto, permite buscar terminos concretos en grabaciones o flujos en directo sin reentrenar el modelo.
- Asistentes de voz con activacion por pausa: usando la opcion "only after a pause" junto con la salida `speech`, se reduce el riesgo de activaciones falsas en mitad de conversaciones, util en entornos con ruido de fondo.
- Filtrado previo en pipelines de voz: combinar Spot con alkove-focus para ignorar otras voces y detectar solo palabras pronunciadas por el usuario objetivo.
- Aplicaciones de accesibilidad: activacion de funciones por palabras clave en dispositivos con recursos limitados, funcionando localmente y sin dependencia de red.
- Analisis de audio en el borde (edge): procesamiento de grabaciones de 16 kHz en Python o Rust para localizar palabras concretas en grandes volumenes de audio sin transcripcion completa.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre MOCKS (fr, en, es, it) y Common Voice (ca, pt), con 40 palabras escritas por idioma, cada una fonetizada por alkove-lex. El umbral se fija para la tasa de falsas alarmas objetivo en la mitad de los hablantes y la recall se mide en la otra mitad.

| Recall | fr | en | es | it | ca | pt | media |
|---|---|---|---|---|---|---|---|
| a 1 falsa alarma / hora | 89,9 | 66,9 | 69,9 | 78,8 | 91,3 | 85,3 | 80,4 % |
| a 0,5 falsas alarmas / hora | 85,3 | 62,2 | 61,9 | 74,0 | 86,8 | 72,2 | 73,7 % |

Con la opcion "only after a pause" (palabra dicha tras 300 ms sin habla), a 1 falsa alarma por hora: 85,9 % de media; a 0,5: 81,3 % de media (fr, en, es, it, ca, pt). El rumano esta soportado pero se excluye de la tabla porque su conjunto de test de Common Voice es demasiado corto para fijar umbrales a esas tasas de falsas alarmas.

Rendimiento del motor:

| Entorno | Rendimiento |
|---|---|
| CPU nativa, 1 hilo, Galaxy Z Fold8 (Android 17) | unos 7,5 ms por segundo de audio |
| CPU nativa, 1 hilo, Apple M1 Max (macOS) | unos 13 ms por segundo de audio |

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta pensado para CPU. Los pesos ocupan 2,8 MB (4 bits e int8).
- GPU recomendadas: no aplica; el motor Alkove ejecuta en CPU de un solo hilo.
- Cabe en cualquier dispositivo consumer: telefonos Android e iOS, navegadores via WebAssembly y ordenadores con CPU estandar.
- Opciones de despliegue: motor Alkove en Rust (nativo o WebAssembly), SDK de Alkove para navegador (npm), paquete Python `alkove`, SDK de Android y Swift package para iOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 90 ms en la salida de fonemas (3 pasos) y 30 ms en la de VAD (1 paso). Throughput medido: 7,5 ms por segundo de audio en Galaxy Z Fold8 y 13 ms por segundo de audio en Apple M1 Max, en un solo hilo.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. alkove-spot-1-preview se posiciona como un detector de palabras clave de vocabulario abierto y on-device, una categoria en la que no se han aportado referencias de alternativas con las que comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Version preview: el autor advierte de que los pesos y la interfaz pueden cambiar antes de la version 1. Ha sido sustituida por alkove-spot-1 en Alkove 0.6; esta version se mantiene para Alkove 0.5 y anteriores, que la descargan en una revision fija.
- No realiza transcripcion de voz; esta explicitamente fuera de alcance.
- El rendimiento varia notablemente por idioma: la recall a 1 falsa alarma por hora va del 66,9 % en ingles al 91,3 % en catalan.
- El rumano esta soportado pero no se ha evaluado en la tabla de benchmarks por falta de datos suficientes en Common Voice.
- La deteccion depende de la fonetizacion previa de la palabra (alkove-lex o manual); errores en los fonemas afectan a la recall.
- Riesgo de falsas alarmas en mitad de frases; se mitiga con la opcion "only after a pause" y con umbrales por palabra.
- Los resultados de benchmarks son declarados por el autor y no estan verificados.
- Licencia Apache-2.0: permite uso comercial, pero el formato `.alk` y el motor son especificos de Alkove.
- Requiere audio de 16 kHz mono en float32 en tramas exactas de 480 muestras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alkove-ai/alkove-spot-1-preview
- Version sustituta: https://huggingface.co/alkove-ai/alkove-spot-1
- Modelo de fonetizacion: https://huggingface.co/alkove-ai/alkove-lex-1-preview
- Demo en el navegador: https://huggingface.co/spaces/alkove-ai/voice-isolation-wake-word
- Sitio de Alkove: https://alkove.ai
- Repositorio del motor: https://github.com/alkove-ai/alkove
- Motor (crates/engine): https://github.com/alkove-ai/alkove/tree/main/crates/engine
- Formato `.alk`: https://github.com/alkove-ai/alkove/blob/main/crates/engine/FORMAT.md
- SDK Android: https://github.com/alkove-ai/alkove/tree/main/android
- SDK iOS: https://github.com/alkove-ai/alkove/tree/main/ios
- Paquete npm: https://www.npmjs.com/package/alkove
- Paquete Python: https://pypi.org/project/alkove/
