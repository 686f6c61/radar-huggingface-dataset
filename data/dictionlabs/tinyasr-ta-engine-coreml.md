# DictionLabs/tinyasr-ta-engine-coreml

## Resumen

DictionLabs/tinyasr-ta-engine-coreml es una conversión a Core ML del paquete multilingüe `ta-te-kn-ml` del modelo TinyASR de Telegram, orientada a reconocimiento automático del habla en tamil sobre dispositivos Apple (iPhone, iPad y Mac). El modelo base es TelegramMessenger/TinyASR y esta versión ha sido producida por DictionLabs, sin que exista respaldo oficial de Telegram. El repositorio ocupa aproximadamente 0,1 GB y el paquete original convertido pesa 89 MB.

La conversión expande los pesos cuantizados a 4 bits del paquete original y los transforma a Core ML: el encoder se almacena en 8 bits con cómputo a 16 bits, mientras que los otros tres submodelos (Features, Prediction y Joint) se guardan en coma flotante de 32 bits. No se ha realizado ningún entrenamiento adicional. El modelo está pensado para ejecución en el Neural Engine de Apple y requiere iOS 17 o macOS 14.

Su relevancia radica en que permite desplegar reconocimiento de voz en tamil de forma local y sin conexión en hardware Apple, con un vocabulario de 4.127 tokens y procesamiento en ventanas de hasta 15 segundos, lo que lo hace adecuado para aplicaciones de dictado o subtitulado en dispositivos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de reconocimiento automático del habla basado en el paquete TinyASR de Telegram; componentes Features, Encoder, Prediction y Joint) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No aplica; ventana de audio de hasta 15 s por inferencia |
| Tipos de cuantizacion | Pesos del encoder en 8 bits con cómputo a 16 bits; Features, Prediction y Joint en 32 bits; paquete original en 4 bits |
| Idiomas soportados | Tamil (código `ta`); el paquete incluye también telugu, kannada y malayalam, pero solo se ha medido tamil |
| Licencia | Apache-2.0 (el archivo `check.wav` es CC BY 4.0) |
| Formato de pesos | Core ML (`.mlmodelc`): Features.mlmodelc, Encoder.mlmodelc, Prediction.mlmodelc, Joint.mlmodelc; vocabulario en `vocab.json` |

## Arquitectura y entrenamiento

El modelo deriva del paquete `ta-te-kn-ml.tzf.gz` de TelegramMessenger/TinyASR (revisión `0b8ad96c02`), que DictionLabs ha expandido desde pesos de 4 bits y convertido a Core ML. La arquitectura se divide en cuatro componentes: `Features.mlmodelc` transforma 15 segundos de audio a 16 kHz junto con su longitud en características; `Encoder.mlmodelc` convierte esas características en una fila cada 40 ms y se ejecuta en el Neural Engine con pesos de 8 bits; `Prediction.mlmodelc` y `Joint.mlmodelc` reciben los últimos seis tokens y una fila para producir el siguiente token, su probabilidad y los frames a saltar, ejecutándose en el procesador. El vocabulario contiene 4.127 tokens y el token blank es 4127. El paquete original incluía búsqueda por haz (beam search), detección de voz y finalización de texto que no se han incorporado a esta conversión.

Según la model card, los datos de entrenamiento son principalmente YODAS v3 de ESPnet, un corpus de audio de YouTube con licencias Creative Commons (CC BY 3.0). No se ha realizado entrenamiento adicional durante la conversión, por lo que no consta información sobre etapas de RLHF, DPO u otros ajustes posteriores en el material disponible. La inferencia utiliza lectura voraz (greedy) con una lógica de bucle específica: un blank avanza al menos un frame, hasta cinco tokens pueden permanecer en un mismo frame y después se avanza uno, y un último token que se prolonga más allá del final cuenta.

## Capacidades

- Reconocimiento automático del habla en tamil sobre dispositivos Apple, con procesamiento en ventanas de hasta 15 segundos de audio a 16 kHz.
- Procesamiento de grabaciones largas mediante ventanas solapadas: aproximadamente 9 segundos de audio nuevo por vez, cortando en puntos silenciosos y añadiendo 2 segundos de margen a ambos lados.
- Detección de ausencia de voz de facto: en 93 de 95 clips sin habla (silencio, ruido, calle, voces de café, metro) no produjo texto.
- Verificación de integridad del cómputo mediante el clip `check.wav` (8,5 s) y su transcripción de referencia en tamil.
- Soporte de selección de idioma en el encoder mediante un valor numérico (`language`), donde tamil corresponde a 0; el paquete incluye telugu, kannada y malayalam, aunque no se han medido.
- No dispone de búsqueda por haz, detección de voz ni finalización de texto propias: esos componentes del runtime de Telegram no se incluyen.
- No se documentan capacidades de tool calling, agentes, razonamiento multimodal ni otros idiomas distintos del tamil medido.

## Casos de uso

