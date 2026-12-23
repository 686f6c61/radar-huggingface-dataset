# m-moravcik/phonon-2.5-ane-coreml

## Resumen

Phonon-2.5 ANE Core ML es una conversión a Core ML del modelo de reconocimiento automático del habla (ASR) Phonon-2.5 de Fermion Research, cuyo encoder ha sido adaptado para ejecutarse en el Apple Neural Engine. El modelo subyacente deriva de NVIDIA Parakeet TDT 0.6B v3 y soporta 25 idiomas. Esta variante concreta, publicada por el usuario m-moravcik, es una copia de la conversión original de ferdinandl007, con los ficheros Core ML sin modificar.

La relevancia de esta build radica en que resuelve dos problemas técnicos del compilador del Neural Engine: el layout de pesos de paleta de 3 bits (que el compilador rechazaba) y la aproximación burda de las funciones sigmoid y silu del hardware. El resultado son transcripciones idénticas a la build GPU en 83 clips de validación, con un consumo energético de aproximadamente 2,6-3,0 J por minuto de audio frente a 18-23 J en GPU, y una velocidad de 124-126 veces tiempo real.

Es un paquete de despliegue orientado a macOS 15 e iOS 18 en adelante, pensado para aplicaciones que necesitan ASR local en Apple Silicon con bajo consumo energético, integrable mediante la librería FluidAudio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ASR derivado de NVIDIA Parakeet TDT (encoder en Core ML para Apple Neural Engine) |
| Parámetros totales | 0,6 B (modelo base Parakeet TDT 0.6B v3) |
| Parámetros activos | no disponible (no es MoE; TDT es un modelo híbrido transducer) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Pesos con paleta de 5 valores en layout sparse-g8 (máscara de 1 bit + paleta de 6 bits); 240 matrices paletizadas |
| Idiomas soportados | 25 idiomas (según la model card); lista detallada no disponible |
| Licencia | CC-BY-4.0 (pesos); código Apache-2.0 |
| Formato de pesos | Core ML (`.mlmodelc`); encoder, preprocesador, decoder, JointDecisionv3 y vocabulario |

## Arquitectura y entrenamiento

El modelo base Phonon-2.5 de Fermion Research es una variante de NVIDIA Parakeet TDT 0.6B v3, una arquitectura transducer con token-and-duration (TDT) para reconocimiento del habla. Esta versión Core ML separa el pipeline en preprocesador, encoder, decoder, JointDecisionv3 y vocabulario; de todos ellos, solo el `Encoder.mlmodelc` se modifica respecto a la build GPU publicada en Muesli-HQ/phonon-2.5-coreml.

Las modificaciones técnicas en este encoder son dos. Primero, el layout de pesos original almacena pesos de cinco valores como índices de paleta de 3 bits, que el compilador del Neural Engine rechaza; se sustituye por el layout `sparse-g8` (máscara de 1 bit más paleta de 6 bits), manteniendo las 240 matrices paletizadas bit-exactas respecto al checkpoint. Segundo, el Neural Engine evalúa `silu` y `sigmoid` con una aproximación interna de baja precisión, fuente de la deriva de activaciones reportada; se reescriben las 72 operaciones `silu` y 24 `sigmoid` a sus definiciones exactas `x/(1+exp(-x))` y `1/(1+exp(-x))`. Los detalles de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe: 25 idiomas según la model card.
- Transcripción en tiempo real: 124-126 veces tiempo real en Neural Engine.
- Ejecución local en Apple Silicon con bajo consumo energético (2,6-3,0 J por minuto de audio).
- Transcripciones bit-idénticas a la build GPU en los 83 clips de validación.
- Integración mediante FluidAudio (API Swift basada en `AsrManager` y `AsrModels.loadLocal`).
- Soporte de cálculo en Neural Engine con contrato de componentes v3.
- No se documentan capacidades de tool calling, agentes, visión ni audio; el pipeline es exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones en macOS: integración en apps nativas sobre macOS 15+, aprovechando el Neural Engine para procesar audio localmente con bajo consumo (2,6-3,0 J/min) y sin enviar datos a la nube.
- Subtitulación en tiempo real en video: el modelo procesa audio a 124-126 veces tiempo real, lo que permite generar subtítulos con baja latencia en flujos pregrabados y puntuales en directo.
- Dictado por voz en apps de productividad: el ASR local sobre Neural Engine es adecuado para apps que requieren privacidad y no pueden depender de servicios en la nube.
- Aplicaciones iOS 18 de notas de voz: el soporte de iOS 18 permite transcribir grabaciones en el dispositivo en apps móviles, evitando el coste de API externas.
- Transcripción multilingüe en dispositivos: con 25 idiomas, es útil para herramientas de accesibilidad o análisis de contenido en varios idiomas sin cambiar de modelo.
- Procesamiento por lotes de archivos de audio en Apple Silicon: el rendimiento de 124-126x en tiempo real permite transcribir grandes volúmenes de audio (podcasts, jornadas de archivo) en minutos.
- Pipelines de análisis de voz en equipos de investigación con Mac: la licencia CC-BY-4.0 facilita el uso en proyectos académicos con atribución.

