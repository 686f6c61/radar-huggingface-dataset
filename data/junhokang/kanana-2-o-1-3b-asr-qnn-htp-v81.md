# JunhoKang/kanana-2-o-1.3b-asr-qnn-htp-v81

## Resumen

Kanana-2-o ASR es una adaptación del modelo base `kakaocorp/kanana-2-o-1.3b` de Kakao Corp. orientada a reconocimiento automático de voz (ASR) en coreano, compilada por JunhoKang como binarios de contexto QNN para la NPU Qualcomm Hexagon (HTP v81) y empaquetada junto a una aplicación Android independiente (`Kanana OnSaegim`). El objetivo es la transcripción de voz completamente en el dispositivo, sin depender de la nube, en smartphones con SoC Snapdragon (en particular SM8850).

El repositorio combina artefactos QNN para ejecución en NPU, un decodificador GGUF cuantizado en Q4_K_M para el modo CPU vía llama.cpp, un codificador de audio nativo Arm NEON y ficheros de diarización de hablantes. El modelo base tiene 1.300 millones de parámetros (1.3B) y está especializado en coreano (`ko`).

Es relevante porque demuestra un flujo completo de despliegue de un modelo de 1.3B en NPU móvil con mediciones reales: en un Galaxy Z Fold8 Ultra (SM8850), el modo NPU alcanza un RTF de 0,166 tras calentamiento, frente a 0,515 en CPU con 4 hilos, sobre 3 clips de FLEURS (40,56 s).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base kanana-2-o-1.3b; decodificador tipo transformer, codificador de audio nativo Arm NEON en modo CPU) |
| Parametros totales | 1.3B (modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (decodificador GGUF en modo CPU); Full-FP16 y variantes QNN (zip4, v5-beta flat, umid0b, v4c, v4b) en modo NPU |
| Idiomas soportados | Coreano (`ko`) |
| Licencia | Kanana Open License (`other`, `license_name: kanana-open-license`) |
| Formato de pesos | Binarios de contexto QNN para Hexagon HTP v81; GGUF (decodificador); PyTorch `.pt` (pesos del codificador de audio); `.npy` (filtros); APK Android |

## Arquitectura y entrenamiento

El modelo base es `kakaocorp/kanana-2-o-1.3b` (revisión `5112669c1f031c13c2e648c23fdaaa6e33ad88e3`), un modelo de 1.3B parámetros de Kakao Corp. especializado en coreano. Sobre ese base, esta build añade una tubería ASR completa con un codificador de audio (implementado como encoder nativo Arm NEON en CPU y como binarios QNN en NPU) y un decodificador que en modo CPU utiliza llama.cpp con cuantización Q4_K_M.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF/DPO. Tampoco se detallan innovaciones como decodificación especulativa o atención lineal. La contribución técnica principal de esta build es la compilación a binarios QNN para HTP v81 y el empaquetado en una app Android que permite seleccionar entre NPU, CPU o modo automático (Auto intenta NPU en SM8850 y cae a CPU en otros chips o si falla la inicialización de la NPU).

## Capacidades

- Reconocimiento automático de voz (ASR) en coreano, en modo offline y en el dispositivo.
- Diarización de hablantes (ficheros de diarización incluidos en el repositorio QNN).
- Transcripción en tiempo real en modo CPU: muestra los segmentos de habla completados a medida que terminan.
- Selección de motor de ejecución: Auto / NPU (HTP v81) / CPU, con persistencia de la preferencia.
- Ejecución en NPU Qualcomm Hexagon (HTP v81) en SoC SM8850; fallback a CPU en otros chips.
- Modo CPU con decodificador llama.cpp (Q4_K_M) y encoder de audio Arm NEON.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de voz en el dispositivo en apps Android: la app `Kanana OnSaegim` integra el modelo y permite dictado y transcripción offline en coreano, sin enviar audio a servidores externos, lo que es adecuado para privacidad y para escenarios sin conectividad.
- Actas de reuniones con diarización: los ficheros de diarización incluidos permiten separar hablantes en grabaciones multi-voz, útil para generar actas con atribución de intervenciones en coreano.
- Asistentes de voz para dispositivos Snapdragon: el modo NPU (HTP v81) ofrece un RTF de 0,166 tras calentamiento en SM8850, lo que permite transcripción casi en tiempo real en el propio terminal.
- Subtitulado y transcripción de contenido en coreano: el modelo puede transcribir audio grabado o en directo en coreano, con la ventaja de ejecutarse localmente en el móvil.
- Integración en pipelines de accesibilidad: transcripción en vivo para personas con discapacidad auditiva en dispositivos Android 12+ (arm64-v8a), sin depender de la nube.
- Evaluación y prototipado de ASR en NPU: el repositorio sirve como referencia para compilar modelos de 1.3B a QNN HTP v81 y medir RTF en hardware real, útil para ingenieros que despliegan ASR en Snapdragon.
- Modo CPU para dispositivos sin NPU compatible: mediante el decodificador GGUF Q4_K_M y el encoder NEON, el modelo puede ejecutarse en CPU en otros chips, aunque con mayor latencia (RTF 0,515 con 4 hilos en el dispositivo probado).

## Benchmarks y rendimiento

Mediciones publicadas por el autor en un Galaxy Z Fold8 Ultra (SM-F976N, SM8850), CLI, 3 clips de FLEURS (40,56 s):

| Motor | Carga del modelo | RTF (excluyendo carga) |
|---|---:|---:|
| CPU · 4 hilos · incluye primera inferencia | 699,7 ms | 0,515 |
| NPU zip4 · tras calentamiento | 2.652,7 ms | 0,166 |

Notas del autor: las transcripciones CPU coincidieron con la tubería de referencia en 3/3 clips (medida de acuerdo de tubería; no se midió CER frente a etiquetas humanas). Los token IDs de NPU coincidieron exactamente con v1.6.x en las cuatro ejecuciones, incluida la ejecución en frío. Las comprobaciones en host con JDK 17 pasaron 34/34.

## Requisitos de hardware

- NPU: Qualcomm Hexagon HTP v81 (SoC SM8850); el modo Auto intenta NPU primero y cae a CPU si falla.
- CPU: modo CPU con decodificador GGUF Q4_K_M y encoder Arm NEON; requiere descarga adicional de 1,21 GB (1.212.192.199 bytes) desde el repositorio GGUF hermano.
- Dispositivo probado: Galaxy Z Fold8 Ultra (SM-F976N, SM8850); el autor indica que solo se probó ese dispositivo y que la velocidad CPU en dispositivos más antiguos es desconocida y puede ser más lenta.
- App Android: `com.kanana.npuasr`, Android 12+, arm64-v8a; APK v1.7 de 61.488.764 bytes.
- VRAM/RAM estimada: no disponible de forma explícita; el decodificador GGUF Q4_K_M ocupa 946.011.552 bytes, los pesos del encoder 266.077.607 bytes y los filtros 103.040 bytes.
- Opciones de despliegue: app Android empaquetada (APK), binarios QNN para HTP v81, llama.cpp vía GGUF en modo CPU (Termux en el repositorio hermano).
- Latencia/throughput: RTF 0,166 en NPU (tras calentamiento) y 0,515 en CPU con 4 hilos en SM8850; carga de modelo 699,7 ms en CPU y 2.652,7 ms en NPU.

## Comparativa con modelos similares

No se han publicado resultados de benchmarks comparativos con modelos similares en la información disponible. Como referencia estructural, el modelo base `kakaocorp/kanana-2-o-1.3b` es la alternativa directa (sin compilación QNN ni app Android), y el repositorio hermano `JunhoKang/kanana-2-o-1.3b-asr-gguf` ofrece la misma tubería ASR en GGUF para CPU/llama.cpp en Termux.

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Kanana-2-o ASR QNN HTP v81 (esta build) | 1.3B | No disponible | QNN, GGUF, APK | Kanana Open License | Android NPU/CPU |
| kanana-2-o-1.3b (base) | 1.3B | No disponible | No disponible | Kanana Open License | General |
| kanana-2-o-1.3b-asr-gguf (hermano) | 1.3B | No disponible | GGUF | Kanana Open License | CPU/llama.cpp, Termux |

## Limitaciones y advertencias

- Solo se probó un dispositivo (Galaxy Z Fold8 Ultra, SM8850); la velocidad CPU en dispositivos más antiguos es desconocida y puede ser más lenta.
- Las comprobaciones de v1.7 no cubrieron la GUI ni la captura de micrófono.
- El autor advierte que la selección de umid0b se hizo tras revisar los resultados de Stage 7, por lo que los resultados históricos de NPU para umid0b y zip4 (que comparten decodificador) son optimistas; el CER no se volvió a medir.
- No se midió el CER de CPU frente a transcripciones humanas; solo se verificó el acuerdo con la tubería de referencia en 3 clips.
- El modelo está especializado únicamente en coreano; no se documenta soporte multilingüe.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Licencia Kanana Open License (marcada como `other`): deben revisarse las restricciones de uso comercial en el fichero LICENSE antes de desplegar en producción.
- El modo CPU requiere una descarga adicional de 1,21 GB desde el repositorio GGUF hermano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JunhoKang/kanana-2-o-1.3b-asr-qnn-htp-v81
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Repositorio hermano GGUF (CPU/llama.cpp/Termux): https://huggingface.co/JunhoKang/kanana-2-o-1.3b-asr-gguf
- APK v1.7: https://huggingface.co/JunhoKang/kanana-2-o-1.3b-asr-qnn-htp-v81/resolve/main/KananaOnSaegim-v1.7-release.apk
- APK v1.6.1: https://huggingface.co/JunhoKang/kanana-2-o-1.3b-asr-qnn-htp-v81/resolve/main/KananaOnSaegim-v1.6.1-release.apk
- APK v1.6: https://huggingface.co/JunhoKang/kanana-2-o-1.3b-asr-qnn-htp-v81/resolve/main/KananaOnSaegim-v1.6-release.apk
- Decodificador GGUF: https://huggingface.co/JunhoKang/kanana-2-o-1.3b-asr-gguf/resolve/main/decoder.gguf
- Pesos del encoder de audio: https://huggingface.co/JunhoKang/kanana-2-o-1.3b-asr-gguf/resolve/main/audio_pack/weights.pt
- Filtros del encoder de audio: https://huggingface.co/JunhoKang/kanana-2-o-1.3b-asr-gguf/resolve/main/audio_pack/filters.npy
- Licencia: https://huggingface.co/JunhoKang/kanana-2-o-1.3b-asr-qnn-htp-v81/blob/main/LICENSE
