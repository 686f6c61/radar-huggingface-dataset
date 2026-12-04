# cormort/blackbear-flash-asr-onnx

## Resumen

BlackBear-Flash-ASR (ONNX INT8) es una exportación cuantizada del modelo de reconocimiento automático del habla (ASR) OpenFormosa/blackbear-flash-asr, publicada por el usuario cormort. El modelo original lo desarrolla OpenFormosa y está orientado a la transcripción de mandarín taiwanés y taiwanés (hokkien, código `nan`). Esta variante no añade capacidades nuevas: su objetivo es hacer viable la inferencia del modelo en el navegador del cliente mediante `onnxruntime-web` y WebAssembly, sin depender de servidores.

El cambio principal respecto al modelo base es técnico: se exportan a ONNX (opset 17) el codificador acústico causal de 4 bloques y la cabeza CTC, se aplica cuantización dinámica de pesos `QUInt8` y se integra el `ArgMax` en el grafo para que la salida sea directamente un tensor de identificadores de token. El resultado reduce el tamaño de 191 MB a unos 48 MB manteniendo una similitud coseno superior a 0,9998 frente a FP32, según la model card.

La relevancia de esta ficha es acotada pero concreta: es un artefacto de despliegue para ASR en el borde (navegador), con licencia Apache-2.0, dos idiomas y un enfoque de streaming. No hay información publicada sobre parámetros, arquitectura detallada del modelo base ni benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador acústico causal de 4 bloques + cabeza CTC (exportado a ONNX, opset 17) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Dinámica `QUInt8` (ONNX Runtime) |
| Idiomas soportados | zh (mandarín taiwanés), nan (taiwanés/hokkien) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17); artefactos auxiliares `prompts.json` y `vocab.json` |

## Arquitectura y entrenamiento

La información disponible describe únicamente la variante exportada: un codificador acústico causal de 4 bloques con cabeza CTC, convertido a ONNX con `ArgMax` integrado en el grafo para devolver `token_ids`. La causalidad del codificador es coherente con el uso en streaming, aunque no se detallan mecanismos de atención, dimensiones ocultas ni número de capas más allá del recuento de bloques.

No se especifican en la información proporcionada los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) ni innovaciones como decodificación especulativa o atención lineal. La cuantización aplicada es dinámica de pesos a `QUInt8`, con una similitud coseno superior a 0,9998 respecto a FP32 según el autor, lo que sugiere una degradación numérica mínima en la representación de pesos.

## Capacidades

- Reconocimiento automático del habla (ASR) en mandarín taiwanés y taiwanés/hokkien.
- Decodificación CTC con salida directa de identificadores de token (`token_ids`) gracias al `ArgMax` integrado en el grafo ONNX.
- Procesamiento en streaming, derivado de la naturaleza causal del codificador.
- Inferencia en navegador mediante `onnxruntime-web` y WebAssembly, sin backend servidor.
- Decodificación ligera en cliente usando la tabla BPE a nivel de byte (`vocab.json`) y los tensores de condicionamiento de idioma (`prompts.json`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio generativo: no disponible (solo entrada de audio para transcripción).

## Casos de uso

- Transcripción en el navegador sin servidor: el modelo se ejecuta con `onnxruntime-web` sobre WASM, de modo que el audio del usuario no sale del dispositivo; adecuado para aplicaciones de dictado o subtitulado en tiempo real con requisitos de privacidad.
- Subtitulado en directo de contenido en mandarín taiwanés o taiwanés: la naturaleza causal del codificador permite alimentar audio por fragmentos y emitir tokens de forma incremental.
- Herramientas de accesibilidad web: integración en editores o formularios para dictado por voz en variedades lingüísticas poco cubiertas por ASR comerciales.
- Aplicaciones offline-first o PWA: al pesar unos 48 MB en `QUInt8`, el modelo puede cachearse y ejecutarse sin conexión tras la primera carga.
- Preprocesado de audio en pipelines de datos: transcripción local de corpus en zh/nan antes de enviar texto a modelos mayores, reduciendo coste y exposición de datos.
- Prototipado y evaluación de ASR en el borde: útil para comparar latencia y calidad de la cuantización `QUInt8` frente a FP32 en entornos de navegador antes de decidir un despliegue en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de calidad reportado por el autor es la similitud coseno superior a 0,9998 entre la salida cuantizada y FP32, que mide fidelidad numérica, no precisión de transcripción (WER/CER).

## Requisitos de hardware

- VRAM estimada: no aplica en el escenario objetivo (inferencia en navegador vía WASM); el artefacto ocupa aproximadamente 48 MB en `QUInt8`.
- GPU recomendadas: no disponible; el despliegue previsto es CPU del cliente a través de WebAssembly.
- ¿Cabe en GPU de consumo? El tamaño es trivial para cualquier GPU moderna, pero no se documentan requisitos de aceleración por GPU para esta exportación.
- Opciones de despliegue: `onnxruntime-web` (objetivo declarado), y potencialmente ONNX Runtime nativo en servidor o edge.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cormort/blackbear-flash-asr-onnx | no disponible | no disponible | zh, nan | Apache-2.0 | ONNX `QUInt8` |
| OpenFormosa/blackbear-flash-asr | no disponible | no disponible | zh, nan | no disponible en esta ficha | no disponible en esta ficha |
| Alternativas ASR multilingües (p. ej. Whisper) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de especificaciones del modelo base en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Cobertura lingüística restringida a mandarín taiwanés y taiwanés/hokkien; el rendimiento en otras variedades del chino no está documentado.
- No hay métricas de precisión (WER/CER) publicadas para esta exportación; la similitud coseno no garantiza calidad de transcripción en audio real.
- La cuantización `QUInt8` puede degradar ligeramente la precisión frente a FP32 en condiciones de ruido o acentos no representados en el entrenamiento.
- El modelo base y su dataset de entrenamiento no están documentados en la información disponible, lo que impide evaluar sesgos demográficos o dialectales.
- Riesgo de alucinación inherente a los sistemas CTC en audio ambiguo o silencioso; conviene validar con umbrales de confianza.
- El repositorio figura con 0 descargas y 0 likes y un tamaño reportado de 0.0 GB, lo que sugiere que los artefactos podrían no estar completamente subidos; verificar antes de integrar.
- Aunque la licencia es Apache-2.0, se deben conservar `LICENSE` y `NOTICE` del modelo original al redistribuir.
- Uso comercial permitido por licencia, pero sin garantías del autor sobre idoneidad para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cormort/blackbear-flash-asr-onnx
- Modelo base: https://huggingface.co/OpenFormosa/blackbear-flash-asr
- ONNX Runtime Web: no disponible en la información proporcionada
- Paper, blog o demo: no disponible
