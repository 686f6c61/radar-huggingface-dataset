# BuilderHelm/Cohere-Transcribe-2-Nano-CoreML

## Resumen

Cohere Transcribe 2 Nano CoreML es una conversión a Core ML del modelo de reconocimiento automático del habla Cohere Transcribe 2 Nano de Cohere Labs (450 millones de parámetros), realizada por BuilderHelm AI para ejecución offline en Apple Silicon. El paquete está pensado para transcripción multilingüe en dispositivo (on-device), sin conexión a red, aprovechando Apple Neural Engine y GPU mediante Core ML.

La versión 1.1.0 incluye dos builds: una cuantizada en INT8 (430 MB) como opción por defecto y una en FP16 (886,8 MB) como referencia de paridad. La build INT8 emplea un encoder con cuantización simétrica per-channel INT8 con cómputo en FP16 y un decoder con tablas de búsqueda de 6 bits que mantiene sus cachés en estado de Core ML. Soporta 14 idiomas y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en la eficiencia: en un Mac con chip M5, la build INT8 procesa un clip de unos 9 segundos en 53 ms (150x tiempo real en inglés, 122x en los otros 13 idiomas), con una tasa de error de palabras del 5,72% en inglés (647 clips, modo Verbatim) y un 5,90% de media en los 13 idiomas restantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder de reconocimiento automático del habla (conversión Core ML del modelo Cohere Transcribe 2 Nano); detalles internos de la arquitectura del modelo base no disponibles |
| Parametros totales | 450 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; ventanas de audio de 10, 20 y 35 segundos en el encoder |
| Tipos de cuantizacion | INT8 (encoder simétrico per-channel, cómputo FP16) y 6 bits (decoder con tablas de búsqueda, cómputo FP16); build FP16 sin cuantizar |
| Idiomas soportados | 14: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y mandarín |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage); encoder y decoder empaquetados por separado |

## Arquitectura y entrenamiento

El modelo base es Cohere Transcribe 2 Nano, un sistema de reconocimiento automático del habla de 450 millones de parámetros desarrollado por Cohere Labs. La conversión a Core ML mantiene sin modificar el tokenizador y la configuración del procesador del modelo original. El paquete Core ML separa el modelo en dos componentes: un encoder con tres ventanas de audio (10, 20 y 35 segundos) que comparten un único conjunto de pesos, y un decoder (`FastDecoder6Bit.mlpackage`) que almacena sus cachés en el estado de Core ML y usa tablas de búsqueda de 6 bits para los pesos.

No se ha realizado reentrenamiento en la conversión: la build INT8 iguala la precisión de FP16 en las pruebas multilingües y en las comprobaciones de inglés con datos retenidos. La evaluación se ha hecho con el dataset google/fleurs y con el normalizador de Whisper para inglés en el split de test completo `en_us` de FLEURS. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset del modelo base ni si se emplearon técnicas como RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla multilingüe en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y mandarín).
- Transcripción offline en dispositivo sobre Apple Silicon, sin necesidad de conexión a red.
- Procesamiento por ventanas de audio de 10, 20 y 35 segundos, seleccionando automáticamente la ventana más pequeña que se ajusta a la duración del clip.
- Ejecución en Apple Neural Engine (`CPU_AND_NE`), CPU (`CPU_ONLY`) y GPU (`CPU_AND_GPU`).
- Dos modos de salida evaluados: Verbatim y Clean (normalización de la transcripción).
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni otras capacidades adicionales.

## Casos de uso

- Transcripción de reuniones y notas de voz en Mac: con ventanas de hasta 35 segundos y un rendimiento de 150x tiempo real en inglés, el modelo permite transcribir grabaciones largas por segmentos directamente en el dispositivo, sin enviar audio a servicios en la nube.
- Subtitulado local de vídeo: la velocidad de 122x tiempo real en los 13 idiomas no ingleses permite generar subtítulos en tiempo casi real para contenido en español, francés, alemán, etc., integrando el paquete Core ML en una app de edición o reproducción.
- Dictado multilingüe en aplicaciones de productividad: el soporte de 14 idiomas y la ejecución offline lo hacen adecuado para funciones de dictado en apps de notas o correo donde la privacidad del audio es un requisito.
- Procesamiento de audio en servidores macOS o granjas de Mac: la build INT8 de 430 MB y el uso de Core ML permiten desplegar transcripción por lotes en máquinas Apple Silicon (M1 en VMs de GitHub, M5 en hardware físico) con bajo consumo de memoria (hasta 221 MB de pico en la app de referencia).
- Investigación y evaluación de ASR multilingüe: la build FP16 sirve como referencia de paridad para comparar cuantizaciones y validar tasas de error por idioma sobre FLEURS.
- Integración en apps de accesibilidad: transcripción en directo de conversaciones o contenido audiovisual en el propio dispositivo, con latencias de decenas de milisegundos por clip corto.
- Archivado y búsqueda de audio: transcripción masiva de grabaciones históricas para indexar y buscar por texto, aprovechando el modo offline y la licencia Apache 2.0 para uso comercial.

## Benchmarks y rendimiento

Resultados de la build INT8 en Apple M5 (FLEURS, clips de unos 9 segundos):

| Metrica | 1.0.0 | 1.1.0 |
|---|---:|---:|
| Tiempo mediano, clip inglés FLEURS (~9 s) | 220 ms | 53 ms |
| Velocidad, inglés | 38x tiempo real | 150x tiempo real |
| Velocidad, otros 13 idiomas | 36x tiempo real | 122x tiempo real |
| WER inglés, Verbatim (647 clips) | 5,80% | 5,72% |
| WER inglés, Clean (647 clips) | 5,70% | 5,68% |
| Error medio, otros 13 idiomas | 5,90% | 5,90% |
| Memoria pico de la app | 123 MB | 221 MB |
| Descarga | 529 MB | 430 MB |
| Primer arranque hasta estar listo | 17 s | 23 s |
| Espacio en disco tras primer arranque (aprox.) | 1,1 GB | 2 GB |

