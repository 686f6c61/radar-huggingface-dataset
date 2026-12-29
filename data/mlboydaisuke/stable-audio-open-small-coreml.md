# mlboydaisuke/Stable-Audio-Open-Small-CoreML

## Resumen

Stable Audio Open Small Core ML es la conversion a formato Core ML del modelo de generacion de audio a partir de texto Stability AI Stable Audio Open Small, realizada por el usuario mlboydaisuke (john-rocky) para su ejecucion en dispositivo en iPhone, iPad y Mac. El modelo resuelve la sintesis de audio estereo a 44,1 kHz a partir de una descripcion textual, con una duracion maxima de 11,9 segundos por generacion.

La relevancia actual de esta ficha reside en que permite ejecutar un modelo generativo de audio completo sin conexion y sin servidores externos en hardware Apple, algo poco comun en la categoria. La conversion se ha dividido en cuatro paquetes Core ML (codificador T5, embedder numerico, DiT y decodificador VAE) que se ejecutan en secuencia desde Swift, con un pico de memoria de aproximadamente 1200 MB y compatibilidad con iOS 17.0 o superior.

El modelo subyacente emplea una arquitectura Rectified Flow DiT combinada con un codificador de texto T5 y un VAE Oobleck. El repositorio ocupa 1,6 GB y la descarga completa de los paquetes asciende a 1,41 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT con rectified flow para el difusor, codificador de texto T5, VAE Oobleck |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada de texto acotada al codificador T5) |
| Tipos de cuantizacion | conversion a Core ML en FP16 (comportamiento por defecto de coremltools), con paquetes separados por compute unit |
| Idiomas soportados | no disponible (el prompt de texto es libre, sin lista declarada) |
| Licencia | Stability AI Community License (hereda la licencia del modelo base) |
| Formato de pesos | Core ML `.mlpackage` dentro de archivos `.zip` (cuatro paquetes), mas `t5_vocab.json` |

Detalles adicionales de los paquetes:

| Paquete | Tamano | Compute units |
|---|---:|---|
| `StableAudioT5Encoder.mlpackage.zip` | 94 MB | `cpuAndGPU` |
| `StableAudioNumberEmbedder.mlpackage.zip` | 367 KB | `cpuAndGPU` |
| `StableAudioDiT.mlpackage.zip` | 1,18 GB | `cpuOnly` |
| `StableAudioVAEDecoder.mlpackage.zip` | 138 MB | `cpuAndGPU` |
| `t5_vocab.json` | 732 KB | no aplica |

## Arquitectura y entrenamiento

El modelo base es Stability AI Stable Audio Open Small, publicado en 2024 y referenciado en el articulo arXiv:2505.08175. Combina tres componentes: un codificador de texto T5 que transforma el prompt en embeddings, un modelo de difusion de tipo DiT con rectified flow que genera el latente de audio, y un VAE Oobleck que decodifica ese latente en audio estereo PCM a 44,1 kHz. La generacion esta acotada a 11,9 segundos por secuencia.

La conversion Core ML, realizada con `coremltools`, mantiene los paquetes sin estado: toda la secuenciacion, el buffering y la gestion de tensores reside en el codigo Swift del integrador. La configuracion de `computeUnits` por paquete no es opcional, ya que la conversion se verifico contra esos valores concretos; mover un paquete a otro compute unit puede alterar la numerica (desbordamiento en atencion FP16) o provocar un fallo en GPU. El paquete DiT se ejecuta en `cpuOnly`, mientras que T5, el embedder y el VAE usan `cpuAndGPU`. El autor documenta problemas durante la conversion (overflow FP16, limites de buffer en ANE, manejo de strides) en `docs/coreml_conversion_notes.md` del repositorio CoreML-Models.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base a partir de la informacion disponible.

## Capacidades

- Generacion de audio musical y sonoro a partir de descripciones en lenguaje natural (text-to-audio).
- Salida estereo a 44,1 kHz con duracion maxima de 11,9 segundos.
- Inferencia completamente en dispositivo en iPhone, iPad y Mac, sin dependencia de red.
- Compatible con iOS 17.0 o superior.
- Ejecucion mediante paquetes Core ML independientes que el codigo Swift encadena secuencialmente.
- No consta soporte de tool calling, agentes, vision ni otros modos; el modelo es exclusivamente de texto a audio.

## Casos de uso

