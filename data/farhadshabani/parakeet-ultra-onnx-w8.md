# FarhadShabani/parakeet-ultra-onnx-w8

## Resumen

Parakeet Ultra ONNX W8 es una conversión cuantizada a 8 bits (weight-only) del modelo de reconocimiento automático del habla Moondream Parakeet Ultra, una variante entrenada por Moondream sobre la base de NVIDIA Parakeet TDT 0.6B v3. Lo publica el usuario FarhadShabani en Hugging Face como build ONNX listo para inferencia con ONNX Runtime, con pesos cuantizados de forma simétrica en los MatMul del encoder y el resto de pesos en FP32.

El modelo resuelve la tarea de transcripción de voz a texto (pipeline `automatic-speech-recognition`) con un tamaño de alrededor de 0,6B parámetros, de modo que puede ejecutarse en hardware modesto sin depender de GPUs de gran memoria. Su relevancia práctica reside en que es un reemplazo directo de `parakeet-tdt-0.6b-v3-onnx-w8`: los grafos `.onnx` y el `vocab.txt` coinciden byte a byte, y solo cambian los ficheros `.onnx.data` de pesos, por lo que se puede integrar en pipelines existentes sin tocar el código de carga.

La ficha se centra en el build ONNX cuantizado, no en el modelo original de NVIDIA ni en la variante post-entrenada de Moondream. El repositorio ocupa 0,8 GB y se distribuye bajo licencia CC BY 4.0 sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (transducer con predictor de duración) exportado a ONNX; derivado de NVIDIA Parakeet TDT 0.6B v3 |
| Parámetros totales | ~0,6B (según el modelo base NVIDIA Parakeet TDT 0.6B v3) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits weight-only (`com.microsoft.MatMulNBits`, `block_size=32`, `accuracy_level=4`) en los MatMul 2D del encoder, incluidos los pointwise 1x1 reescritos; resto de pesos en FP32 |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`.onnx` + `.onnx.data`); requiere ONNX Runtime con soporte de `com.microsoft.MatMulNBits` (opset 1) |

## Arquitectura y entrenamiento

El modelo subyacente es un transducer TDT (Token-and-Duration Transducer) de NVIDIA, del que este repositorio solo contiene la exportación ONNX. La model card no detalla el dataset de entrenamiento original ni si hubo RLHF o DPO; únicamente indica que la variante "Ultra" procede de un post-entrenamiento de Moondream sobre Parakeet TDT 0.6B v3 y que los pesos de este build provienen de una exportación intermedia de Olicorne, repackada en el grafo ONNX de istupakov.

Los cambios técnicos del build son concretos: los pesos MatMul 2D del encoder (incluidas las convoluciones pointwise 1x1 reescritas) se cuantizan a 8 bits simétricos con `com.microsoft.MatMulNBits` y bloque de 32, mientras el resto permanece en FP32. Los pesos conservan el redondeo a mantisa de 12 bits de la exportación de origen y el sesgo de `<unk>` suprimido. Este build omite la cabecera VAD (detección de actividad de voz), por lo que la segmentación previa del audio debe hacerse fuera del modelo.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto).
- Inferencia mediante ONNX Runtime, sin dependencias de PyTorch.
- Compatible como reemplazo directo de `parakeet-tdt-0.6b-v3-onnx-w8` a nivel de grafo y vocabulario.
- Salida con tokens y duraciones por el mecanismo TDT del modelo base.
- No dispone de cabecera VAD integrada en este build.
- Capacidades multilingües, de tool calling, de agentes o multimodales: no disponibles en la información publicada.

## Casos de uso

