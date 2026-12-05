# coffeecatai/whisper-small-coreml

## Resumen

`coffeecatai/whisper-small-coreml` es una conversión a Core ML del codificador de audio (audio encoder) del modelo `openai/whisper-small`, empaquetado como `AudioEncoder.mlmodelc` compilado para su ejecución en dispositivos Apple (iOS 16 / macOS 13 o superior). No se trata de un modelo completo de reconocimiento de voz, sino únicamente de la mitad encodificadora del pipeline de Whisper, exportada en precisión fp16 con pesos cuantizados mediante palettización de 4 bits. El autor es el usuario de Hugging Face `coffeecatai` y la licencia declarada es MIT.

El interés de esta publicación es acotado pero concreto: permite desplegar la fase de codificación acústica de Whisper en el Neural Engine y la GPU de dispositivos Apple sin depender de frameworks de Python en tiempo de inferencia. El decodificador (la parte que genera texto) no se incluye, de modo que el modelo no produce transcripciones por sí solo y debe integrarse en un pipeline propio junto con el decoder correspondiente.

La relevancia práctica es la de un artefacto de despliegue para aplicaciones nativas de Apple que necesiten ASR local con Whisper small, con la ventaja de la cuantización agresiva a 4 bits y la compresión zstd de los ficheros grandes. El repositorio tiene un tamaño declarado de 0.0 GB, 31 descargas y ningún like en el momento de la consulta, lo que indica un uso muy minoritario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (parte de audio de Whisper small), exportado a Core ML |
| Parametros totales | no disponible (solo se publica el encoder de whisper-small) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (3000 frames log-mel de entrada) |
| Tipos de cuantizacion | fp16 con pesos palettizados a 4 bits |
| Idiomas soportados | no disponible (heredados de whisper-small, no declarados en el repo) |
| Licencia | MIT |
| Formato de pesos | `.mlmodelc` compilado, ficheros >1 MB comprimidos con zstd (`.zst`) |

## Arquitectura y entrenamiento

El artefacto es la exportación Core ML del encoder de `openai/whisper-small`, un transformer encoder que transforma una matriz de características log-mel en embeddings de audio. La entrada declarada es `melspectrogram_features` con forma `[1, 80, 1, 3000]` en float16, correspondiente a 30 segundos de audio con 80 canales mel. La salida es `encoder_output_embeds` con forma `[1, 768, 1, 1500]` en float16, es decir, 1500 posiciones de embedding con dimensión oculta 768. Estos valores coinciden con la configuración estándar de whisper-small.

No hay entrenamiento propio ni ajuste fino: el autor no documenta datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, porque el modelo hereda los pesos de `openai/whisper-small`. La única intervención técnica es la conversión a Core ML con cuantización por palettización de 4 bits sobre base fp16, una técnica que agrupa pesos en tablas de colores (paletas) para reducir el espacio de almacenamiento y acelerar la inferencia en hardware Apple. Los ficheros superiores a 1 MB se distribuyen comprimidos con zstd y deben descomprimirse antes de cargarlos.

## Capacidades

- Extracción de embeddings acústicos a partir de características log-mel de 30 segundos de audio.
- Ejecución en el Neural Engine y la GPU de dispositivos Apple mediante Core ML (iOS 16 / macOS 13 o superior).
- Integración en pipelines de ASR locales cuando se combina con un decoder de Whisper small compatible.
- Inferencia en fp16 con pesos palettizados a 4 bits, orientada a reducir el consumo de memoria y almacenamiento.
- No incluye generación de texto, detección de idioma, marcas de tiempo ni segmentación: esas funciones corresponden al decoder, que no forma parte del repositorio.
- No soporta tool calling, function calling, agentes, visión, audio de salida ni modo de razonamiento.
- Capacidades multilingües: no declaradas en el repositorio; dependerían del decoder emparejado.

## Casos de uso

