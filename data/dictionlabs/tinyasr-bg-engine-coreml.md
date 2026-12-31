# DictionLabs/tinyasr-bg-engine-coreml

## Resumen

TinyASR Bulgarian for Core ML es una conversión a Core ML del paquete multilingüe `bg-sr-hr-bs-sl-mk` del modelo TinyASR de TelegramMessenger, orientada a reconocimiento automático del habla (ASR) en búlgaro sobre dispositivos Apple (iPhone, iPad y Mac). Lo publica DictionLabs como conversión propia, sin entrenamiento adicional y sin respaldo oficial de Telegram. El resultado ocupa aproximadamente 81 MB en disco y se distribuye en formato Core ML con pesos cuantizados, lo que permite ejecutar inferencia en el Neural Engine de Apple.

El modelo resuelve transcripción de voz en local, sin depender de servicios en la nube, para aplicaciones iOS y macOS que necesitan dictado o subtitulado en búlgaro con una huella de memoria reducida. Su relevancia actual radica en que expone un runtime Core ML autocontenido (features, encoder, predicción y joint) acompañado de un clip de verificación (`check.wav`) para validar que el dispositivo calcula correctamente.

La información disponible no detalla el número de parámetros ni la arquitectura interna del modelo base; solo se documenta el proceso de conversión, el tamaño de los artefactos, el vocabulario y métricas de error de palabras medidas en un Mac.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base TinyASR de TelegramMessenger; se distribuye como grafo Core ML con módulos Features, Encoder, Prediction y Joint) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No aplica en el sentido de ventana de texto; admite hasta 15 s de audio por inferencia y segmentación iterativa para grabaciones más largas |
| Tipos de cuantización | Pesos del encoder en 8 bits con cómputo en 16 bits; los otros tres modelos en float de 32 bits; el paquete original de Telegram era de 4 bits |
| Idiomas soportados | Búlgaro (código `bg`); el paquete fuente incluye además serbio, croata, bosnio, esloveno y macedonio, pero solo se midió búlgaro. Idioma en el encoder: búlgaro = 0 |
| Licencia | Apache-2.0 (el clip `check.wav` es CC BY 4.0) |
| Formato de pesos | Core ML (`.mlmodelc`), más `vocab.json` con 2.079 tokens (el blank es 2079) |

## Arquitectura y entrenamiento

Se trata de una conversión de inferencia, no de un entrenamiento nuevo. DictionLabs tomó el paquete de 4 bits `models/bg-sr-hr-bs-sl-mk.tzf.gz` de `TelegramMessenger/TinyASR` (commit `0b8ad96c02`), expandió los pesos, los convirtió a Core ML y almacenó los pesos del encoder en 8 bits con cómputo en 16 bits, dejando los otros tres modelos en float de 32 bits. El pipeline se descompone en cuatro módulos: `Features.mlmodelc` (convierte hasta 15 s de audio a 16 kHz en características), `Encoder.mlmodelc` (produce una fila por cada 40 ms de audio y está pensado para el Neural Engine), y `Prediction.mlmodelc` junto con `Joint.mlmodelc` (reciben los últimos seis tokens y una fila, y devuelven el siguiente token, su probabilidad y los frames a saltar).

La decodificación es greedy en bucle: un blank avanza al menos un frame, hasta cinco tokens pueden permanecer en un mismo frame antes de avanzar uno, y un último token que sobrepasa el final cuenta. No se incluyen el beam search, la detección de voz ni el postprocesado de texto que sí trae el runtime de Telegram. Los datos de entrenamiento del modelo base, según indica Telegram, provienen principalmente de YODAS v3 (ESPnet, corpus de audio de YouTube con licencias Creative Commons). No se documenta el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en búlgaro sobre audio de 16 kHz, en fragmentos de hasta 15 s.
- Procesamiento de grabaciones largas mediante segmentación: unos 9 s de audio nuevo por iteración, cortado en un punto silencioso con 2 s de margen a ambos lados.
- Decodificación greedy con saltos de frames y soporte de vocabulario de 2.079 tokens más el token blank.
- Selección de idioma mediante un índice numérico en el encoder (búlgaro = 0), aunque solo se validó búlgaro.
- Ejecución en dispositivo con el Neural Engine y verificación de integridad mediante un clip de prueba (`check.wav`) y su transcripción esperada.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Dictado en aplicaciones iOS y macOS: el modelo convierte voz a texto en local en fragmentos de hasta 15 s, lo que encaja con el flujo típico de un campo de dictado que se reinicia tras cada pausa; al ejecutarse en el dispositivo, no requiere conexión ni envío de audio a servidores.
- Subtitulado de notas de voz largas: usando la estrategia de segmentación del autor (9 s nuevos con 2 s de solape en puntos de silencio), una app puede transcribir grabaciones de un minuto o más sin superar el límite de 15 s por inferencia.
- Aplicaciones de accesibilidad para personas con discapacidad auditiva en búlgaro: transcripción en tiempo casi real en un iPhone o iPad, con la ventaja de que el modelo ocupa unos 81 MB y cabe en el presupuesto de memoria de una app móvil.
- Asistentes personales offline: integración del encoder y el decodificador en un pipeline de comandos de voz domésticos, con detección de voz propia delante para evitar transcripciones espurias en silencio.
- Transcripción de reuniones o entrevistas en búlgaro en un Mac: procesado por lotes en el Neural Engine de un equipo de sobremesa, aprovechando el módulo de features y el encoder optimizado para 8 bits.
- Verificación de instalaciones en producción: usar `check.wav` y su texto de referencia (Но за птиците, които все още приличат на динозаври, има много неща.) como prueba de humo automática tras cargar los modelos en una app, tal como propone el autor.
- Prototipado de ASR multilingüe en el ecosistema Apple: aunque solo se midió búlgaro, el paquete fuente incluye serbio, croata, bosnio, esloveno y macedonio, por lo que sirve como base para experimentar con el selector de idioma del encoder.

