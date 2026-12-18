# drakulavich/parakeet-tdt-0.6b-v3-onnx

## Resumen

`drakulavich/parakeet-tdt-0.6b-v3-onnx` es una réplica en formato ONNX del modelo de reconocimiento automático del habla (ASR) NVIDIA Parakeet TDT 0.6B v3, exportado originalmente por Ilya Stupakov para la librería `onnx-asr`. El repositorio, mantenido por el usuario drakulavich, conserva únicamente los cinco ficheros que consume su proyecto `kesha-voice-kit`, con los bytes exactos de la revisión `8f23f0c03c8761650bdb5b40aaf3e40d2c15f1ce` del repositorio upstream, ya que este reescribió su historial y reexportó el modelo con contenido distinto.

El modelo subyacente es Parakeet TDT 0.6B v3 de NVIDIA, un modelo ASR de aproximadamente 600 millones de parámetros basado en la arquitectura Token-and-Duration Transducer (TDT), que combina un encoder tipo FastConformer con un decoder transducer y un predictor de duración para emitir tokens y saltos temporales de forma conjunta. Su relevancia práctica radica en que permite ejecutar un ASR de calidad cercana al estado del arte en entornos sin GPU NVIDIA ni PyTorch, mediante ONNX Runtime, y en que este repositorio concreto garantiza reproducibilidad byte a byte frente a cambios en el upstream.

El repositorio ocupa 2,5 GB y está publicado bajo licencia CC-BY-4.0, la misma que el modelo original de NVIDIA. No incluye información sobre idiomas soportados ni pipeline declarado en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Token-and-Duration Transducer (TDT) sobre encoder FastConformer con decoder transducer y predictor de duracion |
| Parametros totales | Aproximadamente 0,6 mil millones (600M), segun el nombre del modelo |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene una exportacion ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (5 ficheros, con sumas SHA-256 en `SHA256SUMS`) |

## Arquitectura y entrenamiento

El modelo base es Parakeet TDT 0.6B v3 de NVIDIA. La arquitectura TDT (Token-and-Duration Transducer) extiende el esquema RNN-Transducer clasico: en lugar de predecir unicamente el siguiente token, el decoder predice simultaneamente el token y una duracion (numero de frames que avanza), lo que reduce el numero de pasos de decodificacion y mejora la eficiencia frente a transducers tradicionales. El encoder sigue el diseno FastConformer, una variante de Conformer con atencion subsampleada que reduce el coste computacional en secuencias de audio largas.

