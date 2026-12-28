# FarhadShabani/parakeet-ultra-onnx-w8

## Resumen
Parakeet Ultra ONNX w8 es una build cuantizada a 8 bits (weight-only) en formato ONNX de Moondream Parakeet Ultra, una variante post-entrenada de NVIDIA Parakeet TDT 0.6B v3 orientada a reconocimiento automatico del habla (ASR). Lo publica FarhadShabani en Hugging Face y su proposito es ofrecer un reemplazo directo ("drop-in replacement") de parakeet-tdt-0.6b-v3-onnx-w8, manteniendo los grafos y el vocabulario originales y modificando unicamente los pesos `.onnx.data`.

El modelo base es un sistema de reconocimiento de voz del orden de 600 millones de parametros (segun la nomenclatura del modelo NVIDIA original), con una arquitectura encoder-decoder TDT (Token-and-Duration Transducer). Esta build reduce el tamano del repositorio a 0,8 GB gracias a la cuantizacion de los pesos MatMul del encoder, lo que facilita su despliegue en entornos con recursos limitados mediante ONNX Runtime.

Su relevancia actual radica en que permite ejecutar un modelo ASR derivado de un checkpoint reconocido (Parakeet TDT 0.6B v3) en formato ONNX optimizado para carga rapida, sin necesidad de modificar el pipeline de inferencia existente y con licencia CC BY 4.0 sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder TDT (Token-and-Duration Transducer) exportada a ONNX |
| Parametros totales | ~0,6B (segun el modelo base parakeet-tdt-0.6b-v3); recuento exacto no disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit weight-only (symmetric 8-bit `com.microsoft.MatMulNBits`, `block_size=32`, `accuracy_level=4`) en pesos MatMul 2-D del encoder; resto de pesos en FP32 |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | CC BY 4.0 (sin restricciones adicionales) |
| Formato de pesos | ONNX (`.onnx` y `.onnx.data`), con grafo optimizado opcional `encoder-model.optimized.onnx` |

## Arquitectura y entrenamiento
El modelo deriva de NVIDIA Parakeet TDT 0.6B v3, un sistema de reconocimiento automatico del habla basado en arquitectura TDT (Token-and-Duration Transducer), compuesto por un encoder acustico y un decoder que predice tanto tokens como duraciones. Moondream publico una variante post-entrenada (parakeet-ultra) sobre ese checkpoint, y esta build en concreto repaqueta los pesos de Olicorne/parakeet-tdt-0.6b-v3-ultra-onnx (`1024c48e`) dentro del grafo de istupakov/parakeet-tdt-0.6b-v3-onnx.

Tecnicamente, la cuantizacion afecta solo a los pesos MatMul 2-D del encoder (incluidas convoluciones pointwise 1x1 reescritas), que pasan a `com.microsoft.MatMulNBits` simetrico de 8 bits con `block_size=32` y `accuracy_level=4`; el resto de pesos permanece en FP32. Se conservan del export original el redondeo de mantisa de 12 bits y el sesgo `<unk>` suprimido, y esta build omite la cabeza VAD. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en la informacion proporcionada. El grafo `encoder-model.optimized.onnx` pliega constantes y omite formas de entrada para acelerar la carga.

