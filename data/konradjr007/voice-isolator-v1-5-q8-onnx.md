# konradjr007/voice-isolator-v1.5-q8-ONNX

## Resumen

Voice Isolator v1.5 Q8 ONNX es una exportación comunitaria a ONNX Runtime del modelo Voice Isolator v1.5 de Inworld AI, un denoiser neuronal de voz en dominio STFT con ventana de solapamiento y suma (*overlap-add*) de 2,0 segundos y frecuencia de muestreo de 48 kHz en banda completa, pensado para aislar voz en primer plano (foreground speech). El autor del repositorio es `konradjr007`, que parte del checkpoint oficial en PyTorch y del export ONNX en FP32 para aplicar cuantización de pesos de 8 bits (`MatMulNBits-8bit-block32`) y reducir el artefacto a 93 MB. La licencia del modelo base y de esta exportación es Apache 2.0.

La relevancia de esta variante es de despliegue: al ser un grafo ONNX cuantizado a 8 bits, puede ejecutarse en CPU con `onnxruntime` sin GPU y con huella de memoria baja, lo que interesa en aplicaciones de captura de audio, videollamadas, grabación o preprocesado de ASR en entornos cliente. El autor documenta que descartó la cuantización de 4 bits porque distorsionaba la fase compleja de la STFT (similitud coseno de 0,419 frente a FP32) y mantuvo 8 bits por ese motivo.

