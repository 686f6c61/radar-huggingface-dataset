# JunhoKang/kanana-2-o-1.3b-asr-qnn-htp-v81

## Resumen

Kanana-2-o ASR para Qualcomm Hexagon NPU es una compilación del modelo base `kakaocorp/kanana-2-o-1.3b` (revisión `5112669c1f031c13c2e648c23fdaaa6e33ad88e3`) a binarios de contexto QNN para la NPU Hexagon HTP v81 de Qualcomm, empaquetada junto con una aplicación Android autónoma. El objetivo es ejecutar reconocimiento de voz en coreano íntegramente en el dispositivo, sin conexión a la nube, aprovechando la NPU del SoC Snapdragon 8 Elite Gen 5 (SM8850). El autor es JunhoKang, que publica este artefacto como derivado del modelo de KAKAO Corp.

El paquete incluye un codificador de audio en FP16 y tres variantes del decodificador de texto (v4c, v4b y Full-FP16), además de un modelo de diarización de hablantes basado en `sherpa-onnx` (segmentación pyannote 3.0 + CAM++) y un APK instalable (`KananaNPU-release.apk`). La variante recomendada, v4c, ocupa 2,13 GB y combina 102 multiplicaciones de matrices con cuantización simétrica W8 por fila y 122 en FP16, con el `lm_head` en FP16.

La relevancia de esta ficha es doble: por un lado, demuestra que un modelo de 1.300 millones de parámetros puede compilarse a binarios QNN y ejecutarse en la NPU de un teléfono con un factor de tiempo real (RTF) inferior a 1; por otro, expone las limitaciones de este tipo de artefactos, atados a una generación concreta de hardware (HTP v81) y a una licencia propia de KAKAO que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base transformer (Kanana-2-o); artefacto compilado a binarios de contexto QNN para NPU Hexagon HTP v81 |
| Parametros totales | 1.3B (modelo base); no disponible desglose por componente |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | v4c: 102 matmuls W8 simetricos por fila + 122 matmuls FP16, lm_head FP16; v4b: 188 matmuls W8 por fila + 36 FP16; Full-FP16: 100% FP16; codificador de audio en FP16 |
| Idiomas soportados | Coreano (ko) |
| Licencia | Kanana Open License (license: other) |
| Formato de pesos | Binarios de contexto QNN (.bin) para HTP v81; APK Android; repositorio hermano en GGUF para CPU/llama.cpp |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo nuevo: parte de `kakaocorp/kanana-2-o-1.3b` y lo compila con Qualcomm QAIRT 2.42.0 a binarios de contexto QNN específicos de la NPU Hexagon HTP v81. La canalización separa un codificador de audio en FP16 (que se ejecuta en la NPU) y un decodificador de texto que se ofrece en tres configuraciones con distinto equilibrio entre precisión y tamaño. La cuantización es simétrica W8 por fila en las multiplicaciones de matrices seleccionadas, dejando el resto en FP16; según la model card, la brecha de precisión frente a FP32 en el conjunto c14 (4,03%) es idéntica en las tres variantes y proviene del codificador FP16 de la NPU, no del decodificador.