La exportacion a ONNX fue realizada por Ilya Stupakov para la libreria `onnx-asr`, orientada a inferencia sin dependencias de PyTorch. Este repositorio de drakulavich no aporta entrenamiento ni ajuste propios: es una copia congelada de una revision concreta del repositorio `istupakov/parakeet-tdt-0.6b-v3-onnx`. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (en un modelo ASR, en cualquier caso, no serian el mecanismo habitual).

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) mediante el modelo Parakeet TDT 0.6B v3.
- Decodificacion transducer con prediccion conjunta de token y duracion, lo que permite alineamiento temporal implicito y menor numero de pasos de decodificacion.
- Ejecucion en ONNX Runtime, sin necesidad de PyTorch ni de CUDA, lo que facilita el despliegue en CPU, entornos embebidos y plataformas con aceleradores no NVIDIA.
- Reproducibilidad byte a byte: el repositorio incluye `SHA256SUMS` con los hashes de los cinco ficheros, lo que permite verificar integridad en pipelines de descarga.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision, audio generativo o modo thinking: no aplica; es un modelo exclusivamente ASR.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Transcripcion de reuniones y notas de voz en aplicaciones de escritorio: el formato ONNX permite integrar el modelo en clientes ligeros sin instalar PyTorch, ejecutando la inferencia en CPU o en GPU via ONNX Runtime y gestionando audios de varios minutos con el encoder FastConformer.
- Subtitulado automatico de video en pipelines de postproduccion: el decoder TDT produce alineamiento temporal implicito, util para generar marcas de tiempo por segmento sin un modelo de forced alignment adicional.
- Dictado por voz en herramientas de productividad: al no requerir CUDA, el modelo puede distribuirse dentro de una aplicacion de escritorio multiplataforma (Windows, macOS, Linux) con un unico artefacto ONNX.
- Servicio de transcripcion en backend sin GPU NVIDIA: despliegue sobre servidores con CPU o con aceleradores ONNX Runtime (por ejemplo, DirectML o CoreML) para atender cargas moderadas de transcripcion por lotes.
- Verificacion de integridad en pipelines de MLOps: el fichero `SHA256SUMS` permite fijar la revision exacta del modelo en un pipeline reproducible, evitando que un reexport del upstream rompa los tests.
- Integracion en asistentes de voz locales: el proyecto `kesha-voice-kit`, para el que se mantiene este repositorio, consume los cinco ficheros del modelo, lo que sirve como ejemplo de integracion de un ASR ONNX en un kit de voz completo.
- Procesado de audio en entornos con requisitos de privacidad: al ejecutarse localmente sin llamadas a APIs externas, encaja en escenarios donde el audio no puede salir de la organizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de 600M parametros en FP32 ocupa aproximadamente 2,4 GB de pesos, y el repositorio completo ocupa 2,5 GB, lo que sugiere que la exportacion ONNX se distribuye en precision alta (FP32) o mixta; no se detalla la precision exacta.
- GPU recomendadas: no disponible. Al ser una exportacion ONNX, es compatible con cualquier GPU soportada por ONNX Runtime (CUDA, DirectML, CoreML), pero no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente si en GPUs con 4 GB o mas de VRAM en FP32, y en menos con cuantizacion, pero no se confirma en la informacion disponible.
- Opciones de despliegue: ONNX Runtime (via la libreria `onnx-asr` de istupakov, para la que fue exportado), y cualquier runtime compatible con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drakulavich/parakeet-tdt-0.6b-v3-onnx | ~600M | No disponible | ONNX | CC-BY-4.0 | Hugging Face (copia congelada) |
| istupakov/parakeet-tdt-0.6b-v3-onnx | ~600M | No disponible | ONNX | CC-BY-4.0 | Hugging Face (upstream de la exportacion) |
| nvidia/parakeet-tdt-0.6b-v3 | ~600M | No disponible | Pesos originales de NVIDIA (no detallado) | CC-BY-4.0 | Hugging Face (modelo base) |

Los tres modelos comparten arquitectura, tamano y licencia; la diferencia entre ellos es el formato de distribucion y la revision concreta. Este repositorio existe porque el upstream reescribio su historial y reexporto el modelo con bytes distintos, de modo que la revision original ya no resuelve alli. No se dispone de datos de benchmarks que permitan comparar rendimiento entre ellos ni frente a otros modelos ASR.

## Limitaciones y advertencias

- Es una copia congelada de una revision concreta: no recibira actualizaciones ni correcciones del upstream. Si NVIDIA o istupakov publican mejoras, este repositorio no las incorporara.
- El repositorio upstream reescribio su historial y reexporto el modelo con bytes distintos; este repositorio existe precisamente para fijar la revision original, pero no hay garantia de que el upstream no vuelva a cambiar.
- No se detallan los idiomas soportados en la informacion disponible; no debe asumirse cobertura multilingue sin verificar la model card del modelo base de NVIDIA.
- Al ser un modelo ASR, puede cometer errores de transcripcion en audio con ruido, acentos marcados, solapamiento de hablantes o vocabulario tecnico poco frecuente; no se han publicado tasas de error (WER) en la informacion disponible.
- Licencia CC-BY-4.0: permite uso comercial con atribucion a NVIDIA y al exportador (Ilya Stupakov). Es obligatorio mantener la atribucion y la licencia en redistribuciones.
- El pipeline no esta declarado en los metadatos de Hugging Face, por lo que algunas herramientas pueden no detectar automaticamente que es un modelo ASR.
- No se especifica la precision numerica de los ficheros ONNX ni si existen variantes cuantizadas; el despliegue en entornos con poca memoria requiere verificar el tamano real de los pesos.
- El modelo no genera texto libre ni razona: cualquier caso de uso que requiera comprension semantica del texto transcrito necesita un LLM adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/drakulavich/parakeet-tdt-0.6b-v3-onnx
- Repositorio upstream de la exportacion ONNX: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Modelo base de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Libreria onnx-asr: https://github.com/istupakov/onnx-asr
- Proyecto kesha-voice-kit: https://github.com/drakulavich/kesha-voice-kit
- Issue sobre la reescritura del historial del upstream: https://github.com/drakulavich/kesha-voice-kit/issues/1740