Tasa de error por idioma (100 clips de test de FLEURS por idioma, Verbatim; WER o tasa de error de caracteres para japonés, coreano y mandarín):

| Idioma | 1.0.0 | 1.1.0 |
|---|---:|---:|
| Árabe | 13,67% | 13,97% |
| Alemán | 4,64% | 4,64% |
| Griego | 7,70% | 7,54% |
| Español | 3,76% | 3,72% |
| Francés | 4,87% | 4,87% |
| Italiano | 1,48% | 1,67% |
| Japonés | 5,08% | 5,26% |
| Coreano | 5,91% | 5,78% |
| Neerlandés | 4,50% | 4,25% |
| Polaco | 6,63% | 6,57% |
| Portugués | 4,28% | 4,37% |
| Vietnamita | 5,11% | 4,99% |
| Mandarín | 9,04% | 9,04% |
| Media | 5,90% | 5,90% |

Nota del autor: el árabe es el único cambio fuera del intervalo de confianza del 95% para diferencia nula (+0,31 puntos, +0,05 a +0,62); con 13 idiomas comparados, un resultado así puede ser azar. Los datos de inglés usan el normalizador de Whisper sobre el split completo `en_us` de FLEURS y no son comparables con las tablas de precisión de la versión 1.0.0.

## Requisitos de hardware

- VRAM/almacenamiento: build INT8 de 430 MB de descarga; build FP16 de 886,8 MB. Tras el primer arranque, macOS guarda copias preparadas de cada ventana, por lo que el espacio en disco ronda los 2 GB (build INT8) frente a 1,1 GB en la versión anterior.
- Memoria: pico de 221 MB en la app de referencia con la build INT8 en M5 (123 MB en la versión 1.0.0).
- GPU/SoC recomendados: Apple Silicon Macs con macOS 15 o superior. Validado en un Mac con M5 físico (`CPU_AND_NE`) y en VMs M1 de GitHub (`CPU_ONLY` y `CPU_AND_GPU`).
- Cabe en hardware consumer: sí, en cualquier Mac con Apple Silicon; no está pensado para GPU NVIDIA ni para despliegue con vLLM, llama.cpp, Ollama o TGI, al ser un paquete Core ML.
- Opciones de despliegue: Core ML en macOS 15+; requiere BuilderHelmAudio 0.10.0 o superior para usar la build 1.1.0. Los paquetes se compilan localmente; no se distribuye un modelo compilado específico por dispositivo.
- Latencia y throughput: 53 ms medianos por clip de ~9 s en M5 (150x tiempo real en inglés, 122x en los otros 13 idiomas). El primer arranque tarda 23 s hasta estar listo (la ventana de 35 s se prepara primero y las cortas en segundo plano, unos 40 s adicionales); los arranques posteriores tardan 1-2 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2 Nano CoreML (este) | 450 M | Ventanas de 10, 20 y 35 s | 14 | Apache 2.0 | Hugging Face, Core ML para Apple Silicon |
| Cohere Transcribe 2 Nano (base) | 450 M | No disponible | No disponible | No disponible en la informacion | Hugging Face (CohereLabs) |
| Whisper (referencia de normalizacion citada) | No disponible | No disponible | No disponible | No disponible en la informacion | No disponible en la informacion |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- El árabe muestra la tasa de error más alta (13,97% en la build 1.1.0) y es el único idioma con un cambio estadísticamente apreciable respecto a la versión anterior; conviene validar su precisión en el caso de uso concreto.
- El modelo está limitado a Apple Silicon con macOS 15 o superior; no es portable a otras plataformas sin una nueva conversión.
- Requiere BuilderHelmAudio 0.10.0 o superior para la build 1.1.0; versiones anteriores siguen descargando los archivos de la 1.0.0 (disponibles en la revisión `90c9e5c`).
- El primer arranque consume tiempo y disco adicionales (23 s hasta estar listo y ~2 GB en disco tras el primer arranque) porque macOS prepara copias de cada ventana.
- El rendimiento se ha validado en M5 físico y en VMs M1; no hay datos publicados para otros chips Apple Silicon.
- No hay información disponible sobre sesgos, riesgo de alucinación en transcripción, ni sobre el comportamiento con audio ruidoso o acentos no representados en FLEURS.
- La licencia Apache 2.0 permite uso comercial, pero el paquete depende de la licencia y condiciones del modelo base Cohere Transcribe 2 Nano, cuyos términos no se detallan en la información disponible.
- Las cifras de inglés y de los otros idiomas provienen de tablas con reglas de puntuación distintas y no deben compararse entre sí.

## Enlaces

- Hugging Face: https://huggingface.co/BuilderHelm/Cohere-Transcribe-2-Nano-CoreML
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio BuilderHelmAudio: https://github.com/BuilderHelm/BuilderHelmAudio
- Perfil del autor en Hugging Face: https://huggingface.co/BuilderHelm
- ZenVoice (homepage): https://getzenvoice.com
- ZenVoice para Mac (descarga): https://getzenvoice.com/download
- Revisión 1.0.0 de los archivos: https://huggingface.co/BuilderHelm/Cohere-Transcribe-2-Nano-CoreML/tree/90c9e5c253398ae571e672273754809ee43b0d4e
- Dataset de evaluación: https://huggingface.co/datasets/google/fleurs
