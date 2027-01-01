# eborges78/supertonic-v1-coreml

## Resumen

Supertonic v1 Core ML es la exportación a Core ML (formato ML Program) del modelo de síntesis de voz Supertonic v1 en inglés, publicada por el usuario eborges78. El repositorio aloja únicamente los artefactos binarios pesados (0,4 GB) de un proyecto mayor alojado en GitHub, que contiene el código, los scripts de conversión, el contrato de ejecución, un paquete Swift, pruebas y CI. El pipeline declarado es text-to-speech y el modelo está pensado para inferencia en dispositivo (on-device) en iOS 16+ y macOS.

La exportación divide el sistema TTS en cuatro submodelos independientes: un predictor de duración, un codificador de texto, un estimador de vector (componente de difusión/generación latente) y un vocoder. Los paquetes tienen formas fijas y esperan embeddings de texto externalizados, con límites de 300 caracteres de texto, 20 segundos de audio, longitud latente de 288 y frecuencia de muestreo de 44.100 Hz. Se incluyen también los cuatro modelos ONNX originales para reconversión o inspección.

Su relevancia radica en que permite ejecutar un TTS neuronal completo sin conexión en dispositivos Apple, algo útil para aplicaciones accesibles, lectores de pantalla y asistentes locales con requisitos de privacidad. La licencia de los pesos es OpenRAIL-M (heredada del modelo original de Supertone), mientras que el código de conversión e integración del repositorio de GitHub es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema TTS neuronal en cuatro etapas (predictor de duración, codificador de texto, estimador de vector y vocoder); detalles internos de cada red no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No aplica como contexto de texto; límites de la exportación: 300 caracteres de texto y 20 segundos de audio |
| Tipos de cuantizacion | No disponible (exportación en ML Program de Core ML; no se documentan variantes cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenRAIL-M para los pesos (upstream); MIT para los scripts de conversión e integración en GitHub |
| Formato de pesos | Core ML ML Program (.mlpackage, deployment target iOS 16) y ONNX (.onnx) para reconversión o inspección |

## Arquitectura y entrenamiento

El modelo se estructura como un pipeline TTS de cuatro componentes exportados de forma independiente a Core ML: `duration_predictor` (predice la duración del audio a partir del texto), `text_encoder` (genera embeddings de texto que se pasan externamente), `vector_estimator` (etapa de generación/refinamiento latente) y `vocoder` (convierte el latente en onda de audio a 44,1 kHz). La exportación usa formato ML Program con formas fijas: `max_text_len=300`, `max_seconds=20`, `latent_length=288` y `sample_rate=44100`.

No se proporcionan datos sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens o las técnicas de alineación (RLHF, DPO u otras). Tampoco se documentan innovaciones concretas más allá de la propia conversión de ONNX a Core ML, cuyo proceso describe el autor en su blog. Los modelos ONNX de origen se incluyen en el repositorio para facilitar la reconversión o la inspección.

## Capacidades

- Síntesis de voz en inglés a partir de texto (text-to-speech) con salida a 44.100 Hz.
- Ejecución completamente en dispositivo en iOS 16+ y macOS mediante Core ML (ML Program).
- Integración con Swift a través de un paquete SwiftPM de referencia incluido en el repositorio de GitHub.
- Control de duración mediante el predictor de duración y estilos de voz externos (ficheros de estilos y tablas de embeddings incluidos en el repositorio de GitHub).
- Pipeline modular: cada etapa puede inspeccionarse o sustituirse por separado al estar exportada como paquete independiente.
- No se documenta soporte de tool calling, agentes, razonamiento multiturno, visión ni otros idiomas distintos del inglés.

## Casos de uso

- Lectores de pantalla y accesibilidad en iOS: el modelo puede sintetizar frases en inglés sin conexión en el propio dispositivo, lo que reduce la latencia y evita enviar contenido del usuario a servidores externos.
- Asistentes de voz locales en apps macOS: al ejecutarse como Core ML, se integra en aplicaciones nativas y permite respuestas habladas sin dependencias de red.
- Aplicaciones educativas de idiomas: la salida a 44,1 kHz y el control de duración permiten generar ejercicios de pronunciación con audio de calidad y tiempos ajustados.
- Narración de contenido en apps de lectura o noticias: el límite de 300 caracteres por llamada obliga a trocear el texto, pero el pipeline permite encadenar fragmentos para leer artículos en inglés.
- Generación de avisos y notificaciones habladas en dispositivos Apple: útil en apps de productividad o salud que necesiten leer recordatorios sin conectividad.
- Prototipado e investigación en TTS: al incluir los ONNX originales y los scripts de conversión, sirve como base para estudiar la exportación de modelos TTS a Core ML o para reconvertir a otros formatos.
- Integración en pipelines de generación de audio offline: el vocoder y el estimador de vector pueden reutilizarse en experimentos de síntesis condicionada si se respeta el contrato de tensores documentado en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Ejecución en dispositivo: diseñado para iOS 16+ y macOS con Core ML (ML Program), por lo que requiere chips Apple con soporte de Core ML; no se especifica un SoC mínimo concreto.
- VRAM/ memoria: no disponible. El tamaño del repositorio es de 0,4 GB, lo que da una cota superior aproximada del espacio de almacenamiento necesario para los pesos y los ONNX de origen.
- GPU: no aplica a GPU de escritorio; el despliegue previsto es en hardware Apple (ANE/GPU/CPU mediante Core ML).
- Cabida en GPU de consumo: no disponible; el formato ML Program está orientado a dispositivos Apple, no a GPUs NVIDIA/AMD.
- Opciones de despliegue: Core ML en apps nativas iOS/macOS mediante el paquete Swift de referencia; los ONNX incluidos pueden ejecutarse con runtimes ONNX (por ejemplo, ONNX Runtime) si se reconstruye el pipeline, aunque no se documenta un flujo de despliegue alternativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Supertonic v1 Core ML (este repo) | Core ML ML Program + ONNX | Inglés | OpenRAIL-M (pesos) / MIT (código) | Hugging Face + GitHub | Exportación on-device para iOS/macOS |
| Supertone/supertonic (upstream) | No disponible en la informacion proporcionada | Inglés | OpenRAIL-M | Hugging Face | Modelo original del que deriva esta exportación |
| supertonic-2-coreml (Nooder) | Core ML | No disponible | No disponible | GitHub | Trabajo comunitario de conversión citado como referencia; corresponde a la versión 2 |

No se dispone de datos de benchmarks ni de parámetros para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Solo admite inglés; no hay soporte multilingüe documentado.
- Límites fijos de la exportación: 300 caracteres de texto y 20 segundos de audio por llamada, lo que obliga a trocear entradas largas.
- Los paquetes Core ML tienen formas fijas y esperan embeddings de texto externalizados; cualquier integración debe respetar el contrato de tensores documentado en el repositorio de GitHub.
- El repositorio de Hugging Face solo contiene los pesos; el código, los estilos de voz, las tablas de embeddings, `tts.json` y `unicode_indexer.bin` están en GitHub, por lo que es necesario descargar ambos para un uso funcional.
- Licencia OpenRAIL-M: incluye restricciones de uso heredadas del modelo original; es obligatorio revisar `MODEL_LICENSE.md` antes de un uso comercial.
- Riesgo de alucinación y artefactos de audio: no se documentan evaluaciones de calidad (MOS u otras), por lo que la fidelidad de la síntesis no está verificada en la información disponible.
- Sesgos: no se documenta información sobre sesgos de voz, acento o género en los estilos incluidos.
- Repositorio con muy poca tracción (8 descargas, 0 likes) y mantenido por un único autor; no hay garantía de soporte continuado.
- No se documentan requisitos mínimos de hardware Apple ni rendimiento medido, lo que dificulta planificar presupuestos de latencia en producción.

## Enlaces

- Hugging Face: https://huggingface.co/eborges78/supertonic-v1-coreml
- Repositorio GitHub del proyecto: https://github.com/eborges78/supertonic-1-coreml
- Contrato de ejecución: https://github.com/eborges78/supertonic-1-coreml/blob/main/docs/runtime-contract.md
- Integración Swift de referencia: https://github.com/eborges78/supertonic-1-coreml/blob/main/Sources/SupertonicV1CoreML/SupertonicV1CoreMLPipeline.swift
- Licencia del modelo: https://github.com/eborges78/supertonic-1-coreml/blob/main/MODEL_LICENSE.md
- Artículo del autor sobre la conversión: https://www.eborges.fr/onnx-to-core-ml/
- Modelo upstream: https://huggingface.co/Supertone/supertonic
- Proyecto upstream: https://github.com/supertone-inc/supertonic
- Conversión comunitaria de referencia: https://github.com/Nooder/supertonic-2-coreml
