# alexandreacff/parakeet-tdt-v3-ptBR-30s-onnx

## Resumen

parakeet-tdt-v3-ptBR-30s-onnx es la exportación del checkpoint NeMo parakeet-tdt-v3-ptBR-30s a dos formatos de inferencia: ONNX en el layout de onnx-asr y OpenVINO IR optimizado para Intel NPU. Lo publica el usuario alexandreacff como artefacto derivado del modelo base, con el objetivo de facilitar el despliegue en hardware Intel (Core Ultra con NPU), GPU o CPU sin depender del stack completo de NeMo.

El modelo realiza reconocimiento automático del habla (ASR) en portugués de Brasil, con una arquitectura FastConformer con decodificación TDT (Token-and-Duration Transducer). El encoder procesa mel-spectrogramas de 128 bandas y el decoder joint emite tokens junto con duraciones discretas [0,1,2,3,4], lo que permite decodificación greedy eficiente sin modelo de lenguaje externo.

Es relevante para quienes necesitan transcripción en portugués con latencia baja en dispositivos de borde: en la variante OpenVINO el encoder corre en la NPU con entrada fija de 30 segundos, mientras que el preprocesado mel y el decoder se ejecutan en CPU. El repo ocupa 3,9 GB e incluye pesos ONNX y OpenVINO IR en FP16 y FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer + TDT (Token-and-Duration Transducer), familia NeMo Conformer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | audio de 30 s por segmento (entrada fija [1, 128, 3001] en OpenVINO; encoder ONNX con shape dinámico) |
| Tipos de cuantizacion | FP16 (encoder OpenVINO), FP32 (decoder_joint OpenVINO); ONNX sin cuantización declarada |
| Idiomas soportados | portugués (pt, variante pt-BR) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder-model.onnx + .data, decoder_joint-model.onnx, nemo128.onnx), OpenVINO IR (.xml/.bin), vocab.txt, config.json |

## Arquitectura y entrenamiento

La arquitectura subyacente es un FastConformer (variante de Conformer con downsampling en el encoder) acoplado a un decoder TDT. El preprocesador genera características mel de 128 bandas (nemo128.onnx) a partir de audio a 16 kHz. El encoder transforma esas características en representaciones de mayor nivel y el decoder joint combina la predicción network con la salida del encoder para emitir tokens y duraciones TDT de forma greedy. En la exportación OpenVINO, el encoder se fija a una entrada estática [1, 128, 3001] (30 s con padding) porque la NPU de Intel exige shapes estáticos; el decoder_joint se exporta en FP32 y el encoder en FP16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni detalles del proceso de fine-tuning del checkpoint original. El modelo base es alexandreacff/parakeet-tdt-v3-ptBR-30s, del que esta publicación es una conversión de formato. La innovación técnica destacable es la exportación dual: ONNX portable para onnxruntime en cualquier hardware y OpenVINO IR para aceleración en NPU Intel Core Ultra.

## Capacidades

- Reconocimiento automático del habla en portugués de Brasil sobre audio de 16 kHz.
- Decodificación TDT greedy con duraciones discretas [0,1,2,3,4], sin modelo de lenguaje externo.
- Inferencia en onnxruntime con encoder de shape dinámico (formato onnx-asr).
- Inferencia acelerada en Intel NPU, GPU o CPU mediante OpenVINO IR.
- Integración con la librería onnx-asr mediante `onnx_asr.load_model("nemo-conformer-tdt", ...)`.
- Preprocesado mel de 128 bandas incluido como modelo ONNX separado (nemo128.onnx).
- No soporta tool calling, agentes, visión, audio generation ni razonamiento multi-step: es un modelo ASR puro.

## Casos de uso

