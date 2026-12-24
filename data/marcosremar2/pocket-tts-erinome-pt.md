# marcosremar2/pocket-tts-erinome-pt

## Resumen

Pocket TTS Erinome PT es un modelo de síntesis de voz (text-to-speech) en portugués brasileño, afinado por el usuario marcosremar2 a partir del modelo base kyutai/pocket-tts de Kyutai. El modelo reproduce una única voz fija denominada "Erinome" y ha sido destilado a la variante rápida de 6 capas del modelo FlowLM, lo que le permite ejecutarse a velocidad superior al tiempo real en CPU.

El problema que resuelve es disponer de un TTS en portugués brasileño de bajo coste computacional y despliegue local, con calidad de voz cercana a la de referencia y sin dependencia de GPU. El repositorio incluye pesos en formato PyTorch (safetensors), una exportación completa a ONNX Runtime para inferencia en CPU (usada por la aplicación de escritorio ucast en Rust para doblaje offline de portugués) y el modelo profesor de 24 capas del que deriva el estudiante.

La relevancia actual radica en que el modelo obtiene mejores métricas de inteligibilidad y similitud de hablante que la versión base liberada de 6 capas (WER de 6,2 % frente a 8,2 % en una auditoría de 106 frases), manteniendo una velocidad de aproximadamente 3 veces el tiempo real en CPU con 4 hilos, y se distribuye con licencia CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FlowLM (transformer de 6 capas estudiante; profesor de 24 capas) con decodificador de audio streaming Mimi; exportación ONNX en dos grafos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa por frases; el KV cache del FlowLM de 6 capas tiene forma [6, 2, 1, T, 16, 64]) |
| Tipos de cuantizacion | fp32 (ONNX exportado en opset 17, fp32) |
| Idiomas soportados | pt (portugués brasileño) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (.safetensors, yaml de configuración), ONNX (.onnx + .onnx.data en `split/`), voz en .safetensors y voice.bin |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Pocket TTS de Kyutai: un modelo de lenguaje de flujo (FlowLM) combinado con el decodificador de audio streaming Mimi. El estudiante tiene 6 capas y se inicializó a partir de los pesos liberados de la variante portuguesa de 6 capas, con un proceso de destilación de 16.000 pasos y `distill_cfg_coef 1.0` ejecutado con el código oficial de entrenamiento (kyutai-labs/pocket-tts, MIT). El profesor es la variante `portuguese_24l` afinada durante 1.000 pasos sobre la voz Erinome (1,3 GB en `teacher/erinome_24l.safetensors`).

Los datos de entrenamiento proceden principalmente de `marcosremar2/gemini-dataset-erinome` (estilos conversacionales y de ritmo, 7,3 horas de audio generado con Qwen3-TTS, Apache 2.0, con derechos de la voz de referencia confirmados por el propietario del dataset), más 5 horas de texto FLEURS pt_br (CC BY 4.0) leídas por el profesor afinado para la destilación. No se usó audio de otros hablantes. La voz se fija mediante `erinome_6l_voice.safetensors`, exportada de un clip de 6,0 segundos con tono mediano de 236 Hz (salida alrededor de 245 Hz). La exportación ONNX (`onnx/flow_lm.onnx` de 358 MB y `onnx/mimi_decoder.onnx` de 41 MB) se generó con pocket_tts 3.3, opset 17 y fp32, con paridad de error inferior a 4,5e-5 en el paso FlowLM y 6,4e-6 en el audio Mimi frente a PyTorch.

## Capacidades

- Síntesis de voz a texto de salida en portugués brasileño con una voz fija de hablante ("Erinome").
- Generación de audio en streaming a 24 kHz mediante el decodificador Mimi (tramas de 80 ms, 16 latentes por trama, 1920 muestras por latente).
- Ejecución en CPU a aproximadamente 3 veces el tiempo real con 4 hilos en PyTorch y 0,29 veces el tiempo real en ONNX Runtime con 4 hilos en Xeon.
- Soporte de inferencia en dos modos: PyTorch (paquete `pocket_tts`) y ONNX Runtime en CPU (grafos `flow_lm.onnx` y `mimi_decoder.onnx`).
- Detección de fin de frase integrada en el grafo ONNX mediante la salida `eos` (la frase termina 3 tramas después de que `eos` supere −4 a partir de la trama 6, o 5 tramas para frases de 4 palabras o menos).
- No dispone de tool calling, visión, audio de entrada ni modos de razonamiento; es estrictamente un modelo de texto a voz.

## Casos de uso

- Doblaje offline en escritorio: la aplicación ucast ejecuta los grafos ONNX en Rust sobre ONNX Runtime 1.22 para doblar contenido en portugués brasileño sin conexión, aprovechando el bajo consumo de memoria (564 a 457 MB con pesos en archivo separado `split/`).
- Lectura de avisos y notificaciones en aplicaciones locales: al ejecutarse a 3 veces el tiempo real en CPU, puede sintetizar mensajes cortos en tiempo útil sin GPU ni servicios en la nube.
- Locución de contenidos formativos o audiolibros en portugués brasileño: la voz fija y consistente permite generar pistas de audio a partir de texto normalizado (números, fechas y abreviaturas escritos en letras, ya que el modelo lee mal los dígitos).
- Accesibilidad en interfaces de escritorio o línea de comandos: conversión de salida de texto a voz en portugués con un único binario y sin dependencias de servicios externos.
- Evaluación y experimentación en investigación de TTS: el repositorio incluye el profesor de 24 capas, los scripts de destilación y las configuraciones de Slurm, lo que permite reentrenar o destilar a otras voces y tamaños.
- Integración en pipelines de audioprocesado por lotes: la exportación ONNX con grafo de decodificador streaming facilita el procesamiento por frases con estado inicializado (voice.bin) y control de fin de frase por la salida `eos`.

