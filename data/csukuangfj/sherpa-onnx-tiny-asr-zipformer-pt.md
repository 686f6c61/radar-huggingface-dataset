# csukuangfj/sherpa-onnx-tiny-asr-zipformer-pt

## Resumen

TinyASR Zipformer (pt) es una exportación a ONNX del punto de control multilingüe inglés-español-italiano-portugués de [TelegramMessenger/TinyASR](https://huggingface.co/TelegramMessenger/TinyASR), preparada por csukuangfj para su uso con [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx). Se trata de un modelo de reconocimiento automático del habla (ASR) con arquitectura Zipformer, un codificador de tipo transformer con estructura de pirámide de etapas que reduce la resolución temporal de forma progresiva. El repositorio contiene los grafos exportados del encoder, decoder y joiner, junto con las versiones cuantizadas a int8 generadas mediante cuantización dinámica de ONNX Runtime.

El modelo resuelve la transcripción de voz a texto en portugués (etiqueta de idioma `pt`) en entornos de inferencia local o de borde, donde el tamaño reducido del repositorio (0,2 GB) y el formato ONNX permiten ejecución sin GPU. Es relevante porque sherpa-onnx ofrece un runtime C++/Python ligero y multiplataforma, y esta exportación permite integrar el modelo en aplicaciones de escritorio, móviles o servidores sin depender de frameworks pesados. La licencia es GPL-3.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (encoder-decoder-joiner, ASR transducer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (grafos ONNX originales) e int8 (cuantizacion dinamica de ONNX Runtime) |
| Idiomas soportados | Portugues (`pt`); el checkpoint base cubre ingles, espanol, italiano y portugues |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`*.onnx` y `*.int8.onnx`), tokens en `tokens.txt` |

## Arquitectura y entrenamiento

El modelo es un transducer de reconocimiento del habla basado en Zipformer, la arquitectura introducida por k2-fsa que sustituye el encoder transformer convencional por un codificador con etapas de resolución decreciente y bloques con normalización y atención modificadas. Se compone de tres módulos: encoder (procesa las características acústicas), decoder (predice el historial de tokens) y joiner (combina ambos para emitir el siguiente token). La exportación a ONNX se realiza con `scripts/tiny_asr/export_onnx.py` de sherpa-onnx, que convierte los grafos FP32 a int8 mediante cuantización dinámica de ONNX Runtime y transforma el `tokens.json` original en `tokens.txt`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. El punto de control de origen es el archivo `checkpoints/float32/en-es-it-pt/model.safetensors` de TelegramMessenger/TinyASR, con digest SHA-256 `d1e1800a1db4a6ea9c4d1f019bc933efa05076c44087b348a7c77e1a2bc85532`. El modelo base se distribuye bajo licencia GPL-3.0.

## Capacidades

- Reconocimiento automático del habla en portugués, con transcripción de audio a texto.
- Inferencia mediante sherpa-onnx, con soporte nativo de TinyASR Zipformer a partir de la versión que incluye el PR 4641.
- Ejecución en CPU sin necesidad de GPU, gracias a los grafos ONNX y a las variantes int8.
- Procesamiento de audio de entrada en PCM de 16 bits (el ejemplo de la model card usa audio de Google FLEURS convertido a 16-bit PCM).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento.

## Casos de uso

- Transcripción de audio en portugués en aplicaciones de escritorio: el modelo se integra con sherpa-onnx en un binario C++ o en Python para convertir grabaciones o flujo de micrófono en texto sin depender de servicios en la nube.
- Subtitulado y accesibilidad en vídeo: se puede procesar audio de forma local en lotes para generar subtítulos en portugués, aprovechando que el runtime ONNX funciona en CPU y no requiere GPU dedicada.
- Asistentes de voz embebidos en dispositivos de borde: el tamaño del repositorio (0,2 GB) y las variantes int8 permiten desplegar el modelo en Raspberry Pi, móviles o sistemas empotrados con sherpa-onnx.
- Dictado por voz en herramientas de productividad: integración en editores o aplicaciones de notas para transcripción en tiempo real en portugués, con latencia baja al ejecutarse en local.
- Análisis de llamadas y atención al cliente: transcripción por lotes de grabaciones en portugués para extraer texto y alimentar pipelines de análisis, sin enviar audio a terceros.
- Investigación en ASR multilingüe: el checkpoint base cubre inglés, español, italiano y portugués, por lo que esta exportación sirve como punto de partida para experimentos de reconocimiento en portugués con runtime ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el modelo es lo suficientemente pequeño (repositorio de 0,2 GB, grafos int8 de menor tamaño) como para caber en cualquier GPU con unos pocos GB de memoria, aunque no se publican cifras exactas.
- GPU recomendadas: no disponible; el modelo está pensado para ejecución en CPU mediante ONNX Runtime.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer, aunque no hay datos publicados de consumo de memoria.
- Opciones de despliegue: sherpa-onnx (runtime nativo C++/Python con soporte de TinyASR Zipformer), ONNX Runtime. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo ASR transducer.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zipformer-pt | ASR Zipformer (transducer) | Portugues | GPL-3.0 | ONNX (FP32 e int8) | Hugging Face |
| TelegramMessenger/TinyASR (checkpoint en-es-it-pt) | ASR Zipformer (transducer) | Ingles, espanol, italiano, portugues | GPL-3.0 | safetensors | Hugging Face |
| Whisper (OpenAI) | ASR encoder-decoder | Multilingue | MIT (variantes) | safetensors, GGUF, ONNX | Hugging Face, OpenAI |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft para uso comercial y distribución; es necesario revisar el cumplimiento antes de integrarlo en productos propietarios.
- El modelo está etiquetado únicamente para portugués (`pt`), aunque el checkpoint base cubre cuatro idiomas; no se documenta el comportamiento en otros idiomas en esta exportación.
- No se publican métricas de precisión (WER/CER) ni datos de sesgo, por lo que el rendimiento real en producción es desconocido.
- Riesgo de alucinación y errores de transcripción inherente a los modelos ASR, especialmente en audio ruidoso o con acentos no representados en el entrenamiento.
- El modelo base es un checkpoint "tiny", por lo que cabe esperar una precisión inferior a la de modelos ASR de mayor tamaño.
- Requiere una versión de sherpa-onnx con soporte de TinyASR Zipformer (PR 4641); versiones anteriores no podrán cargar el modelo.
- No se documentan limitaciones de longitud de contexto ni de duración máxima de audio.

## Enlaces

- [csukuangfj/sherpa-onnx-tiny-asr-zipformer-pt en Hugging Face](https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zipformer-pt)
- [TelegramMessenger/TinyASR en Hugging Face](https://huggingface.co/TelegramMessenger/TinyASR)
- [Checkpoint base en-es-it-pt](https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/en-es-it-pt/model.safetensors)
- [Repositorio sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx)
- [PR 4641: soporte de TinyASR Zipformer en sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx/pull/4641)
- [Google FLEURS (dataset de audio de prueba)](https://huggingface.co/datasets/google/fleurs)