- Dictado en tamil en aplicaciones nativas de iOS y macOS: el modelo se integra como modelo Core ML en la app y se ejecuta en el Neural Engine sin conexión, aprovechando la ventana de 15 segundos para frases dictadas por turnos.
- Subtitulado local de grabaciones cortas en tamil: con clips de hasta 15 segundos y vocabulario de 4.127 tokens, puede transcribir mensajes de voz o notas de audio directamente en el dispositivo.
- Transcripción de audio en entornos sin conectividad: al ejecutarse en hardware Apple sin llamadas a servicios externos, es adecuado para escenarios de privacidad o zonas sin red.
- Aplicaciones de accesibilidad: conversión de voz a texto en tamil para usuarios con discapacidad auditiva en dispositivos iPhone o iPad, con procesamiento en tiempo real de fragmentos cortos.
- Procesamiento por lotes de grabaciones largas en Mac: usando el esquema de ventanas solapadas (unos 9 segundos de audio nuevo, corte en silencio y 2 segundos de margen), se pueden transcribir ficheros de 90 segundos o más, aunque con la cautela de empalmar correctamente el texto entre ventanas.
- Verificación en pipelines de despliegue: el clip `check.wav` permite validar tras la carga que el dispositivo calcula correctamente el modelo, útil como prueba de humo en procesos de publicación o actualización de apps.
- Prototipado de asistentes de voz bilingües: aunque solo se ha medido tamil, el selector de idioma del encoder abre la puerta a evaluar telugu, kannada o malayalam en el mismo paquete.

## Benchmarks y rendimiento

Mediciones publicadas en la model card (Neural Engine de un Mac, porcentaje de palabras incorrectas, lectura voraz):

| Prueba | Esta build | Runtime de Telegram (mismo paquete, voraz) |
|---|---|---|
| FLEURS test, 100 clips | 33,5 | 32,8 |
| FLEURS, 10 grabaciones de 90 s o más, clips unidos | 32,9 | 35,9 |

El runtime de Telegram leyó cada grabación en una sola pieza y sin su detección de voz; esta build procesa las grabaciones largas por ventanas. En 95 clips sin habla, 93 no generaron texto y 2 produjeron unas pocas palabras. En 72 grabaciones de más de 11 s se detectaron 3 fragmentos de 8 o más letras seguidos ausentes, mayoritariamente en las uniones entre ventanas de lectura. No se publican otras métricas de benchmarks estándar (por ejemplo MMLU, HumanEval o WER con normalización estándar) en la información disponible.

## Requisitos de hardware

- Ejecución en Neural Engine de Apple; la model card indica que solo se ha probado en un Mac.
- Requiere iOS 17 o macOS 14 como mínimo.
- Tamaño del repositorio: aproximadamente 0,1 GB; el paquete convertido pesa 89 MB.
- VRAM estimada: no disponible (no se indican requisitos de memoria del dispositivo); el encoder se ejecuta en 8 bits con cómputo en 16 bits y los otros tres modelos en 32 bits.
- GPU recomendadas: hardware Apple con Neural Engine (iPhone, iPad y Mac compatibles con iOS 17 o macOS 14); no se mencionan GPU NVIDIA/AMD.
- Opciones de despliegue: integración nativa mediante Core ML (`.mlmodelc`); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.
- No se indica compatibilidad con GPU de consumo no Apple.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/ventana | Rendimiento en tamil | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DictionLabs/tinyasr-ta-engine-coreml | No disponible | 15 s de audio por ventana | 33,5 % de palabras incorrectas en FLEURS test (100 clips) | Apache-2.0 | Hugging Face (Core ML) |
| TelegramMessenger/TinyASR (paquete `ta-te-kn-ml`) | No disponible | No disponible | 32,8 % de palabras incorrectas en FLEURS test (100 clips, lectura voraz) | Apache-2.0 | Hugging Face |
| Otros modelos ASR para tamil | No disponible | No disponible | No disponible | No disponible | No disponible |

El único punto de comparación documentado es el paquete original de Telegram, que obtiene resultados prácticamente idénticos en clips cortos (32,8 % frente a 33,5 %) y peores en grabaciones largas cuando se procesan en una sola pieza (35,9 % frente a 32,9 % en esta build con ventanas solapadas).

## Limitaciones y advertencias

- Solo se ha probado en un Mac; no se ha probado en iPhone ni con dictado real.
- El rendimiento medido corresponde a habla leída; en conversación espontánea los errores serán mayores.
- Tasa de error elevada en tamil: aproximadamente un tercio de las palabras incorrectas en FLEURS test.
- En grabaciones de más de 11 segundos se pierden fragmentos de 8 o más letras, sobre todo en las uniones entre ventanas de lectura; el solapamiento y el empalme del texto deben hacerse con cuidado.
- Una ventana que empieza dentro de una frase puede no producir texto hasta la siguiente, por lo que es necesario conservar lo que escuchó la ventana anterior tras el corte.
- No incorpora búsqueda por haz, detección de voz ni finalización de texto del runtime de Telegram.
- El paquete cubre cuatro idiomas (tamil, telugu, kannada y malayalam), pero solo se ha medido tamil; el rendimiento en los otros no está verificado.
- No es una versión oficial de Telegram y Telegram no la ha revisado ni respaldado.
- Riesgo de alucinación: 2 de 95 clips sin habla generaron unas pocas palabras.
- La licencia Apache-2.0 cubre los archivos del modelo; `check.wav` procede de FLEURS y está bajo CC BY 4.0, y los datos de entrenamiento declarados (YODAS v3) tienen atribución CC BY 3.0 por fuente.
- No hay datos sobre sesgos, latencia, consumo de memoria ni comportamiento en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DictionLabs/tinyasr-ta-engine-coreml
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset de entrenamiento (YODAS v3): https://huggingface.co/datasets/espnet/yodas3
- Dataset del clip de verificación (FLEURS): https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
