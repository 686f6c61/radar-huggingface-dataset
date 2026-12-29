# azemel/whisper-small-CoreML-4bit

## Resumen

`azemel/whisper-small-CoreML-4bit` es una conversión no oficial a Core ML del modelo Whisper small de OpenAI, publicada por el usuario azemel bajo licencia MIT. El paquete contiene un grafo Core ML cuantizado en 4 bits (uint4 en bloques de 64 elementos, con las capas de borde en uint8) obtenido a partir de la exportación ONNX presente en `csukuangfj/sherpa-onnx-whisper-small`, con operaciones de grafo reescritas para Core ML.

El propósito del modelo es ejecutar reconocimiento automático de voz (ASR) completamente en dispositivo en el ecosistema Apple, sin depender de servicios en la nube ni de frameworks adicionales: los pesos se distribuyen compilados (`.mlmodelc`) y se cargan con `MLModel(contentsOf:)`. El repositorio ocupa 0,2 GB y se distribuye junto a `whisper-tokens.txt`, que mapea tokens a cadenas en base64.

Es relevante ahora porque ofrece una alternativa cuantizada y muy ligera de un modelo ASR consolidado, orientada a aplicaciones macOS/iOS con requisitos estrictos de privacidad, latencia y consumo de memoria. El autor indica haber verificado únicamente ruso, polaco e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper small (transformer encoder-decoder) convertido a Core ML |
| Parametros totales | ~244 M (derivados del modelo base openai/whisper-small; no se indica un recuento en el repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 30 s de audio por ventana (valor estandar de Whisper small; no especificado en el repo) |
| Tipos de cuantizacion | uint4 en bloques de 64; capas de borde en uint8; el titulo indica variante de 4 bits |
| Idiomas soportados | en, pl, ru (verificados por el autor) |
| Licencia | MIT |
| Formato de pesos | Core ML compilado (`.mlmodelc`), con `whisper-tokens.txt` para la tabla de tokens |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper small de OpenAI, un transformer encoder-decoder con ~244 M de parámetros diseñado para transcripción y traducción de audio de 30 segundos por ventana. El autor no ha reentrenado el modelo: ha partido de la exportación ONNX de `sherpa-onnx-whisper-small`, ha convertido el grafo a Core ML reescribiendo operaciones y ha cuantizado los pesos a uint4 en bloques de 64, manteniendo las capas de borde en uint8.

No se documentan en el repositorio detalles sobre el dataset original de entrenamiento de Whisper small (tokens, composición, fases de ajuste) ni sobre el procedimiento exacto de calibración de la cuantización. Tampoco se detallan optimizaciones específicas más allá de la propia conversión a Core ML y de la cuantización por bloques.

## Capacidades

- Reconocimiento automático de voz (ASR) con Whisper small.
- Transcripción en inglés, polaco y ruso (únicos idiomas verificados por el autor).
- Traducción y transcripción automática según las capacidades nativas del modelo Whisper small base.
- Ejecución en dispositivo con el framework Core ML de Apple (`MLModel(contentsOf:)`).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no disponible).
- No se documentan capacidades multimodales más allá del audio (no disponible).
- No se documenta modo de pensamiento ni modo `think` (no disponible).

## Casos de uso

- Transcripción local de notas de voz en apps de macOS/iOS: carga directa de `.mlmodelc` con Core ML y procesado en dispositivo en inglés, polaco o ruso, sin enviar audio a servidores.
- Subtitulado de audio pregrabado en aplicaciones de edición: uso de Whisper small para generar transcripciones con ventanas de 30 s, aceptable para clips cortos y medianos.
- Dictado offline en herramientas de escritorio: el modelo cuantizado reduce el espacio a 0,2 GB, adecuado para suites que no pueden asumir cientos de MB adicionales.
- Prototipado rápido de ASR en Mac sin entorno Python: al entregarse como Core ML compilado y cargarse con `MLModel(contentsOf:)`, integra con apps Swift sin dependencias de ONNX Runtime.
- Automatización de transcripción en lotes dentro de un Mac local: combinar Core ML con scripts de macOS para procesar archivos de audio y exportar texto.
- Escenarios con privacidad estricta (sanidad, legal, investigación con audio confidencial): la inferencia local evita la salida de datos de audio del dispositivo.
- Investigación sobre cuantización de modelos ASR: útil como punto de partida para comparar calidad de transcripción uint4 frente al Whisper small original y frente a otras cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica únicamente que el modelo se ha usado y comprobado con ruso, polaco e inglés, sin cifras de WER, latencia ni throughput.

## Requisitos de hardware

- Tamaño del repositorio: 0,2 GB; los pesos uint4 con capas de borde uint8 deben caber en memoria de hardware Apple con margen amplio.
- Diseñado para ejecución en dispositivo mediante Core ML, por lo que el destino natural son chips Apple (Apple Silicon en Mac; Neural Engine o GPU en iPhone/iPad).
- Cabe en GPUs de consumo por tamaño (equivalentes a modelos de 244 M de parámetros en 4 bits), aunque el formato `.mlmodelc` solo es utilizable en plataformas Apple.
- Opciones de despliegue: `MLModel(contentsOf:)` en Swift/Objective-C, frameworks Core ML en Xcode. No aplican vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato/disponibilidad |
|---|---|---|---|---|---|
| azemel/whisper-small-CoreML-4bit | ~244 M (base Whisper small) | 30 s por ventana | en, pl, ru verificados | MIT | Core ML compilado |
| openai/whisper-small | ~244 M | 30 s por ventana | multilingüe (Whisper small nativo) | MIT | PyTorch / safetensors |
| csukuangfj/sherpa-onnx-whisper-small | ~244 M | 30 s por ventana | derivado de Whisper small | MIT | ONNX |

Nota: las cifras de parámetros y contexto de `openai/whisper-small` y `csukuangfj/sherpa-onnx-whisper-small` se basan en la información del modelo base referenciada en la model card; el repo no incluye benchmarks comparativos.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por OpenAI; los resultados pueden diferir del Whisper small original.
- Solo se ha verificado en inglés, polaco y ruso; el comportamiento en otros idiomas de Whisper small no está garantizado.
- Cuantización a 4 bits: es esperable cierta degradación de calidad respecto al modelo en precisión completa o FP16; no se publican métricas de WER que la cuantifiquen.
- Riesgo de alucinación típico de Whisper en audio ruidoso, silencios o segmentos ambiguos; conviene incluir detección de VAD o filtros aguas abajo.
- Sesgos heredados del entrenamiento de Whisper small (variaciones por acento, dominio y calidad de grabación), no documentados en el repo.
- Licencia MIT favorable a uso comercial, pero al ser conversión no oficial conviene revisar la cadena de licencias (Whisper de OpenAI, exportación sherpa-onnx) antes de distribuir.
- El formato `.mlmodelc` ata el despliegue a Core ML: no es portable fuera del ecosistema Apple sin reconversión.
- El repositorio declara 0 descargas y 0 likes; no hay evidencia pública de adopción ni mantenimiento continuado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/azemel/whisper-small-CoreML-4bit
- Modelo base: https://huggingface.co/openai/whisper-small
- Exportación ONNX de origen: https://huggingface.co/csukuangfj/sherpa-onnx-whisper-small
- Repositorio de Whisper (OpenAI): https://github.com/openai/whisper
