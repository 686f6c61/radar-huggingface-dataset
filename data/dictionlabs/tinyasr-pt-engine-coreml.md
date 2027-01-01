# DictionLabs/tinyasr-pt-engine-coreml

## Resumen

TinyASR Portuguese for Core ML es una adaptación no oficial del modelo de reconocimiento automático de voz TinyASR de Telegram, centrada exclusivamente en el idioma portugués y empaquetada en formato Core ML para su ejecución en dispositivos Apple. La conversión ha sido realizada por DictionLabs a partir del paquete de 4 bits `en-es-it-pt.tzf.gz` publicado por Telegram en el repositorio `TelegramMessenger/TinyASR`, del que se ha eliminado el soporte para otros idiomas (salvo el inglés) y se ha integrado el portugués como idioma principal.

El objetivo es ofrecer un modelo de ASR extremadamente compacto (73 MB) que pueda descargarse y ejecutarse íntegramente en el Neural Engine de un iPhone, iPad o Mac sin necesidad de conectividad ni de modelos de varios cientos de megabytes. El modelo base TinyASR de Telegram es un sistema de reconocimiento de voz de tipo streaming, con un encoder cuyas salidas se generan cada 40 ms y un decodificador basado en predicción conjunta (prediction network + joint network) con vocabulario de 2.079 tokens.