La innovación técnica destacable es la integración de una caché KV de copia cero mediante memoria compartida de QNN en el motor nativo, que redujo el tiempo de prefill entre un 35% y un 39% y permitió alcanzar un RTF de 0,457 en un clip de 60 segundos y de 0,571 en uno de 120 segundos sin diarización. El paquete incorpora además un motor de diarización de hablantes en CPU (segmentación pyannote 3.0 + CAM++ vía `sherpa-onnx`) y una app Android que descarga los modelos en la primera ejecución con reanudación y verificación MD5. No se detallan en la información disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático de voz en coreano, con decodificación sobre la NPU Hexagon del dispositivo.
- Tres perfiles de decodificador: v4c (equilibrado, recomendado), v4b (rápido y ligero) y Full-FP16 (referencia de precisión).
- Diarización de hablantes con CAM++ y segmentación pyannote 3.0, tanto en modo por lotes como en línea durante la transcripción en tiempo real.
- Refinado global de etiquetas de hablante tras finalizar la grabación.
- Transcripción en tiempo real desde micrófono y desde ficheros de audio (WAV, M4A, MP3, OGG, incluido el formato `.m4a` del grabador de voz de Samsung).
- Exportación del resultado a texto plano (`.txt`) y copia al portapapeles desde la app.
- Ejecución totalmente en el dispositivo, sin conexión a servicios en la nube.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de reuniones y entrevistas: la variante v4c, con 2,13 GB y RTF de 0,54 a 0,61 en el decodificador, está pensada para clips largos con varios hablantes; la diarización CAM++ separa las intervenciones y el resultado se exporta a texto.
- Apuntes de clase o conferencias: un clip de 30 segundos de una clase real (`real30`) se transcribe con CER del 0,00% en v4c y Full-FP16, lo que permite generar actas o resúmenes posteriores sin salir del teléfono.
- Notas de voz rápidas: v4b, con 1,60 GB y RTF de 0,50 a 0,53, reduce el consumo de almacenamiento y RAM para borradores y memorias de voz donde prima la velocidad sobre la precisión en grabaciones difíciles.
- Grabaciones con ruido o de referencia: Full-FP16 (2,60 GB) es idéntico token a token al modelo FP32 y sirve como referencia de exactitud para audios complicados o para validar otras variantes.
- Transcripción en tiempo real desde el micrófono: la app v1.2 admite dictado en vivo con etiquetado de hablante en línea y una latencia media de 4,86 segundos en una simulación de 120 segundos con dos hablantes.
- Despliegue en dispositivos Android sin PC: el APK se instala directamente, descarga los modelos en la primera ejecución (unos 2,8 GB para v4c + codificador + auxiliares + diarización) y funciona sin depuración USB ni Termux.
- Integración en flujos de trabajo con CPU: el repositorio hermano en GGUF permite usar llama.cpp o Termux en equipos sin NPU Hexagon, a costa de renunciar a la aceleración por hardware.

## Benchmarks y rendimiento

Resultados medidos en un Samsung Galaxy Z Fold8 Ultra (SM-F976N, Android 16) según la model card. `real30` es un clip de clase real de 30 s; `c14` y `c16` son clips no vistos de 30 s; `s0` Top-1 es la coincidencia del siguiente token con el modelo FP32 en 128 posiciones; RTF es tiempo de reloj entre duración del audio.

| Decodificador | Tamano | Cuantizacion | CER real30 | CER c16 | CER c14 vs Full-FP16 | s0 Top-1 | RTF |
|---|---|---|---|---|---|---|---|
| v4c (recomendado) | 2,13 GB | 102 W8 + 122 FP16, lm_head FP16 | 0,00% | 0,00% | 0,66% | 100% | 0,54-0,61 |
| v4b (rapido) | 1,60 GB | 188 W8 + 36 FP16 | 9,33% | 0,00% | 0,66% | 96,9% | 0,50-0,53 |
| Full-FP16 (referencia) | 2,60 GB | 100% FP16 | 0,00% | 0,00% | referencia | - | 0,56-0,87 |

Canalizacion de audio largo con v4c y diarizacion CAM++:

| Clip | Diarizacion (CPU) | Codificador NPU | Decodificador v4c | Total en dispositivo | RTF |
|---|---|---|---|---|---|
| 120 s, panel de 2 hablantes | 7,20 s | 7,32 s | 74,06 s | 88,6 s | 0,738 |
| 60 s, charla de 1 hablante | 3,70 s | 3,73 s | 33,81 s | 41,2 s | 0,687 |

App Android (v4c):