- Transcripción por lotes en servidores de CPU: al ser un modelo de ~0,6B en ONNX 8 bits, puede ejecutarse con ONNX Runtime en máquinas sin GPU para procesar ficheros de audio archivados.
- Sustitución directa en pipelines existentes: al compartir grafos `.onnx` y `vocab.txt` con `parakeet-tdt-0.6b-v3-onnx-w8`, se puede cambiar solo el repositorio de pesos para pasar de la variante base a la variante "Ultra" sin modificar el código de carga.
- Subtitulado y generación de transcripciones en aplicaciones de escritorio: el tamaño reducido del repositorio (0,8 GB) permite empaquetar el modelo en aplicaciones locales que transcriben grabaciones sin conexión.
- Análisis de llamadas y reuniones: integrar el modelo en un pipeline de post-procesado que recibe audio segmentado por un VAD externo (al faltar la cabecera VAD en este build) y genera texto para búsqueda y resúmenes posteriores.
- Prototipado rápido de ASR en entornos de investigación: la exportación ONNX con pesos 8 bits facilita medir el impacto de la cuantización frente al modelo de referencia en FP32.
- Servicio de transcripción de bajo coste en edge: su tamaño permite desplegarlo en dispositivos con memoria limitada cuando no se requiere la máxima precisión del modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria estimada: el repositorio ocupa 0,8 GB; la mayor parte de los pesos del encoder están en 8 bits y el resto en FP32, por lo que la huella de inferencia ronda el gigabyte, más el overhead de ONNX Runtime.
- GPU recomendadas: no se especifican en la model card; por tamaño, cualquier GPU consumer con más de 2 GB de VRAM puede cargar el modelo, incluida una RTX 3060 o superior.
- Cabe en GPU consumer y en CPU: el build está orientado a ONNX Runtime y no requiere GPU.
- Opciones de despliegue: ONNX Runtime con soporte de `com.microsoft.MatMulNBits`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| FarhadShabani/parakeet-ultra-onnx-w8 | ~0,6B | ONNX | 8 bits weight-only (encoder) | CC BY 4.0 | Objeto de esta ficha; sin cabecera VAD |
| FarhadShabani/parakeet-tdt-0.6b-v3-onnx-w8 | ~0,6B | ONNX | 8 bits weight-only | CC BY 4.0 | Reemplazo directo; grafos y vocabulario idénticos |
| Olicorne/parakeet-tdt-0.6b-v3-ultra-onnx | ~0,6B | ONNX | no disponible | CC BY 4.0 | Exportación de origen de los pesos "Ultra" |
| istupakov/parakeet-tdt-0.6b-v3-onnx | ~0,6B | ONNX | no disponible | CC BY 4.0 | Grafo ONNX base sobre el que se repackean los pesos |
| nvidia/parakeet-tdt-0.6b-v3 | ~0,6B | no disponible | no disponible | CC BY 4.0 | Modelo original de NVIDIA |
| moondream/parakeet-ultra | no disponible | no disponible | no disponible | CC BY 4.0 | Variante post-entrenada de Moondream |

## Limitaciones y advertencias

- Este build omite la cabecera VAD: el audio debe segmentarse previamente con una herramienta externa.
- La inferencia exige ONNX Runtime con el operador `com.microsoft.MatMulNBits` (opset 1); versiones sin ese operador fallarán al cargar el grafo.
- Los pesos conservan el redondeo a mantisa de 12 bits de la exportación de origen y el sesgo de `<unk>` suprimido, lo que puede afectar a la precisión respecto al modelo en FP32.
- No se han publicado idiomas soportados ni benchmarks; la evaluación de calidad debe hacerse por cuenta del usuario.
- Es una conversión de terceros: la precisión y el comportamiento pueden diferir del modelo original de NVIDIA y de la variante de Moondream.
- Licencia CC BY 4.0: permite uso comercial con atribución obligatoria a Moondream, NVIDIA, Olicorne, Ilya Stupakov y el autor del repack.
- Riesgo de alucinación en transcripciones con audio ruidoso o dominios no cubiertos: no disponible en la información publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FarhadShabani/parakeet-ultra-onnx-w8
- Modelo base: https://huggingface.co/moondream/parakeet-ultra
- Modelo NVIDIA original: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Exportación de origen de los pesos: https://huggingface.co/Olicorne/parakeet-tdt-0.6b-v3-ultra-onnx
- Grafo ONNX base: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Build al que reemplaza: https://huggingface.co/FarhadShabani/parakeet-tdt-0.6b-v3-onnx-w8
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
