# byros21/killkan-asr-onnx

## Resumen

Killkan-ASR ONNX es la conversión a formato ONNX del modelo `ctaguchi/killkan_asr`, un wav2vec2-large-xlsr-53 ajustado para reconocimiento automático del habla (ASR) en kichwa (variantes qvi y qug), una lengua indígena de la familia quechua hablada en Ecuador. Lo publica el usuario byros21 y está empaquetado específicamente para transformers.js, lo que permite ejecutar la transcripción íntegramente en el navegador mediante WASM o WebGPU, sin servidor ni backend Python.

El modelo resuelve un caso de uso poco cubierto por los sistemas ASR comerciales: la transcripción de audio en una lengua de bajos recursos. Al derivar de wav2vec2-large-xlsr-53, aprovecha el preentrenamiento multilingüe de XLSR-53 y lo especializa con el corpus Killkan, un conjunto de datos ASR en kichwa. La conversión ofrece dos variantes cuantizadas (int8 dinámico de ~317 MB y fp16 de ~632 MB), lo que facilita el despliegue en entornos con recursos limitados.

Su relevancia actual radica en la combinación de un modelo de nicho lingüístico con un formato de despliegue web (transformers.js v4), que abre la puerta a aplicaciones de preservación lingüística y accesibilidad ejecutables directamente en el cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-large-xlsr-53 (transformer encoder, CTC) |
| Parametros totales | no disponible (arquitectura large de wav2vec2; cifra exacta no indicada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | segmentos de audio < 15 s (se recomienda trocear en ventanas de ~14 s) |
| Tipos de cuantizacion | int8 dinamico (q8, QUInt8), fp16 |
| Idiomas soportados | kichwa: qvi (variante Quichua), qug (variante Napo/Quichua) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (opset 17; `model_quantized.onnx`, `model_fp16.onnx`) |

## Arquitectura y entrenamiento

El modelo se basa en wav2vec2-large-xlsr-53, un encoder transformer preentrenado de forma auto-supervisada sobre audio multilingüe (XLSR-53), y posteriormente ajustado para ASR mediante CTC sobre el corpus Killkan de kichwa. La entrada es `input_values` (forma de onda float32 a 16 kHz, mono) y la salida son logits de forma `[B, T, 71]`, lo que indica un vocabulario CTC de 71 tokens.

La conversión a ONNX se realizó con `torch.onnx.export` (opset 17) con ejes dinámicos de batch y secuencia. La cuantización int8 se aplicó con `onnxruntime.quantization.quantize_dynamic` (pesos QUInt8) y la variante fp16 con `onnxruntime.transformers.float16.convert_float_to_float16` manteniendo entradas/salidas en float32. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en kichwa (qvi, qug).
- Ejecución en navegador mediante transformers.js v4, con backend WASM (q8) o WebGPU (fp16).
- Tokenizer CTC incluido (`tokenizer.json` generado desde `vocab.json`) listo para transformers.js.
- Procesamiento offline en el cliente: no requiere envío de audio a servidores externos.
- No se indica soporte de tool calling, agentes, visión, audio de entrada distinto al ASR ni modo de razonamiento.

## Casos de uso

- Preservación lingüística digital: transcripción de grabaciones de hablantes de kichwa directamente en el navegador para crear corpus escritos, aprovechando la ejecución WASM sin infraestructura de servidor.
- Aplicaciones web de accesibilidad: subtitulado en tiempo casi real de audio en kichwa en páginas web, usando transformers.js con WebGPU para latencia baja en el cliente.
- Educación bilingüe: herramienta en el aula que convierte dictados o lecturas en kichwa a texto para apoyo a docentes y estudiantes.
- Archivado de patrimonio oral: proceso por lotes de entrevistas y grabaciones etnográficas en ventanas de ~14 s para digitalizar y buscar contenido.
- Investigación lingüística: generación de transcripciones preliminares que luego se revisan manualmente en estudios de variantes qvi y qug.
- Kioscos o aplicaciones sin conexión: despliegue en dispositivos con recursos limitados usando la variante int8 (~317 MB) en CPU/WASM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~317 MB para la variante int8 (q8) y ~632 MB para fp16, según tamaños indicados en la model card.
- GPU recomendadas: no se indican modelos concretos; la variante fp16 está pensada para WebGPU.
- Cabe en GPU de consumo: sí, ambas variantes son ligeras; q8 pensada para CPU/WASM y fp16 para WebGPU en GPU integradas o dedicadas.
- Opciones de despliegue: transformers.js v4 (WASM, WebGPU) en navegador o Node.js; ONNX Runtime para otros entornos. No se indican vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR ONNX de este tipo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| byros21/killkan-asr-onnx | no disponible (wav2vec2 large) | segmentos < 15 s | qvi, qug | CC-BY-4.0 | ONNX (q8, fp16) |
| ctaguchi/killkan_asr | no disponible (wav2vec2 large) | segmentos < 15 s | qvi, qug | CC-BY-4.0 | PyTorch |
| wav2vec2-large-xlsr-53 (base) | ~317 M (large) | segmentos cortos | multilingue (53 idiomas) | Apache-2.0 / CC-BY-4.0 según variante | PyTorch |

El modelo comparado más directo es `ctaguchi/killkan_asr`, del que esta conversión deriva: misma arquitectura, mismo dataset y misma licencia, pero en formato ONNX optimizado para transformers.js. No se dispone de información sobre otros modelos ASR específicos de kichwa.

## Limitaciones y advertencias

- Riesgo de alucinación y errores de transcripción propios de un modelo ASR de bajos recursos entrenado con un corpus limitado; se recomienda revisión humana en usos críticos.
- Limitación de longitud: el modelo se entrenó con segmentos < 15 s; el audio más largo debe trocearse en ventanas de ~14 s, lo que puede introducir cortes en palabras.
- Idiomas restringidos a las variantes qvi y qug del kichwa; no está validado para español ni otras lenguas.
- Sesgos: no se documentan sesgos específicos, pero el rendimiento dependerá de la variante dialectal, el género de los hablantes y la calidad del audio del corpus Killkan.
- Restricción de licencia: CC-BY-4.0 exige atribución; verificar el cumplimiento (atribución a ctaguchi/Killkan y a byros21) antes de uso comercial o redistribución.
- La conversión ONNX no incluye métricas de evaluación propias; no hay evidencia de que la cuantización int8 preserve exactamente la precisión del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/byros21/killkan-asr-onnx
- Modelo base: https://huggingface.co/ctaguchi/killkan_asr
- Dataset Killkan: https://huggingface.co/datasets/ctaguchi/killkan
- Demo: https://huggingface.co/spaces/byros21/killkan-asr-demo
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
