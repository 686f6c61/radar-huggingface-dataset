# BNarayanaReddy/duet-models

## Resumen

Duet models es un repositorio de paquetes de modelos de voz en formato ONNX y LiteRT pensados para ejecutarse íntegramente en dispositivos Android. Lo mantiene BNarayanaReddy (Duet model lab) para la aplicación Duet, desarrollada por Nyquist, que descarga los modelos desde este repositorio y procesa todo localmente sin enviar datos a servidores externos. El repositorio actúa como catálogo firmado: incluye un `catalog.json` con asignación de paquetes por gama de teléfono y porcentajes de despliegue, una firma Ed25519 y manifiestos con hashes SHA-256 por paquete.

No se trata de un único modelo entrenado desde cero, sino de un conjunto empaquetado de modelos upstream de terceros: reconocimiento de voz (Moonshine v2 tiny/base y Moonshine tiny/base en int8), detección de actividad de voz (Silero VAD), diarización de hablantes (fastdiar small/medium/large, de 2,4 M a 10,4 M de parámetros), embeddings de hablante (ReDimNet2 B3 y B6, de 4,1 M y 12,3 M), y síntesis de voz en inglés (Phonon 31M en int8). Los modelos fastdiar se exportaron a ONNX desde los checkpoints PyTorch v0.1.0 de Microsoft y se validaron contra PyTorch.

Su relevancia radica en la integración de una cadena completa de voz on-device (ASR, VAD, diarización, verificación de hablante y TTS) bajo licencias permisivas (MIT, Apache-2.0, CC BY 4.0), con verificación criptográfica de integridad, y tamaños que caben en smartphones de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de modelos ONNX/LiteRT: ASR (Moonshine, encoder-decoder transformer), VAD (Silero, red recurrente), diarizacion (fastdiar), embeddings de hablante (ReDimNet2, red de extraccion de voiceprints) y TTS (Phonon 31M) |
| Parametros totales | No aplica a un modelo unico; por paquete: fastdiar small 2,4 M; fastdiar medium 4,6 M; fastdiar large 10,4 M; ReDimNet2 B3 4,1 M; ReDimNet2 B6 12,3 M; Phonon 31M 31 M; Moonshine y Silero VAD: no disponible |
| Parametros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (Moonshine tiny/base, Phonon 31M); cuantizado (Moonshine v2 tiny/base); resto: no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (repositorio y Moonshine, Silero VAD, fastdiar, ReDimNet2); Apache-2.0 (Phonon, creditos Mimi/Kyutai CC BY 4.0); sherpa-onnx Apache-2.0 |
| Formato de pesos | ONNX y LiteRT; manifiestos JSON con SHA-256; catalogo firmado con Ed25519 |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: empaqueta y clasifica releases upstream. Los modelos de ASR Moonshine v2 (tiny y base, en ingles) y Moonshine tiny/base en int8 proceden de Moonshine AI / Useful Sensors. La deteccion de actividad de voz usa Silero VAD (snakers4/silero-vad). La diarizacion utiliza fastdiar de Microsoft en tres tamanos (2,4 M, 4,6 M y 10,4 M de parametros), exportados a ONNX desde los checkpoints v0.1.0 con el estado de streaming como entradas y salidas explicitas, y validados frente a la implementacion PyTorch. Los embeddings de hablante se generan con ReDimNet2 B3 y B6 de Palabra.ai. La sintesis de voz en ingles corre sobre Phonon 31M de Gradium, convertido a int8 LiteRT para MediaPipe Audio de Google (voz "freya"), con el codec Mimi de Kyutai.

La innovacion principal es de empaquetado y seguridad: un catalogo firmado con Ed25519 indica que paquete recibe cada gama de movil y con que porcentaje de rollout; la aplicacion solo confia en un paquete si el `manifest_sha256` del catalogo coincide con su manifiesto y cada archivo coincide con el SHA-256 del manifiesto. Ademas se incluye Silero VAD v6 junto a los paquetes fastdiar y se documenta el credito a Nemotron-3-Diarization de NVIDIA. No se indican datos de entrenamiento (tokens, dataset, RLHF) para los modelos upstream.

## Capacidades

- Reconocimiento de voz en ingles on-device con Moonshine v2 tiny/base y Moonshine tiny/base en int8.
- Deteccion de actividad de voz con Silero VAD para segmentar audio y ahorrar computo.
- Diarizacion de hablantes ("quien habla cuando") en tres tamanos: small, medium y large.
- Extraccion de embeddings de hablante (voiceprints) con ReDimNet2 B3 y B6 para verificacion e identificacion.
- Sintesis de voz en ingles con Phonon 31M int8, voz "freya", mediante LiteRT/MediaPipe Audio.
- Procesamiento local: la aplicacion no envia audio ni resultados al exterior.
- Distribucion con integridad verificada por firma Ed25519 y hashes SHA-256.
- Compatibilidad con el runtime sherpa-onnx para los modelos ONNX.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio-de-salida distinto del TTS.

## Casos de uso

