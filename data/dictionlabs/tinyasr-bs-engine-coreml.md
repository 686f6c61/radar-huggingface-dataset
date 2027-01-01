# DictionLabs/tinyasr-bs-engine-coreml

## Resumen

TinyASR Bosnian for Core ML es una conversión no oficial del paquete multilingüe `bg-sr-hr-bs-sl-mk` de TinyASR, desarrollado por Telegram, realizada por DictionLabs para su ejecución en dispositivos Apple mediante Core ML. El modelo resuelve el reconocimiento automático de voz (ASR) en bosnio sobre iPhone, iPad y Mac, aprovechando el Neural Engine, y ocupa 81 MB en disco.

Se trata de un modelo de reconocimiento de voz de pequeño tamaño derivado de `TelegramMessenger/TinyASR` (commit `0b8ad96c02`), cuyos pesos originales en 4 bits se expandieron y convirtieron a Core ML sin entrenamiento adicional. El encoder se almacena con pesos en 8 bits (cómputo en 16 bits) y el resto de componentes en coma flotante de 32 bits. La relevancia actual radica en que permite dictado y transcripción local en el ecosistema Apple sin depender de la nube, aunque solo el bosnio ha sido medido por el autor de la conversión.

No incluye el beam search, la detección de voz ni el postprocesado de texto del runtime original de Telegram; el vocabulario consta de 2.079 tokens con el token en blanco en la posición 2079.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de reconocimiento automático de voz tipo encoder + prediction/joint (familia TinyASR) convertido a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de hasta 15 s por pasada; para grabaciones largas, ventanas de ~9 s con 2 s de solape a ambos lados |
| Tipos de cuantizacion | Pesos originales en 4 bits expandidos; encoder con pesos en 8 bits y cómputo en 16 bits; resto de modelos en float32 |
| Idiomas soportados | Bosnio (medido); el paquete base cubre búlgaro, serbio (dos alfabetos), croata, bosnio, esloveno y macedonio. El código de idioma para bosnio es 4 |
| Licencia | Apache-2.0 (el archivo `check.wav` es CC BY 4.0) |
| Formato de pesos | Core ML (`.mlmodelc`), más `vocab.json` |

## Arquitectura y entrenamiento

El modelo es una conversión a Core ML del paquete `bg-sr-hr-bs-sl-mk` de TelegramMessenger/TinyASR. La canalización se divide en cuatro componentes: `Features.mlmodelc` (convierte 15 s de audio a 16 kHz en características, pensado para el procesador), `Encoder.mlmodelc` (produce una fila cada 40 ms con pesos en 8 bits, pensado para el Neural Engine), y `Prediction.mlmodelc` y `Joint.mlmodelc` (toman los últimos seis tokens y una fila para predecir el siguiente token, su probabilidad y los frames a saltar; se ejecutan en el procesador). El bucle de lectura avanza al menos un frame por cada token en blanco, permite hasta cinco tokens en un mismo frame y contabiliza un último token que se prolongue más allá del final.

No hubo entrenamiento en esta conversión: los pesos de 4 bits se expandieron y se transformaron a Core ML. Según Telegram, los datos de entrenamiento provienen principalmente de YODAS v3 (corpus de audio de YouTube con licencias Creative Commons, de ESPnet, bajo CC BY 3.0), aunque no se detallan el número de tokens, la composición exacta del dataset ni si se empleó RLHF o DPO. El archivo de verificación `check.wav` (8,3 s) procede de FLEURS (bosnio, conjunto de test, frase 1781, archivo `1089695855661261804.wav`, CC BY 4.0), con transcripción: "Madagaskar je daleko najveći i predstavlja kontinent za sebe kada se radi o divljini."

## Capacidades

- Transcripción de voz a texto en bosnio para clips de hasta 15 s por pasada.
- Procesamiento de grabaciones largas mediante ventanas de ~9 s con 2 s de contexto a ambos lados, cortando en zonas silenciosas.
- Selección de idioma mediante un entero en el encoder (bosnio = 4); el paquete base soporta además búlgaro, serbio en dos alfabetos, croata, esloveno y macedonio.
- Ejecución local en el Neural Engine de Apple con pesos en 8 bits en el encoder.
- Verificación de integridad del cómputo en dispositivo mediante `check.wav` tras la carga.
- No incluye beam search, detección de voz ni postprocesado de texto (componentes excluidos de la conversión).
- Tool calling, agentes, multilingüismo amplio, visión o audio generativo: no disponibles en esta versión.

## Casos de uso

