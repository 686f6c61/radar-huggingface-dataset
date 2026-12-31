# DictionLabs/tinyasr-sr-engine-coreml

## Resumen

TinyASR Serbian es una conversión a Core ML del paquete multilingüe `bg-sr-hr-bs-sl-mk` del modelo de reconocimiento automático del habla TinyASR, desarrollado por Telegram y reconvertido por DictionLabs para su ejecución en dispositivos Apple (iPhone, iPad y Mac). El modelo ocupa unos 81 MB en disco y está pensado para transcripción local en el dispositivo, con especial foco en serbio, aunque el paquete original cubre búlgaro, serbio, croata, bosnio, esloveno y macedonio.

La arquitectura subyacente de TinyASR no se detalla en la información disponible, si bien los ficheros publicados (`Features.mlmodelc`, `Encoder.mlmodelc`, `Prediction.mlmodelc` y `Joint.mlmodelc`) indican un esquema típico de reconocimiento con codificador, predicción y salida conjunta tipo RNN-T, con pasos de 40 ms. El vocabulario contiene 2.079 tokens. La conversión no añade entrenamiento: expande los pesos de 4 bits del original y los reempaqueta en Core ML, con el codificador en 8 bits (cómputo en 16 bits) y el resto de módulos en coma flotante de 32 bits.

