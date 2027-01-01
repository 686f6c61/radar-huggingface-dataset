# DictionLabs/tinyasr-he-engine-coreml

## Resumen

TinyASR Hebrew for Core ML es una conversión a Core ML del paquete en hebreo (`he`) de TinyASR, un modelo de reconocimiento automático del habla desarrollado por Telegram. Lo publica DictionLabs como conversión propia, no oficial, orientada a la inferencia local en iPhone, iPad y Mac mediante el Neural Engine de Apple. El repositorio ocupa 0,1 GB y el modelo convertido pesa unos 85 MB, lo que lo hace apto para aplicaciones móviles con restricciones de tamaño.

El modelo resuelve la transcripción de voz en hebreo en dispositivo, sin depender de servicios en la nube. Se distribuye como un conjunto de cuatro artefactos Core ML (`Features`, `Encoder`, `Prediction` y `Joint`), un vocabulario de 3.103 tokens y un clip de verificación (`check.wav`) para comprobar que el dispositivo calcula correctamente. La conversión no incluye la búsqueda por haz, la detección de voz ni el postprocesado de texto del runtime original de Telegram.

Es relevante porque demuestra la viabilidad de ejecutar ASR neuronal de código abierto en hardware Apple de consumo con pesos cuantizados, y porque publica métricas de error medidas en el Neural Engine de un Mac junto con las limitaciones conocidas de la ventana de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR neuronal; el repositorio describe un codificador que produce una fila cada 40 ms y un decodificador conjunto con `Prediction` y `Joint`) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Ventana de audio de hasta 15 s por inferencia; ventana deslizante de unos 9 s de audio nuevo con 2 s de solape a ambos lados para grabaciones largas |
| Tipos de cuantizacion | Pesos de 4 bits expandidos en el paquete original; en esta conversion el codificador almacena pesos en 8 bits con computo en 16 bits y los otros tres modelos en coma flotante de 32 bits |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | Apache-2.0 (los archivos del modelo); `check.wav` bajo CC BY 4.0 |
| Formato de pesos | Core ML (`.mlmodelc`), más `vocab.json` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base. Lo que sí se documenta es la descomposición en cuatro grafos Core ML: `Features.mlmodelc` convierte 15 s de audio a 16 kHz junto con su longitud en características; `Encoder.mlmodelc` transforma esas características en una fila cada 40 ms y está destinado al Neural Engine; `Prediction.mlmodelc` y `Joint.mlmodelc` reciben los últimos seis tokens y una fila para producir el siguiente token, su probabilidad y los fotogramas a saltar, y se ejecutan en el procesador. El vocabulario tiene 3.103 tokens, con el token en blanco en la posición 3103.

El entrenamiento original corresponde a `TelegramMessenger/TinyASR` en la revisión `0b8ad96c02`, del que se tomó el paquete de 4 bits `models/he.tzf.gz`. Según declara Telegram, los datos de entrenamiento proceden principalmente de YODAS v3 de ESPnet, un corpus de audio de YouTube con licencias Creative Commons (CC BY 3.0). La conversión de DictionLabs no realiza ningún entrenamiento adicional: expande los pesos de 4 bits, convierte a Core ML y ajusta las precisiones descritas arriba. No se indica si el modelo base utilizó RLHF, DPO ni ningún otro método de alineación.

## Capacidades

- Reconocimiento automático del habla en hebreo sobre audio de 16 kHz mono, en ventanas de hasta 15 s.
- Decodificación greedy con reglas de avance documentadas: el token en blanco avanza al menos un fotograma, hasta cinco tokens pueden permanecer en el mismo fotograma y un último token que se prolonga más allá del final cuenta.
- Procesamiento de grabaciones largas mediante ventanas deslizantes de unos 9 s de audio nuevo con 2 s de solape, cortando en puntos silenciosos.
- Rechazo razonable de audio sin voz: en 95 clips sin habla (silencio, ruido, calle, voces de cafetería, metro) no produjo texto en 92 de ellos.
- Ejecución en dispositivo con el Neural Engine en iOS 17 o macOS 14.
- No incluye búsqueda por haz, detección de voz ni postprocesado de texto del runtime de Telegram.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Dictado en aplicaciones de iOS y macOS: el modelo ocupa unos 85 MB y se ejecuta en el Neural Engine, por lo que puede integrarse en una app de notas para transcribir fragmentos de hasta 15 s sin conexión a la red.
- Transcripción de notas de voz largas: aplicando la ventana deslizante documentada (9 s nuevos con 2 s de solape), una app puede procesar grabaciones de varios minutos con coste constante de memoria.
- Subtitulado local de vídeo en hebreo: el modelo puede transcribir pistas de audio extraídas a 16 kHz mono en el propio dispositivo, evitando enviar contenido a servicios externos por motivos de privacidad.
- Verificación de integridad en la instalación de la app: el clip `check.wav` (8,3 s, FLEURS hebreo, frase 1956) permite comparar la salida del dispositivo con el texto de referencia al cargar el modelo y detectar conversiones o versiones defectuosas.
- Automatización de accesibilidad: transcripción de voz a texto para usuarios con dificultades motoras o auditivas en apps nativas de Apple, con requisito de iOS 17 o macOS 14.
- Procesamiento por lotes en Mac de archivos de audio en hebreo: dado que la conversión se midió en el Neural Engine de un Mac, es viable ejecutar transcripciones masivas offline en ese entorno.
- Filtrado de audio sin voz: las métricas de rechazo (92 de 95 clips sin habla sin texto) permiten usar el modelo como etapa previa para descartar segmentos silenciosos o ruidosos antes de un pipeline mayor.