- Dictado local en macOS e iOS: integración de `Features.mlmodelc`, `Encoder.mlmodelc`, `Prediction.mlmodelc` y `Joint.mlmodelc` en una app para transcribir voz a texto sin salida a la nube, aprovechando el Neural Engine en equipos con macOS 14 o iOS 17.
- Transcripción de notas de voz cortas: clips de hasta 15 s (mensajes, recordatorios, notas de reunión breves) encajan directamente en la ventana del encoder sin segmentación adicional.
- Procesamiento de grabaciones largas por ventanas: dividir audio de 90 s o más en segmentos de ~9 s con 2 s de solape cortando en zonas silenciosas; el autor midió una tasa de error del 9,7 % en este modo frente al 17,4 % del runtime de Telegram sin detección de voz.
- Aplicaciones de accesibilidad en dispositivos Apple: subtítulos y voz a texto en bosnio ejecutados en local, sin dependencias de red ni de servicios externos.
- Verificación de entorno en producción: usar `check.wav` con la transcripción esperada para validar que el dispositivo calcula correctamente el modelo tras la carga.
- Prototipos de ASR multilingüe: aunque solo el bosnio está medido, el paquete base cubre búlgaro, serbio, croata, esloveno y macedonio mediante el parámetro `language`, útil para experimentar con idiomas de la región balcánica.
- Transcripción offline en campo: para entornos sin conectividad (inspecciones, entrevistas) en Mac o iPad con Neural Engine, donde el tamaño de 81 MB y la ejecución local reducen requisitos de infraestructura.

## Benchmarks y rendimiento

Medido en el Neural Engine de un Mac, con tasa de palabras incorrectas en % y lectura greedy:

| Prueba | Esta conversión | Runtime de Telegram (mismo paquete, greedy) |
|---|---|---|
| FLEURS test, 100 clips | 9,3 | 8,8 |
| FLEURS, 10 grabaciones de 90 s o más, clips unidos | 9,7 | 17,4 |

Prueba de audio sin voz (silencio, ruido, calle, voces de café, metro): 16 de 95 clips no produjeron texto; los otros 79 generaron algunas palabras. No hay más resultados de benchmarks publicados en la información disponible.

## Requisitos de hardware

- Dispositivos Apple con Neural Engine: iPhone, iPad y Mac. El autor indica iOS 17 o macOS 14 como requisito mínimo.
- Tamaño en disco: 81 MB (0,1 GB de repo).
- VRAM o memoria equivalente: no disponible de forma explícita; con pesos de encoder en 8 bits y resto en float32 el modelo está diseñado para ejecución en dispositivo en el Neural Engine.
- GPU dedicada (A100, H100, RTX 4090): no aplica; el formato es Core ML para Apple.
- Despliegue: integración directa de los `.mlmodelc` en apps de Apple; no se indican soportes para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles; solo se indica que el encoder corre en el Neural Engine y el resto en el procesador.
- Solo probado en un Mac; no consta prueba en iPhone ni con dictado real.

## Comparativa con modelos similares

| Modelo | Tamaño | Idiomas | Licencia | Uso en Apple | Estado |
|---|---|---|---|---|---|
| DictionLabs/tinyasr-bs-engine-coreml | 81 MB | Bosnio (medido); paquete base con 6 idiomas balcánicos | Apache-2.0 | Core ML (Neural Engine) | Conversión no oficial, 0 descargas |
| TelegramMessenger/TinyASR (paquete `bg-sr-hr-bs-sl-mk`) | 4 bits, tamaño no disponible | Búlgaro, serbio, croata, bosnio, esloveno, macedonio | Apache-2.0 | No nativo; requiere runtime de Telegram | Modelo original oficial |
| Otros modelos ASR de Apple (por ejemplo Whisper en Core ML) | no disponible | no disponible | no disponible | Core ML | no disponible |

La comparativa se limita al modelo base; no hay datos sobre otros conversores comparables en la información disponible.

## Limitaciones y advertencias

- Solo probado en Mac; no se ha probado en iPhone ni con dictado real.
- Las métricas de error corresponden a habla leída; en conversación libre aumentarán los errores.
- En 66 grabaciones de más de 11 s faltan 9 fragmentos de 8 o más letras seguidas, sobre todo en las uniones entre ventanas de lectura.
- Inserta frases cortas en sonidos sin habla: 79 de 95 clips, con "Hvala." como caso más frecuente. Requiere una comprobación de voz previa.
- Ventana máxima de 15 s por pasada; las grabaciones más largas exigen segmentación externa.
- Solo el bosnio ha sido medido; el resto de idiomas del paquete base no está validado en esta conversión.
- Es una conversión no oficial: Telegram no la ha revisado ni respaldado.
- No incorpora beam search, detección de voz ni postprocesado del runtime de Telegram.
- Riesgo de alucinación en segmentos sin voz; no se dispone de datos sobre sesgos más allá de los resultados de audio sin habla.
- Licencia Apache-2.0 para los archivos del modelo, CC BY 4.0 para `check.wav`; los datos de entrenamiento originales provienen de YODAS v3 bajo CC BY 3.0, lo que exige mantener la atribución correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DictionLabs/tinyasr-bs-engine-coreml
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset YODAS v3: https://huggingface.co/datasets/espnet/yodas3
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