| Prueba | Diarizacion | Total con carga de modelo | RTF solo motor |
|---|---|---|---|
| Charla de 60 s, 1 hablante | desactivada | 38,9 s (RTF 0,649) | 0,569 |
| Panel de 120 s, 2 hablantes | activada (2 hablantes) | 92,0-96,1 s (RTF 0,766-0,801) | 0,639-0,649 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, dado que el artefacto es un modelo ASR y no un modelo de lenguaje general.

## Requisitos de hardware

- SoC obligatorio: Snapdragon 8 Elite Gen 5 (SM8850) con NPU Hexagon HTP v81. Los binarios no cargan en otras generaciones de HTP (por ejemplo, v79).
- Dispositivo de referencia: Samsung Galaxy Z Fold8 Ultra (SM-F976N) con Android 16.
- Almacenamiento: unos 2,8 GB para v4c + codificador + auxiliares + diarización; 1,60 GB solo para el decodificador v4b y 2,60 GB para Full-FP16.
- Memoria: no se especifica la RAM necesaria; v4b se recomienda explícitamente cuando se quiere reducir el consumo de RAM.
- Despliegue: APK Android (`KananaNPU-release.apk`, 50.340.856 bytes) o motor nativo con QNN; para CPU sin NPU existe el repositorio hermano en GGUF para llama.cpp o Termux.
- Latencia y throughput: RTF de 0,457 a 0,571 en el motor nativo con caché KV de copia cero; RTF de 0,766 a 0,801 en la app con diarización activada en un clip de 120 segundos.
- No se documenta soporte para GPU de escritorio (A100, H100, RTX 4090), vLLM, TGI ni Ollama.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanana-2-o ASR QNN HTP v81 (este) | 1,3B | no disponible | ASR coreano en NPU Hexagon, con diarizacion y app Android | Kanana Open License | Hugging Face, solo HTP v81 |
| Kanana-2-o ASR GGUF (repositorio hermano) | 1,3B | no disponible | ASR coreano en CPU con llama.cpp/Termux | Kanana Open License | Hugging Face |
| kakaocorp/kanana-2-o-1.3b (modelo base) | 1,3B | no disponible | Modelo base sin compilar | Kanana Open License | Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos ASR alternativos (Whisper, etc.) que permitan una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- Dependencia estricta de hardware: los binarios QNN solo funcionan en HTP v81; no cargan en generaciones anteriores como v79 ni en GPUs o CPUs de escritorio.
- Idioma: el modelo solo soporta coreano; no se documenta cobertura multilingue.
- Precisión: v4b muestra un CER del 9,33% en el clip `real30`, frente al 0,00% de v4c y Full-FP16; la brecha del 4,03% frente a FP32 en c14 es comun a las tres variantes y proviene del codificador FP16.
- Licencia: la Kanana Open License es una licencia propia de KAKAO Corp. con condiciones específicas; debe revisarse el fichero `LICENSE` antes de cualquier uso comercial.
- Riesgo de alucinación: no evaluado en la información disponible; en ASR, los errores se manifiestan como sustituciones, omisiones o inserciones de texto, no como alucinaciones generativas.
- Sesgos: no se documentan evaluaciones de sesgo por acento, género, edad o ruido ambiental más allá de los clips de prueba citados.
- La app requiere permitir la instalación de aplicaciones de origen desconocido y descarga modelos en la primera ejecución, lo que exige conectividad inicial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente por parte de la comunidad.
- No se documentan requisitos de RAM ni comportamiento térmico en sesiones prolongadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JunhoKang/kanana-2-o-1.3b-asr-qnn-htp-v81
- Repositorio hermano en GGUF para CPU/llama.cpp: https://huggingface.co/JunhoKang/kanana-2-o-1.3b-asr-gguf
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Licencia Kanana Open License: fichero `LICENSE` del repositorio
- `sherpa-onnx` (diarizacion pyannote 3.0 + CAM++): no disponible en la informacion proporcionada
- Qualcomm QAIRT 2.42.0: no disponible enlace directo en la informacion proporcionada
