# BrnCorp/wwt-whisper-turbo-en-npu-mediatek

## Resumen

`wwt-whisper-turbo-en-npu-mediatek` es un paquete de reconocimiento automático del habla (ASR) en inglés derivado de `openai/whisper-large-v3-turbo`, convertido por BrnCorp.ie para ejecutarse completamente en el dispositivo en NPUs de MediaTek mediante LiteRT y sherpa-onnx. Forma parte de la aplicación Android "What was that?", orientada a transcripción offline de llamadas y reuniones sin enviar audio a servidores externos.

El modelo no ha sido reentrenado: mantiene los pesos del base (en almacenamiento fp16 o int8) y solo se ha transformado el formato para inferencia local. Está empaquetado como un ZIP de 1,76 GB que la aplicación descarga y verifica mediante SHA-256. Su relevancia radica en que permite ASR de calidad Whisper large-v3-turbo en smartphones con 8 GB de RAM o más, sin dependencia de la nube.

Según las mediciones publicadas por el autor sobre 20 clips de FLEURS en inglés, obtiene un 5,0 % de WER en audio limpio y un 7,8 % en banda telefónica, con una velocidad de 4× tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), convertido a LiteRT / sherpa-onnx |
| Parametros totales | no disponible (heredados de whisper-large-v3-turbo; el autor no publica la cifra) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper; no confirmada en la ficha) |
| Tipos de cuantizacion | fp16 e int8 en almacenamiento; compilacion parcial en el dispositivo en el primer uso |
| Idiomas soportados | inglés (en) |
| Licencia | MIT (la misma que el modelo base) |
| Formato de pesos | LiteRT / sherpa-onnx empaquetado en `wwt-whisper-turbo-en-npu.zip` (1,76 GB, SHA-256 `cf20a1672ead9c5386780a033b0b11f08697f21fb96f3123e95b157f2b68c215`) |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint `openai/whisper-large-v3-turbo`, un transformer encoder-decoder para ASR. El autor indica explícitamente que los pesos son los del modelo base, almacenados en fp16 o int8, sin entrenamiento adicional ni ajuste fino posterior a la conversión.

La innovación del paquete no está en el entrenamiento sino en el despliegue: los pesos se han compilado para ejecutarse en la NPU de MediaTek a través de LiteRT y sherpa-onnx, con compilación parcial en el propio teléfono durante el primer uso. El objetivo es reducir consumo y latencia en dispositivos Dimensity 9300, 9400 y 9500. No se documentan detalles sobre datos de entrenamiento, RLHF/DPO ni técnicas de decodificación especulativa.

## Capacidades

- Transcripción de voz a texto en inglés, en modo offline sobre el dispositivo.
- Reconocimiento automático del habla orientado a llamadas y reuniones.
- Ejecución en NPU de MediaTek (LiteRT), con velocidad declarada de 4× tiempo real.
- Empaquetado para integración en la app Android "What was that?" con verificación de integridad por SHA-256.
- No se documentan tool calling, capacidades de agente, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción offline de llamadas telefónicas en Android: el modelo procesa el audio en la NPU sin salida a Internet, apto para escenarios de privacidad o cumplimiento normativo.
- Actas de reuniones en el móvil: grabación y transcripción local en inglés con 4× tiempo real, suficiente para procesar una reunión más rápido que su duración.
- Atención al cliente interna con contenido confidencial: al no enviar audio a la nube, encaja en entornos con requisitos de residencia de datos.
- Accesibilidad y subtitulado en directo en dispositivos Dimensity con 8 GB de RAM o más, aprovechando la ejecución en NPU para no penalizar batería.
- Investigación sobre ASR on-device: referencia para comparar Whisper large-v3-turbo en NPU frente a CPU/GPU en términos de 5,0 % WER limpio y 7,8 % en banda telefónica.
- Integración en aplicaciones Android propias: la app descarga el ZIP y verifica su SHA-256, lo que facilita distribución y control de integridad en pipelines de despliegue.

## Benchmarks y rendimiento

Datos aportados por el autor (no se han publicado resultados de benchmarks convencionales como MMLU, HumanEval o GSM8K; son de ASR).

| Benchmark | Resultado | Condiciones |
|---|---|---|
| FLEURS en (WER) | 5,0 % | 20 clips, audio limpio |
| FLEURS en (WER) | 7,8 % | 20 clips, banda telefónica |
| Velocidad | 4× tiempo real | Dispositivo con NPU MediaTek |

## Requisitos de hardware

- NPU de MediaTek con LiteRT; el autor indica Dimensity 9300, 9400 y 9500.
- RAM: 8 GB o más en el dispositivo.
- Almacenamiento: paquete ZIP de 1,76 GB, más espacio para la compilación parcial en el primer uso.
- GPU dedicada: no aplica; el modelo está orientado a NPU móvil.
- Opciones de despliegue: LiteRT y sherpa-onnx según el autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 4× tiempo real declarado; no se especifica la latencia por clip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wwt-whisper-turbo-en-npu-mediatek | no disponible (derivado de whisper-large-v3-turbo) | no disponible | FLEURS en: 5,0 % WER limpio, 7,8 % banda telefónica | MIT | Hugging Face (BrnCorp), uso en app Android |
| openai/whisper-large-v3-turbo | 809 M (según modelos previos al de la ficha; no confirmado aquí) | 30 s de audio | no disponible en la ficha | MIT | Hugging Face, uso amplio |
| openai/whisper-large-v3 | 1.550 M (según modelos previos al de la ficha; no confirmado aquí) | 30 s de audio | no disponible en la ficha | MIT | Hugging Face, uso amplio |

La comparativa se limita a los datos disponibles; el paquete se diferencia por la conversión a NPU MediaTek y su empaquetado para Android, no por cambios en pesos ni entrenamiento.

## Limitaciones y advertencias

- Solo soporta inglés; no es multilingüe.
- El autor advierte de que la salida puede aparecer en minúsculas y sin puntuación en los casos en que el modelo base fue entrenado con texto normalizado.
- No ha sido reentrenado ni ajustado; hereda los sesgos y limitaciones del modelo base de OpenAI.
- La ventana de audio y el comportamiento con audio largo no están documentados en la ficha.
- Restringido a dispositivos MediaTek con NPU y 8 GB de RAM o más; no funciona en GPU ni en entornos de escritorio.
- Licencia MIT, con obligación de atribución a los autores de `openai/whisper-large-v3-turbo`.
- El SHA-256 del ZIP debe verificarse antes de su uso en producción; el autor lo proporciona como control de integridad.
- No se publican resultados de benchmarks estandarizados de texto, razonamiento ni código.

## Enlaces

- Hugging Face: https://huggingface.co/BrnCorp/wwt-whisper-turbo-en-npu-mediatek
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Autor: BrnCorp.ie (app "What was that?", sin URL adicional en la información disponible)