## Benchmarks y rendimiento

Métricas publicadas por el autor en un Mac, con el Neural Engine, tasa de palabras erróneas en porcentaje y decodificación greedy:

| Conjunto | Esta conversión | Runtime de Telegram (mismo paquete, greedy) |
|---|---|---|
| FLEURS test, 100 clips | 9,6 | 9,5 |
| Common Voice 17 test, 100 clips | 14,9 | 14,6 |
| Common Voice, 12 grabaciones de un hablante, clips unidos (~90 s) | 10,1 | 10,3 |
| FLEURS, 10 grabaciones de ~90 s, clips unidos | 9,4 | 9,5 |

Prueba de audio sin voz: de 95 clips sin habla (silencio, ruido, calle, voces de café, metro), el modelo no devolvió texto en 23; en los otros 72 generó unas pocas palabras. Los conjuntos de referencia citados son FLEURS (Google, búlgaro, test) y Common Voice 17.

## Requisitos de hardware

- Tamaño en disco aproximado de 81 MB; el repositorio de Hugging Face ocupa 0,1 GB.
- Requiere iOS 17 o macOS 14 como mínimo.
- El encoder está pensado para el Neural Engine de Apple (Apple Silicon); no se especifica VRAM ni memoria unificada necesaria, aunque por el tamaño del paquete cabe holgadamente en cualquier dispositivo Apple compatible con esas versiones.
- Solo se probó en un Mac; no hay pruebas publicadas en iPhone ni con dictado real.
- No se indican opciones de despliegue alternativas (vLLM, llama.cpp, Ollama o TGI no son aplicables a este formato Core ML); el despliegue es mediante Core ML en la plataforma Apple.
- No se publican datos de latencia ni throughput más allá de la duración máxima de 15 s por inferencia y la producción de una fila de encoder cada 40 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / duración | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DictionLabs/tinyasr-bg-engine-coreml | No disponible | Hasta 15 s por inferencia; segmentación para audio largo | 9,6 % WER en FLEURS (100 clips), 14,9 % en Common Voice 17 | Apache-2.0 | Hugging Face, formato Core ML |
| TelegramMessenger/TinyASR (paquete `bg-sr-hr-bs-sl-mk`) | No disponible | Hasta 15 s; incluye beam search, detección de voz y postprocesado | 9,5 % WER en FLEURS, 14,6 % en Common Voice 17 | Apache-2.0 | Hugging Face, formato `.tzf.gz` de 4 bits |
| Otros ASR para búlgaro | No disponible | No disponible | No disponible | No disponible | No disponible |

La diferencia entre la conversión y el runtime original es mínima en precisión (0,1 a 0,3 puntos de WER), a cambio de portabilidad al ecosistema Core ML y de omitir detección de voz y postprocesado.

## Limitaciones y advertencias

- Solo se probó en un Mac; no hay validación en iPhone ni con dictado real.
- Las métricas corresponden a habla leída; en conversación espontánea el número de errores será mayor.
- El modelo escribe «Благодаря.» ante audio sin voz, por lo que es imprescindible anteponer una detección de voz.
- En la prueba de clips sin habla, 72 de 95 produjeron algunas palabras, lo que implica falsos positivos frecuentes sin VAD.
- No incluye beam search, detección de voz ni acabado de texto del runtime de Telegram; la decodificación es greedy.
- Solo se midió búlgaro, aunque el paquete fuente cubra seis idiomas; el comportamiento en los demás no está validado.
- No es una release oficial de Telegram y Telegram no lo ha revisado ni respaldado.
- El clip `check.wav` tiene licencia CC BY 4.0, distinta de la Apache-2.0 del resto de archivos.
- Los datos de entrenamiento del modelo base provienen de YODAS v3 con licencias Creative Commons por fuente; conviene revisar la atribución del dataset card.
- No hay información sobre sesgos, número de parámetros ni requisitos exactos de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DictionLabs/tinyasr-bg-engine-coreml
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset de entrenamiento (YODAS v3, ESPnet): https://huggingface.co/datasets/espnet/yodas3
- Dataset de verificación (FLEURS, Google): https://huggingface.co/datasets/google/fleurs
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 3.0 (datos de entrenamiento): https://creativecommons.org/licenses/by/3.0/
- Licencia CC BY 4.0 (clip de verificación): https://creativecommons.org/licenses/by/4.0/
