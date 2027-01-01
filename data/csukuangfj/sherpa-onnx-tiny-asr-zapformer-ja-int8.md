# csukuangfj/sherpa-onnx-tiny-asr-zapformer-ja-int8

## Resumen

csukuangfj/sherpa-onnx-tiny-asr-zapformer-ja-int8 es una exportación en ONNX con cuantización dinámica INT8 del checkpoint japonés de TinyASR, un modelo de reconocimiento automático del habla desarrollado por TelegramMessenger bajo el proyecto TinyASR. El paquete lo publica csukuangfj, mantenedor de sherpa-onnx (k2-fsa), y está pensado para inferencia eficiente en local dentro del ecosistema sherpa-onnx.

El modelo resuelve transcripción de audio a texto en japonés con un requisito de recursos muy reducido: el repositorio ocupa 0,3 GB en total, incluyendo los grafos ONNX cuantizados a INT8. La arquitectura subyacente se denomina Zapformer en el nombre del paquete y sigue el esquema encoder-decoder-joiner propio de los modelos transducer (conexionista temporal), típico de ASR en tiempo real con sherpa-onnx.

Es relevante para desarrolladores que necesitan ASR japonés embebible en dispositivos, aplicaciones de escritorio o servicios de baja latencia, con licencia Apache-2.0 y artefactos listos para usar sin conversión adicional. La información disponible no detalla el número de parámetros del checkpoint original ni el contexto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (encoder-decoder-joiner, transducer) exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de streaming/chunk-based en sherpa-onnx) |
| Tipos de cuantizacion | INT8 (cuantizacion dinamica de ONNX Runtime sobre grafos FP32) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`*.int8.onnx`, encoder/decoder/joiner) + `tokens.txt` |

## Arquitectura y entrenamiento

El modelo es una exportación del checkpoint des-cuantizado en float32 de la ruta `checkpoints/float32/ja/model.dequantized.safetensors` del repositorio TelegramMessenger/TinyASR (commit 7a22af6). A partir de ese checkpoint, sherpa-onnx exporta el encoder, el decoder y el joiner a grafos ONNX mediante `scripts/tiny_asr/export_onnx.py`, y aplica la cuantización dinámica de ONNX Runtime para generar los ficheros `*.int8.onnx`. El vocabulario original `tokens.json` se convierte a `tokens.txt`, formato que espera sherpa-onnx.

No se proporciona información sobre el conjunto de datos de entrenamiento, el número de tokens vistos, la composición del corpus ni si se aplicó RLHF, DPO o ajuste fino supervisado en la fase upstream. El nombre Zapformer sugiere una arquitectura de tipo transformer con atención eficiente o lineal, pero no hay detalle técnico publicado en la información disponible. El SHA-256 del checkpoint de origen es `7b9be41eb965c671307c74a477389b986192d01b4b35a2bf525268e3bc014121`, dato útil para verificar procedencia.

## Capacidades

- Reconocimiento automático del habla en japonés (transcripción de audio a texto).
- Inferencia en streaming o por bloques de audio gracias al esquema transducer con joiner, adecuado para ASR de baja latencia.
- Ejecución en CPU y GPU vía ONNX Runtime, integrada en sherpa-onnx.
- Modelo compacto (repositorio de 0,3 GB) pensado para despliegues en edge y dispositivos con memoria limitada.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales de visión o audio generativo.
- Capacidad multilingüe: limitada únicamente al japonés; no hay indicación de detección de idioma.

## Casos de uso