Conviene tener presente que la cuantización introduce un error medible: la similitud coseno entre la forma de onda reconstruida en Q8 y la referencia FP32 es de 0,989354 (16,64 dB de SNR). Además, el export usa un hop de 512 muestras mientras que el programa original emplea 480, y la separación de dos voces simultáneas no funciona ni en esta variante ni en el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal sobre dominio STFT (denoiser feed-forward; arquitectura interna del modelo base no detallada) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de procesado de 2,0 s con solapamiento y suma (*overlap-add*), equivalencia de 8 s en la variante rten |
| Tipos de cuantizacion | Q8 (`MatMulNBits-8bit-block32`) en `onnx/model_q8.onnx`; 7 bits en `rten/isolator.onnx`; el export de referencia se distribuye en FP32 |
| Idiomas soportados | No disponible (modelo de audio; el README no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_q8.onnx`, `rten/isolator.onnx`) mas `stft_config.json` |

Especificaciones adicionales del export:

| Parametro | Valor |
|---|---|
| Modalidad | Audio a audio (STFT real/imaginaria a STFT real/imaginaria) |
| Frecuencia de muestreo | 48 kHz |
| Forma de entrada | Tensor `spec_ri` `[1, 1025, 201, 2]`, float32 |
| Forma de salida | Tensor `clean_spec_ri` `[1, 1025, 201, 2]`, float32 |
| Hop empleado en el export | 512 muestras (el original usa 480) |
| Tamano en disco | 93 MB (`onnx/model_q8.onnx`); 75,5 MB (`rten/isolator.onnx`); repositorio 0,2 GB |
| Modelo base | `inworld/voice-isolator-v1.5` |
| Libreria | onnx |
| Pipeline | audio-to-audio |

## Arquitectura y entrenamiento

El modelo trabaja en el dominio de la transformada de Fourier de tiempo corto: recibe las partes real e imaginaria del espectro de un fragmento de 2,0 segundos a 48 kHz (1025 bins de frecuencia por 201 frames) y devuelve el espectro limpio con la misma forma, que se vuelve a convertir en audio mediante `torch.istft`. La reconstrucción se hace con ventana Hann y parámetros STFT documentados en `stft_config.json`. El repo no detalla el número de capas, dimensiones internas ni si el diseño del modelo base es convolucional temporal, recurrente o basado en atención; esos datos no están disponibles en la información proporcionada.

En cuanto al entrenamiento del modelo base de Inworld AI, no se han publicado en esta ficha el número de tokens o horas de audio, la composición del dataset ni la existencia de fases de RLHF o DPO; todo ello figura como no disponible. Lo que sí documenta el autor de esta exportación es el proceso de cuantización y su verificación: la cuantización de 4 bits degradaba la fase compleja de la STFT (similitud coseno de 0,419 frente a FP32), por lo que se optó por 8 bits con bloques de 32 (`MatMulNBits-8bit-block32`). El export Q8 se validó en `onnxruntime` sobre CPU frente a la referencia FP32 en audio sintético con ruido, obteniendo similitud coseno de 0,989354 en la forma de onda reconstruida, 16,64 dB de SNR y ausencia de NaN o Inf. La variante para el runtime Rust `rten` va en 7 bits y reparte el grafo: las multiplicaciones grandes viven en el ONNX y las recurrencias, ventanas y espectro en `isolate.rs`.

## Capacidades

- Eliminación de ruido y aislamiento de voz en primer plano (*foreground speech policy*) sobre audio a 48 kHz en banda completa.
- Supresión de ruido de fondo y procesado de mejora de habla en general, incluida la salida a formato de dominio STFT que puede conectarse a un `istft` posterior.
- Procesado de audio en streaming por ventanas: el esquema de solapamiento y suma con ventana de 2,0 s permite concatenar fragmentos con continuidad.
- Exportación a ONNX Runtime con proveedor CPU, adecuada para ejecución sin GPU.
- No separa dos voces simultáneas: el propio autor indica que dos hablantes a la vez no se separan ni con esta variante ni con el modelo original.
- No hay información sobre tool calling, function calling, capacidad multimodal o razonamiento; no aplica a este tipo de modelo.
- No se declaran capacidades multilingües ni de texto: es un modelo de audio, no de lenguajes.

## Casos de uso

- Preprocesado de ASR en tiempo real o casi real: aplicar el denoiser sobre el audio de micrófono antes de enviarlo a un motor de reconocimiento de voz reduce el ruido que degrada WER; el formato STFT de entrada/salida encaja con un pipeline que ya trabaja en frecuencia.
- Grabación y edición de podcast: limpiar tomas de estudio con ruido de fondo constante (aires acondicionados, zumbidos) y exportar el audio limpio; el modelo está orientado a voz en primer plano y 48 kHz, idóneo para contenido publicado.
- Videollamadas y conferencia web: ejecutar el denoiser en CPU con `onnxruntime` en el cliente, sin requerir GPU, para entregar voz más clara en entornos domésticos con ruido doméstico.
- Captura de voz en dispositivos embebidos o PCs modestos: el binario Q8 de 93 MB y la alternativa `rten/isolator.onnx` de 75,5 MB con memoria por debajo de 400 MB permiten integrarlo en aplicaciones de escritorio y herramientas en Rust.
- Limpieza de audio para datasets de entrenamiento: procesar horas de audio ruidoso antes de anotar o etiquetar, reduciendo el ruido de fondo que confunde a modelos posteriores.
- Pipelines de voz en agentes y asistentes: preprocesar el micrófono de un asistente local antes de pasar el audio a un modelo de reconocimiento, integrándolo en un backend sin GPU.
- Producción musical y locución amateur: limpiar demos de voz antes de mezclar o masterizar, aunque conviene validar en grabaciones reales ya que el autor no midió audio real de teléfono.

## Benchmarks y rendimiento

El repositorio no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares, no aplicables a un modelo de audio). Los únicos datos disponibles son mediciones de fidelidad de la cuantización y de velocidad del autor.

| Metrica | Resultado |
|---|---|
| Similitud coseno Q8 vs FP32 (forma de onda reconstruida) | 0,989354 |
| SNR de reconstrucción Q8 frente a FP32 | 16,64 dB |
| Similitud coseno con cuantización 4 bits (descartada) | 0,419 |
| Mejora de SNR en habla sintética con ruido (variante rten 7 bits) | 29 a 42 dB con una voz; 18,9 dB en el peor clip (dos voces con ruido fuerte) |
| Velocidad relativa al tiempo real (Ryzen 7 8845HS, 3 hilos) | 0,54 a 0,83 del tiempo real a 16 kHz; 0,8 a 1,1 a 48 kHz |
| Separación de dos voces simultáneas | No conseguida (ni el modelo original) |
| Grabaciones reales y teléfonos | No medidas |

No se han publicado resultados de benchmarks de calidad perceptual (PESQ, STOI, DNSMOS) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica si se ejecuta con `onnxruntime` en CPU; el grafo de 93 MB en Q8 permite inferencia en CPU sin GPU dedicada. El rango de memoria de la variante `rten` se documenta por debajo de 400 MB.
- GPU recomendadas: no hay requisitos declarados; cualquier GPU con soporte de ONNX Runtime (CUDA, DirectML, ROCm) podría ejecutar el grafo, pero el autor solo verificó con `CPUExecutionProvider`.
- Cabe en consumer GPU: sí, el artefacto de 93 MB queda muy por debajo de las capacidades de cualquier GPU de consumo; no obstante, no se han publicado mediciones en GPU.
- Opciones de despliegue: ONNX Runtime (verificado en CPU), runtime Rust `rten` 0.28 con el fichero `rten/isolator.onnx`, y cualquier runtime compatible con ONNX. No hay soporte documentado de llama.cpp, Ollama, vLLM ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: 0,54 a 0,83 veces el tiempo real a 16 kHz y 0,8 a 1,1 a 48 kHz sobre un Ryzen 7 8845HS con 3 hilos en la variante rten; no hay datos de latencia para el Q8 en ONNX con ventana de 2,0 s.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la información proporcionada. La referencia directa es el modelo original del que deriva esta exportación:

| Modelo | Parametros | Contexto / ventana | Formato y tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| konradjr007/voice-isolator-v1.5-q8-ONNX | No disponible | Ventana 2,0 s a 48 kHz | ONNX Q8, 93 MB | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| inworld/voice-isolator-v1.5 (FP32) | No disponible | Ventana 2,0 s a 48 kHz | Checkpoint PyTorch / ONNX FP32 | Apache 2.0 | Hugging Face (modelo oficial) |
| rten/isolator.onnx (variante 7 bits del mismo repo) | No disponible | 8 s, ventana compartida 2 s, hop 480 | ONNX 7 bits, 75,5 MB | Apache 2.0 | Incluido en el mismo repositorio |

## Limitaciones y advertencias

- No separa dos voces simultáneas: si hay dos hablantes superpuestos, el aislamiento falla, según el propio autor.
- El export Q8 no es idéntico al FP32: la similitud coseno es de 0,989354 y el SNR de reconstrucción 16,64 dB, además de que el hop elegido es 512 frente a 480 en el original, lo que puede introducir diferencias de temporización.
- No es un lanzamiento oficial de Inworld AI: es una cuantización comunitaria del modelo base, por lo que no cuenta con soporte del creador original.
- No se han medido grabaciones reales ni audio de teléfono: las métricas de velocidad y calidad proceden de habla sintética con ruido añadido.
- No hay datos sobre sesgos, composición del dataset de entrenamiento ni cobertura de acentos o idiomas; al no ser un modelo de texto, la noción de idioma soportado no está documentada.
- Riesgo de artefactos de audio típicos de denoisers neuronales: supresión agresiva de voz débil o de sonidos consonánticos en condiciones de ruido no vistas en entrenamiento; no se publican evaluaciones perceptuales.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de licencia; deben conservarse los avisos de copyright del modelo original de Inworld AI.
- El fichero `rten/isolator.onnx` no funciona por sí solo: requiere el código de `isolate.rs` del repositorio del autor para las recurrencias, ventanas y espectro.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, creado el 26 de diciembre de 2026 y actualizado el 27 de diciembre de 2026, lo que conviene valorar antes de llevarlo a producción.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/konradjr007/voice-isolator-v1.5-q8-ONNX
- Modelo base oficial, Inworld AI: https://huggingface.co/inworld/voice-isolator-v1.5
- Repositorio GitHub del modelo base: https://github.com/inworld-ai/voice-isolator
- Código e integración Rust del export (rten): https://github.com/syndrixoff/our-space-app/blob/sol/min/src/ai/isolate.rs
- Script de exportación: https://github.com/syndrixoff/our-space-app/blob/sol/min/tools/voice/export_isolator.py
- Runtime Rust rten: https://github.com/robertknight/rten
