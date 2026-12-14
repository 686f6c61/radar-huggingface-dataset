# alphaedge-ai/whisper-small-cat-32768

## Resumen

`whisper-small-cat-32768` es una version podada (*trimmed*) de `openai/whisper-small` especializada en catalan, publicada por `alphaedge-ai`. El modelo reduce el vocabulario del Whisper original de 51.865 a 32.768 tokens mediante la tecnica de *trimming* documentada por Hugging Face, lo que elimina los tokens poco relevantes para el catalan y recorta el numero total de parametros un 6,07% (de 241.734.912 a 227.068.416). El resultado es un modelo de reconocimiento automatico del habla (ASR) con menor huella de memoria y, segun el autor, un rendimiento equivalente al original en catalan.

La relevancia practica esta en el despliegue: al reducir el vocabulario y el tamano de la matriz de embeddings, el modelo ocupa menos VRAM y permite inferencia en hardware mas modesto, algo util para transcripcion en produccion o en el borde. El modelo se distribuye en formato `safetensors` bajo licencia Apache 2.0, es compatible con la libreria `transformers` y con los endpoints de Hugging Face, y esta etiquetado con la region `eu`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para speech-to-text) |
| Parametros totales | 227.068.416 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | catalan (`ca`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de `openai/whisper-small`: un transformer encoder-decoder con entrada de audio a 16 kHz y ventanas de 30 segundos, disenado para transcripcion automatica del habla. La modificacion respecto al original es exclusivamente de vocabulario: se reduce de 51.865 a 32.768 tokens (un 36,82% menos), lo que tambien reduce el numero de parametros en un 6,07%.

La seleccion de tokens se realizo mediante *mining* sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, identificando los tokens relevantes para el catalan y descartando el resto. El autor no detalla si hubo reentrenamiento adicional tras el podado ni el numero de tokens de entrenamiento empleados; solo indica que el modelo podado deberia comportarse de forma similar al original en catalan. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en catalan.
- Generacion de texto a partir de audio mediante el pipeline `automatic-speech-recognition` de `transformers`.
- Compatible con los endpoints de Hugging Face (`endpoints_compatible`).
- Soporte de la tarea de transcripcion configurable via `generate_kwargs` (`language: catalan`, `task: transcribe`).
- No dispone de soporte multilingue: el podado del vocabulario elimina tokens de otros idiomas, por lo que el rendimiento fuera del catalan puede degradarse.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de audio en catalan en produccion: el modelo puede integrarse en un pipeline `transformers` para convertir grabaciones a 16 kHz en texto, con una huella de memoria menor que el Whisper original.
- Subtitulado automatico de contenido audiovisual en catalan: al ser un modelo pequeno (227 M de parametros), permite generar subtitulos en lotes sin requerir GPUs de gran capacidad.
- Atencion al cliente con voz en catalan: transcripcion de llamadas o mensajes de voz para su posterior analisis o enrutado, aprovechando que el modelo esta especializado en un unico idioma.
- Despliegue en el borde o en entornos con recursos limitados: la reduccion del 6,07% en parametros y del 36,82% en vocabulario facilita la inferencia en hardware modesto o en contenedores con restricciones de memoria.
- Archivado y busqueda de reuniones en catalan: transcripcion de reuniones grabadas para indexar y buscar contenido textual.
- Prototipado rapido de aplicaciones ASR en catalan: al estar disponible en `transformers` y ser compatible con endpoints, permite validar flujos de transcripcion sin infraestructura propia.
- Evaluacion comparativa de tecnicas de *trimming*: util como referencia para medir el impacto del podado de vocabulario en un idioma concreto frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo indica que el modelo podado "deberia rendir de forma similar al original" en catalan, sin aportar metricas (WER, MMLU u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 227 M de parametros en `safetensors` (repo de 0,5 GB), la inferencia en precision completa requiere aproximadamente 1 GB de VRAM, y menos con cuantizacion.
- GPU recomendadas: no disponible; por tamano, cabe en GPUs consumer como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: si, por el tamano reducido del modelo.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-small-cat-32768` | 227.068.416 | no disponible (ventana de 30 s) | catalan | Apache 2.0 | Hugging Face |
| `openai/whisper-small` | 241.734.912 | no disponible (ventana de 30 s) | multilingue | Apache 2.0 | Hugging Face |
| Otros modelos ASR en catalan | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa es con `openai/whisper-small`, del que deriva: el modelo podado reduce vocabulario (36,82%) y parametros (6,07%) a cambio de perder cobertura multilingue.

## Limitaciones y advertencias

- El podado del vocabulario elimina tokens de otros idiomas, por lo que el rendimiento fuera del catalan puede degradarse notablemente.
- No se han publicado metricas de benchmarks (WER u otras) que respalden la equivalencia de rendimiento con el modelo original.
- Riesgo de alucinacion propio de los modelos Whisper en segmentos de audio con ruido o silencio.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `openai/whisper-small` tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El modelo solo soporta catalan; no debe usarse en escenarios multilingues sin validacion previa.
- No se documentan opciones de cuantizacion ni formatos alternativos a `safetensors`.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-cat-32768
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Whisper: https://arxiv.org/abs/2212.04356
