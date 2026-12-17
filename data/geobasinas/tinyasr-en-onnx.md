# geobasinas/tinyasr-en-onnx

## Resumen

tinyasr-en-onnx es una conversión a ONNX del checkpoint oficial TinyASR (en-es-it-pt) de Telegram, un modelo de reconocimiento automático del habla (ASR) de tipo RNN-T ("Plain RNN-T"), publicado por el usuario geobasinas. El modelo está orientado a la transcripción de voz en inglés, aunque el checkpoint original declara soporte para inglés, español, italiano y portugués. Su tamaño de repositorio es de 0,3 GB y la licencia es GPL-3.0.

La relevancia de esta ficha radica en que se trata de un artefacto de despliegue: en lugar de distribuir pesos entrenados, ofrece tres grafos ONNX (`encoder.onnx`, `predictor.onnx` y `joiner.onnx`) más un `tokens.json`, lo que permite ejecutar la inferencia en entornos sin PyTorch y en hardware diverso. No obstante, la información pública disponible es muy escasa: no se detallan parámetros, longitud de contexto, datos de entrenamiento ni benchmarks, por lo que muchos apartados de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T ("Plain RNN-T"), transformada a tres grafos ONNX (encoder, predictor, joiner) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los grafos ONNX se derivan de pesos float32) |
| Idiomas soportados | inglés (la model card menciona además es/it/pt en el checkpoint original) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `predictor.onnx`, `joiner.onnx`) + `tokens.json` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura RNN-T (Recurrent Neural Network Transducer) estándar, descompuesta en tres componentes: un encoder que recibe características mel de 80 bins y produce frames; un predictor que toma los últimos tokens de contexto y devuelve el estado del decodificador; y un joiner que combina frame y estado para emitir logits de token y de duración. Todos los grafos se han convertido exclusivamente a partir de los pesos oficiales en float32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de técnicas de alineación o regularización, ni sobre innovaciones técnicas adicionales. La model card únicamente indica que la conversión debe verificarse mediante decodificación greedy contra la transcripción de referencia del repositorio de entrenamiento.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés, con entrada de características mel de 80 bins.
- Predicción conjunta de tokens y duraciones mediante el joiner, lo que permite decodificación greedy.
- Soporte declarado de inglés, español, italiano y portugués en el checkpoint original (la model card de esta conversión enfatiza inglés).
- Ejecución mediante runtime ONNX, sin dependencia de PyTorch.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento.

## Casos de uso

- Transcripción de audio en tiempo real en aplicaciones de escritorio o móviles: al estar en formato ONNX, puede integrarse en runtimes ligeros (ONNX Runtime) para dictado o subtitulado en inglés sin necesidad de GPU dedicada.
- Procesamiento por lotes de grabaciones en servidores sin PyTorch: los tres grafos permiten montar un pipeline de ASR en entornos con ONNX Runtime, reduciendo dependencias y huella de memoria.
- Subtitulado de vídeos en inglés: el modelo puede alimentar un pipeline que extraiga características mel (80 bins) y decodifique con el joiner para generar transcripciones con marcas de duración.
- Integración en aplicaciones de accesibilidad: dictado por voz para usuarios con movilidad reducida en inglés, ejecutándose localmente en el dispositivo.
- Análisis de llamadas o reuniones en inglés: transcripción previa a etapas de resumen o extracción de entidades, aprovechando la salida de duraciones del joiner.
- Prototipado e investigación en ASR: al ser una conversión verificable contra la transcripción de referencia, sirve como base para experimentos de decodificación, cuantización o comparación de runtimes ONNX.
- Despliegue en entornos con restricciones de licencia permisiva: al estar bajo GPL-3.0, encaja en proyectos que ya adopten esa licencia y requieran transparencia del código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 0,3 GB, lo que sugiere que el modelo cabe holgadamente en memoria de CPU o GPU consumer, pero no se confirma el tamaño de parámetros).
- GPU recomendadas: no disponible; al ser ONNX, es compatible con cualquier GPU soportada por ONNX Runtime (CUDA, DirectML, CoreML, etc.).
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del repositorio (0,3 GB), aunque no hay confirmación oficial.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), y potencialmente otros runtimes compatibles con ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a ASR RNN-T).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinyasr-en-onnx | no disponible | no disponible | no disponible | GPL-3.0 | Hugging Face (ONNX) |
| Whisper (OpenAI) | 39M–1.55B según variante | 30 s de audio | benchmarks públicos extensos | MIT | Hugging Face, múltiples formatos |
| wav2vec 2.0 (Meta) | 95M–317M | no aplica (frames) | benchmarks públicos | MIT/Apache | Hugging Face |
| Conformer RNN-T (varias) | variable | no disponible | variable | variable | Hugging Face |

La comparativa es limitada porque no hay datos públicos de parámetros ni de rendimiento para tinyasr-en-onnx; las alternativas citadas cuentan con documentación y benchmarks ampliamente disponibles.

## Limitaciones y advertencias

- Información muy escasa: no se publican parámetros, contexto, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- Riesgo de alucinación y errores de transcripción: como todo modelo ASR, puede producir transcripciones incorrectas, especialmente con ruido, acentos o audio de baja calidad; no se documenta ninguna mitigación.
- Limitaciones de idioma: la model card de esta conversión enfatiza inglés, aunque el checkpoint original declare es/it/pt; el soporte real de esos idiomas en esta conversión no está verificado.
- Restricciones de licencia: GPL-3.0 impone obligaciones de copyleft; su uso en productos propietarios puede requerir revisión legal.
- Verificación pendiente: el autor indica que la conversión debe verificarse mediante decodificación greedy contra la transcripción de referencia; no se aportan resultados de esa verificación.
- Sin soporte documentado de cuantización ni de optimizaciones de latencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/geobasinas/tinyasr-en-onnx
- Repositorio de entrenamiento de referencia: no disponible en la información proporcionada
- Paper o blog del modelo: no disponible en la información proporcionada