- Generacion de efectos de sonido y colas musicales dentro de una aplicacion iOS: la app puede producir pistas breves sin conexion, lo que resulta adecuado para apps de edicion de video, podcasting o redes sociales que requieren funcionar en modo avion.
- Prototipado musical en dispositivo: compositores o disenadores pueden iterar prompts en un Mac sin servidor y obtener fragmentos de hasta 11,9 segundos para explorar texturas sonoras.
- Sonorizacion de notificaciones o experiences interactivas en apps nativas: el modelo cabe en un flujo Swift, con pico aproximado de 1200 MB, siempre que la app gestione la carga secuencial de los cuatro paquetes.
- Educacion y demostraciones de IA generativa: el proyecto de ejemplo `StableAudioDemo` en SwiftUI sirve para ilustrar un pipeline completo T5 a DiT a VAE en un dispositivo Apple.
- Investigacion sobre inferencia en dispositivo: los scripts de conversion y las notas de problemas permiten reproducir el proceso para otros modelos DiT y estudiar los limites de ANE y FP16.
- Evaluacion comparativa de pipelines Core ML: la separacion en cuatro paquetes y las configuraciones de compute units hacen del repositorio un caso util para medir latencia, memoria y precision en distintos dispositivos Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara datos operativos: tamano de descarga de 1,41 GB, pico de RAM aproximado de 1200 MB, minimo de iOS 17.0 y los compute units verificados para cada paquete.

## Requisitos de hardware

- Pico de RAM: aproximadamente 1200 MB segun la model card.
- Tamano total de paquetes: 1,41 GB (1,6 GB de repositorio).
- Plataformas: iPhone, iPad y Mac con iOS 17.0 o superior (para iPhone/iPad).
- Paquetes T5, embedder y VAE: configuracion `cpuAndGPU`.
- Paquete DiT: configuracion `cpuOnly` (1,18 GB de pesos).
- Carga secuencial obligatoria: el autor advierte que dos modelos Core ML grandes residentes a la vez provocan OOM en iPhone.
- Opciones de despliegue: integracion directa en Xcode (compilacion en build time) o compilacion en tiempo de ejecucion con `MLModel.compileModel(at:)`.
- Aplicacion de demostracion: `sample_apps/StableAudioDemo` (SwiftUI) y la app Models Zoo en App Store.
- Latencia y throughput concretos: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Plataforma | Licencia |
|---|---|---|---|---|
| Stable Audio Open Small Core ML (este) | no disponible | hasta 11,9 s, 44,1 kHz estereo | Core ML (iPhone, iPad, Mac) | Stability AI Community License |
| Stable Audio Open Small (upstream) | no disponible | hasta 11,9 s, 44,1 kHz estereo | PyTorch, GPU general | Stability AI Community License |
| Otros modelos text-to-audio en formato Core ML | no disponible | no disponible | Core ML | no disponible |

La unica comparacion sustentada por la informacion disponible es frente al modelo base `stabilityai/stable-audio-open-small`, del cual esta version es una conversion cuantizada en FP16 y empaquetada para Core ML con el mismo limite de 11,9 segundos y la misma licencia. No se dispone de datos de otros modelos comparables.

## Limitaciones y advertencias

- La licencia Stability AI Community License es gratuita para uso no comercial y uso comercial limitado; es necesario revisar los terminos exactos antes de distribuir una aplicacion en produccion.
- El modelo genera audio de hasta 11,9 segundos; no es adecuado para composiciones largas sin mecanismos de concatenacion externos.
- La configuracion de compute units es critica: cambiar un paquete a otro compute unit puede alterar resultados numericos (overflow en atencion FP16) o provocar fallos de ejecucion.
- Dos paquetes grandes residentes simultaneamente causan OOM en iPhone, por lo que el codigo Swift debe copiar salidas y liberar modelos antes de cargar el siguiente.
- Los paquetes son sin estado; toda la logica de secuenciacion y buffering corre a cargo del desarrollador.
- Riesgo de alucinacion y sesgos del modelo subyacente: no disponibles en la informacion proporcionada; se recomienda consultar la model card del modelo base.
- Cobertura de idiomas del prompt: no disponible.
- No se han publicado benchmarks de calidad de audio ni de latencia para esta conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/Stable-Audio-Open-Small-CoreML
- Modelo base: https://huggingface.co/stabilityai/stable-audio-open-small
- Articulo referenciado: https://arxiv.org/abs/2505.08175
- Script de conversion: https://github.com/john-rocky/CoreML-Models/blob/master/conversion_scripts/convert_stable_audio.py
- Notas de conversion: https://github.com/john-rocky/CoreML-Models/blob/master/docs/coreml_conversion_notes.md
- Indice de modelos Core ML: https://github.com/john-rocky/CoreML-Models
- App de demostracion (SwiftUI): https://github.com/john-rocky/CoreML-Models/tree/master/sample_apps/StableAudioDemo
- Models Zoo en App Store: https://apps.apple.com/app/id6762083207
- Coleccion Core ML Model Zoo: https://huggingface.co/collections/mlboydaisuke/core-ml-model-zoo-6a7078dc888e7b13efd35631
- Solicitudes de modelos en dispositivo: https://github.com/john-rocky/on-device-requests
