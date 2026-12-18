# desert-ant-labs/clear

## Resumen

Clear es un modelo de mejora de voz (speech enhancement) orientado a la inferencia en dispositivo, desarrollado por Desert Ant Labs. Su tarea es la de audio-a-audio: recibe voz grabada en condiciones acusticas adversas (ruido ambiental, reverberacion de salas sin tratar, niveles irregulares) y devuelve audio limpio a 48 kHz, con reduccion de ruido, eliminacion de eco de sala y normalizacion de sonoridad. El modelo se distribuye a traves de un SDK multiplataforma (Swift, Kotlin, JavaScript) y no como pesos de un transformer de texto.

La relevancia del modelo reside en su enfoque "on-device": los pesos se ejecutan en Core ML en plataformas Apple y en los denominados Ant Kernels en Android, Linux, Windows y navegador (WebAssembly), sin depender de la nube. Esto lo hace adecuado para aplicaciones de podcasting, grabacion de reuniones, microfonos Bluetooth y microfonos integrados de movil, donde la latencia y la privacidad son criticas. El repositorio ocupa 0,4 GB e incluye formatos TFLite y ONNX, ademas de los artefactos para Core ML y los kernels propios.

No se dispone de informacion publica sobre el numero de parametros, la arquitectura interna exacta ni el dataset de entrenamiento, por lo que los apartados correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de mejora de voz, pesos en TFLite/ONNX/Core ML) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (procesa audio por ventanas; no se especifica la duracion maxima) |
| Tipos de cuantizacion | no disponible (se distribuyen artefactos TFLite, ONNX y Core ML; no se detallan precisiones) |
| Idiomas soportados | no disponible (procesamiento de voz independiente del idioma) |
| Licencia | desert-ant-labs-source-available (licencia propia de codigo disponible) |
| Formato de pesos | TFLite, ONNX, Core ML y kernels propios (Ant Kernels) |
| Frecuencia de salida | 48 kHz |
| Canales | Mono por defecto; estereo opcional (coste de 1,8x respecto a mono) |
| Variantes | Dos variantes del mismo tamano y velocidad (p. ej. `clearNatural`) |
| Plataformas | iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador, Node |
| Version de pesos | v0.4.1 |

## Arquitectura y entrenamiento

La informacion publica no detalla la arquitectura interna del modelo (no se especifica si es una red convolucional, un modelo tipo U-Net, un transformer de audio o una combinacion). Lo que si se documenta es la interfaz de ejecucion: los pesos se compilan a Core ML para Apple y a los Ant Kernels propios para el resto de plataformas, con builds de WebAssembly para navegador y binarios nativos para Node (linux-x64, linux-arm64, darwin-arm64).

El modelo realiza tres operaciones conjuntas sobre la senal: reduccion de ruido (HVAC, teclado, clics de raton, roces de microfono, zumbido de sala, ventiladores de portatil, ruido de cafeteria), eliminacion de reverberacion de salas sin tratar y normalizacion de sonoridad con un masterizado conjunto de canales (una ganancia y una envolvente de limitador compartidas). El SDK expone medidas objetivas como `measuredLUFS`, `measuredTruePeakDBFS` y `realtimeFactor`, lo que permite monitorizar el resultado. No se documenta el numero de tokens de audio, la composicion del dataset ni si se empleo entrenamiento adversario, RLHF o tecnicas similares.

## Capacidades