- Transcripción de reuniones y notas de voz en portugués: el modelo procesa segmentos de hasta 30 s con decodificación greedy, adecuado para pipelines que segmentan audio por VAD y concatenan resultados.
- Subtitulado automático de vídeo en portugués de Brasil: con RTFx 32,9 en NPU, un vídeo de una hora se transcribe en pocos minutos en un portátil Core Ultra.
- Asistentes de voz en el borde: el pipeline wav 16 kHz -> mel (CPU) -> encoder (NPU) -> decoder TDT (CPU) permite STT local con 238 ms de latencia mediana y solo 25 % de uso de CPU del sistema, sin enviar audio a la nube.
- Atención al cliente con transcripción de llamadas: el modelo convierte grabaciones en texto para análisis posterior, con WER normalizado del 6,63 % en FLEURS y CORAA v1.1.
- Generación de actas y búsqueda sobre archivos de audio: al ser ONNX portable, se puede desplegar en servidores sin GPU dedicada usando onnxruntime.
- Investigación en ASR para portugués: sirve como baseline reproducible en formato ONNX para comparar técnicas de decodificación o cuantización.
- Integración en plugins de agentes, como el plugin de STT del Hermes Agent (hermes-parakeet-stt), que usa esta exportación como implementación de referencia.

## Benchmarks y rendimiento

Datos publicados en la model card (Core Ultra 7 258V; 50 audios FLEURS + CORAA v1.1 test, 418 s totales):

| Metrica | Valor |
|---|---|
| Latencia mediana extremo a extremo (NPU) | 238 ms |
| RTFx (NPU) | 32,9 |
| WER normalizado | 6,63 % (igual que OpenVINO en CPU) |
| Uso de CPU del sistema | 25 % |

No se han publicado resultados de MMLU, HumanEval ni GSM8K porque el modelo no es de texto: es un sistema ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 3,9 GB, por lo que en FP16 el conjunto encoder + decoder cabe holgadamente en GPUs de 4-8 GB.
- GPU recomendadas: cualquier GPU compatible con onnxruntime (CUDA o DirectML); para OpenVINO, iGPU Intel o GPU Arc.
- NPU: Intel Core Ultra (probado en Core Ultra 7 258V) con OpenVINO IR de entrada fija de 30 s.
- Consumer GPU: sí, cabe en GPUs de gama media y en portátiles con iGPU; el encoder OpenVINO FP16 está pensado para NPU/iGPU.
- Opciones de despliegue: onnxruntime con onnx-asr, OpenVINO Runtime, y cualquier framework que cargue ONNX (no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a ASR).
- Latencia y throughput: 238 ms de latencia mediana y RTFx 32,9 en NPU con Core Ultra 7 258V.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| parakeet-tdt-v3-ptBR-30s-onnx (este) | no disponible | 30 s por segmento | pt-BR | CC-BY-4.0 | ONNX, OpenVINO IR |
| parakeet-tdt-v3-ptBR-30s (base NeMo) | no disponible | 30 s | pt-BR | CC-BY-4.0 | NeMo .nemo |
| Whisper large-v3 | 1,55 mil millones | 30 s | multilingüe | MIT | safetensors, GGUF, ONNX |
| Whisper small | 244 millones | 30 s | multilingüe | MIT | safetensors, GGUF, ONNX |

La comparación con Whisper es orientativa: este modelo está especializado en portugués y no cubre otros idiomas, mientras que Whisper es multilingüe. No se dispone de datos de benchmarks comparativos directos entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta portugués (pt-BR); no es multilingüe.
- El audio superior a 30 s debe segmentarse por quien llama; en OpenVINO la entrada es fija de 30 s con padding.
- La NPU Intel exige shapes estáticos, lo que limita el uso de entradas de duración variable en esa ruta.
- Riesgo de alucinación y errores en audio con ruido, acentos no brasileños o vocabulario técnico; el WER del 6,63 % corresponde a un conjunto de test concreto (FLEURS + CORAA v1.1) y no garantiza el mismo rendimiento en dominios distintos.
- Licencia CC-BY-4.0: permite uso comercial con atribución; hay que citar al autor y el modelo base.
- No se han publicado detalles sobre sesgos del checkpoint original ni sobre la composición del dataset de entrenamiento.
- El decoder TDT en OpenVINO se exporta en FP32, lo que puede limitar la aceleración en NPU frente al encoder.
- El repo tiene 100 descargas y 0 likes en el momento de la consulta: validación comunitaria escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexandreacff/parakeet-tdt-v3-ptBR-30s-onnx
- Modelo base: https://huggingface.co/alexandreacff/parakeet-tdt-v3-ptBR-30s
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Implementación de referencia (plugin STT Hermes Agent): https://github.com/alexandreacff/hermes-parakeet-stt
