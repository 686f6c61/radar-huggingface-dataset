# desert-ant-labs/uhm

## Resumen

Uhm es un modelo de clasificación de audio desarrollado por Desert Ant Labs, diseñado específicamente para detectar y localizar muletillas y disfluencias del habla ("uh", "um", "hmm") en grabaciones de audio. A diferencia de los enfoques basados en transcripción, Uhm opera directamente sobre la señal acústica sin necesidad de un transcriptor, lo que permite una localización precisa con resolución de 20 ms por frame. El modelo está pensado para ejecutarse en dispositivo (on-device) en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.

El modelo se distribuye en formato Ant Kernels (pesos int8, 25 MB) para las builds de Core ML y Ant Kernels, junto con un clasificador auxiliar Core ML (`UhmLabel.mlmodel`, 13 KB) que etiqueta el tipo de muletilla en plataformas Apple. Está entrenado en inglés con transferencia acústica a español, francés, alemán y neerlandés, y su caso de uso principal es la edición automática de audio para eliminar muletillas sin recortar palabras reales.

Su relevancia actual radica en que ofrece una solución ligera (25 MB de pesos) y privada (sin envío de audio a la nube) para un problema muy concreto de producción de contenido: la limpieza de grabaciones de voz en entrevistas, pódcast y vídeo, con control fino sobre el equilibrio entre precisión y recall.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador de audio por frames; detalles de la red no publicados) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de hasta 30 s (entrada de 16 kHz mono) |
| Tipos de cuantizacion | Pesos int8 (formato Ant Kernels); Core ML para el etiquetador auxiliar |
| Idiomas soportados | Inglés (entrenamiento), con transferencia acústica a español, francés, alemán y neerlandés |
| Licencia | desert-ant-labs-source-available (licencia source-available propia) |
| Formato de pesos | Ant Kernels (`ant/uhm.antk`, int8) y Core ML (`UhmLabel.mlmodel`) |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna de la red (tipo de capas, número de parámetros o diseño del encoder acústico). La información disponible indica que el modelo procesa audio mono a 16 kHz en ventanas de hasta 30 segundos y produce, para cada frame de 20 ms, una distribución softmax sobre 6 clases. Esto implica un modelo de clasificación por frames con resolución temporal de 20 ms, adecuado para delimitar el inicio y el fin de cada muletilla.

El entrenamiento se realizó en inglés, con transferencia acústica a español, francés, alemán y neerlandés. No se especifican el número de tokens o horas de audio, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO (no aplicables directamente a un clasificador de audio). Como innovación destacable, el modelo no requiere transcripción: detecta las muletillas directamente desde la señal de audio, y el SDK incluye una función de reconciliación con palabras del transcriptor (`reconcileWords` en Swift, parámetro `words` en Kotlin y JavaScript) que ajusta los rangos de palabras para recortar muletillas sin cortar palabras reales.

## Capacidades

- Detección de muletillas y disfluencias ("uh", "um", "hmm") con localización precisa por frame (resolución de 20 ms).
- Funcionamiento sin transcripción: analiza directamente la señal de audio.
- Etiquetado del tipo de muletilla (uh, um, hmm, and, other) mediante el clasificador Core ML auxiliar en plataformas Apple; en el resto de plataformas el tipo es `null`.
- Control configurable del equilibrio precisión/recall mediante presets de umbral de confianza: `.precision` (0,75), `.balanced` (0,65, por defecto) y `.recall` (0,50).
- Duración mínima configurable del span detectado (0,12 s por defecto; ajustable, por ejemplo, a 0,08 s).
- Reconciliación con palabras del transcriptor para recortar muletillas sin cortar palabras reales.
- Soporte de audio en múltiples formatos en Apple (cualquier formato legible por AVFoundation, decodificado a 16 kHz mono) y PCM crudo en el resto de plataformas.
- Ejecución on-device en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador (WebAssembly) y Node (build nativo para linux-x64, linux-arm64 y darwin-arm64).
- Seguimiento de progreso en archivos largos y cancelación de tareas.
- Multilingüe: inglés con transferencia acústica a español, francés, alemán y neerlandés.

## Casos de uso

