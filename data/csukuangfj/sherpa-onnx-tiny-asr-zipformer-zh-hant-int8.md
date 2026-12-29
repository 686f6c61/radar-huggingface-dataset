# csukuangfj/sherpa-onnx-tiny-asr-zipformer-zh-hant-int8

## Resumen

TinyASR Zipformer (zh-Hant) es un paquete de modelos ONNX para reconocimiento automático del habla (ASR) en chino, exportado por csukuangfj a partir del checkpoint desquantizado en chino de TelegramMessenger/TinyASR. El modelo está pensado para inferencia local con sherpa-onnx, una librería orientada a despliegue de ASR en dispositivos y entornos con recursos limitados.

El paquete contiene un encoder y un joiner cuantizados a INT8 mediante cuantización dinámica de ONNX Runtime, mientras que el decoder recurrente se mantiene en FP32 para preservar la precisión. La arquitectura subyacente es del tipo Zipformer, un transformer eficiente para tareas de streaming ASR, heredada del modelo base TinyASR. El tamaño total del repositorio es de 0,1 GB, lo que lo hace adecuado para despliegue en CPU o GPUs modestas.

Es relevante ahora porque permite desplegar reconocimiento de voz en chino tradicional dentro de aplicaciones locales sin depender de servicios en la nube, siempre teniendo en cuenta la licencia GPL-3.0 del paquete y las condiciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (transformer eficiente para ASR) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (encoder y joiner), FP32 (decoder) |
| Idiomas soportados | chino (zh) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `decoder.onnx`, `joiner.int8.onnx`) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Zipformer, un diseño de transformer eficiente para reconocimiento automático del habla que reduce el coste computacional frente a transformers convencionales. El paquete ONNX se exportó desde el checkpoint desquantizado en chino (`model.dequantized.safetensors`) de TelegramMessenger/TinyASR mediante el script `scripts/tiny_asr/export_onnx.py` de sherpa-onnx.

La cuantización dinámica de ONNX Runtime se aplicó al encoder y al joiner para producir los archivos `*.int8.onnx` a partir de los grafos FP32. El decoder recurrente se mantiene en FP32, y la inferencia debe usar `decoder.onnx` junto con `encoder.int8.onnx` y `joiner.int8.onnx`. El vocabulario se convirtió desde el `tokens.json` original a `tokens.txt`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en chino.
- Inferencia local con sherpa-onnx mediante soporte nativo de TinyASR Zipformer.
- Cuantización INT8 para reducir el consumo de memoria y acelerar la inferencia.
- Compatibilidad con ONNX Runtime.
- No se ha documentado soporte de tool calling, agentes, capacidades multimodales ni modo de razonamiento.
- El paquete está orientado exclusivamente al idioma chino; no se documentan capacidades multilingües adicionales.

## Casos de uso

- Transcripción local en dispositivos: integrar el modelo en aplicaciones de escritorio o móviles con sherpa-onnx para transcribir audio en chino sin conexión ni servicios en la nube.
- Subtitulado de audio en tiempo real: usar el modelo en pipelines de streaming ASR para generar subtítulos en chino con baja latencia gracias a la cuantización INT8.
- Procesamiento por lotes de grabaciones: transcribir archivos de audio almacenados en servidores con CPU, aprovechando el tamaño reducido del paquete (0,1 GB).
- Asistentes de voz embebidos: desplegar reconocimiento de voz en dispositivos con recursos limitados, como Raspberry Pi o sistemas embebidos, usando el backend CPU de ONNX Runtime.
- Investigación en ASR: servir como punto de partida reproducible para experimentos con modelos Zipformer cuantizados en chino, dado que el checkpoint y el script de exportación están documentados.
- Integración en aplicaciones de accesibilidad: añadir dictado por voz en chino a herramientas de accesibilidad que requieren funcionamiento sin red y con requisitos de licencia GPL compatibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el tamaño del repositorio es de 0,1 GB y la cuantización INT8 reduce el consumo de memoria respecto a FP32.
- GPU recomendadas: no disponible. El modelo está pensado para inferencia con sherpa-onnx y ONNX Runtime, que funcionan tanto en CPU como en GPU.
- Cabe en consumer GPU: no disponible; no se especifican requisitos mínimos de VRAM.
- Opciones de despliegue: sherpa-onnx con soporte de TinyASR Zipformer (PR 4641), ONNX Runtime.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zipformer-zh-hant-int8 | no disponible | no disponible | no disponible | GPL-3.0 | Hugging Face |
| TelegramMessenger/TinyASR (checkpoint chino de origen) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos ASR Zipformer en sherpa-onnx | no disponible | no disponible | no disponible | no disponible | GitHub / Hugging Face |

No se dispone de datos comparativos de parámetros, contexto ni rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Riesgo de alucinación y errores de transcripción: no se han documentado métricas de precisión (WER/CER) ni evaluaciones públicas para este paquete.
- Idioma limitado: solo se documenta chino; no se garantiza funcionamiento en otros idiomas.
- Licencia GPL-3.0: el uso comercial puede quedar sujeto a obligaciones de copyleft; es necesario revisar el archivo LICENSE y la licencia del modelo base.
- Dependencia de una build específica de sherpa-onnx con soporte de TinyASR Zipformer (PR 4641); versiones anteriores pueden no cargar el modelo.
- El decoder debe mantenerse en FP32 y usarse con `encoder.int8.onnx` y `joiner.int8.onnx`; mezclar configuraciones no está documentado.
- El paquete se exportó desde un checkpoint desquantizado del modelo base; cambios en el modelo base o en el script de exportación pueden afectar la reproducibilidad.
- No hay información sobre sesgos, datos de entrenamiento ni condiciones de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zipformer-zh-hant-int8
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR/tree/7a22af6ecb5b28aab96afb92be6b528b079a4d7d
- Checkpoint desquantizado: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/zh/model.dequantized.safetensors
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Soporte de TinyASR Zipformer en sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/pull/4641
- Script de exportación: scripts/tiny_asr/export_onnx.py (en el repositorio de sherpa-onnx)
- Audio de prueba (Google FLEURS, CC BY 4.0): https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/cmn_hans_cn/audio/test.tar.gz
- Licencia Creative Commons BY 4.0: https://creativecommons.org/licenses/by/4.0/
