# dyfo/malaysian-whisper-small-onnx

## Resumen

`dyfo/malaysian-whisper-small-onnx` es una exportación a ONNX del modelo de reconocimiento automático del habla `mesolitica/malaysian-whisper-small-v3`, desarrollado originalmente por Mesolitica. La versión publicada por el usuario dyfo no entrena ni ajusta el modelo: únicamente cambia el formato de pesos y la precisión numérica para que pueda ejecutarse íntegramente en el navegador mediante Transformers.js, sin necesidad de servidor.

El modelo está orientado a la transcripción de audio en malayo (bahasa Melayu) y, de forma secundaria, en inglés. Su relevancia radica en que habilita ASR local en el cliente: la web Talk (talk.space.fast) lo utiliza para convertir el audio de vídeos o ficheros en texto dentro del navegador, lo que evita enviar grabaciones a infraestructura externa y reduce costes de inferencia.

Al estar basado en la arquitectura Whisper Small, el modelo ronda los 244 millones de parámetros en su versión original y ofrece una ventana de contexto de audio de 30 segundos por segmento, con soporte de marcas de tiempo. El repositorio ocupa 0,7 GB e incluye variantes en fp16, q4 y q8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) |
| Parametros totales | No disponible en la informacion proporcionada (Whisper Small estandar: ~244 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (Whisper: ventanas de audio de 30 s) |
| Tipos de cuantizacion | fp16 (encoder), q4 (decoder merged, pesos MatMul 4 bits), q8 (encoder y decoder para dispositivos sin WebGPU) |
| Idiomas soportados | ms (malayo), en (ingles) |
| Licencia | other (mesolitica-malaysian-whisper-small-v3) |
| Formato de pesos | ONNX (encoder_model_fp16.onnx, decoder_model_merged_q4.onnx, encoder_model_quantized.onnx, decoder_model_merged_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper Small, un transformer encoder-decoder diseñado para reconocimiento automático del habla y traducción de voz. El encoder procesa espectrogramas de audio en ventanas de 30 segundos y el decoder genera tokens de texto de forma autorregresiva, con soporte de marcas de tiempo. La exportación a ONNX se realizó con Optimum, generando un encoder independiente y un decoder fusionado con past key values para acelerar la decodificación incremental.

No se realizó entrenamiento ni ajuste fino en esta versión: el autor indica explícitamente que solo se modificaron el formato y la precisión numérica. El encoder se almacena en fp16 y el decoder fusionado en q4 (pesos MatMul de 4 bits), con variantes q8 para dispositivos sin WebGPU. Los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada y deben consultarse en la model card de `mesolitica/malaysian-whisper-small-v3`.

## Capacidades

- Reconocimiento automático del habla en malayo (ms) e inglés (en).
- Transcripción con marcas de tiempo (`return_timestamps: true`).
- Selección explícita de idioma y tarea (`language: "malay"`, `task: "transcribe"`).
- Ejecución en navegador mediante Transformers.js, con backend WebGPU (fp16 + q4) o WASM (q8).
- Inferencia local en el cliente, sin envío de audio a servidores externos.
- Procesamiento de audio de vídeo o ficheros de audio en aplicaciones web.
- No se ha documentado soporte de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de vídeos en el navegador: la web Talk convierte el audio de un vídeo o fichero subido en texto sin salir del cliente, usando WebGPU con encoder fp16 y decoder q4 para mantener la latencia baja y evitar subir grabaciones a un servidor.
- Subtitulado automático de contenido en malayo: el soporte de `return_timestamps` permite generar subtítulos sincronizados para vídeos en bahasa Melayu directamente en una aplicación web.
- Herramientas de accesibilidad para usuarios malayohablantes: transcripción en tiempo casi real de audio grabado en el navegador, útil para personas con discapacidad auditiva o para convertir notas de voz en texto.
- Aplicaciones de privacidad reforzada: al ejecutarse en el cliente, el audio no abandona el dispositivo, lo que encaja en escenarios sanitarios, legales o corporativos con requisitos de confidencialidad.
- Procesamiento por lotes en el edge: integración en extensiones de navegador o PWA que transcriben grabaciones cortas (hasta 30 s por segmento) sin infraestructura de backend.
- Prototipado rápido de ASR en malayo: desarrolladores que necesitan evaluar la calidad de Whisper Small en malayo pueden cargar el modelo con `@huggingface/transformers` en pocas líneas y sin GPU dedicada, usando la variante q8 sobre WASM.
- Educación y aprendizaje de idiomas: transcripción de ejercicios orales en malayo para dar retroalimentación textual automática dentro de una plataforma web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,7 GB y las variantes cuantizadas (q4/q8) reducen el peso en memoria respecto al modelo original en fp32.
- GPU recomendadas: cualquier GPU con soporte WebGPU para la ruta fp16 + q4; no se especifican modelos concretos (A100, H100, RTX 4090) en la información proporcionada.
- Compatibilidad con GPU de consumo: sí, siempre que el navegador exponga WebGPU; en caso contrario, la variante q8 sobre WASM permite ejecución en CPU.
- Opciones de despliegue: Transformers.js en navegador (WebGPU o WASM); al ser un export ONNX, también puede ejecutarse con runtimes ONNX (ONNX Runtime, etc.), aunque no se documenta en la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dyfo/malaysian-whisper-small-onnx | No disponible (~244 M, Whisper Small) | Ventanas de 30 s (Whisper) | ms, en | other (mesolitica-malaysian-whisper-small-v3) | Hugging Face, ONNX para navegador |
| mesolitica/malaysian-whisper-small-v3 | No disponible (~244 M, Whisper Small) | Ventanas de 30 s (Whisper) | ms, en | mesolitica-malaysian-whisper-small-v3 | Hugging Face, pesos originales |
| openai/whisper-small | ~244 M | Ventanas de 30 s | Multilingue (incluye ms) | MIT (modelo original) | Hugging Face |

La comparativa se limita a los datos disponibles; no se han publicado métricas de rendimiento comparativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Whisper Small, hereda los sesgos del modelo base y de los datos de ajuste de Mesolitica.
- Riesgo de alucinación: Whisper puede generar texto plausible en segmentos de silencio o ruido; no se documenta mitigación específica en esta exportación.
- Limitaciones de contexto o idioma: soporte limitado a malayo e inglés; el rendimiento en otros idiomas no está garantizado. La ventana de audio es de 30 segundos por segmento, por lo que audios largos requieren segmentación.
- Restricciones de licencia: la licencia es "other" con nombre `mesolitica-malaysian-whisper-small-v3`; es necesario revisar los términos del modelo base antes de uso comercial.
- Caveats para producción: esta versión no ha sido entrenada ni ajustada, solo convertida a ONNX y cuantizada; la cuantización q4 del decoder puede degradar ligeramente la precisión respecto al modelo original. La ruta WebGPU depende del soporte del navegador y del dispositivo, y la ruta WASM q8 es más lenta.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/dyfo/malaysian-whisper-small-onnx
- Modelo base: https://huggingface.co/mesolitica/malaysian-whisper-small-v3
- Aplicación que lo utiliza: https://talk.space.fast
- Librería Transformers.js: https://www.npmjs.com/package/@huggingface/transformers
