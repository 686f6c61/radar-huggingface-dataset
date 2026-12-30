# esavin/stenograph-models

## Resumen

GigaAM v4 RNNT en formato ONNX para streaming es una exportación del modelo de reconocimiento automático del habla (ASR) `v4_rnnt` de salute-developers/GigaAM, publicada por el usuario esavin bajo licencia MIT. El paquete está pensado para inferencia en dispositivo con ONNX Runtime sin dependencias de sherpa-onnx, e incluye frontend causal, encoder por pasos, red de predicción y joiner de un sistema RNNT (Recurrent Neural Network Transducer) con puntuación y capitalización integradas en la cabeza end-to-end.

El modelo cubre ruso e inglés, admite contexto futuro configurable de 160, 320 o 640 ms mediante un único export con entrada dinámica `context_frames`, y se distribuye cuantizado a int8 dinámico en las matrices de las capas MatMul. El archivo comprimido ocupa 163,6 MB y el repositorio completo 0,2 GB, lo que lo hace viable en dispositivos móviles y entornos de borde con recursos limitados.

Su relevancia actual radica en que ofrece un pipeline ASR en streaming completamente abierto (MIT) y portable a Android u otros runtimes ONNX, con cuantización int8 y control explícito del compromiso entre latencia y precisión a través del contexto futuro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNNT (encoder Zapformer por chunks, red de predicción y joiner) con frontend convolucional causal |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | contexto futuro configurable de 160, 320 o 640 ms (`context_frames`) |
| Tipos de cuantizacion | int8 dinámico en pesos MatMul (`onnxruntime.quantization.quantize_dynamic`) |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (`stream_frontend.onnx`, `stream_step.int8.onnx`, `e2e_decoder.onnx`, `e2e_joint.onnx`), empaquetado en `gigaam-v4-rnnt-stream-ru-en-int8-2026-12-29.tar.bz2` |

## Arquitectura y entrenamiento

El sistema es un transductor RNNT en streaming compuesto por cuatro piezas ONNX: un frontend `stream_frontend.onnx` que aplica submuestreo convolucional causal con 4 tensores de arrastre (carry tensors), un encoder por pasos `stream_step.int8.onnx` basado en bloques Zapformer con 54 tensores de caché, una red de predicción `e2e_decoder.onnx` y un joiner `e2e_joint.onnx`. La decodificación es greedy y la cabeza end-to-end incorpora puntuación y capitalización, de modo que la salida ya incluye signos y mayúsculas sin postprocesado adicional.

El vocabulario se define en `tokens.txt` con 1025 entradas basadas en SentencePiece más el token `<blk>`. El export se genera desde `gigaam.load_model("v4_rnnt", streaming=True)` y `stream.to_onnx(...)`, y la cuantización int8 se aplica con `quantize_step.py`. El contexto futuro se controla dinámicamente mediante la entrada `context_frames`, permitiendo elegir entre 160, 320 y 640 ms en un mismo grafo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la documentación proporcionada.

## Capacidades

- Reconocimiento automático del habla en streaming por chunks, con latencia controlable mediante el contexto futuro.
- Transcripción en ruso e inglés.
- Puntuación y capitalización integradas en la cabeza end-to-end (sin postprocesado externo).
- Inferencia en dispositivo con ONNX Runtime estándar, sin necesidad de sherpa-onnx.
- Ejecución con estado persistente entre chunks (tensores de arrastre del frontend y cachés del encoder).
- Cuantización int8 dinámica para reducir huella de memoria y ancho de banda.
- Integración con el runtime Stenograph y su port de referencia en Kotlin para Android.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de ASR.

## Casos de uso

- Transcripción en tiempo real en aplicaciones Android: el paquete está pensado para la app Stenograph y su port Kotlin, por lo que puede integrarse directamente en un servicio de captura de micrófono con chunks y cachés persistentes.
- Subtitulado en directo de reuniones o clases en ruso o inglés: el contexto futuro de 160 ms permite baja latencia, mientras que 640 ms mejora la precisión en entornos ruidosos.
- Dictado por voz en dispositivos de borde: el tamaño de 163,6 MB comprimido y la cuantización int8 permiten ejecución en móviles o Raspberry Pi sin GPU.
- Asistentes de voz offline: al no requerir sherpa-onnx ni servicios en la nube, encaja en productos con requisitos de privacidad o conectividad intermitente.
- Pipelines de transcripción por lotes con ONNX Runtime: el mismo export puede ejecutarse en servidor con CPU o GPU para procesar audio pregrabado en ruso e inglés.
- Investigación en ASR en streaming: el control dinámico de `context_frames` facilita experimentos sobre el compromiso latencia-precisión sin reexportar el modelo.
- Integración en sistemas de atención al cliente con reconocimiento de voz: la salida ya puntuada y capitalizada reduce el trabajo de postprocesado antes de alimentar un motor de diálogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo comprimido ocupa 163,6 MB; el repositorio completo 0,2 GB, por lo que la huella en memoria es del orden de cientos de MB en int8 (cifra exacta no disponible).
- GPU recomendadas: no disponible; el diseño está orientado a inferencia en dispositivo con ONNX Runtime, por lo que CPU y aceleradores móviles son el objetivo principal.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con unos pocos cientos de MB libres, aunque no se documentan requisitos específicos.
- Opciones de despliegue: ONNX Runtime (plain), runtime Stenograph, port Kotlin para Android; no se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del contexto futuro elegido (160, 320 o 640 ms) y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| GigaAM v4 RNNT streaming ONNX (este) | no disponible | 160/320/640 ms de contexto futuro | ru, en | MIT | ONNX int8 |
| GigaAM v4 RNNT original (salute-developers) | no disponible | streaming nativo | ru (principalmente) | MIT | PyTorch |
| Whisper (OpenAI) | 39M–1.55B según variante | 30 s por ventana | multilingüe | MIT | PyTorch/ONNX/GGUF |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre ruso e inglés; no se documenta soporte para otras lenguas.
- El contexto futuro máximo es de 640 ms, lo que limita la cantidad de información futura disponible para desambiguar.
- La cuantización int8 dinámica puede introducir degradación de precisión frente al modelo en punto flotante; no se publican métricas de dicha degradación.
- No se documentan sesgos conocidos ni tasas de error (WER) en la información disponible.
- La licencia MIT permite uso comercial, pero el modelo deriva de GigaAM de salute-developers, cuya atribución debe conservarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.
- Requiere gestionar correctamente los tensores de arrastre y las cachés entre chunks; un manejo incorrecto del estado produce transcripciones erróneas.
- No se documenta pipeline de Hugging Face ni API de inferencia alojada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/esavin/stenograph-models
- Proyecto GigaAM original: https://github.com/salute-developers/GigaAM
