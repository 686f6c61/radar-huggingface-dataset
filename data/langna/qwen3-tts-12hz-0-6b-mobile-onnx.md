# langna/Qwen3-TTS-12Hz-0.6B-Mobile-ONNX

## Resumen

Qwen3-TTS 12Hz 0.6B Mobile ONNX es un paquete de inferencia en formato ONNX derivado de Qwen/Qwen3-TTS-12Hz-0.6B-Base, un modelo de síntesis de voz (text-to-speech) con capacidad de clonación de voz. Lo publica el usuario langna (bajo la marca LyraStudio) y está optimizado para ejecución local en dispositivos móviles mediante ONNX Runtime con Execution Provider de CPU.

El paquete reduce el tamaño original de 5,51 GiB (versión FP32 con doble Talker) a 2,15 GiB mediante cuantización selectiva: FP16 en las capas lineales del Talker unificado, INT8 por canal en el code predictor y FP32 sin cambios en el vocoder y el speaker encoder para preservar la fidelidad de la clonación de voz. Está pensado para aplicaciones on-device donde el espacio de almacenamiento y la memoria son limitados.

La relevancia actual radica en que demuestra una estrategia de cuantización mixta viable para TTS en móvil: el uso de 8 bits en lugar de 4 bits en las operaciones MatMul se debe a que onnxruntime-android 1.22 en CPU solo desempaqueta 4 bits, y esa cuantización no supera los umbrales de calidad de clonación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neural basada en Qwen3-TTS: Talker unificado, code predictor, vocoder y speaker encoder ECAPA-TDNN |
| Parametros totales | 0,6B (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (lineales del Talker y embeddings), INT8 por canal (code predictor), FP32 (vocoder, speaker encoder, lm_head, RMSNorm, QK-Norm, M-RoPE, Softmax) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (+ ficheros .data, embeddings .npy en FP16 y tokenizer BPE) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-TTS en su variante de 12 Hz y 0,6B de parámetros, compuesta por un Talker unificado que genera tokens de códec de audio, un code predictor de 5 capas, un vocoder a 24 kHz y un speaker encoder ECAPA-TDNN para la clonación de voz. El paquete ONNX reorganiza estos componentes en cuatro grafos separados: `talker_unified.onnx` (853 MiB), `code_predictor.onnx` (196 MiB), `vocoder.onnx` con su fichero de datos (438 MiB) y `speaker_encoder.onnx` (34 MiB), más tablas de embeddings en FP16 (681 MiB) y el tokenizer BPE (4 MiB).

La cuantización aplicada es deliberadamente selectiva. En el Talker unificado se usan operaciones MatMul en FP16 mientras que RMSNorm, QK-Norm, M-RoPE, Softmax y `lm_head` permanecen en FP32. El code predictor se cuantiza a INT8 por canal manteniendo el `lm_head` en FP32. El vocoder y el speaker encoder se conservan íntegramente en FP32 para no alterar la identidad de la voz clonada ni la fidelidad de la forma de onda. Los datos de entrenamiento originales del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en formato de audio a 24 kHz.
- Clonación de voz mediante el speaker encoder ECAPA-TDNN incluido en el paquete.
- Inferencia local on-device en CPU con ONNX Runtime (probado con onnxruntime-android 1.22).
- Generación de tokens de códec de audio a una tasa de 12 Hz (frame rate del modelo base).
- Soporte de cuantización mixta FP16/INT8/FP32 con control fino de precisión por componente.
- Capacidades multilingües: no disponible.
- Tool calling, agentes, visión, audio de entrada o modo de razonamiento: no disponibles (modelo exclusivamente TTS).

## Casos de uso

- Asistentes de voz en aplicaciones móviles sin conexión: el paquete de 2,15 GiB cabe en el almacenamiento de un teléfono moderno y se ejecuta en CPU mediante ONNX Runtime, permitiendo síntesis de voz local sin enviar texto a servidores externos.
- Clonación de voz personalizada en dispositivos: el speaker encoder ECAPA-TDNN en FP32 permite registrar una voz de referencia y sintetizar nuevas frases con esa identidad, útil en apps de accesibilidad o lectura de contenidos.
- Lectura de notificaciones y mensajes en segundo plano: al no requerir GPU ni servicios en la nube, el modelo puede integrarse en un servicio del sistema operativo móvil que lea notificaciones en voz alta con baja latencia de arranque.
- Audiolibros y lectura de artículos en apps de lectura: la tasa de 12 Hz del códec reduce el número de tokens de audio por segundo, lo que abarata la generación de pasajes largos en dispositivos con recursos limitados.
- Integración en aplicaciones de terceros con licencia permisiva: al ser Apache-2.0, puede embeberse en productos comerciales sin obligación de liberar el código de la aplicación, siempre que se respeten las condiciones de la licencia.
- Evaluación y benchmarking de cuantización en pipelines de TTS: el paquete documenta umbrales de calidad (minLogitsCosine = 0,9919 frente a 0,990) y sirve como referencia para comparar estrategias FP16/INT8/FP32 en modelos de voz.
- Prototipado de interfaces conversacionales en entornos sin GPU: permite a desarrolladores probar flujos de voz en portátiles o dispositivos embebidos antes de migrar a infraestructura con aceleración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de calidad proporcionado es la métrica interna del autor: `minLogitsCosine = 0.9919` frente al Talker unificado en FP32, con un umbral de aceptación de `0.990` (Hard Gate 2). No se reportan métricas de MOS, WER, latencia ni throughput.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el paquete ocupa 2,15 GiB en disco; en memoria, el Talker unificado (853 MiB) más embeddings (681 MiB) y el code predictor (196 MiB) sugieren un pico de 1,5-2 GiB de RAM durante la inferencia, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no se especifican; el paquete está orientado a CPU mediante ONNX Runtime CPU EP (probado con onnxruntime-android 1.22).
- Compatibilidad con GPU consumer: no disponible; el diseño es explícitamente para ejecución en CPU de dispositivos móviles.
- Opciones de despliegue: ONNX Runtime (CPU EP en Android y escritorio), con integración en la aplicación LyraStudio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| langna/Qwen3-TTS-12Hz-0.6B-Mobile-ONNX | 0,6B | no disponible | minLogitsCosine 0,9919 vs FP32 | Apache-2.0 | Hugging Face, 2,15 GiB |
| elbruno/Qwen3-TTS-12Hz-0.6B-Base-ONNX | 0,6B | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base | 0,6B | no disponible | referencia FP32 | Apache-2.0 | Hugging Face |

El paquete Mobile ONNX se diferencia de las otras dos variantes por su cuantización mixta orientada a móvil (FP16/INT8/FP32) y por reducir el tamaño de 5,51 GiB a 2,15 GiB. No se dispone de datos de benchmarks comparativos entre las tres variantes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen3-TTS, hereda los sesgos del modelo base, que no se documentan aquí.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto, pero la síntesis puede producir artefactos acústicos o prosodia incorrecta en textos fuera de dominio; no se reportan tasas de error.
- Limitaciones de contexto e idioma: no se especifica la longitud máxima de texto de entrada ni la lista de idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y conservación del aviso de licencia; no hay cláusulas de uso restringido conocidas.
- Caveat de producción: la cuantización INT8 del code predictor y FP16 del Talker introducen una desviación medida (minLogitsCosine 0,9919) frente a FP32; para aplicaciones que exijan fidelidad máxima de clonación puede ser preferible el paquete FP32 original de 5,51 GiB.
- Dependencia de onnxruntime-android 1.22: el diseño evita MatMulNBits de 8 bits porque esa versión solo desempaqueta 4 bits en CPU; versiones distintas de ONNX Runtime pueden requerir revalidación.
- Requiere un tokenizer_encoder adicional de 193 MiB de otro repositorio, lo que complica el despliegue en un único paquete.
- El repositorio tiene 0 descargas y 3 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/langna/Qwen3-TTS-12Hz-0.6B-Mobile-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Paquete ONNX de referencia: https://huggingface.co/elbruno/Qwen3-TTS-12Hz-0.6B-Base-ONNX