- Limpieza automática de pódcast y entrevistas: el modelo detecta cada muletilla con resolución de 20 ms y, combinado con la reconciliación de palabras del transcriptor, permite recortar los segmentos marcados sin cortar palabras reales. El preset `.precision` (0,75) es adecuado cuando el recorte es automático.
- Edición de vídeo para creadores de contenido: integración en el pipeline de postproducción para eliminar "uh" y "um" de forma selectiva, usando el preset `.recall` (0,50) cuando se prefiere revisar y confirmar cada muletilla antes de cortar.
- Herramientas de accesibilidad y entrenamiento de locución: análisis de grabaciones para cuantificar la frecuencia de disfluencias y generar informes de mejora, ejecutándose en dispositivo sin enviar audio a la nube.
- Aplicaciones móviles de grabación de voz: el SDK para iOS y Android (25 MB de pesos int8) permite ofrecer limpieza de audio en tiempo de edición dentro de la propia app, con privacidad total.
- Procesamiento por lotes en servidor: mediante el build nativo de Node (linux-x64, linux-arm64, darwin-arm64) o la build de navegador con WebAssembly, se pueden procesar archivos de audio en pipelines automatizados de transcripción y limpieza.
- Investigación en lingüística y análisis del habla: extracción de spans de disfluencia etiquetados por tipo (en Apple) para estudios de fluidez verbal en inglés, español, francés, alemán y neerlandés.
- Transcripción asistida: como paso previo a un ASR, eliminar o marcar muletillas para mejorar la calidad de la transcripción final y reducir artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los pesos ocupan 25 MB en int8 (formato Ant Kernels), por lo que el consumo de memoria es muy reducido y compatible con dispositivos móviles.
- GPU recomendadas: no se especifican. El modelo está diseñado para ejecución on-device en CPU/GPU/NPU de dispositivos Apple (Core ML) y en Android, Linux, Windows y navegador mediante Ant Kernels; en Node se distribuye build nativo para linux-x64, linux-arm64 y darwin-arm64.
- Cabe en cualquier dispositivo consumer: móviles iOS/Android, ordenadores de escritorio y navegadores con WebAssembly, dado el tamaño de 25 MB de pesos.
- Opciones de despliegue: SDK oficial en Swift (paquete `desert-ant-core` desde 7.0.1), Kotlin (`ai.desertant:uhm` con BOM 7.0.1) y JavaScript (`@desert-ant-labs/uhm`, con subruta `/native` para Node). Los pesos se descargan de Hugging Face en el primer uso y se cachean.
- Latencia y throughput estimados: no disponibles. El SDK expone `phaseTimings.inferenceSec` para medir el tiempo de inferencia en cada ejecución.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Uhm es un clasificador de audio especializado en detección de muletillas, una tarea de nicho para la que no se han identificado alternativas equivalentes en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uhm (desert-ant-labs) | No disponible (pesos de 25 MB int8) | Ventanas de audio de hasta 30 s | No disponible | desert-ant-labs-source-available | Hugging Face, SDK Swift/Kotlin/JS |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El entrenamiento se realizó en inglés; el soporte de español, francés, alemán y neerlandés se basa en transferencia acústica, por lo que el rendimiento en esos idiomas puede ser inferior al del inglés.
- El etiquetado del tipo de muletilla (uh, um, hmm, and, other) solo está disponible en plataformas Apple mediante el clasificador Core ML auxiliar; en Kotlin y JavaScript el campo `type` es `null`.
- La licencia es source-available propia (`desert-ant-labs-source-available`), no open source estándar; es necesario revisar los términos en https://license.desertant.com/ antes de usar el modelo en producción o con fines comerciales.
- El modelo está limitado a la detección de muletillas y disfluencias; no realiza transcripción, diarización ni otras tareas de audio.
- La duración mínima del span detectado (0,12 s por defecto) puede hacer que se omitan muletillas muy cortas si no se ajusta el parámetro.
- El equilibrio entre precisión y recall debe elegirse según el caso de uso: el preset `.precision` puede perder muletillas, mientras que `.recall` puede generar falsos positivos que requieran revisión manual.
- No se han publicado benchmarks que permitan evaluar el rendimiento cuantitativo en cada idioma o tipo de audio.
- El modelo requiere audio mono a 16 kHz; en Apple el SDK decodifica automáticamente desde cualquier formato legible por AVFoundation, pero en otras plataformas hay que proporcionar PCM mono.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/uhm
- Pesos v1.2.1: https://huggingface.co/desert-ant-labs/uhm/tree/v1.2.1
- Demo: https://desertant.com/models/uhm/
- Licencia: https://license.desertant.com/
- Repositorio SDK (desert-ant-core): https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Descargas y caché del modelo: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
