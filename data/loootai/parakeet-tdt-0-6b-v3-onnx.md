# loootai/parakeet-tdt-0.6b-v3-onnx

## Resumen

`loootai/parakeet-tdt-0.6b-v3-onnx` es un espejo (mirror) del modelo de reconocimiento automático del habla (ASR) `nvidia/parakeet-tdt-0.6b-v3` de NVIDIA, en su conversión a formato ONNX cuantizado a int8. El repositorio no introduce cambios propios: replica byte a byte los ficheros generados por `istupakov/parakeet-tdt-0.6b-v3-onnx` en una revisión concreta, con el objetivo de que la descarga que realiza la herramienta `freefall` para transcripción local no se rompa si el repositorio original cambia su historial.

El modelo subyacente es un NeMo Conformer-TDT de aproximadamente 0,6 mil millones de parámetros, especializado en transcripción de voz a texto. La versión ONNX incluye un encoder cuantizado a int8 de unos 652 MB y un decoder-joint int8 de unos 18 MB, lo que reduce el peso del repositorio a unos 0,7 GB y permite ejecución local en CPU sin necesidad de GPU.

Su relevancia práctica es acotada pero clara: sirve como dependencia reproducible para pipelines de ASR offline, con licencia CC-BY-4.0 y sin dependencia de frameworks pesados de NVIDIA en tiempo de inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NeMo Conformer-TDT (Transducer con Token-and-Duration Transducer) |
| Parámetros totales | ~0,6 mil millones (según nombre del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (encoder y decoder-joint) |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento

El modelo base `nvidia/parakeet-tdt-0.6b-v3` emplea una arquitectura Conformer (convolución + atención) combinada con un decodificador de tipo TDT (Token-and-Duration Transducer), que predice de forma conjunta el token emitido y su duración, lo que acelera la decodificación frente a transducers clásicos y permite alinear audio y texto de forma más eficiente. El tamaño indicado en el nombre es de 0,6B parámetros.

No se dispone en la información proporcionada de detalles sobre el corpus de entrenamiento, número de tokens, composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino supervisado. La conversión a ONNX y la cuantización int8 provienen del repositorio `istupakov/parakeet-tdt-0.6b-v3-onnx`, y este repositorio es un espejo exacto sin modificaciones (los hashes SHA-256 de cada fichero están documentados en la model card).

## Capacidades

- Reconocimiento automático del habla (speech-to-text) en local.
- Inferencia offline mediante runtime ONNX, sin dependencia de CUDA.
- Ejecución en CPU con pesos int8, lo que reduce requisitos de memoria.
- Decodificación TDT con predicción conjunta de token y duración.
- No se documentan capacidades de traducción, diarización, timestamps por palabra, tool calling ni agentes en la información disponible.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Transcripción local en aplicaciones de escritorio: la herramienta `freefall` descarga estos ficheros para convertir voz a texto sin enviar audio a servicios en la nube; el espejo garantiza que la descarga no se rompa si el repositorio original cambia.
- Subtitulado offline de grabaciones: el modelo puede transcribir audio pregrabado en un pipeline batch ejecutado en CPU, aprovechando el encoder int8 de 652 MB.
- Dictado por voz en entornos sin conexión: integrable en editores o notas personales donde no se permite salida a Internet.
- Procesamiento de audio en servidores sin GPU: al estar en ONNX int8, puede desplegarse en contenedores ligeros con runtime ONNX Runtime en CPU.
- Pipelines de accesibilidad: generación de transcripciones para contenido audiovisual en entornos con requisitos de privacidad (datos que no salen del equipo).
- Reproducibilidad de builds: al fijar hashes SHA-256 de cada fichero, sirve como dependencia verificable en entornos de CI que necesiten un ASR determinista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en inferencia CPU; en GPU, el encoder int8 de ~652 MB más el decoder-joint de ~18 MB requieren del orden de 1-2 GB de memoria, aunque no se documenta oficialmente.
- GPU recomendadas: no disponible; el formato ONNX int8 está pensado para ejecución en CPU con ONNX Runtime.
- Cabe en cualquier equipo consumer: el repositorio completo ocupa 0,7 GB y el modelo puede ejecutarse en CPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integración con la herramienta `freefall`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo ASR ONNX).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loootai/parakeet-tdt-0.6b-v3-onnx` (este) | ~0,6B | no disponible | ONNX int8 | CC-BY-4.0 | Espejo exacto de la conversión de `istupakov` |
| `nvidia/parakeet-tdt-0.6b-v3` | ~0,6B | no disponible | NeMo / PyTorch | CC-BY-4.0 | Modelo original de NVIDIA |
| `istupakov/parakeet-tdt-0.6b-v3-onnx` | ~0,6B | no disponible | ONNX int8 | CC-BY-4.0 | Conversión original; este repo replica sus ficheros |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un espejo sin mantenimiento propio: si el repositorio upstream o la conversión original se actualizan, este espejo no reflejará los cambios.
- La cuantización int8 puede introducir una ligera degradación de precisión frente a los pesos originales en punto flotante; no se documenta la magnitud de esa pérdida.
- No se especifican los idiomas soportados en la información disponible; conviene consultar la model card de NVIDIA antes de usarlo en producción multilingüe.
- Riesgo de alucinación en ASR: como cualquier modelo de transcripción, puede generar texto plausible en segmentos con ruido o silencios; no se documentan métricas de WER.
- Licencia CC-BY-4.0: permite uso comercial con atribución a NVIDIA como autor del modelo original; es necesario conservar la atribución.
- No se documentan limitaciones de longitud de audio, pero el contexto del modelo no está especificado.
- El pipeline no está declarado en Hugging Face (`Pipeline: no disponible`), por lo que las herramientas que dependan de ese metadato no lo detectarán automáticamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loootai/parakeet-tdt-0.6b-v3-onnx
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Conversión ONNX de referencia: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Herramienta `freefall`: https://github.com/walidboulanouar/freefall