- Transcripción local en apps iOS y macOS: el encoder procesa ventanas de 30 segundos de audio y produce embeddings que un decoder Whisper small puede convertir en texto, todo sin salir del dispositivo.
- Dictado por voz en aplicaciones nativas: al ejecutarse en Core ML sobre el Neural Engine, permite dictado continuo con latencia baja y sin conexión a red.
- Subtitulado offline de contenido pregrabado: se trocea el audio en ventanas de 30 segundos, se codifican con este modelo y se decodifican para generar subtítulos en local.
- Procesamiento de audio en segundo plano en macOS: integrable en tareas de sistema o utilidades de escritorio que necesiten ASR sin depender de servicios en la nube.
- Prototipado de pipelines ASR híbridos: útil para experimentar con la separación encoder/decoder y medir el coste del encoder en hardware Apple frente a alternativas en CPU o GPU.
- Aplicaciones con requisitos de privacidad: al no requerir envío de audio a servidores, encaja en escenarios sanitarios, legales o corporativos donde el audio no puede salir del dispositivo.
- Evaluación de cuantización: sirve como referencia para comparar la calidad de embeddings con pesos palettizados a 4 bits frente al encoder original en fp32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de WER, latencia, throughput ni comparaciones con el encoder original de whisper-small.

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; el modelo se ejecuta en memoria unificada de dispositivos Apple.
- Hardware objetivo: chips Apple con Neural Engine (A-series y M-series) bajo iOS 16 o macOS 13 o superior.
- No está pensado para GPU NVIDIA, AMD ni para CPU x86 convencional; requeriría conversión adicional.
- Opciones de despliegue: Core ML (framework nativo de Apple), con integración en apps Swift/Objective-C mediante `MLModel` o `VNCoreMLRequest`.
- No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que no soportan el formato `.mlmodelc`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Almacenamiento: los ficheros mayores de 1 MB están comprimidos con zstd, por lo que hay que descomprimirlos antes de cargar el modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coffeecatai/whisper-small-coreml | Encoder Core ML de whisper-small | no disponible (hereda whisper-small) | 30 s de audio | MIT | Hugging Face, 31 descargas |
| openai/whisper-small | Modelo ASR completo (encoder + decoder) | 244 M (aproximado, no confirmado en la informacion) | 30 s de audio | MIT | Hugging Face, ampliamente usado |
| openai/whisper-base | Modelo ASR completo | no disponible | 30 s de audio | MIT | Hugging Face |
| openai/whisper-medium | Modelo ASR completo | no disponible | 30 s de audio | MIT | Hugging Face |

La comparación directa es limitada: este repositorio solo contiene el encoder, mientras que las alternativas de OpenAI son pipelines completos. La ventaja del artefacto es el despliegue nativo en Apple con cuantización a 4 bits; la desventaja es que no genera texto por sí solo y carece de métricas publicadas.

## Limitaciones y advertencias

- Solo incluye el encoder: no produce transcripciones sin un decoder Whisper small compatible emparejado.
- No se documentan los idiomas soportados; la cobertura lingüística dependerá del decoder y de los pesos originales de whisper-small.
- La cuantización a 4 bits puede degradar la calidad de los embeddings frente al encoder original en fp32; no hay evaluación publicada que lo cuantifique.
- Riesgo de alucinación inherente a Whisper en el pipeline completo, especialmente en audio con ruido, silencios largos o habla no vista en entrenamiento.
- Sesgos heredados de los datos de entrenamiento de whisper-small, no analizados en este repositorio.
- Dependencia de hardware Apple: no es portable a otras plataformas sin reconversión.
- Los ficheros están comprimidos con zstd; cargarlos sin descomprimir provocará errores.
- Licencia MIT, que permite uso comercial, pero el aviso `NOTICE` debe revisarse para cumplir las condiciones de atribución.
- Repositorio con muy poca actividad (31 descargas, 0 likes) y sin mantenimiento documentado; conviene validar el artefacto antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/coffeecatai/whisper-small-coreml
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio oficial de Whisper (OpenAI): https://github.com/openai/whisper
- Documentación de Core ML: https://developer.apple.com/documentation/coreml