## Benchmarks y rendimiento

Los datos publicados corresponden al porcentaje de palabras erróneas con decodificación greedy, medidos en el Neural Engine de un Mac:

| Prueba | Esta conversion | Runtime de Telegram, mismo paquete, greedy |
|---|---|---|
| FLEURS test, 100 clips | 20,1 % | 20,7 % |
| FLEURS, 10 grabaciones de 90 s o más, clips unidos | 21,2 % | 21,7 % |

Nota de la model card: el runtime de Telegram leyó cada grabación completa, sin su detección de voz, mientras que esta conversión procesa las grabaciones largas por ventanas.

Prueba complementaria: en 95 clips sin habla, 92 no generaron texto y 3 produjeron unas pocas palabras. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks; no aplican a un modelo de ASR.

## Requisitos de hardware

- El repositorio ocupa 0,1 GB y el modelo convertido unos 85 MB, por lo que el peso en memoria es reducido frente a modelos ASR de mayor tamaño.
- Diseñado para el Neural Engine de Apple: ejecución en iPhone, iPad y Mac. La model card solo documenta pruebas en un Mac; no se ha probado en iPhone.
- Requiere iOS 17 o macOS 14 como mínimo.
- No se especifican GPU alternativas (A100, H100, RTX 4090); el artefacto es Core ML y no se distribuye en formatos como GGUF o safetensors.
- Opciones de despliegue: Core ML en apps nativas de Apple. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. La única referencia temporal indirecta es la ventana de 15 s por inferencia y la emisión de una fila de salida cada 40 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR Hebrew Core ML (esta conversion) | No disponible | Ventana de 15 s; ventana deslizante de 9 s + 2 s de solape | 20,1 % WER en FLEURS test (100 clips, greedy, Neural Engine) | Apache-2.0 (pesos); CC BY 4.0 en `check.wav` | Hugging Face, Core ML |
| TelegramMessenger/TinyASR (`models/he.tzf.gz`) | No disponible | Paquete original; el runtime de Telegram lee la grabación completa | 20,7 % WER en FLEURS test con greedy; 21,7 % en grabaciones largas | Apache-2.0 | Hugging Face |
| Otros modelos ASR en hebreo o Core ML | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es frente al paquete original de Telegram, que mejora ligeramente en ambas pruebas (0,6 y 0,5 puntos porcentuales de WER a favor de la conversión). No se han publicado comparaciones con Whisper u otros modelos ASR en la información disponible.

## Limitaciones y advertencias

- Solo se ha probado en un Mac. No se ha probado en iPhone ni con dictado real.
- Las métricas corresponden a habla leída; la conversación espontánea producirá más errores que el 20,1 % medido.
- En 39 grabaciones de más de 11 s se pierden 11 fragmentos de 8 o más letras consecutivas, en su mayoría en las uniones entre ventanas de lectura.
- Una ventana que empieza a mitad de frase puede no escribir nada hasta la siguiente, por lo que el empalme de ventanas debe hacerse con cuidado: cuando el texto de una ventana empieza después de su corte, hay que conservar lo que la ventana anterior oyó después de ese corte.
- No incluye la detección de voz, la búsqueda por haz ni el postprocesado de texto del runtime de Telegram; la calidad depende del bucle de lectura implementado en la aplicación.
- Es una conversión propia de DictionLabs, no una publicación oficial de Telegram, y Telegram no la ha revisado ni respaldado.
- Licencia Apache-2.0 en los archivos del modelo; el clip `check.wav` queda bajo CC BY 4.0 y requiere atribución a Google FLEURS. Los datos de entrenamiento del modelo base proceden de YODAS v3 (CC BY 3.0), con atribución por fuente según su dataset card.
- Riesgo de alucinación: en 3 de 95 clips sin habla el modelo emitió algunas palabras, por lo que conviene filtrar salidas en escenarios de audio ruidoso.
- Idioma limitado a hebreo; no hay soporte multilingüe declarado.
- Requiere iOS 17 o macOS 14; no funciona en versiones anteriores del sistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DictionLabs/tinyasr-he-engine-coreml
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset de entrenamiento (YODAS v3): https://huggingface.co/datasets/espnet/yodas3
- Dataset del clip de verificación (FLEURS): https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
