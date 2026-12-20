# ilucas1b/whisper-large-v3-timestamped

## Resumen
`ilucas1b/whisper-large-v3-timestamped` es una exportación a ONNX de `openai/whisper-large-v3`, el modelo de reconocimiento automático del habla (ASR) de OpenAI, adaptada para ejecutarse con Transformers.js en el navegador. El modelo mantiene el encoder y el decoder de Whisper large-v3, pero modifica el decoder para que emita sus cross-attentions, lo que habilita la generación de marcas de tiempo a nivel de palabra (`return_timestamps: "word"`). Está pensado para Clarity Web, una herramienta de transcripción de historia oral que funciona íntegramente en el cliente.

La relevancia del modelo radica en que permite realizar transcripción ASR de alta calidad con timestamps por palabra sin enviar audio a un servidor, gracias a los formatos cuantizados incluidos (4 bits y 8 bits) y al soporte de WebGPU y WASM. El repositorio ocupa 3,9 GB e incluye variantes fp16 y cuantizadas del encoder y del decoder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | no disponible (hereda los de Whisper large-v3) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos propia de Whisper) |
| Tipos de cuantizacion | fp16 (encoder), q4 MatMulNBits block 32 (decoder), 8-bit quantized (decoder) |
| Idiomas soportados | no disponible en la ficha (Whisper large-v3 soporta multitud de idiomas) |
| Licencia | MIT |
| Formato de pesos | ONNX (`encoder_model_fp16.onnx`, `encoder_model_quantized.onnx`, `decoder_model_merged_q4.onnx`, `decoder_model_merged_quantized.onnx`) |

## Arquitectura y entrenamiento
El modelo es una copia de `openai/whisper-large-v3` exportada a ONNX para Transformers.js. La arquitectura es la de Whisper: un encoder que procesa el espectrograma de audio y un decoder autoregresivo que genera tokens de texto. La modificación clave respecto a `onnx-community/whisper-large-v3-ONNX` es que el decoder devuelve sus cross-attentions, lo que permite calcular timestamps por palabra mediante el mismo método que usan los modelos `*_timestamped`; las cabezas de alineación de large-v3 están en `generation_config.json`.

El proceso de exportación se realizó con `tools/model-export` del repositorio de Clarity Web. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF/DPO, ya que el modelo hereda el entrenamiento de Whisper large-v3 y la ficha no lo detalla.

## Capacidades
- Reconocimiento automático del habla (ASR) con transcripción de audio.
- Generación de timestamps a nivel de palabra mediante `return_timestamps: "word"`.
- Ejecución en navegador con Transformers.js, tanto en WebGPU (encoder fp16 + decoder q4) como en WASM/CPU (encoder y decoder quantized de 8 bits).
- Compatibilidad con el pipeline `automatic-speech-recognition` de Transformers.js.
- Capacidades multilingües heredadas de Whisper large-v3 (la ficha no enumera idiomas concretos).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso
- Transcripción de historia oral en el navegador: Clarity Web usa el modelo para transcribir entrevistas grabadas sin subir el audio a un servidor, con timestamps por palabra para navegar y citar fragmentos.
- Subtitulado automático de vídeo: los timestamps por palabra permiten generar subtítulos sincronizados (SRT/VTT) directamente en el cliente.
- Búsqueda y análisis de entrevistas: los timestamps por palabra facilitan indexar y buscar términos dentro de grabaciones largas.
- Aplicaciones de accesibilidad: transcripción en tiempo real o diferida de audio para personas con discapacidad auditiva, ejecutándose localmente en el dispositivo.
- Herramientas de periodismo y documentación: transcripción de entrevistas y ruedas de prensa con marcas temporales precisas para verificación.
- Prototipado de aplicaciones ASR sin backend: al ser ONNX y compatible con Transformers.js, permite integrar ASR en aplicaciones web estáticas sin infraestructura de servidor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 3,9 GB y las variantes cuantizadas reducen el consumo (decoder q4 y 8-bit).
- GPU recomendadas: no disponible; el modelo está orientado a WebGPU en el navegador y a WASM/CPU.
- Cabe en GPU consumer: sí, mediante las variantes cuantizadas (q4 para WebGPU y 8-bit para WASM/CPU), aunque no se especifican requisitos mínimos.
- Opciones de despliegue: Transformers.js (WebGPU y WASM/CPU); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Timestamps por palabra | Licencia | Formato |
|---|---|---|---|---|---|
| `ilucas1b/whisper-large-v3-timestamped` | no disponible (hereda large-v3) | no disponible | Sí (cross-attentions) | MIT | ONNX |
| `onnx-community/whisper-large-v3-ONNX` | no disponible | no disponible | No documentado | MIT (heredada) | ONNX |
| `openai/whisper-large-v3` | no disponible | no disponible | No documentado | MIT | PyTorch/safetensors |

## Limitaciones y advertencias
- El modelo es una exportación de Whisper large-v3; hereda sus sesgos y su riesgo de alucinación en audio ruidoso o silencioso.
- La ficha no detalla idiomas soportados ni limitaciones de contexto; la ventana de audio de Whisper es de 30 segundos por segmento.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones de la licencia de Whisper large-v3 y de los archivos exportados.
- El repositorio tiene muy pocas descargas (6) y 0 likes, por lo que su adopción y mantenimiento son limitados.
- El uso está orientado a Transformers.js; no se documenta soporte para otros runtimes.
- La cuantización q4 del decoder puede degradar la precisión de la transcripción frente a fp16.

## Enlaces
- Hugging Face: https://huggingface.co/ilucas1b/whisper-large-v3-timestamped
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Transformers.js: https://github.com/huggingface/transformers.js
- Referencia ONNX: https://huggingface.co/onnx-community/whisper-large-v3-ONNX