## Benchmarks y rendimiento

Validación publicada por el autor para la build original (Mac con Apple Silicon, macOS 26, FluidAudio 0.18.4) comparando el encoder contra el encoder fp32 en PyTorch sobre ventanas de 15 segundos, y transcripciones sobre 83 clips (3 de LibriSpeech, 20 de FLEURS para inglés, alemán, francés y español, en tres pasadas):

| Encoder | Dispositivo | Similitud coseno vs fp32 | NRMSE vs fp32 | Transcripciones idénticas a la build GPU |
|---|---|---:|---:|---:|
| 3-bit publicado | GPU | 0,999997 | 0,0012 | — |
| sparse-g8, sigmoid interno | Neural Engine | 0,999546 | 0,0314 | 77/83 |
| **Este encoder** | **Neural Engine** | **0,999996** | **0,0020** | **83/83** |

Rendimiento: 124-126 veces tiempo real en Neural Engine, frente a 111-119 en la build GPU. Energía: 2,6-3,0 J por minuto de audio en Neural Engine, frente a 18-23 J en GPU (medido con contadores IOReport, línea base en reposo sustraída). La model card advierte de que son resultados de una sola máquina y 83 clips, no un benchmark completo.

## Requisitos de hardware

- Ejecución orientada a Apple Neural Engine en chips Apple Silicon (Mac con Apple Silicon); requisito de macOS 15 / iOS 18 o superior.
- VRAM unificada estimada: no disponible de forma explícita; el modelo base tiene 0,6B parámetros y los pesos paletizados reducen el tamaño en disco.
- GPU compatibles: Apple Silicon en Mac (validado en Mac con Apple Silicon con macOS 26); no se documenta soporte en GPU NVIDIA ni AMD.
- No aplica a consumer GPU no Apple. No se indica compatibilidad con GPUs de escritorio.
- Opciones de despliegue: Core ML sobre Apple Neural Engine integrado mediante FluidAudio 0.18.4 (api Swift, `AsrModels.loadLocal(..., encoderComputeUnits: .cpuAndNeuralEngine)`); no se documentan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia de primera carga: compilación del encoder para el Neural Engine de aproximadamente un minuto; cargas posteriores en menos de un segundo.
- Throughput: 124-126 veces tiempo real (en una sola máquina, 83 clips).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| m-moravcik/phonon-2.5-ane-coreml (este) | 0,6 B | no disponible | 25 | CC-BY-4.0; código Apache-2.0 | Core ML / Neural Engine / FluidAudio |
| Muesli-HQ/phonon-2.5-coreml | 0,6 B | no disponible | 25 | CC-BY-4.0 (weigths). Código Apache-2.0 | Core ML (build GPU de referencia) |
| ferdinandl007/phonon-2.5-ane-coreml | 0,6 B | no disponible | 25 | CC-BY-4.0 | Core ML / Neural Engine |
| FermionResearch/Phonon-2.5 | 0,6 B | no disponible | 25 | CC-BY-4.0 | Checkpoint original (model.fermion) |

Las cuatro variantes comparten checkpoint base (Parakeet TDT 0.6B v3 derivado); difieren en empaquetado y dispositivo de ejecución. No se dispone de comparativas con modelos ASR de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- Resultados de validación procedentes de una única máquina y 83 clips: no constituyen un benchmark exhaustivo.
- Requiere macOS 15 / iOS 18 o superior; no funciona en sistemas operativos anteriores ni en hardware sin Neural Engine.
- La primera compilación del encoder tarda aproximadamente un minuto en cada dispositivo.
- Los idiomas están declarados como 25 pero la lista detallada no está disponible; la validación de transcripciones cubre solo inglés, alemán, francés y español (20 clips cada uno).
- Riesgo de deriva de activaciones en Neural Engine si se sustituye el encoder por una versión con sigmoid interno (la build original obtiene 77/83 transcripciones idénticas, frente a 83/83 de esta).
- Licencia CC-BY-4.0 en pesos: requiere atribución completa de la cadena NVIDIA, Fermion Research y Muesli-HQ (ver `NOTICE`); el autor indica que el repositorio no implica aval de esas entidades.
- Este repositorio es una copia del de ferdinandl007; la model card advierte de que el checksum de README.md en `checksums.json` corresponde al README original, no a este.
- No se documentan capacidades de generación de texto, razonamiento, código ni visión; el modelo es exclusivamente ASR.
- No se dispone de lista de sesgos conocidos ni de tasas de alucinación en la información proporcionada.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/m-moravcik/phonon-2.5-ane-coreml
- Conversión original (ferdinandl007): https://huggingface.co/ferdinandl007/phonon-2.5-ane-coreml
- Modelo base: https://huggingface.co/FermionResearch/Phonon-2.5
- Build GPU de referencia (Muesli-HQ): https://huggingface.co/Muesli-HQ/phonon-2.5-coreml
- Código de conversión (FluidInference/mobius): https://github.com/FluidInference/mobius
