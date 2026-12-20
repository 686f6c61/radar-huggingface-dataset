# BrnCorp/wwt-whisper-turbo-sk-npu-snapdragon-sm8750

## Resumen

`wwt-whisper-turbo-sk-npu-snapdragon-sm8750` es un paquete de reconocimiento automático del habla (ASR) en eslovaco, derivado de `kinit/whisper-large-v3-turbo-sk` y convertido por BrnCorp.ie para ejecutarse en la NPU de Qualcomm del Snapdragon 8 Elite (SM8750) mediante LiteRT y QNN. Forma parte de la aplicación Android "What was that?", orientada a transcripción offline de llamadas y reuniones sin salida de datos del dispositivo.

No se ha realizado entrenamiento adicional: los pesos son los del modelo base, almacenados en fp16 o int8 y recompilados para inferencia en dispositivo. El paquete se distribuye como un ZIP de 1,88 GB que la aplicación descarga y verifica por sha256. Su relevancia radica en que demuestra el despliegue de Whisper large-v3-turbo en aceleradores NPU de móvil, un escenario con fuertes restricciones de latencia, memoria y privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (transformer encoder-decoder para ASR), convertido a LiteRT/QNN |
| Parametros totales | no disponible (heredados de whisper-large-v3-turbo; la model card no indica cifra) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper, no confirmada en la ficha) |
| Tipos de cuantizacion | fp16 o int8 (almacenamiento de pesos) |
| Idiomas soportados | eslovaco (sk) |
| Licencia | MIT |
| Formato de pesos | LiteRT / QNN precompilado (paquete ZIP con `wwt-whisper-sk-snapdragon-SM8750-hm16.zip`, 1,88 GB) |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint `kinit/whisper-large-v3-turbo-sk`, un fine-tuning de Whisper large-v3-turbo para eslovaco. Whisper emplea una arquitectura encoder-decoder transformer con entrada de audio log-mel y decodificación autoregresiva de tokens de texto. La model card indica que la conversión se realizó para inferencia en dispositivo con LiteRT / sherpa-onnx y que los pesos son los del modelo base, sin entrenamiento adicional.

La innovación principal no está en el entrenamiento sino en el empaquetado: compilación específica para la NPU Qualcomm del Snapdragon 8 Elite (SM8750) usando LiteRT y QNN, con pesos en fp16 o int8. La model card advierte que la velocidad solo se ha medido en el simulador y que los pesos son los mismos que en el paquete para MediaTek.

## Capacidades

- Reconocimiento automático del habla en eslovaco a partir de audio.
- Transcripción offline en dispositivo, sin envío de audio a servidores.
- Ejecución acelerada en NPU Qualcomm (Snapdragon 8 Elite / SM8750) mediante LiteRT + QNN.
- Almacenamiento de pesos en fp16 o int8 para reducir huella de memoria.
- Integración con la aplicación Android "What was that?" para transcripción de llamadas y reuniones.
- No se documentan capacidades de traducción, diarización, tool calling, agentes ni visión.

## Casos de uso

- Transcripción de llamadas telefónicas en Android: la aplicación captura el audio y lo pasa al paquete LiteRT en la NPU, manteniendo el audio en el dispositivo; es adecuado porque el modelo está compilado para SM8750 y no requiere red.
- Actas de reuniones offline: grabaciones de reuniones en eslovaco se transcriben localmente, lo que evita subir contenido sensible a servicios en la nube.
- Accesibilidad para personas con discapacidad auditiva: subtitulado en tiempo casi real de conversaciones presenciales en un móvil Snapdragon 8 Elite, gracias a la aceleración por NPU.
- Aplicaciones de notas de voz: conversión de dictados en eslovaco a texto dentro de apps de productividad, sin dependencia de conectividad.
- Cumplimiento y privacidad en entornos regulados: organizaciones que no pueden enviar audio a terceros pueden desplegar la transcripción íntegramente en el terminal.
- Investigación en ASR en dispositivo: base para comparar latencia y precisión de Whisper turbo en NPU frente a CPU/GPU en móviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la velocidad se midió en el simulador, sin cifras de WER, latencia ni throughput.

## Requisitos de hardware

- NPU Qualcomm del Snapdragon 8 Elite (SM8750) exclusivamente; el paquete está precompilado para ese SoC.
- Tamaño del paquete: 1,88 GB en disco (ZIP `wwt-whisper-sk-snapdragon-SM8750-hm16.zip`).
- VRAM/RAM estimada: no disponible; depende de la cuantización fp16 o int8 y del runtime LiteRT.
- No cabe en GPU consumer ni en CPU genérica: la compilación QNN es específica de la NPU SM8750.
- Despliegue: LiteRT + QNN dentro de la app Android "What was that?"; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (solo medida en simulador, sin cifras publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wwt-whisper-turbo-sk-npu-snapdragon-sm8750 | no disponible (base whisper-large-v3-turbo) | no disponible | sin benchmarks publicados | MIT | paquete LiteRT/QNN para SM8750 |
| kinit/whisper-large-v3-turbo-sk | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| whisper-large-v3-turbo (OpenAI) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base y a la familia Whisper; no hay datos de benchmarks ni de parámetros en la información proporcionada para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Solo eslovaco: no se documenta soporte multilingüe.
- La salida puede aparecer en minúsculas y sin puntuación cuando el modelo base se entrenó con texto normalizado.
- Compilado exclusivamente para la NPU del Snapdragon 8 Elite (SM8750); no funciona en otros SoC ni en GPU/CPU genéricas.
- La velocidad solo se ha medido en el simulador, no en dispositivo real.
- Riesgo de alucinación propio de Whisper en audio ruidoso o silencioso; no se documentan mitigaciones.
- Licencia MIT heredada del modelo base; se recomienda atribuir a los autores de `kinit/whisper-large-v3-turbo-sk`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte limitados.
- No se documentan sesgos específicos del fine-tuning en eslovaco.

## Enlaces

- Hugging Face: https://huggingface.co/BrnCorp/wwt-whisper-turbo-sk-npu-snapdragon-sm8750
- Modelo base: https://huggingface.co/kinit/whisper-large-v3-turbo-sk