- Reduccion de ruido de fondo en voz grabada con microfonos integrados, Bluetooth o de reunion.
- Eliminacion de reverberacion (dereverberacion) de habitaciones, oficinas y habitaciones de hotel sin tratar.
- Normalizacion de sonoridad con presets de destino (por ejemplo, Spotify) y medicion de LUFS y true peak.
- Masterizado de estereo con ganancia y limitador conjuntos, preservando la imagen estereo original.
- Salida fija a 48 kHz y modo mono por defecto con opcion de preservar canales.
- Procesamiento en tiempo real en dispositivo mediante Core ML y Ant Kernels (WebAssembly en navegador).
- Ejecucion sin conexion a la nube; descarga y cache de pesos desde Hugging Face en el primer uso.
- API en Swift, Kotlin y JavaScript/TypeScript, con variantes de procesamiento en memoria (sin sistema de archivos).
- No es un modelo de texto: no soporta generacion de lenguaje, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- **Podcasting y creacion de video**: grabar en una cafeteria o en una habitacion sin tratar y obtener audio con sonido "de estudio" a 48 kHz, con reduccion de ruido y dereverberacion, sin coste de nube.
- **Grabadoras de reuniones**: limpiar audio capturado con microfonos de sala o Bluetooth, normalizando el volumen para que las voces se escuchen de forma consistente en la transcripcion posterior.
- **Aplicaciones de voz en movil (iOS/Android)**: integrar el SDK en Swift o Kotlin para mejorar el audio del microfono integrado antes de enviarlo a un motor de reconocimiento de voz o a una llamada.
- **Edicion de audio en navegador**: usar el build WebAssembly en una web de edicion o grabacion para procesar voz localmente sin subir archivos a un servidor.
- **Pipelines de servidor en Node**: importar el subpath `/native` para procesar lotes de grabaciones en Linux x64/arm64 o macOS arm64 dentro de un backend.
- **Aplicaciones de accesibilidad**: mejorar la inteligibilidad de grabaciones de voz para personas con dificultades auditivas, reduciendo ruido y reverberacion.
- **Masterizado rapido para plataformas de streaming**: aplicar presets de loudness (por ejemplo, Spotify) y medir true peak para cumplir requisitos de distribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas operativas: coste de estereo de 1,8x respecto a mono, salida a 48 kHz y exposicion de `realtimeFactor` para medir velocidad de inferencia en cada dispositivo.

## Requisitos de hardware

- **VRAM**: no disponible. El modelo esta disenado para ejecucion en dispositivo (CPU/NPU/GPU integradas) y el repositorio completo ocupa 0,4 GB, lo que sugiere una huella de memoria moderada, pero no se publican cifras de VRAM.
- **GPU recomendadas**: no se especifican; el enfoque es Core ML en Apple (Neural Engine/GPU) y Ant Kernels en el resto de plataformas, incluyendo CPU.
- **Consumer GPU**: no aplica como requisito; el modelo esta pensado para moviles, portatiles y navegadores.
- **Opciones de despliegue**: SDK oficial con paquetes Swift (`desert-ant-core` 7.0.1), Kotlin (`ai.desertant:clear`), JavaScript (`@desert-ant-labs/clear` para navegador y `/native` para Node), y artefactos TFLite/ONNX para integraciones propias.
- **Latencia y throughput**: no se publican cifras absolutas; el SDK expone `realtimeFactor` y `phaseTimings.modelPredictSec` para medirlas en cada dispositivo. El coste relativo de estereo frente a mono se documenta como 1,8x.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables en la informacion proporcionada (ni parametros, ni benchmarks, ni contexto) que permitan una comparativa cuantitativa fiable con alternativas de mejora de voz. Se indica, por tanto, "no disponible".

## Limitaciones y advertencias

- **Licencia**: la licencia `desert-ant-labs-source-available` es propia y no es una licencia open source estandar; es necesario revisar los terminos en https://license.desertant.com/ antes de cualquier uso comercial.
- **Idiomas**: no se documenta soporte ni evaluacion por idioma; al ser un modelo de mejora de senal, el comportamiento puede variar segun el tipo de voz y el ruido.
- **Estereo**: el modo por defecto es mono; preservar estereo duplica el coste de inferencia (1,8x) y requiere activarlo explicitamente.
- **Reverberacion**: el modelo elimina reverberacion pero no anade ninguna; no debe esperarse un efecto de "sala" artificial.
- **Sesgos y alucinacion**: no se documentan sesgos conocidos ni riesgos de artefactos, aunque la model card afirma no introducir pumping ni ruido musical; no hay evaluaciones independientes publicadas.
- **Dependencia del SDK**: la seleccion de variantes solo es posible desde el SDK de Swift (`Clear(variant:)`); en otras plataformas no se documenta el mecanismo.
- **Descarga de pesos**: el SDK descarga los pesos desde Hugging Face en el primer uso y los cachea, lo que requiere conectividad inicial o precarga.
- **Datos no disponibles**: no hay informacion sobre arquitectura, parametros, cuantizacion, dataset de entrenamiento ni benchmarks, lo que limita la evaluacion tecnica en profundidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/clear
- Pesos v0.4.1: https://huggingface.co/desert-ant-labs/clear/tree/v0.4.1
- Demo: https://desertant.com/models/clear/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Descargas y cache de modelos: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
- Licencia: https://license.desertant.com/
