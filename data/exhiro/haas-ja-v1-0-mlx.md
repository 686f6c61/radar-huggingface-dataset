# exhiro/Haas-ja-v1.0-mlx

## Resumen

Haas-ja-v1.0-mlx es la conversión no oficial al formato MLX del modelo de reconocimiento automático del habla en japonés Haas-ja-v1.0, desarrollado originalmente por Third Intelligence, Inc. La conversión la ha realizado un tercero independiente (el usuario exhiro) para ejecutar el modelo en Macs con Apple Silicon, sin necesidad de NeMo ni PyTorch en inferencia.

El modelo original emplea una arquitectura FastConformer como codificador, un decodificador TDT y una red de predicción con Kimi Delta Attention, junto con un tokenizador SentencePiece de 3.072 tokens. Cuenta con 615.871.520 parámetros en pesos bfloat16 y está orientado exclusivamente al reconocimiento de voz en japonés.

Su relevancia radica en que permite ejecutar localmente en hardware Apple un sistema ASR japonés de calidad, con pesos idénticos al checkpoint oficial y verificación de concordancia de salida frente a una referencia en PyTorch sobre el conjunto de test de FLEURS japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (codificador) + decodificador TDT + red de predicción con Kimi Delta Attention |
| Parametros totales | 615.871.520 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada; el pipeline divide audios de más de 30 s en puntos de silencio) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16, sin cuantizar) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), bfloat16, 731 tensores |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de reconocimiento de voz híbrida: un codificador FastConformer procesa el audio, un decodificador TDT (Token-and-Duration Transducer) genera las transcripciones y una red de predicción con Kimi Delta Attention aporta el modelado de contexto. El tokenizador es un SentencePiece de 3.072 tokens, incluido byte a byte sin cambios respecto al checkpoint original.

Esta conversión no ha implicado reentrenamiento, ajuste fino ni cuantización: solo se ha transformado el formato desde el checkpoint oficial `.nemo` a safetensors de MLX en bfloat16. Los detalles de datos de entrenamiento, composición del dataset y posibles etapas de RLHF o DPO no están disponibles en la información proporcionada y deben consultarse en la model card del modelo original.

## Capacidades

- Reconocimiento automático del habla en japonés (pipeline `automatic-speech-recognition`).
- Transcripción de audio de cualquier formato legible por soundfile, remuestreado a 16 kHz mono.
- Procesamiento de audios largos: el pipeline `haas-ja-local` divide grabaciones de más de 30 segundos en puntos de silencio.
- Ejecución local en Apple Silicon mediante MLX, sin dependencias de NeMo ni PyTorch en inferencia.
- Interfaz de línea de comandos (`haas-ja-local transcribe`) y API de Python.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Dictado en macOS: el modelo está pensado para Kotodama, una aplicación de dictado en japonés para macOS que se ejecuta íntegramente en el Mac; su tamaño de 1,2 GB y su formato MLX lo hacen adecuado para inferencia local sin conexión.
- Transcripción de reuniones en japonés: el pipeline divide automáticamente audios de más de 30 segundos en puntos de silencio, lo que permite procesar grabaciones largas sin segmentación manual.
- Subtitulado de contenido audiovisual japonés: la API de Python permite transcribir ficheros de audio en lote y obtener el texto para generar subtítulos.
- Archivado y búsqueda de grabaciones: transcripción local de entrevistas o notas de voz en japonés para indexarlas y hacerlas buscables sin enviar datos a la nube.
- Integración en aplicaciones de productividad: la CLI y la API de `haas-ja-local` facilitan incorporar la transcripción a flujos de trabajo en macOS sin infraestructura de servidor.
- Prototipado e investigación en ASR japonés: al ser una conversión verificada con pesos idénticos al checkpoint oficial, sirve como referencia reproducible para comparar implementaciones MLX frente a PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta una verificación de concordancia de salida frente a una referencia en PyTorch sobre el split de test de FLEURS japonés (650 enunciados, 8.511 segundos), pero la tabla de resultados aparece truncada en la información proporcionada.

## Requisitos de hardware

- Hardware: Mac con Apple Silicon (la verificación se realizó en un Apple M5 Max con 128 GB de RAM).
- VRAM/RAM estimada: el repositorio ocupa 1,2 GB y los pesos están en bfloat16, por lo que la inferencia cabe holgadamente en la memoria unificada de cualquier Mac Apple Silicon moderno.
- GPU recomendadas: no aplica (no hay soporte CUDA documentado); el formato MLX está orientado a Apple Silicon.
- Opciones de despliegue: MLX mediante la librería `haas-ja-local` (instalable desde GitHub); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Entorno probado: Python 3.12.16, MLX 0.32.5, macOS 27.2.1.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Haas-ja-v1.0-mlx (este) | 615.871.520 | no disponible | japonés | Apache-2.0 | safetensors MLX |
| third-intelligence/Haas-ja-v1.0 | 615.871.520 | no disponible | japonés | Apache-2.0 | .nemo |
| basyauma-tech/Haas-ja-v1.0-mlx | 615.871.520 | no disponible | japonés | Apache-2.0 | safetensors MLX |

Las dos conversiones MLX publicadas (esta y la de basyauma-tech) contienen datos de tensores idénticos; solo difiere el orden de las entradas de la cabecera del fichero safetensors. No se dispone de datos de benchmarks para comparar con otros modelos ASR japoneses.

## Limitaciones y advertencias

- Es una conversión no oficial: no está afiliada, respaldada ni patrocinada por Third Intelligence, Inc.
- Solo soporta japonés; no hay capacidades multilingües.
- Los audios de más de 30 segundos requieren segmentación previa por parte del pipeline.
- No se han publicado benchmarks en la información disponible, por lo que el rendimiento en producción no está cuantificado aquí.
- Riesgo de alucinación y sesgos: no documentados en esta conversión; deben consultarse en la model card del modelo original.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse los ficheros `LICENSE` y `NOTICE` incluidos.
- Dependencia de Apple Silicon: no hay soporte documentado para GPU NVIDIA ni para despliegue en servidores Linux con CUDA.
- La aplicación Kotodama mencionada en la model card no está publicada todavía.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exhiro/Haas-ja-v1.0-mlx
- Modelo original: https://huggingface.co/third-intelligence/Haas-ja-v1.0
- Conversión de referencia: https://huggingface.co/basyauma-tech/Haas-ja-v1.0-mlx
- Código de inferencia: https://github.com/basyauma-tech/haas-ja-local
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
