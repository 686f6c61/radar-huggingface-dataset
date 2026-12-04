# lkazarin/gigaam-v4-coreml

## Resumen

GigaAM v4 Core ML es un espejo (mirror) de los pesos del motor de reconocimiento de voz GigaAM v4 de SaluteDevices, empaquetados en formato Core ML para su uso en la aplicación macOS Voice2Text. El modelo original GigaAM v4 es un sistema de reconocimiento de voz end-to-end basado en arquitectura RNN-T (Recurrent Neural Network Transducer), desarrollado por SaluteDevices y publicado bajo licencia MIT. Este repositorio concreto no contiene el modelo completo, sino únicamente los ficheros que la aplicación descarga en tiempo de ejecución: la cabeza RNN-T (`e2e.f32`), el fichero de configuración `runtime.json`, la ventana y el banco de filtros mel (`window.f32`, `mel.f32`) y el manifiesto con los pesos del encoder (`Manifest.json`, `weight.bin`).

La relevancia de este repositorio es fundamentalmente práctica: garantiza que la aplicación Voice2Text no dependa de que un repositorio de terceros permanezca disponible, fijando cada fichero por tamaño y hash SHA-256. No obstante, el grafo del encoder Core ML del port original se ha omitido deliberadamente porque en el Neural Engine del M1 produce pérdida de palabras y puntos, por lo que la aplicación compila un grafo parcheado propio con estos pesos. El repositorio ocupa 0,5 GB y está etiquetado para ruso e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (Recurrent Neural Network Transducer) end-to-end, empaquetado en Core ML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de voz, no de texto) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en float32 (`.f32`) y un `weight.bin` |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | MIT |
| Formato de pesos | Core ML: `e2e.f32`, `weight.bin`, `Manifest.json`, `runtime.json`, `window.f32`, `mel.f32` |

## Arquitectura y entrenamiento

El modelo subyacente, GigaAM v4 de SaluteDevices, es un sistema de reconocimiento automático del habla end-to-end basado en RNN-T. La arquitectura RNN-T combina un encoder acústico (que procesa las características mel-espectrales del audio), un predictor (que modela la secuencia de tokens de texto) y una red conjunta que produce la distribución sobre el vocabulario en cada paso temporal. Este repositorio incluye la cabeza RNN-T (`e2e.f32`), la ventana y el banco de filtros mel (`window.f32`, `mel.f32`) necesarios para la extracción de características, y los pesos del encoder en `weight.bin` junto con su `Manifest.json`.

El port a Core ML se ha realizado para ejecución en Apple Silicon, con especial atención al Neural Engine. Según la model card, el grafo del encoder del port original presenta un problema en el Neural Engine del M1: pierde palabras y puntos finales, por lo que la aplicación Voice2Text compila un grafo parcheado propio utilizando estos pesos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino supervisado en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) end-to-end para ruso e inglés.
- Transcripción de audio a texto con puntuación (el modelo maneja puntos finales, según la mención a la pérdida de puntos en el Neural Engine del M1).
- Ejecución optimizada para Apple Silicon mediante Core ML, con soporte para Neural Engine (aunque con el caveat del grafo parcheado).
- Procesamiento de características mel-espectrales incluido en el paquete (`window.f32`, `mel.f32`).
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni otras capacidades de texto, al tratarse de un modelo específico de voz.

## Casos de uso

- Transcripción de voz en aplicaciones macOS: el modelo se integra en la app Voice2Text para convertir audio del micrófono en texto en tiempo real, aprovechando la aceleración por Core ML en Apple Silicon.
- Dictado por voz en ruso e inglés: adecuado para usuarios que alternan entre ambos idiomas en entornos de productividad, gracias al soporte bilingüe declarado.
- Subtitulado automático de reuniones o notas de voz: la arquitectura RNN-T permite transcripción en streaming con baja latencia, adecuada para captura en vivo.
- Accesibilidad: conversión de voz a texto para personas con dificultades motoras o auditivas en el ecosistema macOS.
- Automatización de flujos de trabajo locales: integración en scripts o atajos de macOS que transcriben archivos de audio sin depender de servicios en la nube, al ejecutarse localmente vía Core ML.
- Archivado y búsqueda de contenido hablado: transcripción por lotes de grabaciones para indexación y búsqueda textual, aprovechando la ejecución local y la licencia MIT.
- Desarrollo de asistentes de voz offline: el modelo puede servir como componente ASR en pipelines de voz locales que requieran privacidad y no envíen audio a servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está empaquetado para Core ML y se ejecuta en Apple Silicon (memoria unificada), no en GPUs discretas con VRAM separada.
- GPU recomendadas: Apple Silicon (M1 y posteriores) con soporte de Neural Engine; el repositorio menciona explícitamente el Neural Engine del M1.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon; el tamaño del repo es de 0,5 GB, lo que sugiere un modelo ligero adecuado para ejecución local.
- Opciones de despliegue: Core ML (formato nativo), a través de la app Voice2Text o de un grafo parcheado compilado por la aplicación; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| GigaAM v4 Core ML (este repo) | no disponible | no aplica (ASR) | ru, en | MIT | Core ML |
| Whisper (OpenAI) | no disponible en la informacion | no aplica (ASR) | multilingue | MIT | varios (incl. Core ML via conversiones) |
| Vosk | no disponible en la informacion | no aplica (ASR) | multilingue | Apache 2.0 | Kaldi/Core ML parcial |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Este repositorio es un espejo parcial: no contiene el grafo completo del encoder Core ML, solo los pesos y ficheros auxiliares; no es un paquete autónomo para uso directo sin la aplicación o un grafo compatible.
- El grafo del encoder del port original pierde palabras y puntos finales en el Neural Engine del M1, lo que obliga a usar un grafo parcheado; esto puede afectar a la fidelidad de la transcripción en otros dispositivos o configuraciones.
- Solo soporta ruso e inglés; no se declaran otros idiomas.
- Riesgo de alucinación y errores de transcripción inherente a los sistemas ASR, especialmente en audio ruidoso o con acentos no representados en el entrenamiento; no se dispone de datos sobre sesgos específicos.
- La licencia MIT permite uso comercial, pero el modelo subyacente GigaAM v4 es de SaluteDevices y se distribuye bajo MIT según la model card; conviene verificar los términos del proyecto original.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere poca validación comunitaria; la fecha de creación (2026-12-03) es futura respecto a la información habitual, lo que puede indicar metadatos inconsistentes.
- No se dispone de información sobre el proceso de entrenamiento, dataset ni evaluación, lo que limita la evaluación rigurosa de su calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lkazarin/gigaam-v4-coreml
- Repositorio fuente del port: https://huggingface.co/ilsvls/gigaam-v4-coreml
- Proyecto GigaAM original (GitHub): https://github.com/salute-developers/GigaAM
- Aplicación Voice2Text: https://voice2textai.app
- Fichero de formato de assets: `FORMAT.md` (incluido en el repositorio)