## Benchmarks y rendimiento

Auditoría de pronunciación de 106 frases en portugués con Whisper large-v3-turbo, media de 3 ejecuciones:

| Metrica | Pocket 6l liberado | Este modelo |
|---|---|---|
| WER | 8,2 % | 6,2 % |
| Similitud de hablante a Erinome retenida, WavLM (real vs real 0,889) | 0,834 | 0,855 |
| Similitud ECAPA (real vs real 0,598) | 0,520 | 0,598 |
| DNSMOS (Erinome real 3,36) | 3,25 | 3,31 |
| Velocidad CPU, 4 hilos | ~3× tiempo real | ~3× tiempo real |

Paridad ONNX frente a PyTorch en CPU (onnxruntime 1.22.1, mismas semillas, auditoría de 106 frases): error máximo absoluto del paso FlowLM ≤ 4,5e-5 (teacher forced) y del audio Mimi ≤ 6,4e-6. Round trip con Whisper large-v3-turbo: PyTorch 6,9 / 7,5 / 7,3 % (media 7,2 %), ONNX 7,2 / 7,6 / 7,3 % (media 7,4 %) en tres semillas. Velocidad en CPU (Xeon, 4 hilos): 0,29× tiempo real en ONNX frente a 0,35× en PyTorch.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; el modelo ONNX ocupa 358 MB (FlowLM) + 41 MB (decodificador Mimi) + 4 MB (voice.bin), y el peso en memoria privada del proceso se reduce de 564 a 457 MB al usar los pesos en archivo separado `split/`.
- GPU recomendadas: no se han publicado requisitos de GPU; el modelo está diseñado para CPU (Xeon con 4 hilos) y la variante PyTorch puede ejecutarse con el código oficial de Kyutai.
- Cabe en GPU de consumo: no disponible (no se reportan datos de GPU; el foco declarado es CPU).
- Opciones de despliegue: paquete `pocket_tts` (PyTorch), ONNX Runtime 1.22 en CPU (flujo usado por la aplicación ucast en Rust), ONNX Runtime para escritorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: aproximadamente 3× tiempo real en CPU con 4 hilos en PyTorch; 0,29× tiempo real en ONNX Runtime con 4 hilos en Xeon; el profesor de 24 capas ronda 1× tiempo real con 4 hilos de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (WER auditoría) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pocket TTS Erinome PT (este modelo) | no disponible (6 capas FlowLM) | no disponible | 6,2 % | CC BY 4.0 | Hugging Face, 0 descargas, 0 likes |
| Kyutai Pocket TTS 6l portugués liberado | no disponible (6 capas) | no disponible | 8,2 % | CC BY 4.0 | Hugging Face (kyutai/pocket-tts) |
| Profesor Erinome 24l (`teacher/`) | no disponible (24 capas, 1,3 GB) | no disponible | no disponible | CC BY 4.0 | Incluido en este repositorio |

No se dispone de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Voz única y fija: el modelo solo reproduce la voz Erinome; no permite cambiar de hablante sin reafinado.
- Idioma único: solo portugués brasileño; no hay soporte declarado para otros idiomas.
- Lectura de dígitos deficiente: es necesario normalizar el texto antes de la síntesis (números, fechas, importes y abreviaturas escritos en letras).
- Divergencia en modo libre: al ejecutar ONNX de forma autorregresiva, el bucle puede divergir respecto a PyTorch en algunas frases, del mismo modo que dos ejecuciones de PyTorch en hardware distinto.
- Riesgo de alucinación y contenido: el modelo no está orientado a contenido dañino, pero la licencia CC BY 4.0 remite a las condiciones del modelo base: no suplantar identidad sin consentimiento, no engañar y no generar contenido ilegal o abusivo.
- Datos de entrenamiento sintéticos: 7,3 horas del dataset Erinome se generaron con Qwen3-TTS; los derechos sobre la voz de referencia fueron confirmados por el propietario del dataset, pero el modelo hereda las condiciones de CC BY 4.0 del modelo base.
- Descargas y adopción nulas en el momento de la ficha (0 descargas, 0 likes), por lo que no hay evidencia de uso en producción fuera de la aplicación ucast.
- Los scripts de entrenamiento incluyen rutas y ajustes del clúster del autor; es necesario adaptarlos para reproducir el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/marcosremar2/pocket-tts-erinome-pt
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Dataset de entrenamiento: https://huggingface.co/datasets/marcosremar2/gemini-dataset-erinome
- Código oficial de entrenamiento (Kyutai): https://github.com/kyutai-labs/pocket-tts
- Motor ONNX/ucast: https://github.com/marcosremar/ucast-engine
