# iii-bs/wav2vec2-faroese-onnx

## Resumen

wav2vec2 Faroese (ONNX) es una exportación en formato ONNX del modelo de reconocimiento automático del habla (ASR) `carlosdanielhernandezmena/wav2vec2-large-xlsr-53-faroese-100h`, publicada por el usuario `iii-bs`. El modelo base es un wav2vec2-large XLSR-53 afinado sobre 100 horas de audio en feroés (fo-FO), una lengua germánica insular hablada en las Islas Feroe por unas 50.000 personas. La exportación está pensada para su uso en el navegador mediante transformers.js, lo que permite transcripción de voz sin enviar audio a un servidor.

La relevancia de esta ficha es doble: por un lado, cubre una lengua con muy pocos recursos ASR disponibles; por otro, demuestra el patrón de despliegue de modelos de voz en el cliente (edge) mediante ONNX y WebAssembly/WebGPU. El repositorio pesa 1,9 GB y contiene pesos en fp32, sin cuantizar, lo que condiciona su viabilidad en dispositivos con poca memoria.

No se dispone de información sobre el número exacto de parámetros, la composición del dataset de afinado ni métricas de evaluación en la información proporcionada. La model card es mínima y se limita a indicar la tarea, el idioma y el origen del modelo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer encoder convolucional + atención, preentrenado XLSR-53) |
| Parametros totales | no disponible (el modelo base wav2vec2-large ronda los 300M, dato no confirmado en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (wav2vec2 procesa ventanas de audio; típicamente fragmentos de unos 10-30 s) |
| Tipos de cuantizacion | fp32 (único formato incluido en el repo) |
| Idiomas soportados | feroés (fo / fo-FO) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (`onnx/model.onnx` + `onnx/model.onnx_data`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2, un encoder de voz que combina una pila de capas convolucionales para extraer representaciones del audio crudo con un transformer que modela dependencias temporales. El checkpoint base es XLSR-53 (cross-lingual speech representations, 53 idiomas), sobre el que se realizó un ajuste fino supervisado con CTC para feroés. Según la model card, el ajuste se hizo sobre 100 horas de audio en feroés.

No se detalla en la información proporcionada el número de tokens de audio, la composición exacta del corpus de entrenamiento, ni si se aplicaron técnicas de aumento de datos o regularización específicas. Tampoco se indica si hubo etapas de RLHF (no aplicable habitualmente en ASR) ni decodificación especulativa. La innovación principal de esta publicación no es el entrenamiento, sino la exportación a ONNX para inferencia en el navegador con transformers.js.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) en feroés.
- Salida de transcripción en texto a partir de audio de entrada.
- Ejecución en el navegador mediante transformers.js y ONNX Runtime Web (WebAssembly y potencialmente WebGPU).
- Procesamiento local: el audio no necesita salir del dispositivo del usuario.
- No soporta tool calling ni function calling (es un modelo ASR puro).
- No soporta razonamiento multi-paso ni agentes.
- No dispone de capacidades multimodales más allá del audio de entrada.
- No se documentan capacidades de diarización, timestamps por palabra ni puntuación automática.

## Casos de uso

- Transcripción de audio en el navegador sin servidor: integrar el modelo en una aplicación web con transformers.js para dictado o subtitulado de reuniones en feroés, manteniendo el audio en el cliente por privacidad.
- Accesibilidad para hablantes de feroés: generar subtítulos en tiempo real o diferidos para vídeos y podcasts en esta lengua, donde las alternativas comerciales son escasas.
- Archivística y preservación lingüística: transcribir grabaciones de historia oral o entrevistas en feroés para digitalizar y buscar contenido en archivos sonoros.
- Herramientas educativas: aplicaciones de aprendizaje de feroés que transcriban la pronunciación del estudiante y la comparen con la referencia.
- Prototipado rápido de ASR de bajo recurso: servir como punto de partida para experimentos con otras lenguas minoritarias usando el mismo pipeline de exportación ONNX.
- Subtitulado offline en aplicaciones de escritorio o extensiones: al ser ONNX, puede ejecutarse con onnxruntime en entornos sin GPU dedicada, aunque el tamaño fp32 limita su uso a equipos con memoria suficiente.
- Investigación en ASR multilingüe: comparar el rendimiento de XLSR-53 afinado frente a modelos multilingües grandes en una lengua de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye WER, CER ni comparaciones con otros sistemas para feroés.

## Requisitos de hardware

- El repositorio ocupa 1,9 GB en fp32; la inferencia requiere cargar en memoria el modelo completo más los buffers de activación.
- VRAM/RAM estimada: en torno a 2-3 GB para el modelo en fp32, más el overhead del runtime (no confirmado en la información).
- GPU recomendadas: no es necesario GPU dedicada; el modelo está pensado para ejecución en navegador (CPU vía WebAssembly o WebGPU).
- En GPU de consumo (RTX 3060/4060 o superiores) cabría sin problemas, aunque el objetivo del formato ONNX es el despliegue en cliente.
- Opciones de despliegue: transformers.js (navegador), ONNX Runtime (Python/C++/JS), potencialmente servidores con onnxruntime.
- Latencia y throughput: no disponibles. En navegador con WebAssembly se espera una latencia mayor que en GPU; no se aportan cifras.
- Al no incluir variantes cuantizadas (int8, fp16), el consumo de memoria es mayor que el de exportaciones optimizadas.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Formato | Licencia | Contexto/entrada |
|---|---|---|---|---|---|
| iii-bs/wav2vec2-faroese-onnx | Feroés | wav2vec2-large XLSR-53 | ONNX (fp32) | CC BY-SA 4.0 | Audio, ventana no especificada |
| carlosdanielhernandezmena/wav2vec2-large-xlsr-53-faroese-100h | Feroés | wav2vec2-large XLSR-53 | PyTorch (safetensors/bin) | no disponible en la información | Audio, ventana no especificada |
| Modelos Whisper (OpenAI) | Multilingüe (incluye lenguas germánicas) | Transformer encoder-decoder | PyTorch, GGUF, ONNX | MIT | Audio de hasta 30 s por ventana |
| MMS (Meta) | Multilingüe (1000+ idiomas) | wav2vec2 / CTC | PyTorch | CC BY-NC 4.0 (según variante) | Audio |

La comparación directa con Whisper o MMS no está respaldada por métricas en la información disponible; se incluyen como alternativas de categoría, no como referencias de rendimiento.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en feroés; no es multilingüe y fallará o dará salidas degeneradas con otros idiomas.
- Alucinaciones y errores de transcripción: como todo ASR, puede producir texto plausible pero incorrecto, especialmente con ruido, acentos o audio de baja calidad.
- Sesgos: el corpus de 100 horas puede no representar toda la variación dialectal del feroés; el rendimiento podría degradarse con hablantes de variedades menos representadas.
- Licencia CC BY-SA 4.0: permite uso comercial, pero exige atribución y compartir las obras derivadas bajo la misma licencia; conviene revisar implicaciones en productos propietarios.
- Tamaño fp32 de 1,9 GB: poco adecuado para dispositivos móviles o conexiones lentas; no hay versión cuantizada.
- Sin datos de evaluación publicados: no se puede garantizar un WER aceptable en producción sin una validación propia.
- Dependencia del ecosistema transformers.js: la integración fuera de ese stack requiere adaptar el grafo ONNX.
- No se documentan marcas de tiempo, puntuación ni normalización de texto; habría que añadirlas en post-proceso.

## Enlaces

- Hugging Face: https://huggingface.co/iii-bs/wav2vec2-faroese-onnx
- Modelo base: https://huggingface.co/carlosdanielhernandezmena/wav2vec2-large-xlsr-53-faroese-100h
- transformers.js: https://github.com/huggingface/transformers.js
- ONNX Runtime: https://onnxruntime.ai/
