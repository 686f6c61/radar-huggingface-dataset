# csukuangfj/sherpa-onnx-tiny-asr-zipformer-zh-hans-int8

## Resumen

TinyASR Zipformer (zh-Hans) en formato ONNX es una exportación cuantizada del checkpoint en chino simplificado de TelegramMessenger/TinyASR, preparada por csukuangfj para su uso con el runtime sherpa-onnx. El modelo resuelve el problema de reconocimiento automático del habla (ASR) en chino simplificado mediante una arquitectura Zipformer, un transformer con decodificación tipo recurrent transducer (RNN-T) formada por encoder, decoder y joiner.

El paquete distribuido en Hugging Face pesa 0,2 GB e incluye los grafos ONNX cuantizados a int8 (encoder y joiner) junto con el decoder recurrente en FP32, lo que facilita el despliegue en entornos con recursos limitados sin necesidad de infraestructura GPU dedicada. La licencia Apache 2.0 y el formato ONNX lo hacen adecuado para integrarlo en aplicaciones de transcripción en producción, especialmente en escenarios de inferencia en dispositivo o en servidor sin framework de deep learning pesado.

Es relevante ahora porque los modelos Zipformer compactos permiten ASR de calidad razonable con huella de memoria muy reducida, y esta exportación concreta evita al desarrollador tener que convertir manualmente los pesos desde safetensors a ONNX para usar sherpa-onnx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (transformer con RNN-T encoder-decoder-joiner) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (encoder y joiner) y FP32 (decoder) |
| Idiomas soportados | chino simplificado (zh-Hans) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.onnx, joiner.int8.onnx) |

## Arquitectura y entrenamiento

El modelo deriva de TelegramMessenger/TinyASR, cuyo checkpoint en float32 para chino se exportó a ONNX mediante el script `scripts/tiny_asr/export_onnx.py` de sherpa-onnx. La arquitectura es Zipformer, un transformer orientado a ASR que utiliza un esquema de decodificación RNN-T con tres componentes: encoder, decoder recurrente y joiner. El exportador aplica cuantización dinámica de ONNX Runtime para generar los ficheros `*.int8.onnx` a partir de los grafos FP32, manteniendo el decoder recurrente en FP32.

No se dispone en la documentación proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El vocabulario se convirtió desde el `tokens.json` upstream a `tokens.txt` consumible por sherpa-onnx. Para inferencia nativa se requiere una build de sherpa-onnx con soporte de TinyASR Zipformer (PR 4641 del repositorio k2-fsa/sherpa-onnx).

## Capacidades

- Reconocimiento automático del habla en chino simplificado (zh-Hans).
- Decodificación RNN-T sobre audio convertido a PCM de 16 bits.
- Ejecución mediante el runtime sherpa-onnx, sin dependencia de frameworks de deep learning completos.
- Inferencia en entornos con recursos limitados gracias a la cuantización int8 de encoder y joiner.
- No dispone de soporte documentado de tool calling, agentes, visión ni modo de razonamiento.
- Capacidad multilingüe limitada al chino simplificado; no hay evidencia de otros idiomas.

## Casos de uso

- Transcripción de audio en chino en aplicaciones locales: el paquete ONNX int8 se integra vía sherpa-onnx para transcribir ficheros o flujos PCM en dispositivos sin GPU.
- Subtitulado y notas de voz en aplicaciones móviles o de escritorio: la huella de 0,2 GB permite distribuir el modelo en clientes finales y procesar audio en dispositivo.
- Procesamiento por lotes de grabaciones en servidor: sherpa-onnx ofrece bindings en C++, Python, Java y otras plataformas, lo que facilita pipelines de transcripción masiva.
- Asistentes de voz con requisitos de privacidad: la inferencia local evita enviar audio a servicios externos, útil en entornos regulados.
- Sistemas de atención al cliente en mandarín: transcripción de llamadas o mensajes de voz con un modelo de licencia permisiva.
- Prototipado rápido de aplicaciones ASR: el formato ONNX y la disponibilidad de sherpa-onnx reducen el tiempo de integración frente a exportar desde un checkpoint propietario.
- Investigación en ASR compacto: base para experimentos de cuantización adicional o comparación de Zipformer en chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el paquete ONNX pesa 0,2 GB y la cuantización int8 sugiere requisitos de memoria muy bajos, apto para inferencia en CPU.
- GPU recomendadas: no disponible en la documentación; el uso principal para sherpa-onnx es ejecución en CPU, aunque ONNX Runtime puede aprovechar GPUs compatibles.
- Ejecución en GPU consumer: no documentada, pero el tamaño reducido sugiere que no es requisito; puede ejecutarse en CPU.
- Opciones de despliegue: sherpa-onnx (runtime nativo con soporte TinyASR Zipformer, PR 4641), ONNX Runtime. No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI, que están orientados a LLMs.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zipformer-zh-hans-int8 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (ONNX) |
| TelegramMessenger/TinyASR (checkpoint original zh-Hans) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos sherpa-onnx Zipformer en chino | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

La información disponible no permite una comparativa cuantitativa con alternativas; solo se confirma la relación directa entre este export y el checkpoint original TelegramMessenger/TinyASR.

## Limitaciones y advertencias

- Solo soporta chino simplificado (zh-Hans); no está documentado el comportamiento en otros idiomas o variedades del chino.
- No se han publicado métricas de calidad (WER, CER) ni benchmarks, por lo que el rendimiento real debe validarse en el dominio de uso.
- El decoder recurrente se mantiene en FP32 mientras encoder y joiner están en int8; debe usarse el fichero `decoder.onnx` junto con `encoder.int8.onnx` y `joiner.int8.onnx`, no mezclar variantes.
- Requiere una versión de sherpa-onnx con soporte de TinyASR Zipformer (PR 4641); versiones anteriores no cargarán el modelo correctamente.
- Riesgo de errores de transcripción en audio ruidoso o con acentos no vistos durante el entrenamiento, no cuantificado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero LICENSE del repositorio para confirmar condiciones del modelo base.
- El modelo base proviene de TelegramMessenger/TinyASR; cambios en ese proyecto o caducidad de enlaces del exportador podrían afectar a la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zipformer-zh-hans-int8
- Repositorio base TelegramMessenger/TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint dequantizado zh-Hans: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/zh/model.dequantized.safetensors
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Soporte TinyASR Zipformer en sherpa-onnx (PR 4641): https://github.com/k2-fsa/sherpa-onnx/pull/4641
- Audio de prueba (Google FLEURS, CC BY 4.0): https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/cmn_hans_cn/audio/test.tar.gz
