# BNarayanaReddy/duet-models

## Resumen

Duet models es un repositorio de paquetes de modelos de voz empaquetados para Duet, una aplicación Android desarrollada por Nyquist que ejecuta reconocimiento de voz, diarización de hablantes, verificación de hablantes y texto a voz íntegramente en el dispositivo. El repositorio no contiene un modelo único: agrupa doce paquetes versionados con sus manifiestos, hashes SHA-256 y un catálogo firmado con Ed25519 que la aplicación usa para seleccionar qué paquete descarga cada gama de teléfono.

Los componentes cubren el pipeline completo de audio: detección de actividad de voz (Silero VAD), reconocimiento de voz en inglés con cuatro variantes de Moonshine (tiny y base, en int8 y cuantizados), diarización con fastdiar en tres tamaños (2,4 M, 4,6 M y 10,4 M de parámetros), embeddings de hablante con ReDimNet2 (4,1 M y 12,3 M de parámetros), síntesis de voz con Phonon 31M en int8 y un modelo de escritura basado en Gemma 4 E2B en LiteRT-LM para dictado y limpieza de transcripciones.

La relevancia del repositorio es de infraestructura más que de investigación: muestra un patrón de distribución seguro para modelos en el borde (catálogo firmado, verificación de integridad por hash y despliegue gradual por porcentajes de rollout) y reúne en un solo lugar conversiones ONNX y LiteRT de modelos de voz de terceros. Todos los paquetes son en inglés y los modelos subyacentes son MIT o Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: agregacion de paquetes de modelos heterogeneos (ASR Moonshine, VAD Silero, diarizacion fastdiar, embeddings ReDimNet2, TTS Phonon, LLM Gemma 4 E2B) |
| Parametros totales | fastdiar: 2,4 M (small), 4,6 M (medium), 10,4 M (large); ReDimNet2: 4,1 M (B3), 12,3 M (B6); Phonon TTS: 31 M; Moonshine: no disponible; Gemma 4 E2B: no disponible en la informacion |
| Parametros activos | No aplica (no se describe ningun paquete como MoE; Gemma 4 E2B: no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 y cuantizado (Moonshine); int8 LiteRT (Phonon 31M); ONNX con estado de streaming como entradas y salidas explicitas (fastdiar); LiteRT-LM (Gemma 4 E2B); el resto, no disponible |
| Idiomas soportados | Ingles (etiqueta `en` y los paquetes de ASR, TTS y modelos de escritura declarados en ingles) |
| Licencia | MIT para los paquetes de Moonshine, Silero VAD, fastdiar y ReDimNet2; Apache-2.0 para Phonon 31M (Gradium, con credito Mimi codec de Kyutai, CC BY 4.0) y Gemma 4 E2B (Google DeepMind); exportaciones ONNX de sherpa-onnx bajo Apache-2.0 |
| Formato de pesos | ONNX (sherpa-onnx), LiteRT y LiteRT-LM; manifiesto JSON con sha256 por fichero; catalogo.json firmado con Ed25519 en base64 |

Listado de paquetes declarados en la model card:

| Paquete | Descripcion | Licencia |
|---|---|---|
| moonshine-v2-tiny-en-quantized@1.0.0 | Moonshine v2 tiny (ingles), cuantizado | MIT |
| moonshine-v2-base-en-quantized@1.0.0 | Moonshine v2 base (ingles), cuantizado | MIT |
| moonshine-tiny-en-int8@1.0.0 | Moonshine tiny (ingles), int8 | MIT |
| moonshine-base-en-int8@1.0.0 | Moonshine base (ingles), int8 | MIT |
| silero-vad@1.0.0 | Deteccion de actividad de voz | MIT |
| fastdiar-small@1.0.0 | Diarizacion, 2,4 M parametros + Silero VAD v6 | MIT |
| fastdiar-medium@1.0.0 | Diarizacion, 4,6 M parametros + Silero VAD v6 | MIT |
| fastdiar-large@1.0.0 | Diarizacion, 10,4 M parametros + Silero VAD v6 | MIT |
| redimnet2-b6@1.0.0 | Embeddings de hablante, 12,3 M parametros | MIT |
| redimnet2-b3@1.0.0 | Embeddings de hablante, 4,1 M parametros | MIT |
| phonon-31m-en-int8@1.0.0 | TTS en ingles, 31 M, int8 LiteRT, voz "freya" | Apache-2.0 / CC BY 4.0 (codec) |
| gemma-4-e2b-it-litertlm@1.0.0 | Gemma 4 E2B instrucciones, LiteRT-LM, modelo de escritura | Apache-2.0 |

## Arquitectura y entrenamiento

El repositorio no publica arquitecturas propias ni procesos de entrenamiento. Los modelos incluidos son conversiones o empaquetados de publicaciones de terceros, "sin cambios salvo el empaquetado", con una única excepción: los checkpoints de fastdiar v0.1.0 de Microsoft se exportaron a ONNX convirtiendo el estado de streaming en entradas y salidas explícitas, y se verificaron frente al original en PyTorch. El resto de los modelos ONNX proceden de sherpa-onnx.

La innovación técnica del paquete está en el mecanismo de distribución: `catalog.json` asigna a cada gama de teléfono qué paquete le corresponde con porcentajes de rollout, y va firmado con Ed25519 (firma en `catalog.json.sig`, clave pública embebida en la app). Cada directorio de paquete incluye un `manifest.json` con la lista de ficheros, su sha256, la licencia y los parámetros de ejecución; la app solo confía en un paquete si el `manifest_sha256` del catálogo firmado coincide con su manifiesto y cada fichero coincide con el sha256 del manifiesto. El repositorio pesa 3,4 GB.

## Capacidades

- Reconocimiento de voz en inglés en cuatro configuraciones de Moonshine (tiny y base, int8 y cuantizado), exportadas a ONNX para inferencia local.
- Detección de actividad de voz con Silero VAD para segmentar audio antes de transcribir o diarizar.
- Diarización de hablantes con fastdiar en tres tamaños, con estado de streaming explícito en el grafo ONNX.
- Extracción de embeddings de hablante (huellas de voz) con ReDimNet2 B3 y B6.
- Verificación de hablante a partir de esos embeddings.
- Síntesis de voz en inglés con Phonon 31M en int8 LiteRT, voz "freya", con codec Mimi (Kyutai).
- Limpieza de transcripciones y dictado mediante Gemma 4 E2B instrucciones en LiteRT-LM ("writing model: dictation and transcript clean-up").
- Ejecución completamente en dispositivo sin envío de datos a servidores ("nothing is sent back").
- Integridad y actualización gestionadas por catálogo firmado y manifiestos con hashes.
- Capacidades fuera de voz (razonamiento general, código, tool calling, agentes): solo las que aporte Gemma 4 E2B, cuya profundidad no se detalla; el resto no disponible.

## Casos de uso

- Dictado en Android sin conexión: la app captura audio, lo segmenta con Silero VAD, lo transcribe con Moonshine y pasa el resultado por Gemma 4 E2B para limpiar puntuación y muletillas; todo ocurre en el teléfono sin subir audio a la red.
- Actas de reuniones con separación de interlocutores: fastdiar small, medium o large asigna segmentos a hablantes según la gama de dispositivo, y las transcripciones Moonshine quedan etiquetadas por hablante.
- Control de acceso por voz: ReDimNet2 B3/B6 genera embeddings que se comparan con la huella registrada del usuario para verificación local, evitando enviar muestras biométricas a la nube.
- Aplicaciones de accesibilidad: entrada de voz continua con bajo coste computacional (modelos de 2,4 a 12,3 M de parámetros y ASR cuantizado) apta para dispositivos de gama media.
- Grabadoras de notas con resumen local: la transcripción se pasa por Gemma 4 E2B para condensar o reescribir el texto antes de mostrarlo o almacenarlo.
- Lectura en voz alta de textos de la interfaz: Phonon 31M en int8 LiteRT sintetiza avisos, notificaciones o transcripciones con la voz "freya".
- Distribución escalonada de modelos en producción: el catálogo firmado con porcentajes de rollout permite activar un modelo nuevo por gama de teléfono sin actualizar la app, manteniendo verificación de integridad por sha256.
- Pipeline de grabación donde solo interesa el hablante principal: VAD + ReDimNet2 descartan ruido y segmentos de otros hablantes antes de procesar el audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que las exportaciones de fastdiar se comprobaron frente a los checkpoints en PyTorch, sin cifras.

## Requisitos de hardware

- El destino declarado es Android con inferencia on-device; el repositorio no publica requisitos de VRAM ni de RAM.
- Los tamaños de los modelos de voz (entre 2,4 M y 12,3 M de parámetros para diarización y embeddings; 31 M para TTS) indican que el almacenamiento de pesos es pequeño; sin embargo, no se indican tamaños exactos de fichero por paquete.
- El repo completo ocupa 3,4 GB, lo que incluye todas las variantes y versiones; la app descarga solo el paquete asignado a la gama de teléfono.
- Gemma 4 E2B en LiteRT-LM es el paquete más exigente en memoria, pero no se publica su huella de memoria en la información disponible.
- No hay datos de compatibilidad con GPU de escritorio (A100, H100, RTX 4090) ni recomendaciones de servidor.
- Opciones de despliegue citadas: sherpa-onnx (exportaciones ONNX), LiteRT y LiteRT-LM; la integración nativa es la app Duet. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Duet models | sherpa-onnx releases | Modelos ONNX de Moonshine | Modelos LiteRT de Gemma |
|---|---|---|---|---|
| Tipo | Agregador de paquetes + catalogo firmado | Motor y exportaciones ONNX | Conversiones de ASR | Conversiones de LLM para movil |
| Componentes | Moonshine, Silero VAD, fastdiar, ReDimNet2, Phonon, Gemma 4 E2B | Varia segun modelo | Solo ASR | Solo LLM |
| Idiomas | Ingles | No disponible | Ingles y otros segun variante | Multilingue segun el modelo |
| Licencia | MIT, Apache-2.0 y CC BY 4.0 segun paquete | Apache-2.0 (herramienta) | MIT | Apache-2.0 (Gemma) |
| Valor diferencial | Verificacion de integridad firmada, rollout por gama de dispositivo y verificacion de fastdiar frente a PyTorch | Cobertura amplia de modelos | Especifico para ASR | Optimizado para movil |

Nota: la model card no ofrece una comparativa de rendimiento frente a otros modelos, por lo que las comparaciones anteriores son de alcance y licencia, no de calidad.

## Limitaciones y advertencias

- Todos los paquetes de reconocimiento, síntesis, diarización y escritura están en inglés; no se soporta castellano.
- El repositorio no contiene modelos propios: utilizado fuera de la app Duet, cada paquete depende de que el desarrollador implemente el pipeline correcto (VAD, manifiestos, parámetros de ejecución).
- El catálogo firmado solo aporta seguridad si la clave pública embebida en la app no se filtra; la confianza depende de la verificación del sha256 de todos los ficheros.
- No hay cifras de precisión, tasa de error de palabra ni latencia, por lo que no se puede evaluar el rendimiento real sin pruebas propias.
- fastdiar se exportó manualmente desde checkpoints v0.1.0 y se verificó frente a PyTorch, pero no se publican métricas de error de introducción de la exportación.
- Gemma 4 E2B puede alucinar en la limpieza de transcripciones; conviene revisar el texto generado en contextos sensibles.
- Licencias mixtas por paquete: MIT, Apache-2.0 y una componente CC BY 4.0 (codec Mimi de Kyutai) que exige atribución.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia pública de uso en producción fuera de la app.
- La app no reenvía datos, pero la precisión y el comportamiento del paquete dependen del tier de dispositivo asignado por el catálogo, que puede variar con el rollout.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BNarayanaReddy/duet-models
- sherpa-onnx (exportaciones ONNX): https://github.com/k2-fsa/sherpa-onnx
- fastdiar (checkpoints v0.1.0): https://github.com/microsoft/fastdiar/releases/tag/v0.1.0
- Repositorio fastdiar: https://github.com/microsoft/fastdiar
- Moonshine: https://github.com/moonshine-ai/moonshine
- Silero VAD: https://github.com/snakers4/silero-vad
- ReDimNet2: https://github.com/PalabraAI/redimnet2
- Nemotron-3-Diarization: https://huggingface.co/nvidia/Nemotron-3-Diarization
