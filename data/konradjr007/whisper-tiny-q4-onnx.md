# konradjr007/whisper-tiny-q4-ONNX

## Resumen
Whisper tiny q4 ONNX es una conversión a formato ONNX con cuantización de 4 bits del modelo Whisper tiny de OpenAI, realizada originalmente por la comunidad onnx-community y replicada sin cambios por el usuario konradjr007. Whisper es un modelo de reconocimiento automático del habla (ASR) basado en una arquitectura encoder-decoder transformer entrenada con supervisión débil a gran escala, publicado en el artículo "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., OpenAI, 2022).

El modelo resuelve el problema de transcripción de voz a texto en 99 idiomas, aunque el tamaño tiny (alrededor de 39 millones de parámetros en su versión original) implica una precisión limitada, especialmente en idiomas distintos del inglés, como señala la propia model card respecto a las lenguas indias. Su relevancia práctica radica en que los dos ficheros ONNX cuantizados a 4 bits ocupan aproximadamente 96 MB en total (9 MB el encoder y 87 MB el decoder fusionado), lo que permite ejecutar transcripción de voz en dispositivos con recursos muy limitados mediante ONNX Runtime.

La conversión mantiene la licencia Apache 2.0 del modelo base y emplea tokenizer.json (2 MB) junto con los pesos cuantizados. No se han publicado métricas de rendimiento ni evaluaciones asociadas a esta variante cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | No disponible en la ficha (Whisper tiny original: ~39 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (q4 ONNX) |
| Idiomas soportados | 99 idiomas segun la model card; el modelo tiny tiene bajo rendimiento en muchos de ellos |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder_model_q4.onnx, decoder_model_merged_q4.onnx) + tokenizer.json |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura original de Whisper: un transformer encoder-decoder que procesa espectrogramas mel logarítmicos de 30 segundos de audio como entrada y genera tokens de texto de forma autorregresiva. En esta variante el decoder se distribuye como fichero fusionado (decoder_model_merged_q4.onnx), que combina los pasos de inicialización y decodificación en un único grafo ONNX. Los pesos han sido redondeados a 4 bits mediante cuantización.

El entrenamiento corresponde al modelo Whisper tiny original de OpenAI, no realizado por el autor de esta réplica. Segun el artículo de referencia (arXiv:2212.04356), Whisper se entrenó con 680 000 horas de datos de audio etiquetados de forma débil procedentes de Internet, cubriendo múltiples tareas (transcripción, traducción, detección de idioma, alineación de marcas temporales). No se dispone en la información proporcionada de detalles sobre fases posteriores de ajuste (RLHF, DPO) ni de una descripción de composición del dataset específica de esta variante.

## Capacidades
- Transcripción de voz a texto en 99 idiomas (con rendimiento reducido en idiomas distintos del inglés por el tamaño tiny).
- Traducción de voz a texto (capacidad inherente a Whisper según el artículo de referencia; no verificada en esta variante).
- Detección de idioma y tareas auxiliares de Whisper (según el modelo base; no verificadas en la conversión).
- Inferencia mediante ONNX Runtime, adecuada para entornos embebidos, navegador (web) o servidores sin GPU.
- Procesamiento de audio en formato de 30 segundos por ventana (convención de Whisper).
- No hay soporte documentado de tool calling, agentes, visión ni modo de razonamiento extendido en esta ficha.

## Casos de uso
- Transcripción on-device en aplicaciones móviles o de escritorio: los 96 MB totales de los ficheros ONNX permiten incluirlos en aplicaciones sin acceso a la nube, usando ONNX Runtime para transcribir notas de voz.
- Subtitulado en tiempo casi real de vídeos grabados: procesar audio por ventanas de 30 segundos y generar transcripciones en local con CPU.
- Atención al cliente con voz en entornos con baja latencia de red: integración en pipelines de IVR que requieren transcripción inmediata sin enviar audio a servidores externos por motivos de privacidad.
- Prototipado de investigación en ASR: servir de línea base ligera para comparar cuantizaciones o técnicas de despliegue en ONNX Runtime.
- Transcripción de reuniones internas en dispositivos sin GPU: ejecución en portátiles modestos o Raspberry Pi cuando la precisión en inglés es suficiente.
- Integración en pipelines de accesibilidad web: transcripción de contenido de audio en el navegador mediante ONNX Runtime Web para generar transcripciones bajo demanda.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/ memoria estimada: ~100 MB para los pesos cuantizados (96 MB de ficheros ONNX) más memoria de activaciones y del tokenizer; ejecutable en CPU con unos pocos cientos de MB de RAM.
- GPU recomendadas: innecesaria; funciona en cualquier GPU compatible con ONNX Runtime (CUDA, DirectML, CoreML), pero no requiere GPU.
- Consumer GPU: cabe ampliamente en cualquier GPU doméstica, incluso en dispositivos con muy poca memoria, y también en CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, JavaScript/ONNX Runtime Web, móvil), transformers.js y cualquier entorno compatible con ficheros ONNX; no está orientado a vLLM, llama.cpp ni Ollama (que no soportan Whisper ONNX de esta forma).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| konradjr007/whisper-tiny-q4-ONNX | ~39 M (original), cuantizado q4 | Ventana de 30 s (Whisper) | Apache-2.0 | ONNX | Réplica exacta de onnx-community/whisper-tiny |
| onnx-community/whisper-tiny | ~39 M (original) | Ventana de 30 s | No especificada en su página | ONNX | Fuente original de los ficheros ONNX |
| openai/whisper-tiny | ~39 M | Ventana de 30 s | Apache-2.0 | PyTorch (safetensors) | Modelo base sin cuantizar |
| openai/whisper-base | ~74 M | Ventana de 30 s | Apache-2.0 | PyTorch | Mayor tamaño y precisión en idiomas no ingleses |

## Limitaciones y advertencias
- Precisión limitada: el tamaño tiny es débil en muchos idiomas; la propia model card señala especialmente las lenguas indias. En inglés suele ser aceptable para usos de baja exigencia.
- No es una release oficial: el repositorio es una copia de onnx-community/whisper-tiny sin cambios; no cuenta con el respaldo de OpenAI ni de onnx-community.
- Licencia: los ficheros ONNX de onnx-community no declaran una licencia propia, aunque el modelo base openai/whisper-tiny es Apache-2.0; conviene revisar esta cadena de licencias antes de un uso comercial.
- Riesgo de alucinación: los modelos Whisper pueden generar transcripciones inventadas en audio con silencio, ruido o idiomas no representados en el entrenamiento, más aún en el tamaño tiny.
- Sin benchmarks específicos de la versión cuantizada a 4 bits: no hay datos que cuantifiquen la pérdida de precisión respecto a la versión en punto flotante.
- Longitud de contexto y manejo de audio largo: no documentados en la ficha; por herencia de Whisper se suele procesar en ventanas de 30 segundos, con posibles errores en las fronteras.
- Modelo recién creado (2026-12-26) y sin descargas ni likes: no existe validación de la comunidad.

## Enlaces
- https://huggingface.co/konradjr007/whisper-tiny-q4-ONNX
- https://huggingface.co/openai/whisper-tiny
- https://huggingface.co/onnx-community/whisper-tiny
- https://arxiv.org/abs/2212.04356
