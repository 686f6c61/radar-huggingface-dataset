# csukuangfj/sherpa-onnx-tiny-asr-zapformer-lv-int8

## Resumen

TinyASR Zapformer (lv) es una exportación a ONNX con cuantización int8 del checkpoint multiidioma lituano-letón de TinyASR, desarrollado por TelegramMessenger. El autor de la conversión es csukuangfj, y el artefacto está pensado para su uso con el framework sherpa-onnx, orientado a reconocimiento automático del habla (ASR) embebido y de bajos recursos.

El modelo resuelve la transcripción de audio en letón (código de idioma `lv`) con un formato de pesos optimizado para inferencia ligera. Se generan tres grafos (encoder, decoder y joiner), lo que indica una arquitectura de tipo transducer (Zapformer, variante de RNN-Transducer con atención) cuantizada dinámicamente con ONNX Runtime a int8 para reducir el tamaño del repositorio a unos 0,1 GB.

Es relevante ahora porque representa un ejemplo de pipeline de producción de ASR de código abierto: exportación sistemática desde un checkpoint de TelegramMessenger a ONNX e integración directa con sherpa-onnx, lo que permite desplegar transcripción en dispositivos con recursos muy limitados y sin dependencias de frameworks pesados. La licencia GPL-3.0 condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer (Zapformer: encoder, decoder y joiner) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (cuantizacion dinamica de ONNX Runtime desde grafos FP32) |
| Idiomas soportados | Leton (`lv`); el checkpoint de origen es lituano-leton (`lt-lv`) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (ficheros `*.int8.onnx`); tokenizador en `tokens.txt` |

## Arquitectura y entrenamiento

El modelo es una exportación del checkpoint original de TelegramMessenger/TinyASR, en concreto el checkpoint multiidioma lituano-leton (`lt-lv`, SHA-256 `49e5195f9ba771148849c0aba70f714f156507e1c71c6b9d652e7da55f80f117`). La arquitectura Zapformer se exporta como transducer con tres componentes: encoder, decoder y joiner, generados mediante el script `scripts/tiny_asr/export_onnx.py` de sherpa-onnx. Los grafos FP32 se convierten a int8 con cuantización dinámica de ONNX Runtime. El tokenizador original `tokens.json` se transforma a `tokens.txt`.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas del entrenamiento. El audio de prueba mencionado procede de Google FLEURS (letón, `lv_lv`), cita que sugiere evaluación con ese corpus, aunque no se publican métricas en la model card.

## Capacidades

- Reconocimiento automático del habla en letón (`lv`), con entrada de audio convertida a PCM de 16 bits.
- Exportación en tres grafos ONNX (encoder, decoder, joiner), compatible con inferencia en sherpa-onnx.
- Cuantización int8 para reducir requisitos de memoria y tamaño de despliegue.
- Uso en modo offline y en entornos de bajos recursos, dado el tamaño del repositorio (0,1 GB).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modos de pensamiento.
- No se documenta soporte multilingüe más allá del letón y del checkpoint de origen lituano-letón.

## Casos de uso

- Transcripción de audio en tiempo real en dispositivos móviles o embebidos: la exportación ONNX int8 y el formato transducer permiten decodificación en streaming con sherpa-onnx sin necesidad de GPU.
- Subtitulado de contenido audiovisual en letón: el modelo procesa audio PCM de 16 bits y produce texto en `lv`, adecuado para pipelines de generación de subtítulos offline.
- Asistentes de voz locales: al no requerir servicios en la nube, se puede integrar en aplicaciones de escritorio o móviles que prioricen privacidad.
- Transcripción de llamadas o reuniones en contextos con recursos limitados: un modelo de 0,1 GB puede ejecutarse en CPU y en placas SBC.
- Evaluación comparativa de corpus ASR en letón: el origen del test en Google FLEURS facilita reproducir pruebas sobre ese dataset.
- Integración en pipelines de investigación sobre ASR de bajo coste: sirve como baseline cuantizado frente al checkpoint FP32 original de TinyASR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa aproximadamente 0,1 GB, por lo que la inferencia es viable en CPU y en GPUs integradas de baja capacidad.
- GPU recomendadas: no disponibles; el modelo está orientado a ejecución en CPU mediante ONNX Runtime, por lo que no requiere GPU dedicada.
- Compatibilidad con GPU de consumo: probable en la mayoría de GPUs y CPUs consumer, aunque no se publican mediciones.
- Opciones de despliegue: sherpa-onnx (framework principal de integración), ONNX Runtime; no se documenta soporte directo de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se indica "no disponible".

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft que pueden afectar a productos propietarios que distribuyan el modelo o derivados.
- Idiomas limitados: la model card indica `lv`; el checkpoint de origen cubre lituano y letón, pero no se garantiza más cobertura.
- Riesgo de alucinación y errores de transcripción: no se publican métricas (p. ej. WER) que permitan valorar su precisión.
- Tamaño y cuantización int8: la cuantización dinámica reduce el tamaño pero puede degradar la calidad; no se compara frente al modelo FP32.
- Ausencia de especificaciones de contexto y parámetros: no se puede dimensionar el coste computacional exacto ni la longitud máxima de audio soportada.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zapformer-lv-int8
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint lituano-leton: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/lt-lv/model.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Corpus Google FLEURS (letón): https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 4.0 (audio de prueba): https://creativecommons.org/licenses/by/4.0/