- Transcripcion de notas de voz en Android: Moonshine v2 tiny/base con cuantizacion int8 permite transcribir grabaciones en el propio telefono sin conectividad y sin subir audio a la nube.
- Reuniones y entrevistas con separacion de hablantes: combinar Silero VAD para segmentar, fastdiar small en gama media o large en gama alta para la diarizacion, y Moonshine para la transcripcion produce actas con etiquetas de hablante.
- Control por voz de bajo consumo: Silero VAD detecta el inicio de habla y evita ejecutar el ASR cuando no hay voz, reduciendo el gasto de bateria en escucha continua.
- Verificacion de identidad de hablante: ReDimNet2 B3/B6 genera voiceprints que se comparan para confirmar que el usuario del dispositivo es el titular.
- Lectura de textos en voz alta: Phonon 31M int8 (voz freya) en LiteRT lee notificaciones o documentos en ingles localmente.
- Asistencia desatendida en campos: catalog.json permite distribuir paquetes por gama de telefono con porcentajes de rollout, de modo que un dispositivo antiguo recibe modelos ligeros y uno nuevo opciones mayores.
- Integracion en aplicaciones Android propias: como los modelos estan en ONNX y con manifiestos con SHA-256, un desarrollador puede reutilizar los paquetes y la verificacion de integridad en otra app.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion mencionada es que los checkpoints fastdiar exportados a ONNX se comprobaron contra la implementacion PyTorch, sin cifras concretas.

## Requisitos de hardware

- VRAM: irrelevante; ejecucion en CPU/NPU de moviles Android. No se publica memoria RAM necesaria.
- Tamano del repositorio completo: 0,8 GB. Los paquetes individuales son pequeños: fastdiar small/medium/large ocupan 2,4/4,6/10,4 M de parametros; ReDimNet2 B3/B6, 4,1 y 12,3 M; Phonon 31M, 31 M.
- GPU recomendadas: no se documentan; el hardware objetivo son telefonos Android, segmentados por gama mediante catalog.json.
- Caben en smarthphones de gama media y alta por el tamano de los modelos; no hay requisitos especificos de GPU de escritorio.
- Opciones de despliegue: aplicacion Android Duet, runtime sherpa-onnx (ONNX), LiteRT/MediaPipe Audio para el TTS.
- Latencia y throughput: no disponible. Las cuantizaciones int8 y la VAD previa reducen coste, pero no hay cifras publicadas.

## Comparativa con modelos similares

No disponible: el repositorio no se corresponde con un unico modelo comparable y no aporta datos de rendimiento frente a alternativas. Se puede leer indirectamente como un ensamblaje de modelos upstream con releases publicos propios:

| Paquete | Upstream | Parametros | Licencia | Formato |
|---|---|---|---|---|
| Moonshine v2 tiny/base | Moonshine AI / Useful Sensors | no disponible | MIT | ONNX cuantizado |
| Silero VAD | snakers4/silero-vad | no disponible | MIT | ONNX |
| fastdiar small/medium/large | Microsoft | 2,4 / 4,6 / 10,4 M | MIT | ONNX |
| ReDimNet2 B3/B6 | Palabra.ai | 4,1 / 12,3 M | MIT | ONNX |
| Phonon 31M int8 | Gradium | 31 M | Apache-2.0 | LiteRT |

## Limitaciones y advertencias

- Solo ingles: los modelos de ASR y TTS empaquetados estan etiquetados como "en"; no hay soporte documentado de otros idiomas.
- No es un modelo entrenado por el autor: las terceras partes (Moonshine, Silero, Microsoft, Palabra.ai, Gradium) mantienen el soporte y las actualizaciones.
- Riesgo de error de transcripcion y de diarizacion inherente a modelos pequeños (2,4-10,4 M en fastdiar); no hay cifras de WER ni de DER publicadas.
- Los voiceprints (ReDimNet2) son datos biometricos: su almacenamiento local implica obligaciones legales de privacidad aunque no salgan del dispositivo.
- La confianza en los paquetes depende de la integridad de la clave publica Ed25519 incrustada en la app; si el catalogo se filtra o la clave se compromete, el modelo de seguridad se debilita.
- El repositorio tiene 0 descargas y 0 likes en Hugging Face y su pipeline no esta declarado: la madurez de produccion no esta demostrada.
- Licencias mixtas: MIT mayoritariamente, Apache-2.0 para Phonon y CC BY 4.0 para el codec Mimi; conviene citar a los autores upstream al redistribuir.
- Los modelos Moonshine y Silero no exponen su numero de parametros en la informacion disponible, lo que dificulta dimensionar memoria.

## Enlaces

- Hugging Face: https://huggingface.co/BNarayanaReddy/duet-models
- Moonshine: https://github.com/moonshine-ai/moonshine
- Silero VAD: https://github.com/snakers4/silero-vad
- fastdiar (Microsoft): https://github.com/microsoft/fastdiar
- fastdiar releases v0.1.0: https://github.com/microsoft/fastdiar/releases/tag/v0.1.0
- ReDimNet2 (Palabra.ai): https://github.com/PalabraAI/redimnet2
- Nemotron-3-Diarization (NVIDIA): https://huggingface.co/nvidia/Nemotron-3-Diarization
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