- Transcripción en tiempo real de audio japonés en aplicaciones de escritorio: el modelo se integra como backend de sherpa-onnx y permite subtitulado en directo con latencia baja gracias al joiner transducer.
- Asistentes de voz en dispositivos embebidos: con un paquete de 0,3 GB y ejecución en CPU vía ONNX Runtime, es adecuado para Raspberry Pi o dispositivos similares sin GPU.
- Subtitulado de reuniones y grabaciones en japonés: se puede procesar audio en streaming y emitir hipótesis parciales mientras se captura el sonido.
- Dictado por voz en aplicaciones móviles o de escritorio: el modelo traduce voz a texto localmente sin enviar audio a la nube, lo que reduce latencia y mejora la privacidad.
- Indexación y búsqueda de contenido audiovisual en japonés: transcribir archivos de audio o vídeo para construir índices de búsqueda textual en catálogos de medios.
- Sistemas de atención al cliente con reconocimiento de voz: como paso previo a un motor de NLU, transcribe la consulta del usuario en japonés antes de enrutarla.
- Pipelines de análisis de llamadas o entrevistas: transcripción por lotes con sherpa-onnx y posterior procesamiento de texto para extracción de información.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El repositorio no incluye métricas de WER, CER ni latencia medidas, más allá de la referencia a un directorio de audio de prueba alojado en otro repositorio (`sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17`), que no viene acompañado de resultados numéricos.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. Con cuantización INT8 y un repositorio total de 0,3 GB, la huella de memoria en inferencia es muy reducida, del orden de cientos de MB en CPU, pero no se publican cifras exactas.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime (CUDA o TensorRT); modelos como RTX 4090, A100 o H100 no son necesarios por el tamaño del modelo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de gama baja o integrada; también funciona en CPU, que es el escenario principal de sherpa-onnx.
- Opciones de despliegue: sherpa-onnx (principal, con bindings para C++, Python, Android, iOS, etc.), ONNX Runtime directo. No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR transducer.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zapformer-ja-int8 | no disponible | no disponible | sin benchmarks publicados | Apache-2.0 | Hugging Face, formato ONNX INT8 |
| TelegramMessenger/TinyASR (checkpoint ja float32) | no disponible | no disponible | no disponible | Apache-2.0 (según el paquete derivado) | Hugging Face, safetensors |
| Modelos ASR de sherpa-onnx (p. ej. SenseVoice, Zipformer) | no disponible en la información | no disponible | no disponible | Apache-2.0 en varios casos | Hugging Face / GitHub k2-fsa |

No hay datos suficientes en la información proporcionada para una comparativa cuantitativa fiable; la única relación documentada es que este paquete deriva del checkpoint japonés de TelegramMessenger/TinyASR.

## Limitaciones y advertencias

- Solo reconoce japonés; no hay soporte multilingüe ni detección automática de idioma.
- No se han publicado métricas de calidad (WER/CER), por lo que no es posible evaluar su precisión frente a alternativas sin pruebas propias.
- La cuantización INT8 puede degradar ligeramente la precisión respecto al checkpoint float32 de origen; conviene validar en el dominio concreto de uso.
- Sesgos conocidos: no disponibles; al ser un modelo pequeño, es probable que tenga menor robustez ante ruido, acentos o vocabulario técnico, aunque no hay evidencia publicada en la información disponible.
- Riesgo de alucinación: en ASR transducer puede haber inserciones o errores en segmentos ruidosos; no hay estudios publicados para este paquete.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar el fichero LICENSE del repositorio, ya que el autor remite a la licencia del modelo upstream.
- El paquete no incluye el script de exportación ni el checkpoint original; para reproducibilidad hay que acudir al repositorio TelegramMessenger/TinyASR en el commit indicado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de su funcionamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zapformer-ja-int8
- Modelo base TelegramMessenger/TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint de origen (float32, ja): https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/ja/model.dequantized.safetensors
- Árbol del repositorio base en el commit de referencia: https://huggingface.co/TelegramMessenger/TinyASR/tree/7a22af6ecb5b28aab96afb92be6b528b079a4d7d
- sherpa-onnx (GitHub): https://github.com/k2-fsa/sherpa-onnx
- Audio de prueba (repositorio separado): https://huggingface.co/csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17/tree/2365baeacb507f821a0c8120fcee3d484dba7a07/test_wavs
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