Es relevante para desarrolladores que necesiten dictado o transcripción offline con baja huella de memoria en el ecosistema Apple, aprovechando el Neural Engine, y como ejemplo de portado de un modelo abierto de ASR a Core ML con artefactos de verificación incluidos (`check.wav`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (esquema encoder-prediction-joint, pasos de 40 ms) |
| Parametros totales | no disponible (modelo de 81 MB en disco) |
| Parametros activos | no aplica |
| Longitud de contexto | 15 s de audio por ventana; troceado con ~9 s de avance y 2 s de solape |
| Tipos de cuantizacion | Pesos originales en 4 bits; conversión: encoder en 8 bits (cómputo 16 bits), resto en float32 |
| Idiomas soportados | Serbio (medido); el paquete incluye búlgaro, serbio, croata, bosnio, esloveno y macedonio |
| Licencia | Apache-2.0 (`check.wav` bajo CC BY 4.0) |
| Formato de pesos | Core ML (`mlmodelc`) |

## Arquitectura y entrenamiento

El artefacto publicado se compone de cuatro modelos Core ML: `Features.mlmodelc`, que convierte hasta 15 s de audio a 16 kHz en características; `Encoder.mlmodelc`, que produce una fila cada 40 ms y está destinado al Neural Engine con pesos de 8 bits; y `Prediction.mlmodelc` y `Joint.mlmodelc`, que reciben los últimos seis tokens y una fila para predecir el siguiente token, su probabilidad y los fotogramas a saltar. El vocabulario (`vocab.json`) tiene 2.079 tokens, con el blank en la posición 2079. No se especifica la arquitectura interna del modelo original (transformer, convolucional u otra).

Esta versión no se ha entrenado: expande los pesos de 4 bits del paquete `bg-sr-hr-bs-sl-mk.tzf.gz` de TelegramMessenger/TinyASR, los convierte a Core ML y store el encoder en 8 bits. No incluye la búsqueda por haz, la detección de voz ni el postprocesado de texto del runtime original de Telegram. Según la model card, los datos de entrenamiento originales son principalmente YODAS v3 (corpus de audio de YouTube con licencias Creative Commons) de ESPnet. No se reportan detalles de fases de RLHF, DPO ni número de tokens de entrenamiento.

## Capacidades

- Reconocimiento automático del habla en serbio (latino o cirílico) sobre audio de 16 kHz mono.
- Soporte del paquete multilingüe `bg-sr-hr-bs-sl-mk`: búlgaro, serbio, croata, bosnio, esloveno y macedonio, seleccionando el idioma mediante el parámetro `language`.
- Procesado local en dispositivo con Core ML y aceleración por Neural Engine.
- Transcripción de grabaciones de hasta 15 s por ventana; el bucle de lectura indicado permite encadenar ventanas con solape para audios más largos.
- Verificación de la integridad de la ejecución mediante `check.wav` y su transcripción de referencia.
- Salida con probabilidades por token y fotogramas a saltar, útil para controlar la decodificación.
- No incluye detección de voz ni corrección de texto; esas funciones deben añadirse en la aplicación.

## Casos de uso

- Dictado offline en iPhone, iPad y Mac: la aplicación captura audio de 16 kHz y llama a los modelos Core ML sin conexión, con un tamaño de 81 MB que cabe sin problemas en el almacenamiento de la app.
- Notas de voz en aplicaciones locales: trocear grabaciones en ventanas de hasta 15 s con avance de ~9 s y solape de 2 s, y unir las transcripciones gestionando los cortes con cuidado según las indicaciones de la model card.
- Subtitulado o transcripción de contenido en serbio en Mac: procesar lotes de clips mediante el bucle de lectura y la decodificación greedy para obtener texto en alfabeto latino o cirílico.
- Prototipado de pipelines ASR en el ecosistema Apple: usar `check.wav` tras cargar los modelos para comprobar que el dispositivo ejecuta correctamente el encoder, la predicción y la joint.
- Investigación sobre cuantización y portabilidad de ASR: comparar el rendimiento de la conversión Core ML (encoder 8 bits) frente al runtime de Telegram sobre los mismos paquetes de prueba publicados.
- Integración en apps de accesibilidad o herramientas de productividad: transcripción de comandos de voz cortos con un modelo ligero y en local, evitando enviar audio a servidores externos.

## Benchmarks y rendimiento

Tasa de palabras erróneas (%) en el Neural Engine de un Mac con decodificación greedy, en alfabeto latino:

| Prueba | Esta compilación | Runtime de Telegram (mismo paquete, greedy) |
|---|---|---|
| FLEURS test, 100 clips | 6,8 | 6,6 |
| Common Voice 17 test, 100 clips | 6,7 | 7,0 |
| Common Voice, 12 grabaciones de un hablante (~90 s unidas) | 8,6 | 10,2 |
| FLEURS, 10 grabaciones de ~90 s unidas | 7,2 | 12,3 |

Adicionalmente, de 95 clips sin habla (silencio, ruido, calle, voces de café, metro), 81 no produjeron texto y 14 devolvieron unas pocas palabras. Los números anteriores se midieron con el esquema de troceado y bucle de lectura descrito en la model card.

## Requisitos de hardware

- Dispositivo Apple con iOS 17 o macOS 14 como mínimo, según la model card.
- Uso previsto del Neural Engine para el encoder (pesos de 8 bits, cómputo en 16 bits); el resto de módulos en float32.
- Huella en disco de 81 MB para los modelos y el clip de verificación (repositorio de 0,1 GB).
- No se proporcionan estimaciones de VRAM ni de consumo de memoria en ejecución.
- No se indican opciones de despliegue alternativas (vLLM, llama.cpp, Ollama o TGI): el formato Core ML está orientado a dispositivos Apple.
- Latencia y throughput no disponibles; las mediciones publicadas son de precisión, no de velocidad.

## Comparativa con modelos similares

| Modelo | Tamaño | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| TinyASR Serbian (esta conversión) | 81 MB | Serbio (medido); paquete de 6 idiomas | Apache-2.0 | Core ML, Hugging Face |
| TelegramMessenger/TinyASR (original) | paquete 4 bits, tamaño por confirmar en su card | Búlgaro, serbio, croata, bosnio, esloveno, macedonio | Apache-2.0 | Runtime propio de Telegram, Hugging Face |
| Otras alternativas de ASR en serbio | no disponible | no disponible | no disponible | no disponible |

La comparativa de rendimiento directa con el original de Telegram es la de la tabla de benchmarks: en clips cortos (FLEURS, 100 clips) ambos rondan el 6,6-6,8 % de error, mientras que en grabaciones largas unidas la conversión Core ML mejora al original (8,6 frente a 10,2 y 7,2 frente a 12,3).

## Limitaciones y advertencias

- Solo se ha probado en un Mac; no se ha validado en iPhone ni con dictado real.
- Las métricas corresponden a habla leída; la conversación espontánea producirá más errores.
- En grabaciones de más de 11 s puede omitir palabras en la unión de ventanas: 7 casos en 70 grabaciones.
- Puede generar "Hvala." ante audio sin habla; conviene anteponer una comprobación de voz.
- Solo se ha medido el serbio; el resto de idiomas del paquete no está cuantificado en este repositorio.
- La conversión no es una publicación oficial de Telegram y Telegram no la ha revisado ni respaldado.
- No incluye detección de voz, búsqueda por haz ni postprocesado de texto; hay que implementarlos en la aplicación.
- El uso de los datos de entrenamiento originales está sujeto a las condiciones de YODAS v3 y sus fuentes; el clip `check.wav` tiene licencia CC BY 4.0 independiente.
- Requiere iOS 17 o macOS 14; no es ejecutable fuera del ecosistema Apple en este formato.

## Enlaces

- Hugging Face: https://huggingface.co/DictionLabs/tinyasr-sr-engine-coreml
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset de entrenamiento original (YODAS v3): https://huggingface.co/datasets/espnet/yodas3
- Dataset de verificación (FLEURS): https://huggingface.co/datasets/google/fleurs
- Licencia Apache-2.0: https://creativecommons.org/licenses/by/3.0/ (atribución de YODAS v3) y https://creativecommons.org/licenses/by/4.0/ (CC BY 4.0 para `check.wav`)