La relevancia actual radica en la demanda de ASR local y privado en dispositivos de consumo; este modelo demuestra que es posible obtener una tasa de error cercana a la de modelos mucho más grandes (7,5 % de palabras erróneas en FLEURS test) con una huella de apenas 73 MB, a costa de limitar la entrada a ventanas de 15 segundos y de renunciar a funciones auxiliares como la detección de voz o el beam search de Telegram.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder + decoder con prediction network y joint network (estilo RNN-T/transducer), convertido a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 15 segundos de audio por ventana (16 kHz mono) |
| Tipos de cuantizacion | Pesos de encoder en 8 bits con computo en 16 bits; resto de modelos en float32; pesos originales expandidos desde 4 bits |
| Idiomas soportados | Portugues (con capacidad residual de escritura en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (`.mlmodelc`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un modelo de reconocimiento automático de voz de tipo transducer (RNN-T), con cuatro componentes separados en Core ML: `Features.mlmodelc` (extracción de características a partir de 15 s de audio a 16 kHz y su longitud), `Encoder.mlmodelc` (produce una fila por cada 40 ms de audio, con pesos en 8 bits y computo en 16 bits, destinado al Neural Engine), `Prediction.mlmodelc` y `Joint.mlmodelc` (toman los dos últimos tokens y una fila del encoder y devuelven el siguiente token, su probabilidad y los frames a saltar). El vocabulario consta de 2.079 tokens y el token blank tiene el índice 2079.

No se ha realizado ningún entrenamiento adicional en esta conversión: los pesos del encoder y del decoder provienen del paquete de 4 bits de Telegram (`models/en-es-it-pt.tzf.gz`), del que se han expandido los pesos cuantizados, se ha integrado el portugués y se han eliminado los tokens de los otros idiomas excepto el inglés. Los datos de entrenamiento originales, según Telegram, provienen principalmente de YODAS v3 (corpus de audio de YouTube con licencia Creative Commons, CC BY 3.0). No se ha aplicado RLHF ni DPO específico en esta adaptación; Telegram ha documentado el uso de beam search, detección de voz y acabado de texto en su runtime, pero estas funciones no están incluidas en esta build.

## Capacidades

- Reconocimiento automático de voz en portugués sobre clips de hasta 15 segundos.
- Procesamiento de grabaciones más largas mediante solapamiento de ventanas de unos 9 segundos con 2 segundos de contexto a cada lado, cortadas en puntos silenciosos.
- Decodificación greedy con un bucle de lectura concreto: el blank avanza al menos un frame, un token permanece en su frame y tras tres tokens en el mismo frame se avanza uno.
- Escritura residual de inglés: el vocabulario conserva tokens ingleses, aunque el modelo está orientado al portugués.
- Ejecución en el Neural Engine de Apple, lo que permite inferencia local sin red.
- Verificación de integridad de cómputo mediante el clip `check.wav` incluido (9,0 s), cuya transcripción esperada es: "A umidade das mãos reage com as camadas externas, o que causa uma sensação estranha e forma um tipo de concha."
- Sin soporte de tool calling, agentes, visión, audio de entrada distinto a voz o razonamiento multi-paso.
- Sin detección de voz (VAD), beam search ni post-procesado de texto.

## Casos de uso

- Dictado por voz en aplicaciones iOS y macOS: el modelo cabe en 73 MB y se ejecuta en el Neural Engine, lo que permite dictado local y privado en iPhone, iPad y Mac sin enviar audio a la nube, siempre que las grabaciones se segmenten en ventanas de 15 s.
- Transcripción de notas de voz cortas: mensajes de voz de apps de mensajería suelen durar menos de 15 s, por lo que encajan directamente en la ventana del modelo sin necesidad de segmentación ni solapamiento.
- Subtitulado offline de clips cortos en portugués: para vídeos de duración reducida (por ejemplo, stories o clips de redes sociales de hasta 15 s) el modelo puede generar subtítulos sin conexión en dispositivos Apple.
- Asistente de voz en apps de accesibilidad: personas con dificultades motoras pueden dictar texto en portugués en un dispositivo Apple sin depender de servicios externos, gracias a la inferencia local y a la baja huella de memoria.
- Registro de voz en aplicaciones de campo sin conectividad: escenarios como inspección técnica o toma de notas en entornos sin red, donde un iPhone o iPad puede transcribir grabaciones cortas en portugués y almacenar el texto localmente.
- Validación de pipeline de ASR en dispositivos Apple: el clip `check.wav` incluido permite a una app comprobar tras la carga que el cómputo del modelo es correcto en el dispositivo, útil como prueba de humo en integración continua o en instalaciones de campo.
- Prototipado de experiencias de voz en Swift: al estar empaquetado como Core ML, se integra directamente en Xcode y permite a desarrolladores evaluar calidad de transcripción portuguesa antes de invertir en modelos más grandes.

## Benchmarks y rendimiento

Resultados medidos en el Neural Engine de un Mac, con porcentaje de palabras erróneas y decodificación greedy:

| Prueba | Esta build | Runtime de Telegram (mismo paquete, greedy) | Parakeet Ultra (~630 MB) |
|---|---|---|---|
| FLEURS test, 100 clips | 7,5 | 7,6 | 4,4 |
| FLEURS, 10 grabaciones de ~90 s, clips unidos | 9,9 | 10,7 | 4,9 |

Notas adicionales: el runtime de Telegram leyó cada grabación en una sola pieza y sin su detección de voz; esta build lee grabaciones largas por ventanas. En 90 de 95 clips sin habla (silencio, ruido, calle, voces de cafetería, metro) no se produjo texto; los otros 5 devolvieron algunas palabras.

No se han publicado resultados de benchmarks adicionales (por ejemplo, WER por idioma o MMLU) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño del repositorio es de 0,1 GB y el paquete pesa 73 MB, por lo que la huella de memoria es muy reducida y apta para dispositivos de consumo.
- GPU recomendadas: Neural Engine de Apple (iPhone, iPad, Mac); el encoder está específicamente destinado al Neural Engine. No se documenta soporte en GPU NVIDIA.
- Compatibilidad con GPU de consumo: sí, en el sentido de que está pensado para hardware Apple de consumo (iPhone, iPad, Mac); no se indica compatibilidad con RTX 4090, A100 o H100.
- Opciones de despliegue: Core ML exclusivamente (`.mlmodelc`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de sistema: iOS 17 o macOS 14.
- Latencia y throughput: no disponibles. Solo se indica que el encoder produce una fila cada 40 ms de audio.
- Estado de pruebas: probado únicamente en un Mac; no se ha probado en iPhone ni con dictado real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | WER FLEURS (portugues) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR Portuguese for Core ML (esta build) | no disponible (73 MB en disco) | 15 s por ventana | 7,5 % (100 clips) / 9,9 % (90 s) | Apache-2.0 | Hugging Face (DictionLabs) |
| TinyASR de Telegram (runtime original, mismo paquete) | no disponible | Sin límite de 15 s documentado en el runtime | 7,6 % (100 clips) / 10,7 % (90 s) | Apache-2.0 | Hugging Face (TelegramMessenger) |
| Parakeet Ultra | no disponible (~630 MB en disco) | no disponible | 4,4 % (100 clips) / 4,9 % (90 s) | no disponible | no disponible |

## Limitaciones y advertencias

- Solo se ha probado en un Mac; no hay validación en iPhone, iPad ni con dictado real, por lo que el comportamiento en producción móvil es incierto.
- Las métricas corresponden a habla leída; en conversación libre el número de errores será mayor.
- Requiere iOS 17 o macOS 14 como mínimo.
- Limitación de longitud: máximo 15 s por ventana; las grabaciones largas deben segmentarse con solapamiento (unos 9 s de audio nuevo y 2 s de contexto a cada lado) y cortarse en puntos silenciosos, lo que introduce complejidad en la integración.
- Riesgo de alucinación en clips sin habla: en 5 de 95 clips sin voz el modelo generó algunas palabras; en producción conviene añadir un VAD externo.
- No incluye beam search, detección de voz ni acabado de texto del runtime de Telegram, lo que puede penalizar la calidad frente a la versión oficial.
- No es una versión oficial de Telegram y Telegram no la ha revisado ni respaldado.
- Idioma limitado: portugués como idioma principal, con capacidad residual de inglés; no se garantiza el rendimiento en otros idiomas.
- El clip `check.wav` está bajo licencia CC BY 4.0, distinta de la licencia Apache-2.0 de los pesos del modelo; los datos de entrenamiento originales proceden de YODAS v3 bajo CC BY 3.0.
- No se documentan sesgos específicos del modelo, aunque al derivar de datos de YouTube pueden heredarse sesgos de acento, género o registro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DictionLabs/tinyasr-pt-engine-coreml
- Modelo base TinyASR de Telegram: https://huggingface.co/TelegramMessenger/TinyASR
- Copia del paquete fuente: https://huggingface.co/DictionLabs/TinyASR
- Dataset YODAS v3: https://huggingface.co/datasets/espnet/yodas3
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
