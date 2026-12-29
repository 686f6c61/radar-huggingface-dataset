# csukuangfj/sherpa-onnx-tiny-asr-zapformer-lv

## Resumen

csukuangfj/sherpa-onnx-tiny-asr-zapformer-lv es una exportación a ONNX del modelo TinyASR de TelegramMessenger, concretamente del checkpoint multilingüe lituano-letón (lt-lv), orientada al reconocimiento automático del habla (ASR) en letón. El modelo se distribuye en formato ONNX, incluyendo variantes cuantizadas a int8 mediante cuantización dinámica de ONNX Runtime, lo que facilita su despliegue en entornos de producción con CPU o GPU sin necesidad de frameworks de entrenamiento.

El modelo deriva de la arquitectura Zapformer de TinyASR, un sistema de reconocimiento de voz de tipo encoder-decoder con joiner (estructura típica de los modelos transducer o RNN-T), exportado con el script `scripts/tiny_asr/export_onnx.py` del proyecto sherpa-onnx. El repositorio ocupa aproximadamente 0,3 GB e incluye los grafos ONNX del encoder, decoder y joiner, junto con el vocabulario convertido de `tokens.json` a `tokens.txt`.

Su relevancia radica en que permite ejecutar ASR en letón con sherpa-onnx, un runtime ligero y multiplataforma, lo que lo hace adecuado para escenarios de despliegue embebido o en servidor con requisitos moderados de recursos. La licencia es GPL-3.0, lo que condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo transducer (encoder-decoder con joiner), familia Zapformer/TinyASR |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (grafos ONNX originales) e int8 (cuantizacion dinamica de ONNX Runtime) |
| Idiomas soportados | Leton (lv); el checkpoint de origen cubre lituano y leton (lt-lv) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (encoder, decoder y joiner; variantes FP32 e int8) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Zapformer de TinyASR, un sistema de reconocimiento automático del habla basado en transducer: un encoder que procesa las características acústicas, un decoder que modela la secuencia de tokens y un joiner que combina ambas representaciones para emitir predicciones. Los grafos se exportan por separado como ONNX, lo que permite ejecutar cada componente de forma independiente en el runtime de sherpa-onnx.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; estos datos no aparecen en la model card proporcionada. La exportación convierte los grafos FP32 a int8 mediante cuantización dinámica de ONNX Runtime, y transforma el vocabulario `tokens.json` del checkpoint original en `tokens.txt`. El checkpoint de origen procede de `TelegramMessenger/TinyASR` (ruta `checkpoints/float32/lt-lv/model.safetensors`, con digest SHA-256 `49e5195f9ba771148849c0aba70f714f156507e1c71c6b9d652e7da55f80f117`).

## Capacidades

- Reconocimiento automático del habla en letón a partir de audio convertido a PCM de 16 bits.
- Inferencia mediante grafos ONNX con soporte para ejecución en CPU y GPU a través de sherpa-onnx.
- Variantes cuantizadas int8 para reducir el consumo de memoria y acelerar la inferencia.
- No se documentan capacidades de traducción, diarización, puntuación ni reconocimiento de emociones.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo ASR).
- Capacidades multilingües limitadas al par lituano-letón del checkpoint de origen, con foco en letón.

## Casos de uso

- Transcripción de audio en letón en aplicaciones de accesibilidad: el modelo convierte grabaciones de voz en texto para subtitulado o lectura asistida, aprovechando su formato ONNX ligero para integrarse en aplicaciones de escritorio o móviles.
- Procesamiento por lotes de archivos de audio en servidor: mediante sherpa-onnx se pueden transcribir grandes volúmenes de grabaciones en letón sin depender de servicios en la nube.
- Sistemas de voz a texto embebidos: al disponer de variantes int8 y grafos ONNX, el modelo puede ejecutarse en dispositivos con recursos limitados para dictado offline.
- Atención al cliente en letón: integración en pipelines de transcripción de llamadas para generar registros textuales y alimentar sistemas de análisis posteriores.
- Generación de subtítulos para contenido audiovisual en letón: el modelo transcribe pistas de audio para producir subtítulos que luego pueden postprocesarse.
- Investigación en ASR de bajo recurso: el modelo sirve como punto de partida reproducible para experimentos con sherpa-onnx y para comparar cuantización FP32 frente a int8 en letón.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,3 GB, por lo que el modelo completo en FP32 cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican; dado el tamaño reducido, cualquier GPU con al menos unos pocos GB de VRAM es suficiente. También puede ejecutarse en CPU mediante ONNX Runtime.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior), aunque no hay cifras oficiales de VRAM.
- Opciones de despliegue: sherpa-onnx (runtime principal), ONNX Runtime; no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zapformer-lv | no disponible | no disponible | sin benchmarks publicados | GPL-3.0 | Hugging Face (ONNX) |
| TelegramMessenger/TinyASR (lt-lv) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face (safetensors) |
| Otras variantes sherpa-onnx de TinyASR | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría (ASR en letón), por lo que la comparativa se limita a la disponibilidad y licencia conocidas.

## Limitaciones y advertencias

- La licencia GPL-3.0 impone obligaciones de copyleft: el uso en productos propietarios o distribuidos puede requerir liberar el código derivado, por lo que debe revisarse antes de un despliegue comercial.
- El modelo está orientado al letón; no se garantiza un rendimiento adecuado en otros idiomas.
- No hay benchmarks publicados que permitan evaluar su precisión (WER) ni compararla con alternativas.
- Al ser una exportación cuantizada a int8, puede existir una pérdida de precisión respecto al checkpoint FP32 original; no se documenta el impacto.
- Riesgo de errores de transcripción en audio con ruido, acentos marcados o vocabulario específico no representado en los datos de entrenamiento.
- No se dispone de información sobre sesgos del modelo ni sobre la composición de los datos de entrenamiento.
- Es un modelo ASR, no un modelo generativo de texto: no debe esperarse razonamiento, tool calling ni generación libre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zapformer-lv
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint lt-lv original: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/lt-lv/model.safetensors
- Repositorio del modelo base: https://huggingface.co/TelegramMessenger/TinyASR/tree/7a22af6ecb5b28aab96afb92be6b528b079a4d7d
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Dataset Google FLEURS (audio de prueba): https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/lv_lv/audio/test.tar.gz
- Licencia CC BY 4.0 de FLEURS: https://creativecommons.org/licenses/by/4.0/