## Capacidades
- Reconocimiento automatico del habla (ASR) en formato encoder-decoder TDT.
- Transcripcion de audio con prediccion conjunta de tokens y duraciones (mecanismo TDT).
- Formato ONNX listo para ejecucion en ONNX Runtime, con grafo optimizado para carga mas rapida.
- Reemplazo directo de parakeet-tdt-0.6b-v3-onnx-w8: los grafos y el `vocab.txt` coinciden byte a byte.
- Cuantizacion weight-only de 8 bits para reducir huella de memoria en inferencia.
- Sin cabeza VAD integrada (omision explicita en esta build).
- Soporte de tool calling, agentes, vision, audio generativo o razonamiento multi-paso: no disponible (modelo ASR especializado).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Transcripcion en produccion con ONNX Runtime: al ser un reemplazo directo de una build ONNX ya existente, se puede integrar en pipelines de ASR sin cambiar grafos ni vocabulario, aprovechando la carga reducida de memoria de la cuantizacion a 8 bits.
- Despliegue en servidores con VRAM o RAM limitadas: el repositorio ocupa 0,8 GB, lo que permite ejecutar ASR en maquinas donde un checkpoint FP32 completo resultaria mas costoso en memoria.
- Procesado por lotes de audio en backend: las builds ONNX se integran en servicios de inferencia basados en ONNX Runtime, adecuadas para transcripcion masiva de llamadas o reuniones.
- Carga rapida en arranque en frio: usar `encoder-model.optimized.onnx` reduce el tiempo de carga en ONNX Runtime, util en funciones serverless o contenedores que se reinician con frecuencia.
- Sustitucion de modelos ASR en aplicaciones existentes: al compartir `vocab.txt` y grafos con parakeet-tdt-0.6b-v3-onnx-w8, encaja como actualizacion de pesos sin cambios en el codigo de integracion.
- Evaluacion de variantes post-entrenadas (Parakeet Ultra) en entornos de investigacion sobre reconocimiento de voz, con licencia permisiva CC BY 4.0.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: no disponible de forma exacta; el repositorio pesa 0,8 GB, aunque parte de los pesos permanece en FP32 y la memoria en ejecucion depende del grafo y del runtime.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el formato ONNX permite ejecucion en CPU y GPU mediante ONNX Runtime, pero no consta validacion especifica.
- Opciones de despliegue: ONNX Runtime con soporte de `com.microsoft.MatMulNBits` (opset 1). Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan indicadas para este modelo.
- Latencia y throughput: no disponibles.
- Nota de carga: para reducir el tiempo de carga en ONNX Runtime, usar `encoder-model.optimized.onnx`, manteniendo `encoder-model.onnx.data` a su lado con el nombre original.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FarhadShabani/parakeet-ultra-onnx-w8 | ~0,6B (base) | ONNX, 8-bit weight-only | No disponible | CC BY 4.0 | Hugging Face |
| FarhadShabani/parakeet-tdt-0.6b-v3-onnx-w8 | ~0,6B (base) | ONNX, 8-bit | No disponible | CC BY 4.0 | Hugging Face |
| moondream/parakeet-ultra | No disponible | No disponible | No disponible | CC BY 4.0 | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6B | No disponible | No disponible | CC BY 4.0 | Hugging Face |
| Olicorne/parakeet-tdt-0.6b-v3-ultra-onnx | ~0,6B (base) | ONNX | No disponible | CC BY 4.0 | Hugging Face |
| istupakov/parakeet-tdt-0.6b-v3-onnx | ~0,6B (base) | ONNX | No disponible | CC BY 4.0 | Hugging Face |

Todos los modelos comparados comparten linaje y licencia; esta build se distingue por ser una variante cuantizada de 8 bits (weight-only) compatible byte a byte con la build de referencia de parakeet-tdt-0.6b-v3-onnx-w8.

## Limitaciones y advertencias
- No se dispone de informacion sobre idiomas y sesgos; aunque el modelo base sea Parakeet TDT 0.6B v3, no debe asumirse cobertura multilingue sin verificar.
- Riesgo de alucinacion/transcripcion erronea inherente a los modelos ASR; no se han publicado metricas (WER) en la informacion disponible.
- Esta build omite la cabeza VAD, por lo que no realiza deteccion de actividad de voz; habra que gestionarla en el pipeline externo.
- Requiere ONNX Runtime con el operador `com.microsoft.MatMulNBits` (opset 1); runtimes sin soporte no podran ejecutarla.
- El grafo optimizado `encoder-model.optimized.onnx` omite formas de entrada; usar el grafo original si las herramientas requieren formas de entrada explicitas.
- No publica recuento de descargas ni likes (0/0), lo que limita la evidencia comunitaria sobre el rendimiento en produccion.
- Licencia CC BY 4.0 sin restricciones adicionales, por lo que el uso comercial es permitido siempre que se mantenga la atribucion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/FarhadShabani/parakeet-ultra-onnx-w8
- Modelo base Moondream Parakeet Ultra: https://huggingface.co/moondream/parakeet-ultra
- Modelo original NVIDIA Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Export ONNX de Olicorne: https://huggingface.co/Olicorne/parakeet-tdt-0.6b-v3-ultra-onnx
- Grafo de referencia de istupakov: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Build de reemplazo directo parakeet-tdt-0.6b-v3-onnx-w8: https://huggingface.co/FarhadShabani/parakeet-tdt-0.6b-v3-onnx-w8
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
